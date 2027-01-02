#!/usr/bin/env python3
"""Tests of converters/hewiki_openlaw.py on invented markup: python3 -I docs/source-record/test_hewiki_openlaw.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'converters'))
import hewiki_openlaw as H   # noqa: E402

PAGE = """{{ח:התחלה}}
{{ח:כותרת|חוק הדוגמה, התשפ״ז–2027}}
{{ח:פתיח-התחלה}}
{{ח:תיבה|ס״ח תשפ״ז, 1|חוק הדוגמה}}
{{ח:סוגר}}
{{ח:סעיף|1|הגדרות}}
{{ח:ת}} דוגמה {{ח:הערה|הוראת שעה עד יום 31.8.2026}} לפי {{ח:פנימי|סעיף 2|סעיף 2(א)}}.
{{ח:סעיף|2|זכות}}
{{ח:תת|(א)}} לאדם זכות.{{ח:הערה|הותקנו {{ח:חיצוני|תקנות הדוגמה|תקנות}}.}}
{{ח:תתת|(1)}} <!-- note --> עוד.
[[קטגוריה:בוט חוקים]]
"""
TEXT = """חוק הדוגמה

חוק הדוגמה, התשפ״ז–2027
1. הגדרות
 דוגמה לפי סעיף 2(א).
2. זכות
(א) לאדם זכות.
(1) עוד.

הערות
לשורה 5: הוראת שעה עד יום 31.8.2026
לשורה 7: הותקנו תקנות.
"""


class Converter(unittest.TestCase):
    def test_page(self):
        self.assertEqual(H.convert([PAGE.encode('utf-8')]), TEXT)

    def test_a_footnote_names_its_line(self):
        lines = TEXT.split('\n')
        self.assertIn('דוגמה', lines[5 - 1])
        self.assertIn('לאדם זכות', lines[7 - 1])

    def test_without_footnotes_there_is_no_heading_for_them(self):
        page = PAGE.replace('{{ח:הערה|הוראת שעה עד יום 31.8.2026}}', '').replace('{{ח:הערה|הותקנו {{ח:חיצוני|תקנות הדוגמה|תקנות}}.}}', '')
        self.assertEqual(H.convert([page.encode('utf-8')]), TEXT[:TEXT.index('\nהערות')])

    def test_windows_line_ends_change_nothing(self):
        self.assertEqual(H.convert([PAGE.replace('\n', '\r\n').encode('utf-8')]), TEXT)

    def test_what_is_not_such_a_page_is_refused(self):
        for bad in ([b'<html>challenge</html>'], [], [PAGE.encode('utf-8')] * 2,
                    [PAGE.replace('ח:כותרת', 'ח:אחר').encode('utf-8')]):
            with self.assertRaises(ValueError):
                H.convert(bad)


def body(markup):
    """the lines that a few lines of markup become, without the name above them and the footnotes below"""
    page = '{{ח:התחלה}}\n{{ח:כותרת|חוק הדוגמה, התשפ״ז–2027}}\n' + markup + '\n[[קטגוריה:בוט חוקים]]'
    text = H.convert([page.encode('utf-8')])
    return text.split('\nהערות\n')[0].split('\n', 3)[3].rstrip('\n'), text


class NothingIsLost(unittest.TestCase):
    CASES = [
        ('a sign that is not a tag', '{{ח:ת}} ערך < 45 או VC<50%, וגם > 3.', ' ערך < 45 או VC<50%, וגם > 3.'),
        ('words in angle brackets', '{{ח:ת}} לפי <מדד אחר>.', ' לפי <מדד אחר>.'),
        ('the sign = in an argument', '{{ח:ת}} {{מוקטן|(Um{{=}}36 kv)}}', ' (Um=36 kv)'),
        ('two numbers of one provision', '{{ח:תת|(א)|(1)}} ראשון.', '(א) (1) ראשון.'),
        ('a numbered argument', '{{ח:ת}} {{ממורכז|1=G = 5}}', ' G = 5'),
        ('a formula', '{{ח:ת}} {{ממורכז|<math>x = \\frac{1}{{n}}</math>}}', ' x = \\frac{1}{{n}}'),
        ('a raised number', '{{ח:ת}} 3×10<sup>−6</sup> W/cm<sup>2</sup>', ' 3×10^−6 W/cm^2'),
        ('a fraction', '{{ח:ת}} 21 <sup>2</sup>⁄<sub>3</sub> ימים', ' 21 2 ⁄ 3 ימים'),
        ('struck words', '{{ח:תת|(א)}} <s>השר רשאי.</s>', '(א) [מחוק: השר רשאי.]'),
        ('a struck bracket', '{{ח:ת}} תקנה 12<s>(</s>א', ' תקנה 12א'),
        ('a place to break a word', '{{ח:ת}} דו־<wbr>תחמוצת', ' דו־תחמוצת'),
        ('a line break', '{{ח:ת}} דיגיטלי{{ש}}ולא', ' דיגיטלי ולא'),
        ('a heading with its anchor', '{{ח:קטע2|פרק א|פרק א׳: פרשנות|תיקון: תשע״ח}}', 'פרק א׳: פרשנות'),
        ('a letter that an editor restored', '{{ח:ת}} דוגמ{{ח:הערה|א}}ות', ' דוגמאות'),
        ('signs that an editor restored', '{{ח:ת}} לחם{{ח:הערה|,}} {{ח:הערה|(}}מזון{{ח:הערה|)}}', ' לחם, (מזון)'),
        ('a link with words shown when pointed at', '{{ח:ת}} {{ח:פנימי|סעיף 2|סעיף 2(א)|הגדרות}}', ' סעיף 2(א)'),
        ('a setting of a template', '{{ח:ת}} {{ממורכז|רוחב=10em|טור א׳}}', ' טור א׳'),
        ('a fraction with a setting', '{{ח:ת}} {{שבר|גודל=100%|3|4}}', ' 3/4'),
        ('an image', '{{ח:ת}} [[קובץ:x.png|400px|link=]]', ' [תמונה]'),
        ('an address that the law prints', '{{ח:ת}} {{לשמאל|https://example.org/a}}', ' https://example.org/a'),
    ]

    def test_each(self):
        for what, markup, expected in self.CASES:
            with self.subTest(what):
                self.assertEqual(body(markup)[0].strip(), expected.strip())

    def test_an_unclosed_comment_stops_it(self):
        with self.assertRaises(ValueError):
            body('{{ח:ת}} א <!-- ב')

    def test_a_footnote_alone_belongs_to_the_provision_above_it(self):
        text = body('{{ח:סעיף|10|}}\n{{ח:ת}} {{ח:הערה|(בוטל).}}\n{{ח:סעיף|11|זכות}}\n{{ח:ת}} לאדם זכות.')[1]
        line = int(text.split('לשורה ')[1].split(':')[0])
        self.assertEqual(text.split('\n')[line - 1], '10')

    def test_a_footnote_of_the_history_is_kept(self):
        text = body('{{ח:פתיח-התחלה}}\nק״ת {{ח:הערה|בוטלו ביום 2.5.2022}}\n{{ח:סוגר}}\n{{ח:סעיף|1|שם}}')[1]
        self.assertIn('לתיבת הפרסום: בוטלו ביום 2.5.2022', text)

    def test_a_footnote_within_a_footnote_is_kept(self):
        text = body('{{ח:ת}} א {{ח:הערה|ב {{ח:הערה|ג}}}}')[1]
        self.assertIn(': ב\n', text)
        self.assertIn(': ג\n', text)


if __name__ == '__main__':
    unittest.main()
