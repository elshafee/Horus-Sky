<div align="center">

<img src="src/brand/logo-blue.png" alt="Horus University – Egypt" width="340">

# Horus Sky | سماء حورس

**Every graduate is a star in the Eye of Horus**<br>
**كل خريج نجمة في عين حورس**

Horus Sky is a graduate search for the Faculty of Engineering, Horus University – Egypt.<br>
684 graduates, four programs, 2023 to 2026, in Arabic and English.

<img src="docs/eye-of-horus.jpg" alt="684 stars, one for each graduate, forming the Eye of Horus above a search box" width="860">

</div>

## What it does

Open Horus Sky and find any graduate by name or student code.

| | |
|---|---|
| **Search** | Arabic spelling variants match: `اسراء` finds `إسراء`, and `عبد السلام` finds `عبدالسلام`. Arabic and Latin digits both work. The closest match comes first. |
| **Eye of Horus** | One star per graduate. Gold honours stars surround the pupil, then everyone else from highest to lowest GPA. |
| **Constellations** | A small set of results lights up and joins into a constellation. |
| **Journey through the years** | The eye fills one graduating class at a time. |
| **Graduate record** | Grade, GPA, program, year, term and source PDF, with the graduate's position among classmates. Can be printed. |
| **Programs and statistics** | Totals by program, grade, year and term. Select one to light up its stars. |
| **Opening scene** | The eye opens, becomes the university logo, and the view flies through the pupil. It can be skipped, and respects the reduced-motion setting. |

It is a single HTML file. There is no server, database or tracking, and nothing is loaded from other sites.

## Privacy

**The data on this page is public.** `index.html` contains the name, student code, program, grade, GPA, nationality, graduation year and term of every graduate, and it is not locked or encrypted. Anyone with the link, or access to this repository, can read and copy all of it.

- Publishing it needs the university's approval.
- The page asks search engines not to list it. This is a request, not protection.
- Removing a graduate later does not remove them from the Git history or from copies already made.

> [!CAUTION]
> Never commit the PDFs, `graduates.xlsx`, `graduates.db` or `search.html`. `.gitignore` blocks them for Git commands, but **not** for files dragged into the GitHub website.

## Publish it

1. Create an empty repository named `Horus-Sky` on GitHub, without a README.
2. In a terminal, go to this folder and run the commands below:

   ```bash
   git init -b main
   git add .
   git commit -m "Publish Horus Sky"
   git remote add origin https://github.com/elshafee/Horus-Sky.git
   git push -u origin main
   ```

3. On GitHub, open **Settings → Pages**. Under **Build and deployment**, choose **Deploy from a branch**, then `main` and `/ (root)`, and save.
4. After a minute or two the page is at `https://elshafee.github.io/Horus-Sky/`.
5. Open it, search for a graduate, and share the link.

GitHub Pages is free for public repositories. A private repository needs a paid plan, and its Pages site is normally still public.

## Add graduates

You need Python 3.10 or newer.

```bash
pip install -r src/requirements.txt
python3 src/publish.py "/path/to/folder with all the PDFs"
```

Then commit and push `index.html`.

- **Keep every PDF in the folder, old and new.** Each build replaces all the data.
- **Keep that folder outside this repository.**
- **New program?** Add its Arabic and English names to `PROGRAMS` in `src/publish.py`. The build stops and tells you if one is missing.
- **PDF layout:** the files must use the same table layout as the current ones. The build stops if it cannot read every row.

## What is in this folder

```text
index.html            The published page, with the graduate data
README.md             This file
docs/                 Screenshots, with no student data
src/
  publish.py          Reads the PDFs and writes index.html
  extract.py          Reads the graduate tables and repairs reversed Arabic letters
  template.html       The search page, without data
  brand/              University logo and fonts
  requirements.txt    Python packages
```

## If something goes wrong

| Problem | Solution |
|---|---|
| The old version still shows | Wait two minutes, then refresh with <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd> (<kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd> on a Mac). |
| The page is a 404 | Check that Pages is set to `main` and `/ (root)`, and that `index.html` is at the top level of the repository. |

<div dir="rtl">

## دليل سريع لاستخدام سماء حورس

1. افتح رابط الصفحة.
2. اكتب جزءًا من اسم الخريج أو كود الطالب.
3. اضغط على الاسم لعرض البيانات أو طباعتها.

لإيقاف الحركة، اضغط على زر الإيقاف المؤقت بجوار زر اللغة.

</div>

## Rights

The Horus University name and logo belong to the university. The Poppins and Tajawal fonts are used under the SIL Open Font License. No licence is granted to reuse the student data.
