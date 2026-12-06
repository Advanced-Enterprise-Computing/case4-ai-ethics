# Report PDF

Builds our report as one PDF, ready to upload:

- a front page with the team, and a contents page where every line is a link
- Task 1 from `report/task_1.md`, `report/task_1a.md` and `report/task_1b.md`, in that order
- Task 2 from `report/task_2.md`
- one reference list, merged from all tasks

Anyone in the team can run it, on macOS, Windows or Linux. A file that isn't written yet is skipped, so the script also works before everything is in.

## What you need

- **Python 3.8 or newer.** Nothing to install.
- **On Windows and Linux: Google Chrome or Microsoft Edge.** Every Windows PC has Edge.
- **`team.json` for the front page.** Copy `team.example.json` in this folder to `team.json`, and replace each `000000` with that person's matriculation number. Git ignores `team.json`, so the numbers stay on your computer.

## Build it

Run `git pull` first, so you have everyone's latest texts. Then, in the repo folder:

**Windows** (PowerShell or Command Prompt)

```
py tools\report_pdf\make_pdf.py --out ..\case4_report.pdf
```

**macOS and Linux**

```bash
python3 tools/report_pdf/make_pdf.py --out ../case4_report.pdf
```

`../case4_report.pdf` saves the PDF next to the repo folder. It must stay outside the repo, because it holds our matriculation numbers and this repo is public. The script refuses a path inside the repo, and git ignores PDF files.

At the end, the script lists the tasks, sections and references that went in, and where the PDF is. Then it warns about anything missing, such as a file that isn't written yet or a matriculation number that is still `000000`.

## Options

| Option | Use |
|---|---|
| `--team PATH` | a `team.json` kept somewhere else (default: the one in this folder) |
| `--engine browser` | lay out with Chrome or Edge on a Mac too |
| `--browser PATH` | the browser to use, if it isn't found by itself |

## macOS and Windows

Both give A4 pages with the same text and style, and every task starts on a new page.

| | macOS | Windows and Linux |
|---|---|---|
| Lays out the pages | WebKit, part of macOS | Chrome or Edge, without opening a window |
| Page numbers | yes | yes, with Chrome or Edge 131 or newer |
| Contents | links with page numbers | links without page numbers |
| Bookmarks | yes | depends on the browser version |

## Writing a task so it shows up right

- **Files:** Task 1 is three files, joined in this order: `task_1.md` (the title, the intro and the foundation), `task_1a.md` (P1–P4), `task_1b.md` (P5–P7). Task 2 is `task_2.md`.
- **Headings:** `# Task 2 – Title` once at the top of a task, and `## P1 – Title` or `## 2.1 Title` for each section. Labels such as `P1` or `2.1` become the section numbers. Both levels go into the contents.
- **References:** a `## References` heading at the end of the file, with one `- ` line per source. All lists are merged into one, sorted and without duplicates.
- **Quotes:** lines that start with `> ` become one framed block.
- **Figures:** a line `![Figure 1 – Title](img/file.png)`, with the image in `report/img/`, and below it a paragraph that starts with `**Figure 1.**` as the caption. Figures go into a list of figures after the contents.

## How it works

1. `make_pdf.py` copies the texts and the figures into a temporary folder, so nothing generated ends up in the repo.
2. `build.py` turns them into one HTML page: the front page, the contents, the tasks and the references.
3. The page is laid out as A4:
   - **macOS:** `render.js` loads it in WebKit, and `paginate.js` splits it into pages.
     - Every task starts on a new page.
     - Paragraphs, lists and tables can break between lines or rows. At least two lines stay on each side, and a split table repeats its header row.
     - Headings stay with their text. Two headings in a row move to the next page together.
     - The script warns if a heading still ends up alone at the bottom of a page.
     - Then `render.js` writes vector PDF with links and bookmarks.
   - **Windows and Linux:** the browser prints the page to PDF. Print rules in the page start each task on a new page and keep headings with their text.

## If it stops

- **No front-page file:** create `team.json` as described above, or pass `--team`.
- **Chrome or Edge not found:** give the path, for example `--browser "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"`.
- **The PDF can't be saved (Windows):** close it in your PDF viewer, then run the script again.
