# 🇳🇵 Nepali Nibedan Generator

A production-ready, full-stack Django monolith application that allows users to browse official Nepali document templates, fill out dynamic form fields, upload signatures, preview generated letters in an interactive **A4 page editor**, and instantly compile professional, print-perfect PDFs. 

Inspired by platforms like *SajiloNibedan*, it implements a dynamic database-driven form engine and uses **WeasyPrint** alongside pre-packaged local Devanagari typography to guarantee flawless offline PDF generation with zero web dependencies.

---

## ✨ Features & Architecture

1. **Dynamic Database Form Engine**
   - Templates and form inputs are defined dynamically in the database via the Django Admin Panel.
   - The platform programmatically constructs Django Forms with full client-side and server-side validation on-the-fly depending on the selected template's required variables.

2. **Decoupled Raw Templates Repository**
   - All 11 HTML document bodies are separated into pure `.html` files in `/apps/documents/templates_raw/` rather than being hardcoded in Python seeder commands.
   - Enables native syntax highlighting, bracket matching, and ease of design for developers.

3. **In-Page A4 Interactive Editor**
   - Once the user fills in the form, the application displays a premium paper-like A4 sheet.
   - Powered by `contenteditable="true"`, users can click anywhere inside the generated document to correct text, adjust spacing, or add personalized touchups.
   - A secure form handler captures the updated DOM and relays it directly to the WeasyPrint PDF compiler.

4. **Flawless Unicode PDF Compilation**
   - Integrates **WeasyPrint** for high-fidelity conversion of compiled HTML-CSS into printing-press-standard A4 files.
   - Embeds local **Noto Sans Devanagari** and **Outfit** typography. No broken glyph boxes (`[]`) or web request latency.
   - Declares official letterhead borders, pagination counts ("Page X of Y"), and signature frames in a customized printable stylesheet.

5. **User Accounts & Dashboard History**
   - Secure login, signup, and profile panels.
   - Authenticated users can review their complete document history log and instantly re-download past generated PDFs directly from their dashboard.

---

## 🗄️ Pre-Seeded Templates (11 Official Forms)

The system is pre-configured with **11 high-quality document templates** across 5 administrative categories:

*   **Official Form**
    *   *Leave Application - बिदा निवेदन*
    *   *Character Certificate Recommendation - चारित्रिक प्रमाणपत्र सिफारिस*
*   **Ward Office**
    *   *Birth Date Certification - जन्ममिति प्रमाणित सिफारिस*
    *   *Marriage Certificate Recommendation - विवाह सिफारिस*
    *   *New Electricity Line Connection Recommendation - नयाँ विद्युत लाईन जडान सिफारिस*
*   **Professional**
    *   *Resignation Letter - राजीनामा पत्र*
    *   *Professional CV / Resume - संक्षिप्त व्यक्तिगत विवरण*
*   **Legal & Financial**
    *   *Bank Account Recommendation - बैंक सिफारिस*
    *   *House/Room Rent Agreement - घर/कोठा बहाल सम्झौता*
    *   *Loan Agreement / Promissory Note - लेनदेन तमसुक*
*   **Utilities & Services**
    *   *Personal .com.np Domain Application*

---

## 🛠️ Technology Stack

*   **Backend:** Django (Monolith architecture)
*   **Frontend:** HTML5, Tailwind CSS, Vanilla JS
*   **Database:** SQLite (local development) / PostgreSQL (`dj-database-url` configured for Render)
*   **PDF Compiler:** WeasyPrint (with Cairo and Pango system rendering libraries)
*   **Assets:** WhiteNoise (static asset serving and compression)

---

## 🚀 Local Installation & Launch Guide

Follow these simple step-by-step instructions to boot the application locally on your machine:

### 1. Prerequisite System Packages
WeasyPrint relies on `cairo` and `pango` to compile PDF graphics. Install them using your package manager:
```bash
# Ubuntu / Debian
sudo apt-get update
sudo apt-get install build-essential python3-dev python3-pip python3-setuptools python3-wheel python3-cffi libcairo2 libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0 libffi-dev shared-mime-info
```

### 2. Clone and Setup Virtual Environment
Activate your Python virtual environment inside the workspace directory:
```bash
# Activate existing virtual environment
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run Migrations & Seed Database
Sync your database tables and seed all 11 official templates and fields:
```bash
python manage.py migrate
python manage.py seed_templates
```

### 5. Create Superuser (Optional)
Create an admin account to manage categories, add fields, or inspect document submissions:
```bash
python manage.py createsuperuser
```

### 6. Launch the Application
```bash
python manage.py runserver
```
Once booted, open your browser and navigate to **[http://127.0.0.1:8000](http://127.0.0.1:8000)**!

---

## ☁️ Deploying on Render

The codebase is fully production-ready and pre-configured for one-click deployment on **Render**:

1. **Blueprint Blueprint ([render.yaml](file:///home/mrrv/code/Nepali%20nibedan%20/render.yaml)):**
   - Orchestrates a secure Web Service running Gunicorn and a PostgreSQL database.
2. **System Dependencies ([apt.txt](file:///home/mrrv/code/Nepali%20nibedan%20/apt.txt)):**
   - Automatically installs `shared-mime-info`, `libpango-1.0-0`, and `libcairo2` inside Render's Dockerized container.
3. **Build Pipeline ([build.sh](file:///home/mrrv/code/Nepali%20nibedan%20/build.sh)):**
   - Automatically runs pip installations, standard migrations, WhiteNoise static collection, and the database seeder on every deployment.

To deploy:
- Push the repository to GitHub.
- Connect your GitHub repository to Render and click **Apply** on the detected Blueprint.

---

## 📂 Project Structure

```text
/home/mrrv/code/Nepali nibedan /
├── apps/
│   ├── accounts/          # User authentication (Login, Signup, History logs)
│   └── documents/         # Core application (Models, Views, Forms)
│       ├── templates_raw/ # Standalone modular HTML templates (11 files)
│       └── management/    # Custom database seeder scripts
├── config/                # Central Django settings & urls configuration
├── static/                # Global assets (CSS animations, local Noto Sans fonts)
├── templates/             # Premium Tailwind UI page layouts
├── render.yaml            # Render deployment blueprint
├── build.sh               # Render build pipeline script
├── apt.txt                # System packages for Cairo/Pango graphics rendering
└── README.md              # Documentation
```
