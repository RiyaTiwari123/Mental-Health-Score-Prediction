# Mental Health Signal — Student Wellness Demo

An educational full-stack machine-learning project that estimates a demo wellness score from lifestyle and digital-habit inputs.

> **Important:** This repository is an independent recreation inspired by the publicly visible form of a website. It is **not the original source code** of that deployed website. The model is trained on synthetic sample data and is not suitable for diagnosis, treatment, or real health decisions.

## Features
- Responsive HTML, CSS and JavaScript form
- FastAPI REST API with input validation
- Scikit-learn Random Forest regression pipeline
- Synthetic demo-data generator and model training script

## Project structure
```text
mental-health-score-project/
├── backend/
│   ├── main.py
│   ├── train_model.py
│   └── requirements.txt
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── .gitignore
└── README.md
```

## Run locally (Windows)

1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\\Scripts\\activate
   ```
4. Install dependencies:
   ```bash
   pip install -r backend/requirements.txt
   ```
5. Train the demo model:
   ```bash
   python backend/train_model.py
   ```
6. Start the API:
   ```bash
   uvicorn backend.main:app --reload
   ```
7. Open `frontend/index.html` in your browser.

API documentation is available at `http://127.0.0.1:8000/docs`.

## Publish to GitHub
1. Create a new empty repository on your GitHub account.
2. Extract this ZIP file.
3. Open a terminal inside the extracted project folder and run:
   ```bash
   git init
   git add .
   git commit -m "Add student wellness ML demo"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
   git push -u origin main
   ```
4. Replace `YOUR-USERNAME` and `YOUR-REPOSITORY` with your own GitHub details.

## Deploying
For a backend deployment, use a Python web service and set:
- Build command: `pip install -r backend/requirements.txt && python backend/train_model.py`
- Start command: `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`

If the frontend is hosted separately, update `API_URL` in `frontend/script.js` to your deployed backend URL. Also restrict CORS in `backend/main.py` to your frontend domain before production.

## Ethical use
The score is generated from synthetic data for software demonstration only. Do not use it to label people, make clinical decisions, or replace qualified support.
