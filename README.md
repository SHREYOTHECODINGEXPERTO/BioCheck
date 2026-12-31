# BioCheck 💚❤️

### AI-Powered Dating Bio Red Flag & Green Flag Classifier

BioCheck is a Machine Learning-based application that analyses dating profile bios and identifies different relationship-related language patterns.

It aims to help users understand the tone and possible signals in a dating bio by classifying text into three categories:

- ❤️ **Red Flag:** Potentially concerning relationship language or intentions.
- 💚 **Green Flag:** Positive relationship signals such as honesty, respect and communication.
- 💛 **Generic:** Neutral, unclear or mixed signals that may require further interpretation.

## 🚀 Features

- Dating bio text classification.
- Red Flag, Green Flag and Generic predictions.
- Machine Learning-based text analysis.
- TF-IDF text feature extraction.
- Logistic Regression classification.
- Simple web interface built with Streamlit.

## 🧠 Machine Learning Approach

BioCheck uses Natural Language Processing (NLP) and traditional Machine Learning techniques.

**Model pipeline:**

1. Text preprocessing
2. TF-IDF Vectorization
3. Logistic Regression Classification
4. Prediction of the bio category

### Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data handling |
| Scikit-learn | Machine Learning |
| TF-IDF | Text feature extraction |
| Logistic Regression | Classification |
| Streamlit | Web application |
| Joblib | Model saving and loading |
| Google Colab | Model development |

## 📂 Project Structure

```text
BioCheck/
│
├── app.py
├── dating_bio_model.joblib
├── requirements.txt
└── README.md
```

## ⚙️ Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/SHREYOTHECODINGEXPERTO/BioCheck.git
```

**2. Open the project folder**

```bash
cd BioCheck
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
streamlit run app.py
```

## 🔗 Model Development Repository

The model development, dataset preparation, experimentation and Google Colab notebooks are maintained separately.

Explore the original development repository:

[Dating App Red Flag Green Flag Bio Classifier](https://github.com/SHREYOTHECODINGEXPERTO/Dating-App-Red-Flag-Green-Flag-Bio-Classifier)

## 🌐 Live Application

The live application link will be added after successful deployment on Streamlit Community Cloud.

## ⚠️ Limitations

- Predictions are based on patterns learned from training data.
- Slang, sarcasm, abbreviations and unfamiliar expressions may be misunderstood.
- A phrase should not automatically determine someone's personality or intentions.
- Predictions are informational and should not replace personal judgement.

## 🔮 Future Improvements

- Better recognition of Gen Z slang and dating terminology.
- Improved contextual and negation detection.
- More diverse and accurately labelled training data.
- Enhanced NLP techniques.
- Improved classification accuracy and evaluation.

## 👩‍💻 Project

**BioCheck** is an NLP and Machine Learning project focused on analysing dating profile text.

Developed using Python, Scikit-learn and Streamlit.

**GitHub:** [SHREYOTHECODINGEXPERTO](https://github.com/SHREYOTHECODINGEXPERTO)
