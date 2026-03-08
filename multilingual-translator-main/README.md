# 🌍 Multilingual Neural Machine Translator

A powerful **Neural Machine Translation (NMT)** web application built using **Streamlit**, powered by Facebook’s **NLLB-200 model**, with integrated:

- 🌐 Multi-language Translation  
- 🎭 Emotion Analysis  
- 🔠 Abbreviation Expansion  
- 🎤 Voice Input (OpenAI Whisper)  
- 📊 BLEU Score Evaluation  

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
- **facebook/nllb-200-distilled-600M**
- Supports 200 languages
- Transformer-based sequence-to-sequence model

### 🎭 Emotion Model
- **j-hartmann/emotion-english-distilroberta-base**
- Multi-class emotion classification

### 🎤 Speech-to-Text Model
- **OpenAI Whisper (base model)**
- Converts recorded voice input into text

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

- Sentence-level BLEU  
- Corpus-level BLEU  
- Based on SacreBLEU  
- Visual score indicator  

Used to evaluate translation quality.

---

## 🎤 Voice Input (Whisper Integration)

Users can:

- Record audio from browser  
- Transcribe using Whisper  
- Automatically send transcribed text for translation  

⚠ Requires FFmpeg installed and added to system PATH.

---

## 🖼 Application Output

### 🌍 Translation Interface
![Translation UI](https://github.com/user-attachments/assets/486a8e90-a8e5-4247-8b2d-3333b198b240)

![Loading models](https://github.com/user-attachments/assets/63c422ee-3fa1-4dc4-a888-f1b28dbf7cf1)

### 🎭 Emotion Analysis
![Emotion Analysis](https://github.com/user-attachments/assets/86577a6c-936d-4e5d-b1a8-b9669e781a99)

### 📊 Emotion Detection
![Emotion Detection](https://github.com/user-attachments/assets/b8357890-a8a3-4fb8-87e5-d6eaa34d1fdb)

### 🎤 Voice Input
![Voice transcribing Detection](https://github.com/user-attachments/assets/0b57778d-beae-416a-a13c-042e1269f389)

<img width="927" height="884" alt="Image" src="https://github.com/user-attachments/assets/4f242a57-0271-4697-ad95-8fbe5a7c5c1c" />

<img width="924" height="845" alt="Image" src="https://github.com/user-attachments/assets/afe16e3b-9a9c-47b8-8e1a-f0099119def8" />

### 📈 BLEU Score Evaluation

![BLEU Score UI](https://github.com/user-attachments/assets/64494558-cb02-4905-9310-5eea51acd835)
![BLEU Score Output](https://github.com/user-attachments/assets/c500a179-e03e-4aa3-ac5c-cc1d788eae82)

---

## 🌎 Supported Languages

- English  
- Hindi  
- Tamil  
- Telugu  
- Marathi  
- Bengali  
- Gujarati  
- Kannada  
- Malayalam  
- Punjabi  
- Oriya  
- Assamese  
- French  
- German  
- Spanish  
- Arabic  
- Portuguese  
- Russian  
- Japanese  
- Chinese (Simplified)  

---

## 🛠 Tech Stack

- Python  
- Streamlit  
- HuggingFace Transformers  
- PyTorch  
- Matplotlib  
- OpenAI Whisper  
- SacreBLEU  
- FFmpeg  

---

## 📦 Installation

### 1️⃣ Clone Repository

```
git clone https://github.com/BharkaviPM/multilingual-translator.git
cd multilingual-translator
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

- Real-time translation streaming  
- Text-to-Speech output  
- Custom abbreviation learning  
- Deployment on Streamlit Cloud  
- Advanced evaluation metrics (ROUGE, METEOR)  
- Language auto-detection  

---

## 👩‍💻 Author

Computer Science Engineering  
AI & Machine Learning Enthusiast  

---