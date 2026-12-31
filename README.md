# BioCheck 💚❤️

### AI-Powered Dating Bio Tone Classifier

BioCheck is an NLP and Machine Learning project that analyses the wording of dating profile bios and classifies them into three text categories:

- 🟢 **Green Flag:** Positive or respectful wording patterns.
- 🔴 **Red Flag:** Potentially concerning wording or relationship-intent signals.
- 🟡 **Generic:** Neutral, unclear, or mixed wording patterns.

> **Important:** BioCheck analyses text patterns only. It cannot determine someone's actual personality, character, or intentions. Predictions may be inaccurate, especially with slang, sarcasm, short bios, or missing context.

---

## 🌐 Live Website

**Try BioCheck here:**

👉 **[https://biocheck.streamlit.app/](https://biocheck.streamlit.app/)**

The app is hosted on Streamlit Community Cloud. On the free tier, an app may go to sleep after a period without visitors. When someone opens a sleeping app, Streamlit may need a little time to wake it up.

---

## ✨ Features

- Enter a dating bio and receive a predicted category.
- Classifies text as Red Flag, Green Flag, or Generic.
- Uses a trained Machine Learning pipeline.
- Simple browser-based interface built with Streamlit.
- Displays prediction information provided by the model.

---

## 🧠 How It Works

BioCheck uses Natural Language Processing (NLP) and supervised Machine Learning.

1. **Text input:** The user enters a bio.
2. **TF-IDF:** The text is converted into numerical features.
3. **Logistic Regression:** The trained classifier predicts a category.
4. **Result:** The application displays the predicted label and any available prediction scores.

### Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web interface and hosting |
| Scikit-learn | Machine Learning pipeline |
| TF-IDF | Text feature extraction |
| Logistic Regression | Text classification |
| Joblib | Loading the saved model |
| Pandas / NumPy | Data and numerical operations |
| Google Colab | Model development and training |

---

## 📁 Deployment Repository Structure

```text
BioCheck/
├── app.py
├── dating_bio_model.joblib
├── requirements.txt
└── README.md
```

- `app.py`: Streamlit application.
- `dating_bio_model.joblib`: Saved, trained Machine Learning pipeline.
- `requirements.txt`: Python dependencies required by the app.
- `README.md`: Project and deployment documentation.

---

## 🚀 Run Locally

### 1. Clone this repository

```bash
git clone https://github.com/SHREYOTHECODINGEXPERTO/BioCheck.git
cd BioCheck
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the Streamlit app

```bash
streamlit run app.py
```

The application will open in your browser at the local address shown in the terminal.

---

## 🔄 Model Training and Updating

The model development work is maintained in a separate repository:

👉 **[Dating App Red Flag Green Flag Bio Classifier](https://github.com/SHREYOTHECODINGEXPERTO/Dating-App-Red-Flag-Green-Flag-Bio-Classifier)**

That repository contains the model-development notebook and related training materials.

To update the deployed model:

1. Train and evaluate the model in the development repository.
2. Export the complete fitted TF-IDF and Logistic Regression pipeline as `dating_bio_model.joblib`.
3. Replace the existing `dating_bio_model.joblib` file in this BioCheck repository with the newly exported file.
4. Commit the updated model to GitHub.
5. Streamlit Community Cloud will detect the repository update and redeploy the app.

**Important:** The saved model and the Scikit-learn version used to load it should be compatible. Only use model files from a trusted training process.

---

## ⚠️ Limitations

- The model's predictions depend on the quality and coverage of its labelled training data.
- Gen Z slang, abbreviations, sarcasm, irony, and unfamiliar phrases may be misinterpreted.
- Negation and context can change the meaning of a phrase.
- Mixed or ambiguous wording may not fit neatly into one category.
- Prediction scores are model estimates, not guarantees of correctness.
- A label should not be treated as a definitive judgement about a person.

---

## 🔮 Future Improvements

- Expand and diversify the labelled dataset.
- Improve recognition of slang and newer expressions.
- Strengthen context and negation handling.
- Add clearer explanations for predictions.
- Compare the current model with more advanced NLP approaches.
- Improve testing and evaluation on unseen bios.

---

## 👩‍💻 Author

**Shreya Kar**  
B.Tech CSE (AI/ML) Student

Interested in Artificial Intelligence, Machine Learning, Natural Language Processing, and Full Stack Development.

**GitHub:** [SHREYOTHECODINGEXPERTO](https://github.com/SHREYOTHECODINGEXPERTO)
