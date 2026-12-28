<div align="center">

<img src="src/brand/logo-blue.png" alt="Horus University – Egypt" width="340">

# Horus Sky | سماء حورس

**Every graduate is a star in the Eye of Horus**<br>
**كل خريج نجمة في عين حورس**

Horus Sky is a password-protected graduate search for the Faculty of Engineering, Horus University – Egypt.<br>
684 graduates, four programs, 2023 to 2026, in Arabic and English.

<img src="docs/eye-of-horus.jpg" alt="684 stars, one for each graduate, forming the Eye of Horus above a search box" width="860">

</div>

## What it does

Staff open Horus Sky, enter the password and find any graduate by name or student code.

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

## How the data is protected

<img src="docs/lock-screen.jpg" alt="The lock screen, asking for the staff password" width="560">

GitHub Pages sites are public, so **`index.html` holds only encrypted data**. The browser decrypts it after the correct password is entered.

- **Encryption:** AES-256-GCM. The key comes from the password through PBKDF2-SHA-256 with 600,000 rounds and a random salt.
- **Built-in check:** the build stops if any student name or code would be readable in the page.
- **Password length:** the build refuses fewer than 16 characters.

Know the limits before you publish:

- Anyone can download the locked page and try passwords on their own computer. **The password is the only protection, so keep it long and random.**
- All staff share one password. There are no individual accounts and no record of who looked up what.
- Changing the password does not lock copies that were already downloaded, or older versions in the Git history.
- Student records are personal data. Get the university's approval before publishing, even encrypted.

> [!CAUTION]
> Never commit the PDFs, `graduates.xlsx`, `graduates.db`, the unlocked `search.html` or the password. `.gitignore` blocks them for Git commands, but **not** for files dragged into the GitHub website.

## Publish it

1. Create an empty repository named `horus-sky` on GitHub, without a README.
2. In a terminal, go to this folder and run the commands below, with your own GitHub user name:

   ```bash
   git init -b main
   git add .
   git commit -m "Publish Horus Sky"
   git remote add origin https://github.com/USERNAME/horus-sky.git
   git push -u origin main
   ```

3. On GitHub, open **Settings → Pages**. Under **Build and deployment**, choose **Deploy from a branch**, then `main` and `/ (root)`, and save.
4. After a minute or two the page is at `https://USERNAME.github.io/horus-sky/`.
5. Open it, test the password, and send staff the link and the password **in separate messages**.

GitHub Pages is free for public repositories. A private repository needs a paid plan, and its Pages site is normally still public.

## Add graduates or change the password

You need Python 3.10 or newer.

```bash
pip install -r src/requirements.txt
python3 src/publish.py "/path/to/folder with all the PDFs"
```

Enter the password when asked, then commit and push `index.html`.

- **Keep every PDF in the folder, old and new.** Each build replaces all the data.
- **Keep that folder outside this repository.**
- **New program?** Add its Arabic and English names to `PROGRAMS` in `src/publish.py`. The build stops and tells you if one is missing.
- **PDF layout:** the files must use the same table layout as the current ones. The build stops if it cannot read every row.

## What is in this folder

```text
index.html            The published page, encrypted
README.md             This file
docs/                 Screenshots, with no student data
src/
  publish.py          Reads the PDFs, encrypts them, writes index.html
  extract.py          Reads the graduate tables and repairs reversed Arabic letters
  template.html       The search page, without data
  lock.html           The lock screen
  brand/              University logo and fonts
  requirements.txt    Python packages
```

## If something goes wrong

| Problem | Solution |
|---|---|
| "Wrong password" | Passwords are case-sensitive, and the dashes count. Paste it without spaces at either end. |
| "Open this page from an https link" | Use the `https://` address of the site. |
| The old version still shows | Wait two minutes, then refresh with <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd> (<kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd> on a Mac). |
| The page is a 404 | Check that Pages is set to `main` and `/ (root)`, and that `index.html` is at the top level of the repository. |
| The password is lost | It cannot be recovered. Run `publish.py` again with a new one. |

<div dir="rtl">

## دليل سريع لاستخدام سماء حورس

1. افتح رابط الصفحة واكتب كلمة المرور، ثم اضغط **دخول**.
2. اكتب جزءًا من اسم الخريج أو كود الطالب.
3. اضغط على الاسم لعرض البيانات أو طباعتها.

لإيقاف الحركة، اضغط على زر الإيقاف المؤقت بجوار زر اللغة. لا ترسل كلمة المرور مع الرابط في رسالة واحدة، ولا تشاركها خارج الجامعة.

</div>

## Rights

The Horus University name and logo belong to the university. The Poppins and Tajawal fonts are used under the SIL Open Font License. No licence is granted to reuse the student data.
