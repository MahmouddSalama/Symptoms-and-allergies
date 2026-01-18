# Symptoms and Allergies Prediction & Search

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/flask-%23000.svg?style=flat&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)

A machine learning-powered web service that predicts medicine categories based on drug names and descriptions, while providing a comprehensive search interface for medicine details, side effects, and reviews.

## 📋 Table of Contents
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [API Endpoints](#-api-endpoints)
- [Requirements](#-requirements)
- [Contributing](#-contributing)
- [License](#-license)
- [Contact](#-contact)

## ✨ Features
- **Medicine Categorization**: Predicts the therapeutic class (e.g., Acne, Allergies, Fever) using a Naive Bayes model.
- **Symptom-based Search**: Search for medicines based on symptoms or "Uses" descriptions.
- **Detailed Insights**: Retrieve medicine side effects and average review ratings.
- **Pre-trained Models**: Includes pre-trained TfidfVectorizer and MultinomialNB model for instant deployment.

## 🛠 Tech Stack
- **Backend**: [Flask](https://flask.palletsprojects.com/)
- **Machine Learning**: [Scikit-learn](https://scikit-learn.org/), [Joblib](https://joblib.readthedocs.io/)
- **Data Handling**: [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/)
- **Notebooks**: Jupyter (for data analysis and training)

## 📂 Project Structure
```text
Symptoms and allergies/
├── data/                   # Dataset files (CSV)
│   ├── Medicine_description.csv
│   └── Medicine_Details.csv
├── deploy/                 # Deployment files
│   ├── app.py              # Flask API
│   ├── model               # Serialized NB model
│   └── vectorizer          # Serialized TfidfVectorizer
├── model.ipynb             # Data exploration & training notebook
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/MahmouddSalama/Symptoms-and-allergies.git
   cd Symptoms-and-allergies
   ```

2. **Set up a virtual environment (optional but recommended)**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

### Running the API
To start the Flask server, navigate to the project root and run:
```bash
python deploy/app.py
```
The server will start at `http://127.0.0.1:5000`.

### Data Exploration
You can explore the training process and data analysis using the provided Jupyter Notebook:
```bash
jupyter notebook model.ipynb
```

## 🔌 API Endpoints

### 1. Predict Medicine Category
- **Endpoint**: `/predict`
- **Method**: `POST`
- **Parameters**:
  - `Drug_Name`: (string) Name of the drug.
  - `Description`: (string) Brief description or symptoms.
- **Response**:
  ```json
  {
    "placement": "Acne"
  }
  ```

### 2. Search Medicine Details
- **Endpoint**: `/search_csv`
- **Method**: `POST`
- **Parameters**:
  - `txt`: (string) Search term (e.g., "Cancer of colon").
- **Response**:
  ```json
  {
    "respons": [
      {
        "Medicine_Name": "Avastin 400mg Injection",
        "Side_effects": "Rectal bleeding, Taste change...",
        "Average_Review": "56"
      }
    ]
  }
  ```

## 📦 Requirements
Dependencies are listed in [requirements.txt](file:///media/mahmoud-gado/New%20Volume/mohamed%20AbdelKAreem/Symptoms%20and%20allergies/requirements.txt):
- `pandas`
- `numpy`
- `scikit-learn`
- `flask`
- `joblib`

## 🤝 Contributing
Contributions are welcome! Please follow these steps:
1. Fork the Project.
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`).
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the Branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

## 📄 License
Distributed under the MIT License. See `LICENSE` for more information.

## 👤 Contact
**Mahmoud Salama** - [GitHub](https://github.com/MahmouddSalama)
Project Link: [https://github.com/MahmouddSalama/Symptoms-and-allergies](https://github.com/MahmouddSalama/Symptoms-and-allergies)

## 🙏 Acknowledgements
- Scikit-learn documentation for ML implementation.
- Open datasets used for training and search functionality.
