#### CV Matcher  ####

> Upload a CV, paste a job description, and instantly see how well they match, which skills are present, and which are missing.

![Python](https://img.shields.io/badge/Python-72.3%25-3776AB?logo=python&logoColor=white)
![HTML](https://img.shields.io/badge/HTML-27.7%25-E34F26?logo=html5&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

#### Table of Contents ####

- [About](#about)
- [Features](#features)
- [How It Works](#how-it-works)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Configuration](#configuration)
- [Usage](#usage)
- [Screenshots](#screenshots)
- [Testing](#testing)
- [Deployment](#deployment)
- [Privacy Note](#privacy-note)
- [Troubleshooting](#troubleshooting)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [Contributors](#contributors)
- [License](#license)

#### About ####

****CV Matcher** helps job seekers and recruiters compare a CV (resume) against a job description. It gives a match score, highlights the skills a candidate already has, and points out the skills that are missing, so a job seeker can improve their CV and a recruiter can shortlist faster.

Python handles the CV parsing and matching logic, and HTML templates provide the web interface.

#### Features ####

- Upload a CV in ****PDF** or ****DOCX ***** format
- Paste or upload a ****job description ****
- ****Match score** (percentage) between the CV and the job
- ****Matched skills** and **missing skills** lists
- Keyword extraction from both the CV and the job description
- Clear result page with suggestions to improve the CV
- Simple web interface that works on desktop and mobile

#### How It Works ####

1. ****Extract text** from the uploaded CV (PDF/DOCX) and read the job description.
2. ****Clean the text**: lowercase, remove stop words and special characters.
3. ****Extract skills and keywords** (using a skills list and/or NLP).
4. ****Compute similarity** between the CV and the job description, for example with TF-IDF and cosine similarity.
5. ****Show results**: overall match score, matched skills, missing skills.

> Adjust these steps to match what your code actually does (for example, if you use spaCy, sentence embeddings, or a different scoring method).

#### Tech Stack ####

| Layer          | Technology                                        |
|----------------|---------------------------------------------------|
| Backend        | Python 3.10+ (72.3%), Flask or Django             |
| Frontend       | HTML templates (27.7%), CSS                       |
| CV parsing     | PyPDF2 / pdfplumber (PDF), python-docx (DOCX)     |
| Matching       | scikit-learn (TF-IDF, cosine similarity), optional spaCy |
| Testing        | pytest                                            |

#### Project Structure ####

```
cv-matcher/
├── app.py                 #### Main application entry point
├── matcher/
│   ├── parser.py          #### Extract text from PDF/DOCX
│   ├── preprocess.py      #### Text cleaning
│   ├── skills.py          #### Skill extraction (skills list)
│   └── scoring.py         #### Match score calculation
├── templates/
│   ├── base.html          #### Shared layout
│   ├── index.html         #### Upload form (CV + job description)
│   └── result.html        #### Match score and skills result
├── static/
│   ├── css/
│   └── images/
├── uploads/               # Temporary uploaded CVs (not committed)
├── tests/
├── requirements.txt
├── .env.example
└── README.md
```

#### Getting Started ####

#### Prerequisites ####

- [Python](https://www.python.org/downloads/) 3.10 or later
- [pip](https://pip.pypa.io/)
- [Git](https://git-scm.com/)

#### Installation ####

1. Clone the repository:

   ```bash
   git clone https://github.com/rowshanara01/cv-matcher.git
   cd cv-matcher
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv

   #### Linux / macOS ####
   source venv/bin/activate

   #### Windows ####
   venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. (If you use spaCy) download the language model:

   ```bash
   python -m spacy download en_core_web_sm
   ```

5. Copy the example environment file and edit it:

   ```bash
   cp .env.example .env
   ```

6. Run the app:

   ```bash
   #### Flask ####
   python app.py

   #### Django ####
   python manage.py runserver
   ```

7. Open `http://localhost:5000` (Flask) or `http://localhost:8000` (Django) in your browser.

#### Configuration ####

Settings are read from environment variables in the `.env` file:

| Variable           | Description                            | Default   |
|--------------------|----------------------------------------|-----------|
| `SECRET_KEY`       | Secret key for sessions and security   | none      |
| `DEBUG`            | Enable debug mode (`true` / `false`)   | `false`   |
| `UPLOAD_FOLDER`    | Folder for temporary CV uploads        | `uploads` |
| `MAX_CONTENT_MB`   | Maximum upload size in MB              | `5`       |

> Never commit your real `.env` file. Keep it in `.gitignore`.

#### Usage ####

1. Open the home page.
2. Upload your CV (PDF or DOCX).
3. Paste the job description into the text box.
4. Click **Match**.
5. Read the result: match score, matched skills, missing skills and suggestions.
6. Update your CV with the missing skills (where honestly applicable) and try again.

#### Screenshots ####

Add screenshots of your pages here:

```markdown
![Upload page](static/images/upload.png)
![Result page](static/images/result.png)
```

#### Testing ####

```bash
pytest -q
```

Suggested tests:

- Text extraction works for a sample PDF and DOCX
- Identical CV and job description gives a very high score
- Unrelated CV and job description gives a low score
- Invalid or oversized file is rejected with a clear message

#### Deployment ####

The app can be deployed on:

- [Render](https://render.com) or [Railway](https://railway.app): connect the GitHub repo and set the start command
- [PythonAnywhere](https://www.pythonanywhere.com): good for small Flask/Django apps
- A VPS with Gunicorn and Nginx

Example production start command:

```bash
gunicorn app:app
```

Before going live: set `DEBUG=false`, use a strong `SECRET_KEY`, limit upload size and file types, and use HTTPS.

#### Privacy Note ####

CVs contain personal information. This project should:

- Process uploaded files only for matching, and delete them afterwards
- Never share CV data with third parties
- Clearly tell users how their data is handled

#### Troubleshooting ####

| Problem                          | Fix                                                                 |
|----------------------------------|---------------------------------------------------------------------|
| `ModuleNotFoundError`            | Activate the virtual environment and rerun `pip install -r requirements.txt` |
| PDF text comes out empty         | The PDF may be a scanned image; use a text-based PDF or add OCR     |
| `TemplateNotFound`               | Make sure HTML files are inside the `templates/` folder             |
| Upload fails                     | Check file type (PDF/DOCX) and the `MAX_CONTENT_MB` limit           |
| Low score for a good match       | Expand the skills list or improve text preprocessing                |

#### Roadmap ####

- [ ] Support multiple CVs at once and rank candidates (recruiter mode)
- [ ] Use sentence embeddings for smarter semantic matching
- [ ] Download the result as a PDF report
- [ ] Bangla CV and job description support
- [ ] User accounts and saved match history
- [ ] CI with GitHub Actions

#### Contributing ####

Contributions are welcome.

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push the branch: `git push origin feature/your-feature`
5. Open a pull request

#### Contributors ####

- ****[rowshanara01](https://github.com/rowshanara01)**** – Rowshanara Akhter

#### License ####

This project is licensed under the MIT License.
