# 387: repo-wide TODO

Updated 2026-12-19 to match `REVISION_PLAN.md` (version 7), which is the working plan and the detailed record of what was done. Module-level tasks are in each module's `TODO.md`. `PROPOSAL.md` is an October snapshot and is left as is.

## Where things stand

- **Format.** Spring 2027, Tuesday/Thursday 9:25 to 10:40 (75 minutes), 28 meetings from Jan 7 to Apr 20 (spring recess removes Mar 9 and 11). The 28 meetings are 23 notebook days, 1 review day (before the unit 22 exam) and 4 in-class exams; the unit 23 exam is in the final exam period. Each class is a paper reading check and a pair activity; activities are sized for the whole period minus five minutes (70 minutes). The class notebook is required reading before class, a pre-class demo (a Canvas walkthrough page) is required, and nothing graded is done outside class. No final project.
- **Weights** (revised 2026-11-27): exams 77 (5 × 15.4%), reading checks 15, pairs 8. Canvas weighted groups: Exams 20904, Pair Activities 21230, Reading Checks 21231.
- **Plan steps.** Step A (calendar, `tools/check_core.py`, five-seed runs, the CNN without batch norm, `venv-colab/`) is done except for the unit 23 exam slot. Step B (the restructure: 22_2 to `extras/`, 19_1_4 split, tensors and 21_1_2 merged forward, renumbering) is done. Step D (building each unit) is done for units 19 to 23 except the Colab checks below.
- **Units 19 to 23** are drafted, blind-reviewed and posted to Canvas course 10614, unpublished:

  | Unit | Module | Pair activities | Exam (own module) | Sources |
  |---|---|---|---|---|
  | 19 | 49857 | 88838 to 88844 | 88845 (Feb 2; 51233) | `canvas/private/387_unit19/` |
  | 20 | 49858 | 88848 to 88850 | 88851 (Feb 16; 51234) | `canvas/private/387_unit20/` |
  | 21 | 50224 | 89915, 89916 | 89917 (Feb 25; 51235) | `canvas/private/387_unit21/` |
  | 22 | 50225 | 89918 to 89921 | 89922 (Mar 25; 51236) | `canvas/private/387_unit22/` |
  | 23 | 50226 | 89940 to 89946 | 89947 (Apr 26, 1:15 to 3:15 pm; 51237) | `canvas/private/387_unit23/` |

  All 22 paper reading checks (15 true/false items each) are written and posted, unpublished and dated: an On Paper assignment
  in each class's module (89923 to 89937 for units 19 to 22, 89948 to 89954 for unit 23), followed by an unpublished link to its
  print copy, a Google Doc in Drive folder "DS387 Reading Checks". Source: `canvas/private/387_reading_checks/rc_387.py`.
- **Pushed** 2026-11-27: `public/387` main (`712ac09`) and the canvas branch `125-end-of-term-revamp` (`6d9b47c`).

## To do

### Real Colab (steps D5 to D7)
- [ ] Open every course notebook in Colab and look at it, and follow every walkthrough page step by step.
- [x] Units 19 to 21 (2026-12-19): every notebook run in Colab and the keys checked, on the CPU and, where it matters, a T4. 21_1_1 is now quoted from the T4.
- [x] 19_1_3: Colab no longer prints the `OptimizeWarning` (2026-12-19).
- [ ] 23_3_2: check that SmolLM2's answers still match the text with Colab's January versions.
- [ ] 23_2_2: confirm it loads `data/imdb_distilbert_*.csv` from GitHub.
- [ ] January 2027: run `tools/colab_check.ipynb` on a T4, rebuild `venv-colab/` from the versions it reports, and re-pin `requirements.txt` (with transformers and datasets).

### Canvas, by hand
- [x] LockDown on all five exams (required in the Respondus dashboard 2026-11-27; Monitor not used).
- [ ] Read through the 22 reading checks and their keys (`canvas/private/387_reading_checks/drafts/`) before they are printed.
- [ ] Click through the CNN Explainer walkthrough (22_0_1) and the Transformer Explainer walkthrough (23_1_1) in a desktop browser. Each explainer walkthrough should note the tool's version and date and have a screenshot fallback.
- [x] Unit 23 exam (89947) dated Apr 26, 1:15 to 3:15 pm.
- [ ] Publish modules, pages, activities and exams.
- [ ] Syllabus: prerequisites (377, or CS 128 C- + CS/MATH 136), weights, free materials list.

- [x] Grading split into halves (2026-12-15, matching the syllabus): Reading Checks, First Half 21231 (15%, drop 2, 13 items), Second Half 21428 (15%, drop 2, 9 items); Pair Activities, First Half 21230 (10%, drop 2, 14 items), Second Half 21429 (10%, drop 2, 9 items); Exams 20904 50%. Items placed by due date (before Mar 8 is first half). Attendance group 21430 (0%) with seven unpublished, omitted, manually posted columns: Flex Credits, First Half 91722 and Second Half 91723 (2 points each), Attendance with Flex Credits Applied, First Half 91724 and Second Half 91725, Attendance Penalty, First Half 91726 and Second Half 91727, Attendance Penalty to Final Course Grade 91728. Publish them before entering grades.

### Planning
- [ ] Review day (Tue Mar 23): content is Brad's to plan. It is also the most likely home for the debugging material (shape and device errors, NaN loss, seeds, reading a stack trace).
- [ ] Ethics: tie each unit's ethics item (`COURSE_MAP.md`, Ethics Thread) to a pair activity so it gets class time.
- [ ] After each of the first six classes (Jan 7 to Jan 26), pull minutes to submission, the share of pairs finishing the required questions and the median last question from Canvas. If about four in five pairs finish unit 19's 5 required questions with 10 minutes to spare, units 20 to 23 keep 6 required; otherwise they drop to 5.
- [ ] After the unit 19 exam, split item results by newcomers and 377 graduates.

### Later pass (by decision)
- [ ] Outlines, glossaries and practice quizzes for units 20 to 23; refresh the existing 19_0 and 19_1 ones. When doing this, fix the bare `19_0`, `19_1` and `20_1` references in outlines and glossaries (`grep -rnE '\b(19_0|19_1|20_1)\b'`), which weren't renumbered in step B.
- [ ] Quiz site (`quizzes/*.md`, `quiz_site/build.py`, GitHub Pages), if any.
- [ ] Student `README.md` (course description, opening notebooks in Colab).
- [ ] Seaborn conversion, collapsing plotting cells, replacing `lambda`, the 19_0_1 terms table, the 23_3_2 comparison with current chatbots.
- [ ] The new demo app: a fresh app (not `interactive/`), one screen per row of the plan's step C "Pre-class demo" column. When a screen replaces a walkthrough's Colab steps, revise that class's reading check.
- [ ] Consider a `CLAUDE.md` for this repo.

## Settled (kept for reference)

- **Datasets:** Pets, penguins, Fashion-MNIST, IMDB and the XOR toy (`COURSE_MAP.md`).
- **Pets course copy is frozen:** `data/pets4_*` and the 19_0 saved outputs are not re-run on Colab (plan decision E3).
- **GPU policy:** students use Colab's free GPU. Notebooks too slow on a CPU (22_0_2, 22_1_1) open with a "This notebook needs a GPU" paragraph; 23_2_2 now loads the instructor's fine-tuning run and runs in seconds on a CPU. Pair activities keep required questions off long cells.
- **Saved outputs:** decided per notebook; `smoke_test.py` keeps an allowlist in `KEEP_OUTPUTS`, and `NOT_YET_REVIEWED` is empty.
- **377 references:** every remaining citation of a 377 notebook is an "Optional reference. If you took CS 377..." callout.
- **Calculus boxes:** `<details><summary><b>If you've taken calculus</b></summary> ... </details>`.
- **Colab timing runs (Oct 27 T4, Nov 2 CPU):** all course notebooks pass on the T4; on the CPU only 22_0_2 and 22_1_1 are too slow. Numbers are in the module TODOs and `tools/colab_check.ipynb`.
- **Pair-activity sources** go in `canvas/private/387_*` (instructor-only), not in this repo.
