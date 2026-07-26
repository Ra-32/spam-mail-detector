# 📧 Spam Mail Detector

A Machine Learning project that classifies SMS or Email messages as **Spam** or **Ham (Not Spam)** using **Natural Language Processing (NLP)** and **Naive Bayes Classification**.

This project demonstrates the complete Machine Learning workflow, including text preprocessing, feature extraction using TF-IDF, model training, evaluation, and deployment with Streamlit.

---

## 📌 Project Overview

Spam messages are unwanted messages that often contain advertisements, scams, phishing links, or fraudulent content.

The goal of this project is to build a Machine Learning model that can automatically classify a message into:

- ✅ Ham (Not Spam)
- 🚨 Spam

---

## 🚀 Features

- Clean and interactive Streamlit UI
- Text preprocessing
- TF-IDF Feature Extraction
- Naive Bayes Classification
- Model Saving using Joblib
- Real-time Spam Prediction
- Beginner Friendly Project

---

# 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-Learn
- Joblib
- NLTK (Optional)

---

# 📂 Project Structure

```
spam-mail-detector/
│
├── app.py
├── train_model.py
├── model.pkl
├── vectorizer.pkl
├── spam.csv
├── requirements.txt
├── README.md
└── .venv/
```

---

# 📊 Dataset

This project uses the **SMS Spam Collection Dataset**.

### Download Dataset

### UCI Repository

https://archive.ics.uci.edu/dataset/228/sms+spam+collection

or

### Kaggle

https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset

---

After downloading,

Place

```
spam.csv
```

inside the project folder.

---

## Dataset Information

Number of Messages

```
5572
```

Classes

```
Ham
Spam
```

Columns

| Column | Description |
|----------|------------|
| v1 | Label (ham/spam) |
| v2 | Message |

---

# ⚙️ Installation

## Clone Repository

```bash
git clone <repository-url>
```

Move into project

```bash
cd spam-mail-detector
```

---

# Create Virtual Environment (UV)

```bash
uv venv
```

Activate Environment

### Windows

```powershell
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

---

# Install Dependencies

```bash
uv add pandas==2.2.3 numpy scikit-learn streamlit joblib nltk
```

or

```bash
uv sync
```

---

# ▶️ Train the Model

Run

```bash
uv run train_model.py
```

This will

- Load Dataset
- Clean Text
- Convert Text into TF-IDF Features
- Train Naive Bayes Model
- Evaluate Model
- Save

```
model.pkl
vectorizer.pkl
```

---

# ▶️ Run Streamlit App

```bash
uv run streamlit run app.py
```

Open your browser

```
http://localhost:8501
```

---

# 🧠 Machine Learning Workflow

```
Load Dataset
      │
      ▼
Text Preprocessing
      │
      ▼
Lowercase
      │
      ▼
Remove Punctuation
      │
      ▼
Remove Stopwords
      │
      ▼
TF-IDF Vectorization
      │
      ▼
Train/Test Split
      │
      ▼
Train Naive Bayes Model
      │
      ▼
Evaluate Model
      │
      ▼
Save Model
      │
      ▼
Deploy using Streamlit
```

---

# 📈 Model Used

**Algorithm**

```
Multinomial Naive Bayes
```

Why Naive Bayes?

- Fast
- Simple
- Excellent for text classification
- High accuracy on spam detection datasets

---

# 📊 Evaluation Metrics

The model is evaluated using

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

Example

```
Accuracy : 98%
```

*(Accuracy may vary slightly depending on the train-test split.)*

---

# 📥 Input

Example Ham Message

```
Hi Rahul,

Your interview is scheduled tomorrow at 10 AM.

Thank you.
```

---

Example Spam Message

```
Congratulations!

You have won ₹50,000.

Click the link below to claim your prize.
```

---

# 📤 Output

For Ham

```
✅ Ham (Not Spam)
```

For Spam

```
🚨 Spam Message
```

---

# 📸 Application

The Streamlit application allows users to

- Enter an Email/SMS
- Click Predict
- View Instant Result

---

# 📦 Saved Files

After training

```
model.pkl
```

Contains trained Naive Bayes model.

```
vectorizer.pkl
```

Contains trained TF-IDF Vectorizer.

---

# 🧪 Example

Input

```
Congratulations!

You have won a FREE iPhone.

Click here now.
```

Prediction

```
Spam
```

---

Input

```
Hi Rahul,

Can we meet tomorrow for the project discussion?
```

Prediction

```
Ham
```

---

# 🎯 Learning Outcomes

Through this project, you will learn

- Text Preprocessing
- Natural Language Processing (NLP)
- Feature Extraction
- TF-IDF Vectorization
- Naive Bayes Classification
- Machine Learning Pipeline
- Model Serialization
- Streamlit Deployment

---

# 🔮 Future Improvements

- Support Email Attachments
- Deep Learning Models
- BERT-based Spam Detection
- Multi-language Spam Detection
- Probability Score Display
- Upload Text File for Prediction
- Batch Prediction

---

# 👨‍💻 Author

**Rahul Kapade**

AI Engineer | Machine Learning | Generative AI | Full Stack Developer

GitHub: https://github.com/Ra-32

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.