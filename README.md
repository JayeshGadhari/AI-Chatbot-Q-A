# 💬 Iron Lady Chatbot — LangChain + Hugging Face

A simple **Flask-based chatbot** that uses **LangChain** and **Hugging Face Transformers** to answer FAQs about **Iron Lady leadership programs**.

---

## 🛠 Tools & Tech Stack Used

- **Backend:** Flask (Python web framework)  
- **Frontend:** HTML, CSS, JavaScript (simple web UI)  
- **AI/NLP:**  
  - `langchain` (for prompt + chain management)  
  - `langchain-huggingface` (integration layer)  
  - `transformers` (text generation with Hugging Face models)  
  - `torch` (for model inference)  
- **Model Used:** `google/flan-t5-small` (text-to-text generation)  

---

## ⚙ Features Implemented

1. **Interactive Web Chatbot**  
   - Users can ask questions about Iron Lady programs.  
   - Bot responds with context-aware answers.  

2. **Context-Aware Responses**  
   - Knowledge base includes Iron Lady’s **programs, durations, formats, and certifications**.  

3. **LangChain Integration**  
   - Uses `create_stuff_documents_chain` to combine **context documents** with user queries.  

4. **Lightweight Frontend**  
   - Minimal **HTML + JS** interface for chatting.  

---

## 🚀 How to Run the Project

1. **Clone the repository:**
   ```bash
   git clone https://github.com/JayeshGadhari/AI-Chatbot-Q-A.git
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Flask app:**
   ```bash
   python app.py
   ```

5. **Open in browser:**
   ```
   http://127.0.0.1:5000
   ```

---

## 📸 Screenshot
Screenshot of your chatbot UI here:

![Chatbot Screenshot](images/chatbot.png)

---

## 🎬 Demo Video
You can watch demo video here:

[Watch Demo](https://drive.google.com/file/d/15mHmUbPEn11y21FKvq8S6hPq7tbtgpn3/view?usp=sharing)

---

