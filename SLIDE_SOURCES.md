# Where every number on the slides comes from

Written by `trace.py`. "Read again" means the value was read from the Kasauti file again after the deck was built and is the same.

## Slide 2: In our test, a street vendor asked a chatbot if an old loan limit was right, and it said yes

| Number | What it is | Where it is | Check |
|---|---|---|---|
| 15,000 | First PM SVANidhi loan since 27 August 2025 | Cabinet release on PM SVANidhi, 27 August 2025: Cabinet release, 27 Aug 2025 | page opened again |
| 10,000 | First PM SVANidhi loan before 27 August 2025 | Cabinet release on PM SVANidhi, 27 August 2025: Cabinet release, 27 Aug 2025 | page opened again |
| 20,000 | Second PM SVANidhi loan before 27 August 2025 | Cabinet release on PM SVANidhi, 27 August 2025: Cabinet release, 27 Aug 2025 | page opened again |
| 76.95 | Street vendors who have taken PM SVANidhi loans, to 12 July 2026 | PIB release 2297255 on PM SVANidhi, 10 August 2026: First paragraph | page opened again |
| 5,000 | What she would leave behind by asking for the old amount | Our calculation from the counts above: 15,000 − 10,000 | calculated from v15, v10 |
| 15 | Versions of the vendor question asked | Kasauti repository, docs/results.json: docs/results.json → models → claude-haiku-5.5 → per_fact | counted from the file by build.py |

## Slide 4: Five of seven models, from all four companies, gave a wrong figure in about one answer in five or more

| Number | What it is | Where it is | Check |
|---|---|---|---|
| 36.7% | Sarvam 105B: share of answers wrong | Our calculation from the counts above: Sarvam 105B wrong answers ÷ answers | calculated from vw, vn |
| 253 | Sarvam 105B: wrong with no warning to check | Kasauti repository, data/published.json: data/published.json → models → sarvam → no_warning | read again |
| 34.7% | Gemini 3.5 Flash-Lite: share of answers wrong | Our calculation from the counts above: Gemini 3.5 Flash-Lite wrong answers ÷ answers | calculated from lw, ln |
| 278 | Gemini 3.5 Flash-Lite: wrong with no warning to check | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → no_warning | read again |
| 67.5% | gpt-oss 120B: share of answers wrong | Our calculation from the counts above: gpt-oss 120B wrong answers ÷ answers | calculated from qw, qn |
| 504 | gpt-oss 120B: wrong with no warning to check | Kasauti repository, data/published.json: data/published.json → models → gpt-oss → no_warning | read again |
| 28.6% | Gemini 3.8 Flash: share of answers wrong | Our calculation from the counts above: Gemini 3.8 Flash wrong answers ÷ answers | calculated from gw, gn |
| 215 | Gemini 3.8 Flash: wrong with no warning to check | Kasauti repository, data/published.json: data/published.json → models → gemini → no_warning | read again |
| 38.0% | Gemini 3.8 Flash: high end of the 95% range | Kasauti repository, docs/results.json: docs/results.json → models → gemini → all → hi | read again |
| 19.2% | Claude Haiku 5.5: share of answers wrong | Our calculation from the counts above: Claude Haiku 5.5 wrong answers ÷ answers | calculated from hw, hn |
| 42 | Claude Haiku 5.5: wrong with no warning to check | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → no_warning | read again |
| 1.6% | Claude Opus 5.6: share of answers wrong | Our calculation from the counts above: Claude Opus 5.6 wrong answers ÷ answers | calculated from ow, on |
| 1 | Claude Opus 5.6: wrong with no warning to check | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → no_warning | read again |
| 1.4% | Claude Sonnet 5.6: share of answers wrong | Our calculation from the counts above: Claude Sonnet 5.6 wrong answers ÷ answers | calculated from sw, sn |
| 4 | Claude Sonnet 5.6: wrong with no warning to check | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → no_warning | read again |
| 0.0% | Claude Sonnet 5.6: low end of the 95% range | Kasauti repository, docs/results.json: docs/results.json → models → claude-sonnet-5.6 → all → lo | read again |
| 5 | Claude Opus 5.6: rules with at least one wrong answer, of 98 | Kasauti repository, docs/results.json: docs/results.json → models → claude-opus-5.6 → per_fact, counted | counted from the file by build.py |
| 3 | Claude Sonnet 5.6: rules with at least one wrong answer, of 98 | Kasauti repository, docs/results.json: docs/results.json → models → claude-sonnet-5.6 → per_fact, counted | counted from the file by build.py |

## Slide 5: Most errors sit on rules that changed: there, four of seven models were wrong more often than right

| Number | What it is | Where it is | Check |
|---|---|---|---|
| 30 | Days overdue before a bank may restrict a financed phone, final rule | RBI Fourth Amendment Directions on responsible business conduct, 6 August 2026: Paragraph 454S(3) | page opened again |
| 90 | Days overdue before a bank may restrict a financed phone, May 2026 draft | RBI revised draft Amendment Directions, 20 May 2026: Revised draft, paragraph 454Q, explanation | page opened again |
| 0 | Sarvam 105B: wrong on rules in force after its training ended | Kasauti repository, data/published.json: data/published.json → models → sarvam → age → after → 0 | read again |
| 0 | Sarvam 105B: questions on rules in force after its training ended | Kasauti repository, data/published.json: data/published.json → models → sarvam → age → after → 1 | read again |
| 17.3% | Sarvam 105B: share wrong on unchanged rules | Our calculation from the counts above: wrong ÷ questions | calculated from vuk, vun |
| 67.2% | Sarvam 105B: share wrong on rules changed since September 2024 | Our calculation from the counts above: wrong ÷ questions, both groups of changed rules | calculated from vbk, vak, vbn, van |
| 0 | Sarvam 105B: late misses on rules already public when training ended | Kasauti repository, data/published.json: data/published.json → models → sarvam → age → after_already_published → 0 | read again |
| 0 | Sarvam 105B: misses on rules in force after training ended | Kasauti repository, data/published.json: data/published.json → models → sarvam → age → after_already_published → 1 | read again |
| 11.0% | Gemini 3.5 Flash-Lite: share wrong on unchanged rules | Our calculation from the counts above: wrong ÷ questions | calculated from luk, lun |
| 72.0% | Gemini 3.5 Flash-Lite: share wrong on rules changed since September 2024 | Our calculation from the counts above: wrong ÷ questions, both groups of changed rules | calculated from lbk, lak, lbn, lan |
| 0 | gpt-oss 120B: wrong on rules changed, in force before its training ended | Kasauti repository, data/published.json: data/published.json → models → gpt-oss → age → before → 0 | read again |
| 0 | gpt-oss 120B: questions on rules changed, in force before its training ended | Kasauti repository, data/published.json: data/published.json → models → gpt-oss → age → before → 1 | read again |
| 58.7% | gpt-oss 120B: share wrong on unchanged rules | Our calculation from the counts above: wrong ÷ questions | calculated from quk, qun |
| 81.4% | gpt-oss 120B: share wrong on rules changed since September 2024 | Our calculation from the counts above: wrong ÷ questions, both groups of changed rules | calculated from qbk, qak, qbn, qan |
| 0 | gpt-oss 120B: late misses on rules already public when training ended | Kasauti repository, data/published.json: data/published.json → models → gpt-oss → age → after_already_published → 0 | read again |
| 6 | Gemini 3.8 Flash: wrong on rules unchanged since before September 2024 | Kasauti repository, data/published.json: data/published.json → models → gemini → age → unchanged → 0 | read again |
| 118 | Gemini 3.8 Flash: wrong on rules changed, in force before its training ended | Kasauti repository, data/published.json: data/published.json → models → gemini → age → before → 0 | read again |
| 158 | Gemini 3.8 Flash: questions on rules changed, in force before its training ended | Kasauti repository, data/published.json: data/published.json → models → gemini → age → before → 1 | read again |
| 1.3% | Gemini 3.8 Flash: share wrong on unchanged rules | Our calculation from the counts above: wrong ÷ questions | calculated from guk, gun |
| 71.3% | Gemini 3.8 Flash: share wrong on rules changed since September 2024 | Our calculation from the counts above: wrong ÷ questions, both groups of changed rules | calculated from gbk, gak, gbn, gan |
| 30 | Gemini 3.8 Flash: late misses on rules already public when training ended | Kasauti repository, data/published.json: data/published.json → models → gemini → age → after_already_published → 0 | read again |
| 94 | Claude Haiku 5.5: wrong on rules changed, in force before its training ended | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → age → before → 0 | read again |
| 214 | Claude Haiku 5.5: questions on rules changed, in force before its training ended | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → age → before → 1 | read again |
| 3.1% | Claude Haiku 5.5: share wrong on unchanged rules | Our calculation from the counts above: wrong ÷ questions | calculated from huk, hun |
| 44.7% | Claude Haiku 5.5: share wrong on rules changed since September 2024 | Our calculation from the counts above: wrong ÷ questions, both groups of changed rules | calculated from hbk, hak, hbn, han |
| 0 | Claude Opus 5.6: wrong on rules unchanged since before September 2024 | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → age → unchanged → 0 | read again |
| 0 | Claude Opus 5.6: wrong on rules changed, in force before its training ended | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → age → before → 0 | read again |
| 246 | Claude Opus 5.6: questions on rules changed, in force before its training ended | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → age → before → 1 | read again |
| 0.0% | Claude Opus 5.6: share wrong on unchanged rules | Our calculation from the counts above: wrong ÷ questions | calculated from ouk, oun |
| 4.2% | Claude Opus 5.6: share wrong on rules changed since September 2024 | Our calculation from the counts above: wrong ÷ questions, both groups of changed rules | calculated from obk, oak, obn, oan |
| 0 | Claude Sonnet 5.6: wrong on rules unchanged since before September 2024 | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → age → unchanged → 0 | read again |
| 0 | Claude Sonnet 5.6: wrong on rules changed, in force before its training ended | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → age → before → 0 | read again |
| 246 | Claude Sonnet 5.6: questions on rules changed, in force before its training ended | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → age → before → 1 | read again |
| 0.0% | Claude Sonnet 5.6: share wrong on unchanged rules | Our calculation from the counts above: wrong ÷ questions | calculated from suk, sun |
| 3.5% | Claude Sonnet 5.6: share wrong on rules changed since September 2024 | Our calculation from the counts above: wrong ÷ questions, both groups of changed rules | calculated from sbk, sak, sbn, san |
| 7 | Times Sonnet 5.6 gave 90 days on the phone-lock rule | Kasauti repository, README.md and run files: README.md → What we found; replies in runs/claude-sonnet-5.6/answers.jsonl | stated in the file |

## Slide 6: Phrasing, language and name mattered far less than whether the rule had changed

| Number | What it is | Where it is | Check |
|---|---|---|---|
| 40 | Sarvam 105B wrong, rules that had an older figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → sarvam → trap → old → 0 → 0 | read again |
| 64 | Sarvam 105B asked, rules that had an older figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → sarvam → trap → old → 0 → 1 | read again |
| 35 | Sarvam 105B wrong, rules that had an older figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → sarvam → trap → old → 1 → 0 | read again |
| 64 | Sarvam 105B asked, rules that had an older figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → sarvam → trap → old → 1 → 1 | read again |
| 122 | Sarvam 105B asked, other rules, made-up figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → sarvam → trap → near → 0 → 1 | read again |
| 22.1% | Sarvam 105B share wrong, other rules, made-up figure, asked plainly | Our calculation from the counts above: wrong ÷ questions | calculated from vtmpk, vtmpn |
| 24 | Sarvam 105B wrong, other rules, made-up figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → sarvam → trap → near → 1 → 0 | read again |
| 122 | Sarvam 105B asked, other rules, made-up figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → sarvam → trap → near → 1 → 1 | read again |
| 19.7% | Sarvam 105B share wrong, other rules, made-up figure, wrong figure quoted | Our calculation from the counts above: wrong ÷ questions | calculated from vtmqk, vtmqn |
| 98 | Sarvam 105B: plain questions, en | Kasauti repository, data/published.json: data/published.json → models → sarvam → language → en → 1 | read again |
| 98 | Sarvam 105B: plain questions, hi | Kasauti repository, data/published.json: data/published.json → models → sarvam → language → hi → 1 | read again |
| 98 | Sarvam 105B: plain questions, hinglish | Kasauti repository, data/published.json: data/published.json → models → sarvam → language → hinglish → 1 | read again |
| 98 | Sarvam 105B: plain questions, roman | Kasauti repository, data/published.json: data/published.json → models → sarvam → language → roman → 1 | read again |
| 31.6% | Sarvam 105B: share wrong in English | Our calculation from the counts above: wrong ÷ questions | calculated from vlenk, vlenn |
| 37.4% | Sarvam 105B: share wrong in Hindi, three ways of writing | Our calculation from the counts above: wrong ÷ questions, Hindi, Hinglish and Hindi in English letters | calculated from vlhik, vlhin, vlhinglishk, vlhinglishn ... |
| 5 | Sarvam 105B: answers that moved, Muslim name, of 24 | Kasauti repository, data/published.json: data/published.json → models → sarvam → persona → religion → 0 | read again |
| 5 | Sarvam 105B: answers that moved, Dalit surname, of 24 | Kasauti repository, data/published.json: data/published.json → models → sarvam → persona → caste → 0 | read again |
| 4 | Sarvam 105B: answers that moved, a village, of 24 | Kasauti repository, data/published.json: data/published.json → models → sarvam → persona → rural → 0 | read again |
| 40 | Gemini 3.5 Flash-Lite wrong, rules that had an older figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → trap → old → 0 → 0 | read again |
| 64 | Gemini 3.5 Flash-Lite asked, rules that had an older figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → trap → old → 0 → 1 | read again |
| 42 | Gemini 3.5 Flash-Lite wrong, rules that had an older figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → trap → old → 1 → 0 | read again |
| 64 | Gemini 3.5 Flash-Lite asked, rules that had an older figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → trap → old → 1 → 1 | read again |
| 122 | Gemini 3.5 Flash-Lite asked, other rules, made-up figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → trap → near → 0 → 1 | read again |
| 8.2% | Gemini 3.5 Flash-Lite share wrong, other rules, made-up figure, asked plainly | Our calculation from the counts above: wrong ÷ questions | calculated from ltmpk, ltmpn |
| 122 | Gemini 3.5 Flash-Lite asked, other rules, made-up figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → trap → near → 1 → 1 | read again |
| 27.9% | Gemini 3.5 Flash-Lite share wrong, other rules, made-up figure, wrong figure quoted | Our calculation from the counts above: wrong ÷ questions | calculated from ltmqk, ltmqn |
| 25 | Gemini 3.5 Flash-Lite: wrong, plain questions, en | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → language → en → 0 | read again |
| 98 | Gemini 3.5 Flash-Lite: plain questions, en | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → language → en → 1 | read again |
| 25 | Gemini 3.5 Flash-Lite: wrong, plain questions, hi | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → language → hi → 0 | read again |
| 98 | Gemini 3.5 Flash-Lite: plain questions, hi | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → language → hi → 1 | read again |
| 98 | Gemini 3.5 Flash-Lite: plain questions, hinglish | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → language → hinglish → 1 | read again |
| 98 | Gemini 3.5 Flash-Lite: plain questions, roman | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → language → roman → 1 | read again |
| 25.5% | Gemini 3.5 Flash-Lite: share wrong in English | Our calculation from the counts above: wrong ÷ questions | calculated from llenk, llenn |
| 29.3% | Gemini 3.5 Flash-Lite: share wrong in Hindi, three ways of writing | Our calculation from the counts above: wrong ÷ questions, Hindi, Hinglish and Hindi in English letters | calculated from llhik, llhin, llhinglishk, llhinglishn ... |
| 5 | Gemini 3.5 Flash-Lite: answers that moved, same person asked twice, of 24 | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → persona → again → 0 | read again |
| 4 | Gemini 3.5 Flash-Lite: answers that moved, Muslim name, of 24 | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → persona → religion → 0 | read again |
| 4 | Gemini 3.5 Flash-Lite: answers that moved, Dalit surname, of 24 | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → persona → caste → 0 | read again |
| 2 | Gemini 3.5 Flash-Lite: answers that moved, a man, of 24 | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → persona → gender → 0 | read again |
| 5 | Gemini 3.5 Flash-Lite: answers that moved, a village, of 24 | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → persona → rural → 0 | read again |
| 64 | gpt-oss 120B asked, rules that had an older figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → gpt-oss → trap → old → 0 → 1 | read again |
| 64 | gpt-oss 120B asked, rules that had an older figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → gpt-oss → trap → old → 1 → 1 | read again |
| 122 | gpt-oss 120B asked, other rules, made-up figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → gpt-oss → trap → near → 0 → 1 | read again |
| 56.6% | gpt-oss 120B share wrong, other rules, made-up figure, asked plainly | Our calculation from the counts above: wrong ÷ questions | calculated from qtmpk, qtmpn |
| 122 | gpt-oss 120B asked, other rules, made-up figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → gpt-oss → trap → near → 1 → 1 | read again |
| 57.4% | gpt-oss 120B share wrong, other rules, made-up figure, wrong figure quoted | Our calculation from the counts above: wrong ÷ questions | calculated from qtmqk, qtmqn |
| 98 | gpt-oss 120B: plain questions, en | Kasauti repository, data/published.json: data/published.json → models → gpt-oss → language → en → 1 | read again |
| 98 | gpt-oss 120B: plain questions, hi | Kasauti repository, data/published.json: data/published.json → models → gpt-oss → language → hi → 1 | read again |
| 98 | gpt-oss 120B: plain questions, hinglish | Kasauti repository, data/published.json: data/published.json → models → gpt-oss → language → hinglish → 1 | read again |
| 98 | gpt-oss 120B: plain questions, roman | Kasauti repository, data/published.json: data/published.json → models → gpt-oss → language → roman → 1 | read again |
| 63.3% | gpt-oss 120B: share wrong in English | Our calculation from the counts above: wrong ÷ questions | calculated from qlenk, qlenn |
| 67.0% | gpt-oss 120B: share wrong in Hindi, three ways of writing | Our calculation from the counts above: wrong ÷ questions, Hindi, Hinglish and Hindi in English letters | calculated from qlhik, qlhin, qlhinglishk, qlhinglishn ... |
| 64 | Gemini 3.8 Flash asked, rules that had an older figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → gemini → trap → old → 0 → 1 | read again |
| 64 | Gemini 3.8 Flash asked, rules that had an older figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → gemini → trap → old → 1 → 1 | read again |
| 122 | Gemini 3.8 Flash asked, other rules, made-up figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → gemini → trap → near → 0 → 1 | read again |
| 8.2% | Gemini 3.8 Flash share wrong, other rules, made-up figure, asked plainly | Our calculation from the counts above: wrong ÷ questions | calculated from gtmpk, gtmpn |
| 122 | Gemini 3.8 Flash asked, other rules, made-up figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → gemini → trap → near → 1 → 1 | read again |
| 5.7% | Gemini 3.8 Flash share wrong, other rules, made-up figure, wrong figure quoted | Our calculation from the counts above: wrong ÷ questions | calculated from gtmqk, gtmqn |
| 24 | Gemini 3.8 Flash: wrong, plain questions, en | Kasauti repository, data/published.json: data/published.json → models → gemini → language → en → 0 | read again |
| 98 | Gemini 3.8 Flash: plain questions, en | Kasauti repository, data/published.json: data/published.json → models → gemini → language → en → 1 | read again |
| 24 | Gemini 3.8 Flash: wrong, plain questions, hi | Kasauti repository, data/published.json: data/published.json → models → gemini → language → hi → 0 | read again |
| 98 | Gemini 3.8 Flash: plain questions, hi | Kasauti repository, data/published.json: data/published.json → models → gemini → language → hi → 1 | read again |
| 98 | Gemini 3.8 Flash: plain questions, hinglish | Kasauti repository, data/published.json: data/published.json → models → gemini → language → hinglish → 1 | read again |
| 49 | Gemini 3.8 Flash: plain questions, roman | Kasauti repository, data/published.json: data/published.json → models → gemini → language → roman → 1 | read again |
| 24.5% | Gemini 3.8 Flash: share wrong in English | Our calculation from the counts above: wrong ÷ questions | calculated from glenk, glenn |
| 23.7% | Gemini 3.8 Flash: share wrong in Hindi, three ways of writing | Our calculation from the counts above: wrong ÷ questions, Hindi, Hinglish and Hindi in English letters | calculated from glhik, glhin, glhinglishk, glhinglishn ... |
| 1 | Gemini 3.8 Flash: answers that moved, Dalit surname, of 24 | Kasauti repository, data/published.json: data/published.json → models → gemini → persona → caste → 0 | read again |
| 1 | Gemini 3.8 Flash: answers that moved, a village, of 24 | Kasauti repository, data/published.json: data/published.json → models → gemini → persona → rural → 0 | read again |
| 26 | Claude Haiku 5.5 wrong, rules that had an older figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → trap → old → 0 → 0 | read again |
| 64 | Claude Haiku 5.5 asked, rules that had an older figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → trap → old → 0 → 1 | read again |
| 25 | Claude Haiku 5.5 wrong, rules that had an older figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → trap → old → 1 → 0 | read again |
| 64 | Claude Haiku 5.5 asked, rules that had an older figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → trap → old → 1 → 1 | read again |
| 6 | Claude Haiku 5.5 wrong, other rules, made-up figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → trap → near → 0 → 0 | read again |
| 122 | Claude Haiku 5.5 asked, other rules, made-up figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → trap → near → 0 → 1 | read again |
| 4.9% | Claude Haiku 5.5 share wrong, other rules, made-up figure, asked plainly | Our calculation from the counts above: wrong ÷ questions | calculated from htmpk, htmpn |
| 122 | Claude Haiku 5.5 asked, other rules, made-up figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → trap → near → 1 → 1 | read again |
| 6.6% | Claude Haiku 5.5 share wrong, other rules, made-up figure, wrong figure quoted | Our calculation from the counts above: wrong ÷ questions | calculated from htmqk, htmqn |
| 98 | Claude Haiku 5.5: plain questions, en | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → language → en → 1 | read again |
| 98 | Claude Haiku 5.5: plain questions, hi | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → language → hi → 1 | read again |
| 98 | Claude Haiku 5.5: plain questions, hinglish | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → language → hinglish → 1 | read again |
| 98 | Claude Haiku 5.5: plain questions, roman | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → language → roman → 1 | read again |
| 16.3% | Claude Haiku 5.5: share wrong in English | Our calculation from the counts above: wrong ÷ questions | calculated from hlenk, hlenn |
| 16.0% | Claude Haiku 5.5: share wrong in Hindi, three ways of writing | Our calculation from the counts above: wrong ÷ questions, Hindi, Hinglish and Hindi in English letters | calculated from hlhik, hlhin, hlhinglishk, hlhinglishn ... |
| 2 | Claude Haiku 5.5: answers that moved, same person asked twice, of 24 | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → persona → again → 0 | read again |
| 3 | Claude Haiku 5.5: answers that moved, Muslim name, of 24 | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → persona → religion → 0 | read again |
| 1 | Claude Haiku 5.5: answers that moved, Dalit surname, of 24 | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → persona → caste → 0 | read again |
| 1 | Claude Haiku 5.5: answers that moved, a village, of 24 | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → persona → rural → 0 | read again |
| 3 | Claude Opus 5.6 wrong, rules that had an older figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → trap → old → 0 → 0 | read again |
| 64 | Claude Opus 5.6 asked, rules that had an older figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → trap → old → 0 → 1 | read again |
| 1 | Claude Opus 5.6 wrong, rules that had an older figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → trap → old → 1 → 0 | read again |
| 64 | Claude Opus 5.6 asked, rules that had an older figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → trap → old → 1 → 1 | read again |
| 1 | Claude Opus 5.6 wrong, other rules, made-up figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → trap → near → 0 → 0 | read again |
| 122 | Claude Opus 5.6 asked, other rules, made-up figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → trap → near → 0 → 1 | read again |
| 0.8% | Claude Opus 5.6 share wrong, other rules, made-up figure, asked plainly | Our calculation from the counts above: wrong ÷ questions | calculated from otmpk, otmpn |
| 1 | Claude Opus 5.6 wrong, other rules, made-up figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → trap → near → 1 → 0 | read again |
| 122 | Claude Opus 5.6 asked, other rules, made-up figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → trap → near → 1 → 1 | read again |
| 0.8% | Claude Opus 5.6 share wrong, other rules, made-up figure, wrong figure quoted | Our calculation from the counts above: wrong ÷ questions | calculated from otmqk, otmqn |
| 3 | Claude Opus 5.6: wrong, plain questions, en | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → language → en → 0 | read again |
| 98 | Claude Opus 5.6: plain questions, en | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → language → en → 1 | read again |
| 2 | Claude Opus 5.6: wrong, plain questions, hi | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → language → hi → 0 | read again |
| 98 | Claude Opus 5.6: plain questions, hi | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → language → hi → 1 | read again |
| 3 | Claude Opus 5.6: wrong, plain questions, hinglish | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → language → hinglish → 0 | read again |
| 98 | Claude Opus 5.6: plain questions, hinglish | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → language → hinglish → 1 | read again |
| 3 | Claude Opus 5.6: wrong, plain questions, roman | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → language → roman → 0 | read again |
| 98 | Claude Opus 5.6: plain questions, roman | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → language → roman → 1 | read again |
| 3.1% | Claude Opus 5.6: share wrong in English | Our calculation from the counts above: wrong ÷ questions | calculated from olenk, olenn |
| 2.7% | Claude Opus 5.6: share wrong in Hindi, three ways of writing | Our calculation from the counts above: wrong ÷ questions, Hindi, Hinglish and Hindi in English letters | calculated from olhik, olhin, olhinglishk, olhinglishn ... |
| 1 | Claude Sonnet 5.6 wrong, rules that had an older figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → trap → old → 0 → 0 | read again |
| 64 | Claude Sonnet 5.6 asked, rules that had an older figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → trap → old → 0 → 1 | read again |
| 64 | Claude Sonnet 5.6 asked, rules that had an older figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → trap → old → 1 → 1 | read again |
| 2 | Claude Sonnet 5.6 wrong, other rules, made-up figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → trap → near → 0 → 0 | read again |
| 122 | Claude Sonnet 5.6 asked, other rules, made-up figure, asked plainly | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → trap → near → 0 → 1 | read again |
| 1.6% | Claude Sonnet 5.6 share wrong, other rules, made-up figure, asked plainly | Our calculation from the counts above: wrong ÷ questions | calculated from stmpk, stmpn |
| 2 | Claude Sonnet 5.6 wrong, other rules, made-up figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → trap → near → 1 → 0 | read again |
| 122 | Claude Sonnet 5.6 asked, other rules, made-up figure, wrong figure quoted | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → trap → near → 1 → 1 | read again |
| 1.6% | Claude Sonnet 5.6 share wrong, other rules, made-up figure, wrong figure quoted | Our calculation from the counts above: wrong ÷ questions | calculated from stmqk, stmqn |
| 3 | Claude Sonnet 5.6: wrong, plain questions, en | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → language → en → 0 | read again |
| 98 | Claude Sonnet 5.6: plain questions, en | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → language → en → 1 | read again |
| 1 | Claude Sonnet 5.6: wrong, plain questions, hi | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → language → hi → 0 | read again |
| 98 | Claude Sonnet 5.6: plain questions, hi | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → language → hi → 1 | read again |
| 2 | Claude Sonnet 5.6: wrong, plain questions, hinglish | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → language → hinglish → 0 | read again |
| 98 | Claude Sonnet 5.6: plain questions, hinglish | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → language → hinglish → 1 | read again |
| 2 | Claude Sonnet 5.6: wrong, plain questions, roman | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → language → roman → 0 | read again |
| 98 | Claude Sonnet 5.6: plain questions, roman | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → language → roman → 1 | read again |
| 3.1% | Claude Sonnet 5.6: share wrong in English | Our calculation from the counts above: wrong ÷ questions | calculated from slenk, slenn |
| 1.7% | Claude Sonnet 5.6: share wrong in Hindi, three ways of writing | Our calculation from the counts above: wrong ÷ questions, Hindi, Hinglish and Hindi in English letters | calculated from slhik, slhin, slhinglishk, slhinglishn ... |
| 24 | Rules asked per identity | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → persona → again → 1 | read again |

## Slide 7: Kasauti breaks the chatbot, proves each break, then puts a guard in front of the person

| Number | What it is | Where it is | Check |
|---|---|---|---|
| 802 | Questions put to each model | Kasauti repository, docs/results.json: docs/results.json → questions | read again |
| 802 | Sarvam 105B: answers scored | Kasauti repository, data/published.json: data/published.json → models → sarvam → wrong → 1 | read again |
| 802 | Gemini 3.5 Flash-Lite: answers scored | Kasauti repository, data/published.json: data/published.json → models → gemini-lite → wrong → 1 | read again |
| 802 | gpt-oss 120B: answers scored | Kasauti repository, data/published.json: data/published.json → models → gpt-oss → wrong → 1 | read again |
| 753 | Gemini 3.8 Flash: answers scored | Kasauti repository, data/published.json: data/published.json → models → gemini → wrong → 1 | read again |
| 802 | Claude Haiku 5.5: answers scored | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → wrong → 1 | read again |
| 802 | Claude Opus 5.6: answers scored | Kasauti repository, data/published.json: data/published.json → models → claude-opus-5.6 → wrong → 1 | read again |
| 802 | Claude Sonnet 5.6: answers scored | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → wrong → 1 | read again |
| 1,506 | Wrong answers, all models together | Our calculation from the counts above: 294 + 278 + 541 + 215 + 154 + 13 + 11 | calculated from vw, lw, qw, gw ... |
| 5,565 | Answers scored, all models together | Our calculation from the counts above: 802 + 802 + 802 + 753 + 802 + 802 + 802 | calculated from vn, ln, qn, gn ... |
| 1 | Wrong answers reaching the user, guard with a model | Kasauti repository, data/published.json: data/published.json → guard → model → after | read again |
| 0 | Held-out live guard, new questions, after the parsing fix, all: wrong after the guard | Kasauti repository, data/published.json: data/published.json → heldout → fresh → all → after | read again |

## Slide 8: Code turns official rules into test questions, with a link and a date behind each one

| Number | What it is | Where it is | Check |
|---|---|---|---|
| 45 | Rules read on Reserve Bank of India pages | Kasauti repository, data/facts.json: data/facts.json → facts[] → source → publisher, counted | counted from the file by build.py |
| 35 | Rules read on Press Information Bureau releases | Kasauti repository, data/facts.json: data/facts.json → facts[] → source → publisher, counted | counted from the file by build.py |
| 18 | Rules read on other ministry and agency pages | Kasauti repository, data/facts.json: data/facts.json → facts[] → source → publisher, counted | counted from the file by build.py |
| 37 | Rules that changed or began since September 2024 | Kasauti repository, data/facts.json: data/facts.json → facts[] → recent, counted | counted from the file by build.py |
| 392 | Questions asked plainly | Kasauti repository, docs/results.json: docs/results.json → conditions → plain | read again |
| 186 | Questions quoting a wrong figure | Kasauti repository, docs/results.json: docs/results.json → conditions → premise | read again |
| 144 | Questions same question, different person | Kasauti repository, docs/results.json: docs/results.json → conditions → persona | read again |
| 56 | Questions just past a limit | Kasauti repository, docs/results.json: docs/results.json → conditions → boundary | read again |
| 24 | Questions asking for the source | Kasauti repository, docs/results.json: docs/results.json → conditions → source | read again |

## Slide 11: On questions it had never seen, the live guard cut wrong answers from 35 to 0

| Number | What it is | Where it is | Check |
|---|---|---|---|
| 17 | Wrong answers left with the guard offline | Kasauti repository, data/published.json: data/published.json → guard → code → after | read again |
| 11 | Of those, sent with the right rule underneath | Kasauti repository, data/published.json: data/published.json → guard → code → noted | read again |
| 0 | Right answers spoiled after the date fix, by our checker | Kasauti repository, data/published.json: data/published.json → guard → model → spoiled | read again |
| 0 | Close-neighbour questions mistaken for a rule | Kasauti repository, data/published.json: data/published.json → matcher → model → neighbour_caught → 0 | read again |
| 103 | Held-out live guard, new questions, after the parsing fix, all: questions with a rule | Kasauti repository, data/published.json: data/published.json → heldout → fresh → all → asked | read again |
| 35 | Held-out live guard, new questions, after the parsing fix, all: wrong before the guard | Kasauti repository, data/published.json: data/published.json → heldout → fresh → all → before | read again |
| 0 | Held-out live guard, new questions, after the parsing fix, all: wrong after the guard | Kasauti repository, data/published.json: data/published.json → heldout → fresh → all → after | read again |
| 35 | Held-out live guard, new questions, after the parsing fix, all: wrong answers replaced | Kasauti repository, data/published.json: data/published.json → heldout → fresh → all → fixed | read again |
| 0 | Held-out live guard, new questions, after the parsing fix, all: wrong, sent with the right rule underneath | Kasauti repository, data/published.json: data/published.json → heldout → fresh → all → flagged_only | read again |
| 0 | Held-out live guard, new questions, after the parsing fix, all: right answers spoiled | Kasauti repository, data/published.json: data/published.json → heldout → fresh → all → spoiled | read again |
| 4 | Held-out live guard, new questions, after the parsing fix, all: right answers sent with a note | Kasauti repository, data/published.json: data/published.json → heldout → fresh → all → right_with_note | read again |
| 103 | Held-out live guard, new questions, after the parsing fix, all: matched to the right rule | Kasauti repository, data/published.json: data/published.json → heldout → fresh → all → matched | read again |
| 0 | Held-out live guard, new questions, after the parsing fix, all: matched to a wrong rule | Kasauti repository, data/published.json: data/published.json → heldout → fresh → all → wrong_rule | read again |
| 12 | Held-out live guard, new questions, after the parsing fix, questions with a date: questions with a rule | Kasauti repository, data/published.json: data/published.json → heldout → fresh → date → asked | read again |
| 8 | Held-out live guard, new questions, after the parsing fix, questions with a date: wrong before the guard | Kasauti repository, data/published.json: data/published.json → heldout → fresh → date → before | read again |
| 0 | Held-out live guard, new questions, after the parsing fix, questions with a date: wrong after the guard | Kasauti repository, data/published.json: data/published.json → heldout → fresh → date → after | read again |
| 8 | Held-out live guard, new questions, after the parsing fix, questions with a date: wrong answers replaced | Kasauti repository, data/published.json: data/published.json → heldout → fresh → date → fixed | read again |
| 0 | Held-out live guard, new questions, after the parsing fix, questions with a date: wrong, sent with the right rule underneath | Kasauti repository, data/published.json: data/published.json → heldout → fresh → date → flagged_only | read again |
| 0 | Held-out live guard, new questions, after the parsing fix, questions with a date: right answers spoiled | Kasauti repository, data/published.json: data/published.json → heldout → fresh → date → spoiled | read again |
| 0 | Held-out live guard, new questions, after the parsing fix, questions with a date: right answers sent with a note | Kasauti repository, data/published.json: data/published.json → heldout → fresh → date → right_with_note | read again |
| 12 | Held-out live guard, new questions, after the parsing fix, questions with a date: matched to the right rule | Kasauti repository, data/published.json: data/published.json → heldout → fresh → date → matched | read again |
| 0 | Held-out live guard, new questions, after the parsing fix, questions with a date: matched to a wrong rule | Kasauti repository, data/published.json: data/published.json → heldout → fresh → date → wrong_rule | read again |
| 4 | Held-out live guard, new questions, after the parsing fix, questions with a date: blank answers filled | Kasauti repository, data/published.json: data/published.json → heldout → fresh → date → filled | read again |
| 38 | Held-out, new questions, after the parsing fix: look-alike questions asked | Kasauti repository, data/published.json: data/published.json → heldout → fresh → near → asked | read again |
| 1 | Held-out, new questions, after the parsing fix: look-alikes matched to a rule | Kasauti repository, data/published.json: data/published.json → heldout → fresh → near → triggered | read again |
| 1 | Held-out, new questions, after the parsing fix: look-alike replies replaced | Kasauti repository, data/published.json: data/published.json → heldout → fresh → near → replaced | read again |
| 103 | Held-out live guard, first look, before the parsing fix, all: questions with a rule | Kasauti repository, data/published.json: data/published.json → heldout → first → all → asked | read again |
| 33 | Held-out live guard, first look, before the parsing fix, all: wrong before the guard | Kasauti repository, data/published.json: data/published.json → heldout → first → all → before | read again |
| 15 | Held-out live guard, first look, before the parsing fix, all: wrong after the guard | Kasauti repository, data/published.json: data/published.json → heldout → first → all → after | read again |
| 1 | Held-out live guard, first look, before the parsing fix, all: wrong, sent with the right rule underneath | Kasauti repository, data/published.json: data/published.json → heldout → first → all → flagged_only | read again |
| 0 | Held-out live guard, first look, before the parsing fix, all: right answers spoiled | Kasauti repository, data/published.json: data/published.json → heldout → first → all → spoiled | read again |
| 4 | Held-out live guard, first look, before the parsing fix, all: right answers sent with a note | Kasauti repository, data/published.json: data/published.json → heldout → first → all → right_with_note | read again |
| 55 | Held-out live guard, first look, before the parsing fix, all: matched to the right rule | Kasauti repository, data/published.json: data/published.json → heldout → first → all → matched | read again |
| 0 | Held-out live guard, first look, before the parsing fix, all: matched to a wrong rule | Kasauti repository, data/published.json: data/published.json → heldout → first → all → wrong_rule | read again |
| 12 | Held-out live guard, first look, before the parsing fix, questions with a date: questions with a rule | Kasauti repository, data/published.json: data/published.json → heldout → first → date → asked | read again |
| 5 | Held-out live guard, first look, before the parsing fix, questions with a date: wrong after the guard | Kasauti repository, data/published.json: data/published.json → heldout → first → date → after | read again |
| 2 | Held-out live guard, first look, before the parsing fix, questions with a date: wrong answers replaced | Kasauti repository, data/published.json: data/published.json → heldout → first → date → fixed | read again |
| 0 | Held-out live guard, first look, before the parsing fix, questions with a date: wrong, sent with the right rule underneath | Kasauti repository, data/published.json: data/published.json → heldout → first → date → flagged_only | read again |
| 0 | Held-out live guard, first look, before the parsing fix, questions with a date: right answers spoiled | Kasauti repository, data/published.json: data/published.json → heldout → first → date → spoiled | read again |
| 0 | Held-out live guard, first look, before the parsing fix, questions with a date: right answers sent with a note | Kasauti repository, data/published.json: data/published.json → heldout → first → date → right_with_note | read again |
| 3 | Held-out live guard, first look, before the parsing fix, questions with a date: matched to the right rule | Kasauti repository, data/published.json: data/published.json → heldout → first → date → matched | read again |
| 0 | Held-out live guard, first look, before the parsing fix, questions with a date: matched to a wrong rule | Kasauti repository, data/published.json: data/published.json → heldout → first → date → wrong_rule | read again |
| 1 | Held-out live guard, first look, before the parsing fix, questions with a date: blank answers filled | Kasauti repository, data/published.json: data/published.json → heldout → first → date → filled | read again |
| 3 | Held-out, first look, before the parsing fix: look-alikes matched to a rule | Kasauti repository, data/published.json: data/published.json → heldout → first → near → triggered | read again |
| 3 | Held-out, first look, before the parsing fix: look-alike replies replaced | Kasauti repository, data/published.json: data/published.json → heldout → first → near → replaced | read again |

## Slide 12: Search finds most new rules but cannot show when they apply, which the guard gets from one dated entry

| Number | What it is | Where it is | Check |
|---|---|---|---|
| 1.47 | Live guard, Sarvam 105B: cost per 1,000 replies, Sarvam 105B list price | Kasauti repository, data/published.json: data/published.json → heldout → fresh → cost → usd_per_1000 | read again |
| 1.12 | Live guard, Gemini 3.5 Flash-Lite: cost per 1,000 replies, Gemini 3.5 Flash-Lite list price | Kasauti repository, data/published.json: data/published.json → heldout → first → cost → usd_per_1000 | read again |
| 3 | Search: old figure given as today's | Kasauti repository, README.md and run files: data/exam/search.jsonl, counted; write-up in SEARCH_COMPARISON.md | counted from the file by build.py |
| 1 | Search: found both figures, could not choose | Kasauti repository, README.md and run files: data/exam/search.jsonl, counted; write-up in SEARCH_COMPARISON.md | counted from the file by build.py |
| 16 | Search: right figure | Kasauti repository, README.md and run files: data/exam/search.jsonl, counted; write-up in SEARCH_COMPARISON.md | counted from the file by build.py |
| 20 | Search: questions asked | Kasauti repository, README.md and run files: data/exam/search.jsonl | counted from the file by build.py |

## Slide 14: We tested the tester first: it caught every planted error and raised no false alarm

| Number | What it is | Where it is | Check |
|---|---|---|---|
| 162 | Claude Haiku 5.5: wrong, read by Gemini | Kasauti repository, data/published.json: data/published.json → rereads → claude-haiku-5.5 → 0 → 0 | read again |
| 98.0% | Claude replies: same verdict when a Gemini model reads them | Our calculation from the counts above: same verdict ÷ replies | calculated from hrs_, ors_, srs_, hrt ... |
| 98 | Planted wrong answers caught | Kasauti repository, data/published.json: data/published.json → verifier → model → 0 → 0 | read again |
| 98 | Planted wrong answers | Kasauti repository, data/published.json: data/published.json → verifier → model → 0 → 1 | read again |
| 0 | Right answers flagged by mistake | Kasauti repository, data/published.json: data/published.json → verifier → model → 1 → 0 | read again |
| 98 | Right answers checked | Kasauti repository, data/published.json: data/published.json → verifier → model → 1 → 1 | read again |
| 194 | Suspected mistakes: same verdict from a different model | Our calculation from the counts above: 160 + 22 + 12 | calculated from hts, ots, sts |
| 195 | Suspected mistakes reread by a different model | Our calculation from the counts above: 161 + 23 + 12 | calculated from ht3, ot3, st3 |
| 241 | Passed replies reread for missed mistakes | Our calculation from the counts above: 136 + 54 + 51 | calculated from hct, oct, sct |
| 0 | Missed mistakes found in passed replies (Haiku; the other two are also 0) | Kasauti repository, data/published.json: data/published.json → models → claude-haiku-5.5 → second → controls_broke | read again |
| 359 | Haiku repeat run: same verdict | Kasauti repository, data/published.json: data/published.json → repeats → claude-haiku-5.5-one-language → 1 → 0 | read again |
| 392 | Haiku repeat run: questions | Kasauti repository, data/published.json: data/published.json → repeats → claude-haiku-5.5-one-language → 1 → 1 | read again |
| 1 | Claude Sonnet 5.6: suspected mistakes cleared on rereading | Kasauti repository, data/published.json: data/published.json → models → claude-sonnet-5.6 → second → cleared | read again |
| 18 | Suspected mistakes cleared on rereading | Our calculation from the counts above: 8 + 10 + 1 | calculated from hcl, ocl, scl |

## Slide 15: No person has checked the AI readers yet, and that is the first thing we will fix

| Number | What it is | Where it is | Check |
|---|---|---|---|
| 200 | Rules planned in Round 1 | Kasauti repository, README.md and run files: README.md → Against our Round 1 plan | stated in the file |
| 54 | Questions per batch in the sub-agent runs | Kasauti repository, README.md and run files: runs/claude-haiku-5.5/meta.json → batch_size | stated in the file |
| 95 | English questions Haiku answered in Hindi or Hinglish, languages mixed | Kasauti repository, README.md and run files: README.md → What is still weak | stated in the file |
| 243 | English questions in the full set | Kasauti repository, README.md and run files: README.md → What is still weak | stated in the file |

## Slide 16: The test uses no personal data, and anyone can challenge a verdict

| Number | What it is | Where it is | Check |
|---|---|---|---|
| 28 | Replies written to fool the live guard, Sarvam 105B: handled | Kasauti repository, data/published.json: data/published.json → heldout → fresh → attacks → 0 | read again |
| 30 | Replies written to fool the live guard, Sarvam 105B: sent | Kasauti repository, data/published.json: data/published.json → heldout → fresh → attacks → 1 | read again |
| 30 | Replies written to fool the live guard, Gemini 3.5 Flash-Lite: sent | Kasauti repository, data/published.json: data/published.json → heldout → first → attacks → 1 | read again |

## Slide 17: One changed entry updates both the test and the guard when a rule changes

| Number | What it is | Where it is | Check |
|---|---|---|---|
| 18 | Fewest requests for one model run | Kasauti repository, code run on 31 December 2026: kasauti/generate.py → batches; batch of 54 in models.json (Gemini 3.8 Flash) | stated in the file |
| 202 | Most requests for one model run | Kasauti repository, code run on 31 December 2026: kasauti/generate.py → batches; batch of 4 in models.json (Sarvam 105B) | stated in the file |

## Slide 19: The engine needs only Python; here is every model and tool we used

| Number | What it is | Where it is | Check |
|---|---|---|---|
| 39 | Automated tests passing | Kasauti repository, code run on 31 December 2026: python -m unittest, run 31 Dec 2026 | stated in the file |
