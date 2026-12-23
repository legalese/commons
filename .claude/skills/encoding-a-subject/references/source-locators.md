# Quote lines and source locators

For an encoding whose source is deposited as a plain-text file.
Quote that file in the L4, and say on the `@ref` which lines the citation rests on; [`check.sh`](../check.sh) then checks both against the file.
An encoding with no such file still cites with `@ref`, without locators.

## Quote lines

A quote line is a comment that copies one or more lines of the deposited text:

```
-- src:N | text
-- src:N-M | text
-- src:ID:N | text
-- src:ID:N-M | text
```

`N` is the line number in the file, counted from 1. `ID` is the file's name without its extension, for an encoding that quotes more than one text.

Do not retype a quotation. `check.sh quote FILE FROM TO` prints the lines ready to paste:

```
$ check.sh quote registers/source-bundle/law08-2022-qh15.txt 760 763
-- src:760 | Điều 35. Thời gian cân nhắc tham gia bảo hiểm
-- src:761 | Đối với các hợp đồng bảo hiểm có thời hạn trên 01 năm, trong thời hạn 21
-- src:762 | ngày kể từ ngày nhận được hợp đồng bảo hiểm, bên mua bảo hiểm có quyền từ
-- src:763 | chối tiếp tục tham gia bảo hiểm. Trường hợp bên mua bảo hiểm từ chối tiếp tục
```

- The words, the case and the punctuation must be those of the file. Only the spacing may differ.
- You may quote part of a line, from one whole word to another. `…` at the end means that the text goes on.
- Leave out page footers and blank lines. Your numbers then skip those lines, and that is fine.
- If the text has markup, such as a wiki page, quote its plain-text copy ([Sources](../../../../ENCODING-GUIDE.md#8-sources)).
- To quote the deposited text of another law, list the folder of that law in `quoted_subjects` in `encoding.json`.

## Locators

A locator is the same `src:N`, `src:N-M` or `src:ID:N-M`, inside an `@ref`. Write the range with a plain hyphen.
The first and the last line it names must be quoted in the same file.

```l4
-- src:760 | Điều 35. Thời gian cân nhắc tham gia bảo hiểm
-- src:761 | Đối với các hợp đồng bảo hiểm có thời hạn trên 01 năm, trong thời hạn 21
-- src:762 | ngày kể từ ngày nhận được hợp đồng bảo hiểm, bên mua bảo hiểm có quyền từ
-- src:763 | chối tiếp tục tham gia bảo hiểm. Trường hợp bên mua bảo hiểm từ chối tiếp tục
@ref Điều 35 (src:760-763)
GIVEN days IS A NUMBER
GIVETH A BOOLEAN
`Dieu 35: the policyholder may still refuse to go on` days MEANS
    days AT MOST 21
```

- Put the `@ref` under the quote lines and directly above the rule they support. L4 attaches an `@ref` to whatever comes next, and does not say when that is the wrong rule.
- If one quotation supports several rules, give each rule its own `@ref`.
- Never put an `@ref` above a `§` heading, above a `#ASSERT` or `#EVAL`, after code on the same line, or at the end of a file.
- `@ref-map NAME URL` links an `@ref` only when `NAME` repeats its whole text, locator included.

## What no script can tell

`check.sh` compares text with text. It cannot see that:

- a locator names the wrong provision, although its lines are quoted;
- the `@ref` is above the wrong rule;
- a line was left out in the middle of a quotation;
- the rule does not mean what the quoted text says.

A person has to check those, with the source beside the module.
