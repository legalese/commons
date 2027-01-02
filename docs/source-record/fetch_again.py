#!/usr/bin/env python3
"""Fetch a linked source again, run its converter, and say whether the words are the same.

  python3 -I docs/source-record/fetch_again.py RECORD.meta.json [RECORD ...] [--save DIR] [--compare FOLDER]

For each record it says exactly one of:
  same words
  different words, look for a new edition
  could not check (with why)
The words are what is compared: a web page's download hash changes between visits and says nothing by itself.
It takes its form from the fetch scripts that some subjects had beside their encodings (fetch.sh, fetch-sso.py; in the git
history before 2026-12-23): name every input and its digest, refuse what is not the expected thing, convert, keep both.

  --save DIR        keep the converted text as DIR/<record stem>.txt and each download beside it as
                    DIR/<record stem>-<last part of its address>, numbered when two would have one name; different words
                    are named by their sha256 instead, and overwrite nothing of the record's; DIR is outside this repository
  --compare FOLDER  when every record gives the same words, repeat the comparison of that encoding's quote lines and
                    record it (record_comparison.py --write)

It makes one request for robots.txt of each host and one for each input, waits between requests, retries nothing,
and treats a refusal, a challenge page or a redirect to a held host as "could not check".
After a refusal or a challenge it asks that host for nothing more in the same run.
It makes no request at all for a host on a register hold.
It does not fetch a git pin.
Exit status: 0 all the same words; 3 some are different; 4 some could not be checked (and none differ); 2 usage.
Decided by Claude 2027-01-02, pending Meng's review.
"""
import argparse
import hashlib
import http.client
import importlib.util
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
import urllib.robotparser
from urllib.parse import urlsplit

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)        # python3 -I leaves the script's folder off the path
sys.dont_write_bytecode = True
import checked_page as P        # noqa: E402
import linked as L              # noqa: E402

CONVERTERS = os.path.join(HERE, 'converters')
AGENT = 'legalese-commons-source-fetcher/1.0 (+https://github.com/legalese/commons)'
PAUSE = 5                       # seconds between two requests, or more where robots.txt asks for more
# Hosts that ask for more care than that, as (seconds between requests, requests in one run): ENCODING-GUIDE.md, section 8.
SLOW = {'www.legislation.gov.au': (20, 20)}
CHALLENGE = re.compile(rb'<title>\s*Just a moment|cf-chl-|cf_chl_')
SAME, DIFFERENT, UNCHECKED = 'same words', 'different words, look for a new edition', 'could not check'


class Refused(Exception):
    pass


def held(url):
    return bool(P.HOSTS.search(urlsplit(url).hostname or ''))


def allowed_url(url):
    if urlsplit(url).scheme not in ('http', 'https'):
        raise Refused('the address is not http or https')
    if held(url):
        raise Refused('the host is on a register hold, so no request was made')


class _Redirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        allowed_url(newurl)
        if urlsplit(newurl).hostname != urlsplit(req.full_url).hostname:
            raise Refused(f'it redirects to {urlsplit(newurl).hostname}, whose robots.txt has not been read; '
                          'put the address it redirects to in the record')
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def get(url):
    """-> (status, headers as a dict with lower-case names, body).  One request, and the redirects it leads to."""
    allowed_url(url)
    opener = urllib.request.build_opener(_Redirects)
    try:
        with opener.open(urllib.request.Request(url, headers={'User-Agent': AGENT}), timeout=60) as r:
            return r.status, {k.lower(): v for k, v in r.headers.items()}, r.read()
    except urllib.error.HTTPError as e:
        return e.code, {k.lower(): v for k, v in e.headers.items()} if e.headers else {}, b''


class Web:
    def __init__(self, fetch=get, sleep=time.sleep):
        self.fetch, self.sleep = fetch, sleep
        self.robots = {}
        self.refused = {}       # host -> why: after a refusal nothing more is asked of that host
        self.last = None
        self.asked = {}        # host -> how many requests it has had

    def _request(self, url, pause=PAUSE):
        if self.last is not None:
            self.sleep(max(pause, SLOW.get(urlsplit(url).hostname, (0, None))[0]))
        self.last = url
        host = urlsplit(url).hostname
        slow, most = SLOW.get(host, (0, None))
        if most is not None and self.asked.get(host, 0) >= most:
            raise Refused(f'{host} takes at most {most} requests in one run')
        self.asked[host] = self.asked.get(host, 0) + 1
        return self.fetch(url)

    def download(self, url):
        allowed_url(url)
        parts = urlsplit(url)
        host = f'{parts.scheme}://{parts.netloc}'
        if host in self.refused:
            raise Refused(f'no request made, because {self.refused[host]}')
        if host not in self.robots:
            status, _, body = self._request(host + '/robots.txt')
            if status in (404, 410):
                body = b''
            elif status != 200 or CHALLENGE.search(body):
                self.refused[host] = f'{parts.netloc} has already refused in this run'
                raise Refused(f'robots.txt of {parts.netloc} could not be read (HTTP {status})')
            rules = urllib.robotparser.RobotFileParser()
            rules.parse(body.decode('utf-8', 'replace').splitlines())
            self.robots[host] = rules
        rules = self.robots[host]
        if not rules.can_fetch(AGENT, url):
            raise Refused(f'robots.txt of {parts.netloc} does not allow it')
        status, headers, body = self._request(url, max(PAUSE, rules.crawl_delay(AGENT) or 0))
        challenge = 'cf-mitigated' in headers or CHALLENGE.search(body)
        if challenge or status in (401, 403, 429, 451):
            self.refused[host] = f'{parts.netloc} has already refused in this run'
        if challenge:
            raise Refused(f'{parts.netloc} answered with a challenge page, which is a no')
        if status != 200:
            raise Refused(f'{parts.netloc} answered HTTP {status}')
        return body


def load_converter(entry):
    name = str(entry.get('name', ''))
    if not re.fullmatch(r'[a-z0-9_]+[.]py', name):
        raise Refused(f'the converter {name!r} is not a script of docs/source-record/converters/')
    path = os.path.join(CONVERTERS, name)
    try:
        with open(path, 'rb') as fh:
            body = fh.read()
    except OSError:
        raise Refused(f'there is no converter {name}')
    if hashlib.sha256(body).hexdigest() != entry.get('converter_sha256'):
        raise Refused(f'{name} is not the converter the record names (its sha256 differs)')
    spec = importlib.util.spec_from_file_location('converter_' + name[:-3], path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def download_name(stem, url, body):
    last = re.sub(r'[^A-Za-z0-9._-]+', '-', urlsplit(url).path.rstrip('/').rsplit('/', 1)[-1]).strip('-.') or 'download'
    suffix = '.pdf' if body.startswith(b'%PDF-') else '.html' if body.lstrip()[:1] == b'<' else '.bin'
    return f'{stem}-{last}' if last.endswith(suffix) else f'{stem}-{last}{suffix}'


def save(folder, stem, outcome, text, got):
    """Keep the text and the downloads. Only the record's own words are written over <stem>.txt: other words are named by
    their sha256, and so are their downloads, so that the copy the record describes is not lost."""
    sha = hashlib.sha256(text).hexdigest()
    if outcome == SAME:
        text_name, prefix = stem + '.txt', stem
    else:
        text_name, prefix = sha + '.txt', f'{stem}-{sha[:12]}'
    names = [download_name(prefix, url, body) for url, _, body in got]
    if len(set(names)) < len(names):
        names = [download_name(f'{prefix}-{i}', url, body) for i, (url, _, body) in enumerate(got, 1)]
    os.makedirs(folder, exist_ok=True)
    for name, body in [(text_name, text)] + [(name, body) for name, (_, _, body) in zip(names, got)]:
        with open(os.path.join(folder, name), 'wb') as fh:
            fh.write(body)


def fetch_again(record, web, got=None):
    """-> (SAME, DIFFERENT or UNCHECKED, why or None, the converted text as bytes or None).
    `got`, if a list is given, receives (address, recorded download hash, body) for each download."""
    try:
        if not L.is_linked(record):
            raise Refused('it is not the record of a linked source')
        want = record['words'].get('sha256')
        if not isinstance(want, str) or not L.HASH.match(want):
            raise Refused('the record has no words hash')
        entry = L.converter_of(record)
        if not entry:
            raise Refused('the record names no converter with a hash')
        inputs = (record.get('proof') or {}).get('inputs') or []
        if not inputs:
            raise Refused('the record names no input')
        if any(not i.get('url') for i in inputs):
            raise Refused('an input is a git pin, which this script does not fetch')
        converter = load_converter(entry)
        for i in inputs:        # every address is looked at before the first request
            allowed_url(i['url'])
        downloads = [web.download(i['url']) for i in inputs]
        if got is not None:
            got += [(i['url'], i.get('download_sha256'), body) for i, body in zip(inputs, downloads)]
        try:
            text = converter.convert(downloads).encode('utf-8')
        except Exception as e:
            raise Refused(f'the converter could not read what was fetched ({e})')
    except Refused as e:
        return UNCHECKED, str(e), None
    except (OSError, ValueError, http.client.HTTPException) as e:
        return UNCHECKED, f'the request failed ({e})', None
    return (SAME if hashlib.sha256(text).hexdigest() == want else DIFFERENT), None, text


def main(argv=None, web=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('records', nargs='+')
    ap.add_argument('--save')
    ap.add_argument('--compare')
    ap.add_argument('--root', default='.')
    a = ap.parse_args(argv)
    web = web or Web()
    seen = set()
    with tempfile.TemporaryDirectory() as tmp:
        for path in a.records:
            record = L.load('', path)
            got = []
            if record is None:
                outcome, why, text = UNCHECKED, 'it cannot be read as a JSON object', None
            else:
                outcome, why, text = fetch_again(record, web, got)
            seen.add(outcome)
            print(f'{path}: {outcome}' + (f' ({why})' if why else ''))
            other = sum(1 for _, want, body in got if want and hashlib.sha256(body).hexdigest() != want)
            if other:
                print(f'  {other} of {len(got)} downloads have other bytes than the record names; only the words decide')
            if text is None:
                continue
            with open(os.path.join(tmp, hashlib.sha256(text).hexdigest() + '.txt'), 'wb') as fh:
                fh.write(text)
            if a.save:
                save(a.save, os.path.basename(path).removesuffix('.meta.json'), outcome, text, got)
        if a.compare and seen == {SAME}:
            import record_comparison as R
            folder = os.path.relpath(os.path.realpath(a.compare), os.path.realpath(a.root)).replace(os.sep, '/')
            status, message = R.record(a.root, folder, tmp, True)
            print(message)
            if status:
                return 4
    return 3 if DIFFERENT in seen else 4 if UNCHECKED in seen else 0


if __name__ == '__main__':
    sys.exit(main())
