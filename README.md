# HealthShield AI

**AI-Powered Health Insurance Premium Predictor**

A Django web application that wraps a trained Random Forest regression
model in a premium, modern healthcare-SaaS-style interface — built to
be a portfolio-quality showcase project.

---

## ✨ What it does

Users enter five details — **age, gender, health insurance cover,
height, and weight**. The app automatically calculates BMI from
height/weight, feeds `[age, gender, cover, BMI]` into the pre-trained
`rf_model.pkl` (Random Forest Regressor), and returns an estimated
annual premium along with a full health summary report.

The ML model itself was already trained and is **not retrained or
modified** — this project only builds the product experience around it.

---

## 🗂 Project structure

```
healthshield_ai/
├── manage.py
├── requirements.txt
├── healthshield/              # Django project config
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py / asgi.py
└── predictor/                 # Main app
    ├── views.py                # home / predict / result / about
    ├── forms.py                 # PredictionForm (validation)
    ├── ml_utils.py               # model loading, BMI calc, prediction
    ├── ml_model/rf_model.pkl      # your trained model (already included)
    ├── templates/predictor/        # base, home, predict, result, about
    ├── static/predictor/            # css/style.css, js/main.js
    └── tests.py
```

---

## 🚀 Getting started

1. **Create a virtual environment (recommended)**

   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

   > ⚠️ The bundled `rf_model.pkl` was trained with **scikit-learn
   > 1.6.1**. If you install a newer scikit-learn, you may see an
   > `InconsistentVersionWarning` when the model loads — it's usually
   > harmless, but for guaranteed identical predictions, install
   > `scikit-learn==1.6.1` instead of the version pinned in
   > `requirements.txt`.

3. **Run migrations** (creates the default SQLite DB — the app has no
   custom models, this just satisfies Django's session framework)

   ```bash
   python manage.py migrate
   ```

4. **Run the development server**

   ```bash
   python manage.py runserver
   ```

5. Open **http://127.0.0.1:8000/** in your browser.

---

## 🧠 How prediction works (`predictor/ml_utils.py`)

1. `get_model()` loads `rf_model.pkl` once per process (cached).
2. `calculate_bmi(weight_kg, height_cm)` → `weight / (height/100)²`.
3. `encode_gender()` → `male: 0, female: 1` (matches training encoding).
4. `predict_premium(age, gender, cover, bmi)` builds the feature array
   in the **exact order the model expects**:
   `[Age, Gender, Health Insurance Cover, BMI]`
   and calls `model.predict(...)`.

The view (`predictor/views.py → predict`) validates the form, computes
BMI, calls `predict_premium`, then stores the result in the session and
redirects to `/result/` (Post/Redirect/Get pattern — refreshing the
result page never re-submits the form or re-runs the model unnecessarily).

---

## 🎨 Design system

All custom styling lives in `predictor/static/predictor/css/style.css`,
built on top of Bootstrap 5 + Bootstrap Icons with:

- A blue → violet gradient brand identity (`--hs-gradient`)
- Inter (body) + Sora (headings) from Google Fonts
- Glassmorphism navbar, gradient hero glows, animated bar chart
- Scroll-reveal animations (`predictor/static/predictor/js/main.js`,
  via `IntersectionObserver`)
- A multi-step animated loading overlay on the Predict page
- A dark "AI report" hero card on the Result page

---

## 🧪 Tests

```bash
python manage.py test
```

Covers: all four pages load, the result page redirects safely if
visited with no prediction in the session, and a full form submission
successfully reaches the result page with a computed BMI in context.

---

## 📌 Notes for deployment

Before deploying to production:

- Set `DEBUG = False` in `healthshield/settings.py`
- Replace `SECRET_KEY` with a value from an environment variable
- Set `ALLOWED_HOSTS` to your real domain(s)
- Run `python manage.py collectstatic`
- Serve static files via whitenoise / your web server / a CDN

---

## ⚕️ Disclaimer

Predictions are AI-generated estimates for demonstration purposes only
and do not constitute an official insurance quote.
