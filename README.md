# 🤖 AI FAQ Chatbot

An AI-powered FAQ Chatbot developed using **Python**, **Streamlit**, **Natural Language Processing (NLP)**, **TF-IDF Vectorization**, and **Cosine Similarity**. The chatbot intelligently answers user queries by finding the most relevant FAQ from multiple domains.

## 🚀 Features

* 🤖 Interactive chatbot interface
* 🧠 NLP-based question matching
* 📊 TF-IDF Vectorization
* 🔍 Cosine Similarity for intelligent answer retrieval
* 🏥 Hospital FAQ Support
* 🏦 Banking FAQ Support
* 🎓 College FAQ Support
* 🛒 E-Commerce FAQ Support
* 💡 Domain-specific suggested questions
* 📈 Confidence score display
* 🎨 Modern Streamlit UI
* ⚡ Fast and efficient responses

---

## 🛠️ Technologies Used

* Python
* Streamlit
* Pandas
* Scikit-Learn
* NLTK
* TF-IDF Vectorizer
* Cosine Similarity

---

## 📂 Project Structure

```text
CodeAlpha_FAQ_Chatbot/

│
├── app.py
├── hospital.csv
├── banking.csv
├── college.csv
├── ecommerce.csv
├── requirements.txt
├── README.md
└── screenshots/
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/sohamdhake27/CodeAlpha_FAQ_Chatbot.git
cd CodeAlpha_FAQ_Chatbot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
streamlit run app.py
```

---

## 🎯 How It Works

### Step 1: Select Domain

Choose one of the available domains:

* Hospital
* Banking
* College
* E-Commerce

### Step 2: Ask a Question

Enter your query in the chatbot interface.

### Step 3: NLP Processing

The chatbot:

* Cleans and preprocesses the text
* Converts questions into TF-IDF vectors
* Calculates cosine similarity
* Finds the most relevant FAQ

### Step 4: Response Generation

The chatbot returns:

* Best matching answer
* Confidence score

---

## 📊 Supported Domains

### 🏥 Hospital

* Appointment booking
* Emergency services
* Insurance
* Pharmacy
* Medical records
* Vaccination services

### 🏦 Banking

* Account opening
* Credit cards
* Loans
* UPI
* Internet banking
* Debit card services

### 🎓 College

* Admissions
* Scholarships
* Attendance
* Examinations
* Hostel facilities
* Student support

### 🛒 E-Commerce

* Order tracking
* Returns & refunds
* Payments
* Delivery services
* Wishlist
* Product reviews

---

## 📸 Screenshots

### Home Page

<p align="center">
  <img src="screenshots/homep.png" width="900">
</p>

### Domain Selection

<p align="center">
  <img src="screenshots/Domains.png" width="900">
</p>


### Suggested Questions

<p align="center">
  <img src="screenshots/suggestedQ.png" width="900">
</p>

### Chat Response

<p align="center">
  <img src="screenshots/chatR.png" width="900">
</p>

---

## 📈 Sample Workflow

```text
User Question
      ↓
Text Preprocessing
      ↓
TF-IDF Vectorization
      ↓
Cosine Similarity
      ↓
Best FAQ Match
      ↓
Answer Display
```

---

## 🎁 Additional Features

* Domain-specific FAQ datasets
* Dynamic question suggestions
* Confidence score analysis
* Responsive UI design
* Scalable architecture for adding new domains

---

## 🎯 Internship Task Objective

This project was developed as part of the **Artificial Intelligence Internship Program at CodeAlpha**.

Task Requirements Implemented:

✅ FAQ Dataset Collection

✅ NLP Text Preprocessing

✅ TF-IDF Vectorization

✅ Cosine Similarity Matching

✅ Intelligent Response Generation

✅ Interactive Chat Interface

---

## 🔮 Future Enhancements

* Voice Input Support
* Multilingual Chatbot
* Generative AI (Gemini) Fallback
* Chat History Storage
* Sentiment Analysis
* Database Integration

---

## 👨‍💻 Author

**Soham Dhake**

Artificial Intelligence & Data Science Student

Passionate about Artificial Intelligence, Machine Learning, NLP, Data Science, and Software Development.

---

## 📜 License

This project is developed for educational and internship purposes.
