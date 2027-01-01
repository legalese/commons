#!/usr/bin/env python3
"""Turn section pages of the New York Senate's consolidated laws into one text.

  python3 -I nysenate_section.py PAGE.html [PAGE.html ...] > text.txt

The pages are given in the order of their sections.
Of each page it keeps only the paragraphs of the section text (the element with id "entry"), one paragraph to a line,
with the publisher's note ("* NB ...") included, and one empty line between pages.
Anything else inside that element stops it: a page whose shape has changed is not converted.
Standard library only; it makes no network request.
Decided by Claude 2027-01-02, pending Meng's review.
"""
import re
import sys
from html.parser import HTMLParser

VERSION = '1'


class _Entry(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0          # open <div>s from the entry element down
        self.found = 0
        self.paragraph = None
        self.paragraphs = []

    def handle_starttag(self, tag, attrs):
        if not self.depth:
            if tag == 'div' and dict(attrs).get('id') == 'entry':
                self.depth = 1
                self.found += 1
            return
        if tag != 'p' or self.paragraph is not None:
            raise ValueError(f'unexpected <{tag}> in the section text')
        self.paragraph = []

    def handle_startendtag(self, tag, attrs):
        if self.depth:
            raise ValueError(f'unexpected <{tag}/> in the section text')

    def handle_endtag(self, tag):
        if not self.depth:
            return
        if tag == 'p' and self.paragraph is not None:
            line = re.sub(r'[ \t\r\n]+', ' ', ''.join(self.paragraph)).strip(' ')
            if line:
                self.paragraphs.append(line)
            self.paragraph = None
        elif tag == 'div' and self.paragraph is None:
            self.depth = 0
        else:
            raise ValueError(f'unexpected </{tag}> in the section text')

    def handle_data(self, data):
        if not self.depth:
            return
        if self.paragraph is not None:
            self.paragraph.append(data)
        elif data.strip():
            raise ValueError('words outside a paragraph in the section text')


def section(body):
    parser = _Entry()
    parser.feed(body.decode('utf-8'))
    parser.close()
    if parser.found != 1 or parser.depth or not parser.paragraphs:
        raise ValueError('the page does not hold exactly one complete section text')
    return parser.paragraphs


def convert(downloads):
    """-> the text of the pages, as str with LF line ends."""
    return '\n'.join(''.join(line + '\n' for line in section(body)) for body in downloads)


def main(argv):
    if not argv:
        print(__doc__, file=sys.stderr)
        return 2
    bodies = []
    for path in argv:
        with open(path, 'rb') as fh:
            bodies.append(fh.read())
    sys.stdout.buffer.write(convert(bodies).encode('utf-8'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
