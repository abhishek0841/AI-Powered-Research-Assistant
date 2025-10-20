# 🧠 Deep Research Assistant (CrewAI + OpenRouter + Streamlit)

An **AI-powered research automation tool** that performs deep topic exploration across the web, summarizes findings with large language models, and generates professional research briefs in PDF format.

---

## 🚀 Features

- 🔹 **Multi-Agent Research Pipeline (CrewAI)**  
  Researcher → Summarizer → Presenter agents simulate human-style research collaboration.

- 🔹 **AI Summarization**  
  Uses free-tier **OpenRouter** LLMs (DeepSeek, Mistral) for concise and reliable summaries.

- 🔹 **Flexible Modes**  
  `LIVE` (real APIs) or `MOCK` (no-cost offline demo).

- 🔹 **Interactive Streamlit App**  
  Configure research topic, depth, and breadth — preview results and export PDF.

- 🔹 **Dynamic PDF Reports**  
  Automatically generate structured summaries with clickable source links.

---

## 🧩 Tech Stack

| Component | Technology |
|------------|-------------|
| Agents & Orchestration | CrewAI |
| LLM Interface | LangChain + OpenRouter |
| Web Search | Firecrawl API |
| Frontend | Streamlit |
| PDF Generation | ReportLab |
| Configuration | Python Dotenv |

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository  
`git clone https://github.com/abhishek0841/deep-research-assistant.git`  
`cd deep-research-assistant`

### 2️⃣ Install Dependencies  
`pip install -r requirements.txt`

### 3️⃣ Configure Environment Variables  
Create a `.env` file in the root folder:


### 4️⃣ Run the App  
`streamlit run main.py`

Then open 👉 [http://localhost:8501](http://localhost:8501) in your browser.

---

## 🧠 Example Query

> “Latest AI tools for small-business automation”

The tool:
1. Collects real data using Firecrawl  
2. Summarizes insights using OpenRouter LLMs  
3. Formats a professional report (Markdown + PDF)

---

## 🧾 Folder Structure

deep-research-assistant/
├── main.py
├── controllers/
│ └── research_controller.py
├── services/
│ └── agents_service.py
├── models/
│ └── pdf_generator.py
├── utils/
│ └── markdown_cleaner.py
├── samples/
│ └── mock_articles.json
├── .env.example
└── requirements.txt


---

## 🧰 Future Enhancements

- Integrate **RAG (Retrieval-Augmented Generation)** for factual accuracy  
- Add **topic analytics dashboard**  
- Include **voice-based queries** and **AI visual summaries**

---

## 👨‍💻 Author

**Abhishek Kumar**  
MSc Business Analytics | Maynooth University  
📍 Ireland | 💼 [LinkedIn](https://www.linkedin.com/in/abhishek0841) | 🧠 [GitHub](https://github.com/abhishek0841)

---

## 📜 License  
MIT License – free for educational and research use.
