# 🌍 Multilingual Neural Machine Translator

A powerful **Neural Machine Translation (NMT)** web application built using **Streamlit**, powered by Facebook’s **NLLB-200 model**, with integrated:

* 🌐 Multi-language Translation
* 🎭 Emotion Analysis
* 🔠 Abbreviation Expansion
* 🎤 Voice Input (OpenAI Whisper)
* 📊 BLEU Score Evaluation

---

## 🚀 Application Features

1. Translate text across 20+ global languages
2. Upload `.txt` and `.docx` documents
3. 🎤 Voice-to-Text using OpenAI Whisper
4. Automatic Abbreviation Expansion (WHO → World Health Organization)
5. Emotion Detection (Anger, Joy, Sadness, etc.)
6. Emotion Probability Graph
7. BLEU Score Evaluation (Sentence + Corpus)
8. Clean and Fast UI with Streamlit

---

## 🧠 Models Used

### 🌐 Translation Model

* **facebook/nllb-200-distilled-600M**
* Supports 200 languages
* Transformer-based sequence-to-sequence model

### 🎭 Emotion Model

* **j-hartmann/emotion-english-distilroberta-base**
* Multi-class emotion classification

### 🎤 Speech-to-Text Model

* **OpenAI Whisper (base model)**
* Converts recorded voice input into text

---

## 🔠 Abbreviation Expansion

Before translation, abbreviations are automatically expanded for better contextual translation.

### Example

Input:

```
WHO and UN are working together.
```

Internally Expanded:

```
World Health Organization and United Nations are working together.
```

Then translated accurately into the selected language.

---

## 📊 BLEU Score Evaluation

Includes a separate BLEU Score tool:

* Sentence-level BLEU
* Corpus-level BLEU
* Based on SacreBLEU
* Visual score indicator

Used to evaluate translation quality.

---

## 🎤 Voice Input (Whisper Integration)

Users can:

* Record audio from browser
* Transcribe using Whisper
* Automatically send transcribed text for translation

⚠ Requires FFmpeg installed and added to system PATH.

---

## 🌎 Supported Languages

* English
* Hindi
* Tamil
* Telugu
* Marathi
* Bengali
* Gujarati
* Kannada
* Malayalam
* Punjabi
* Oriya
* Assamese
* French
* German
* Spanish
* Arabic
* Portuguese
* Russian
* Japanese
* Chinese (Simplified)

---

## 🛠 Tech Stack

* Python
* Streamlit
* HuggingFace Transformers
* PyTorch
* Matplotlib
* OpenAI Whisper
* SacreBLEU
* FFmpeg

---

## 📦 Installation

### 1️⃣ Clone Repository

```
git clone https://github.com/Sai28maddala/sentiment-aware-multilingual-translator.git
cd sentiment-aware-multilingual-translator
```

---

### 2️⃣ Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Requirements

```
pip install -r requirements.txt
```

If using voice input:

```
pip install openai-whisper ffmpeg-python sacrebleu
```

---

### 4️⃣ Install FFmpeg (Required for Whisper)

Download from:

https://www.gyan.dev/ffmpeg/builds/

Add the `/bin` folder to system PATH.

Verify installation:

```
ffmpeg -version
```

---

## ▶ Run the Application

```
streamlit run app.py
```

Open in browser:

```
http://localhost:8501
```

---

## 🧪 Run BLEU Score Tool

```
streamlit run bleu_score.py
```

---

## 📈 Future Improvements

* Real-time translation streaming
* Text-to-Speech output
* Custom abbreviation learning
* Deployment on Streamlit Cloud
* Advanced evaluation metrics (ROUGE, METEOR)
* Language auto-detection

---

## 👩‍💻 Author

**Maddala Venkata Sai Lakshmi**
Computer Science Engineering
AI & Machine Learning Enthusiast
