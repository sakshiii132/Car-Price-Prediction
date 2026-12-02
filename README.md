# 🚗 Car Price Prediction
### End-to-End Machine Learning Web Application

<p align="center">
  <strong>AI-Powered Used Ford Car Price Prediction</strong>
  <br>
  A Machine Learning application that predicts the selling price of used Ford cars based on their specifications.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Machine%20Learning-Linear%20Regression-orange?style=for-the-badge&logo=scikitlearn&logoColor=white"/>
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white"/>
  <img src="https://img.shields.io/badge/HTML5-Frontend-E34F26?style=for-the-badge&logo=html5&logoColor=white"/>
  <img src="https://img.shields.io/badge/Docker-Containerization-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/GitHub-Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white"/>
  <img src="https://img.shields.io/badge/Render-Deployed-46E3B7?style=flat-square&logo=render&logoColor=black"/>
  <img src="https://img.shields.io/badge/Vercel-Deployed-black?style=flat-square&logo=vercel&logoColor=white"/>
  <img src="https://img.shields.io/badge/Pytest-Testing-0A9EDC?style=flat-square&logo=pytest&logoColor=white"/>
</p>

---

A Machine Learning-powered web application that predicts the selling price of a used Ford car based on its features, including manufacturing year, mileage, engine size, transmission, fuel type, and more.

The project uses **Linear Regression with a Scikit-learn preprocessing pipeline**, a **FastAPI backend**, and a simple HTML, CSS, and JavaScript frontend. It is containerized using Docker and deployed using Render and Vercel, with automated CI through GitHub Actions.

---

## 🌐 Live Demo

<p align="center">

**🚀 Frontend:**  
https://car-price-prediction-frontend.vercel.app

**⚙️ Backend API:**  
https://car-price-prediction-api-j4oz.onrender.com

**📖 API Documentation (Swagger):**  
https://car-price-prediction-api-j4oz.onrender.com/docs

**📂 GitHub Repository:**  
https://github.com/sakshiii132/Car-Price-Prediction

</p>

---

## 📌 Project Overview

Buying or selling a used car can be challenging because vehicle prices depend on several factors.

This project uses Machine Learning to estimate the selling price of a used Ford car based on its specifications.

Users can enter car details through a web interface and receive a predicted price from the trained ML model.

### ✨ Features

- Predict used Ford car prices using Machine Learning.
- Input multiple vehicle specifications.
- Data preprocessing using Scikit-learn pipelines.
- REST API built with FastAPI.
- Interactive frontend using HTML, CSS, and JavaScript.
- Docker-based containerization.
- Automated API testing using Pytest.
- Continuous Integration using GitHub Actions.
- Continuous Deployment using Render and Vercel.

---

## 🛠️ Technology Stack

### 💻 Programming Language

<p align="left">
  <img src="https://skillicons.dev/icons?i=python" height="50"/>
</p>

### 📊 Data Science and Machine Learning

<p align="left">
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white"/>
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white"/>
  <img src="https://img.shields.io/badge/Linear%20Regression-ML-orange?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Joblib%20%7C%20Pickle-Model%20Serialization-2C3E50?style=for-the-badge"/>
</p>

### ⚙️ Backend Development

<p align="left">
  <img src="https://skillicons.dev/icons?i=fastapi,python"/>
  <img src="https://img.shields.io/badge/Pydantic-Validation-E92063?style=for-the-badge&logo=pydantic&logoColor=white"/>
</p>

### 🎨 Frontend Development

<p align="left">
  <img src="https://skillicons.dev/icons?i=html,css,js"/>
</p>

### 🐳 DevOps and Deployment

<p align="left">
  <img src="https://skillicons.dev/icons?i=docker,git,github,githubactions"/>
  <img src="https://img.shields.io/badge/Pytest-Testing-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white"/>
</p>

### ☁️ Cloud and Hosting

<p align="left">
  <img src="https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=black"/>
  <img src="https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white"/>
</p>

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning and preprocessing |
| Linear Regression | Price prediction algorithm |
| Joblib / Pickle | Saving and loading trained models |
| FastAPI | Backend REST API |
| Pydantic | API request validation |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality and API requests |
| Docker | Application containerization |
| Git & GitHub | Version control and source code management |
| GitHub Actions | Continuous Integration |
| Pytest | Automated testing |
| Render | Backend deployment |
| Vercel | Frontend deployment |

---

## 🧠 Machine Learning Workflow

The project follows a typical Machine Learning workflow:

1. **Data Collection:** Used the Ford car price dataset.
2. **Data Exploration:** Explored the dataset using Pandas and Jupyter Notebook.
3. **Data Preprocessing:** Handled numerical and categorical features.
4. **Feature Transformation:**
   - StandardScaler for numerical features.
   - OneHotEncoder for categorical features.
5. **Model Training:** Trained a Linear Regression model.
6. **Model Saving:** Saved the trained preprocessing and prediction pipeline.
7. **Model Deployment:** Loaded the saved pipeline into the FastAPI backend.

### Model Features

The prediction model uses the following inputs:

| Feature | Description |
|---|---|
| year | Manufacturing year |
| mileage | Distance travelled |
| tax | Vehicle road tax |
| mpg | Miles per gallon |
| engineSize | Engine capacity |
| model | Ford car model |
| transmission | Transmission type |
| fuelType | Fuel type |

The saved pipeline performs preprocessing and prediction together.

---

## 📂 Project Structure

```text
Car-Price-Prediction/
│
├── app.py
├── car_price_pipeline.pkl
├── car_price_model.pkl
├── car_price_model2.pkl
│
├── Ford _Car Price_prediction.ipynb
├── ford.csv
│
├── test_app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
│
├── frontend/
│   └── index.html
│
└── .github/
    └── workflows/
        └── ci.yml
```

### Important Files

- `app.py` – FastAPI backend application.
- `car_price_pipeline.pkl` – Trained preprocessing and ML prediction pipeline used by the API.
- `car_price_model.pkl` – Saved model artifact.
- `car_price_model2.pkl` – Additional saved model artifact.
- `ford.csv` – Ford car dataset.
- `Ford _Car Price_prediction.ipynb` – Jupyter Notebook containing the ML workflow.
- `frontend/index.html` – Frontend application.
- `test_app.py` – Automated API tests.
- `requirements.txt` – Python dependencies.
- `Dockerfile` – Docker image configuration.
- `.github/workflows/ci.yml` – GitHub Actions CI workflow.

---

# ⚙️ Installation and Setup

Follow these instructions to run the project on your local machine.

## 1. Prerequisites

Install the following before starting:

- Python 3.14
- Git
- Docker Desktop (optional, for running the containerized application)
- VS Code or any code editor
- A modern web browser

Verify your installations:

```bash
python --version
git --version
docker --version
```

Docker is only required if you want to run the Docker-based setup.

## 2. Clone the Repository

Open your terminal and execute:

```bash
git clone https://github.com/sakshiii132/Car-Price-Prediction.git
```

Navigate into the project directory:

```bash
cd Car-Price-Prediction
```

## 3. Create a Virtual Environment

Create a Python virtual environment:

```bash
python -m venv venv
```

Activate it.

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

## 4. Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

The requirements file includes the packages needed for the backend, Machine Learning pipeline, and automated testing.

---

# ▶️ Running the Application Locally

## 1. Start the FastAPI Backend

From the root project directory, execute:

```bash
uvicorn app:app --reload
```

The backend will start at:

```text
http://127.0.0.1:8000
```

## 2. Access API Documentation

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

FastAPI provides interactive Swagger documentation.

You can test the `/predict` endpoint directly through the documentation interface.

## 3. Run the Frontend

Before running the frontend locally, open:

```text
frontend/index.html
```

Change the API URL in the JavaScript section to:

```javascript
const API_URL = 'http://127.0.0.1:8000/predict';
```

This ensures the frontend sends prediction requests to your local FastAPI backend instead of the deployed Render backend.

Save the file and open `frontend/index.html` in your browser.

You can now enter car details and test predictions locally.

**Note:** Restore the deployed Render API URL when preparing to push frontend changes to the production deployment.

---

# 🐳 Running with Docker

Docker allows you to run the application in a consistent containerized environment.

### 1. Build the Docker Image

From the root directory:

```bash
docker build -t car-price-api .
```

### 2. Run the Docker Container

```bash
docker run --rm -p 8000:8000 car-price-api
```

### 3. Open the API

Visit:

```text
http://localhost:8000/docs
```

You can now interact with the API through Swagger UI.

---

# 🧪 Running Automated Tests

The project includes automated tests using Pytest and FastAPI TestClient.

The tests currently verify:

- Whether the API homepage responds successfully.
- Whether the prediction endpoint returns a successful response and predicted price.

### Run Tests Locally

```bash
python -m pytest -v
```

### Run Tests Using Docker

If your Windows environment blocks compiled Python dependencies, Docker provides an alternative:

```bash
docker build -t car-price-api .
```

Then execute:

```bash
docker run --rm car-price-api python -m pytest -v
```

Expected output:

```text
test_app.py::test_home PASSED
test_app.py::test_prediction PASSED

2 passed
```

---

# 🔄 CI/CD Pipeline

This project uses GitHub Actions, Render, and Vercel to automate testing and deployment.

### Continuous Integration (CI)

GitHub Actions automatically runs when code is pushed to the `main` branch or a pull request targets `main`.

The CI workflow:

1. Checks out the GitHub repository.
2. Builds the Docker image.
3. Runs automated API tests inside Docker.

This helps identify errors before deployment.

### Continuous Deployment (CD)

**Backend – Render**

- The FastAPI backend is deployed on Render.
- Render is connected to the GitHub repository.
- New commits trigger automatic backend deployments.

**Frontend – Vercel**

- The frontend is deployed on Vercel.
- Vercel is connected to the GitHub repository.
- New commits trigger automatic frontend deployments.

### Deployment Architecture

```text
                 Developer
                     |
                     v
                Local Project
                     |
                     v
                 Git Push
                     |
                     v
                  GitHub
                     |
                     v
              GitHub Actions
                     |
              Docker Build
                     |
              Automated Tests
                     |
             +-------+-------+
             |               |
             v               v
           Render           Vercel
             |               |
             v               v
        FastAPI Backend   Frontend
             |               |
             +-------+-------+
                     |
                     v
              ML Predictions
```

**Important:** Saving files locally does not automatically push them to GitHub. You need to commit and push your changes. Once pushed, CI and connected deployment services run automatically.

### Git Commands for Updating the Project

After making changes:

```bash
git add .
```

```bash
git commit -m "Describe your changes"
```

```bash
git push origin main
```

GitHub Actions, Render, and Vercel then process the pushed changes according to their configured workflows.

---

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API homepage |
| POST | `/predict` | Predicts the selling price of a car |
| GET | `/docs` | Interactive Swagger API documentation |

### Prediction API

The `/predict` endpoint accepts car specifications as JSON.

Example request:

```json
{
    "year": 2019,
    "mileage": 25000,
    "tax": 150,
    "mpg": 55.4,
    "engineSize": 1.5,
    "model": "Focus",
    "transmission": "Manual",
    "fuelType": "Petrol"
}
```

The API returns the predicted car price in its response.

---

## 🚀 Future Improvements

Some potential improvements for the project:

- Add more regression algorithms and compare their performance.
- Improve model accuracy through hyperparameter tuning.
- Add model evaluation metrics such as MAE, MSE, RMSE, and R².
- Implement better input validation and error handling.
- Add logging and API monitoring.
- Improve frontend responsiveness and user experience.
- Add model versioning and experiment tracking.
- Expand the prediction system to support more car brands.

---

## 👩‍💻 Author

<p align="center">
  <strong>Sakshi Parab</strong>
  <br>
  <a href="https://github.com/sakshiii132">GitHub Profile</a>
</p>

---

## ⭐ Support

<p align="center">
  If you find this project useful, consider giving the repository a star on GitHub!
  <br><br>
  <strong>Thank you for checking out the Car Price Prediction project.</strong>
</p>
