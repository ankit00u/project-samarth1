# 🌾 Project SAMARTH: Climate–Agriculture Q&A Assistant

**Project SAMARTH** is an intelligent **Question–Answer chatbot** that helps users understand the relationship between **climate change and agricultural productivity** using real-world datasets and machine learning.

It enables farmers, policymakers, and researchers to query data-driven insights like rainfall impact, crop yield trends, and temperature effects through an intuitive **Streamlit web app**.

---

## 🚀 Features

- 🧠 **Smart Q&A System** — Ask climate or agriculture-related questions and get intelligent responses.

- 📊 **Dataset Integration** — Combines agricultural yield data with climatic variables for analysis.

- 🧹 **Data Preprocessing Scripts** — Includes automated cleaning and merging of datasets.

- 💬 **Streamlit Interface** — Interactive web-based chatbot UI.

- ⚙️ **Scalable Structure** — Easy to extend with additional ML/NLP capabilities.

---

## 🗂️ Project Structure

Project_Samarth/
│

├── app.py # Streamlit web app entry point

├── data_prep.py # Dataset cleaning and preparation

├── clean_agri.csv # Processed agriculture dataset

├── clean_climate.csv # Processed climate dataset

├── merged_dataset.csv # Final merged dataset used in model

├── venv/ # Virtual environment (optional, not needed for upload)

├── pycache/ # Cache files (auto-generated)

└── README.md # Project documentation


---

## 🧩 Installation

### 1️⃣ Clone this repository
```bash

git clone https://github.com/ankit00u/Project-Samarth.git
cd Project-Samarth

2️⃣ Create and activate a virtual environment

python -m venv venv
venv\Scripts\activate    # On Windows
# or
source venv/bin/activate # On Mac/Linux

3️⃣ Install dependencies

Create a file named requirements.txt in this folder and add the following:

Copy code
streamlit
pandas
numpy
scikit-learn
nltk

Then install:

pip install -r requirements.txt

▶️ Usage

Run the Streamlit app:

streamlit run app.py
Once launched, open the displayed local URL (usually http://localhost:8501/) in your browser.

You’ll see an interactive Q&A chatbox where you can:

Ask questions about climate and agriculture.

View processed insights and relevant patterns.

Understand the correlation between weather and crop production.

💡 Future Enhancements

Integration with real-time weather APIs.

Improved NLP using transformer-based models.

Voice-enabled question answering.

Dashboard view for visualization and trend tracking.

📧 Contact

Developer: Ankit Dey

GitHub: github.com/ankit00u

⭐ If you found this project interesting, give it a star on GitHub! 🌟
