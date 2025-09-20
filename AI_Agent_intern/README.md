 AI Agent Intern – Take-Home Assignment

This repository contains my submission for the AI Agent Intern Take-Home Assignment.
It implements an AI agent that takes a user query, finds relevant sources online, summarizes them using an LLM, saves the report, and displays past reports in a simple web interface.

1.How It Works
Plain words

User query: User enters a search term such as “Latest research on AI in education.”

Web Search API: The agent calls an external search API (Tavily/Brave/Bing/SerpAPI – replace with the one you actually used) to find relevant URLs.

Content Extraction: Each URL is fetched and the text is cleaned using a content extractor (Trafilatura/Readability + pypdf for PDFs).

Summarization with LLM: The clean text from 2-3 sources is sent to an LLM (Gemini/OpenAI – replace with what you used) to generate a concise, structured summary.

Saving to Database: The summary, links, and timestamp are stored in SQLite (or MongoDB – replace with your DB).

Web UI:

/ page lets user enter a query.

/reports page lists all saved reports.

/reports/<id> page shows an individual saved report.

Simple diagram
User Query ──> Search API ──> URLs
               │
               ▼
       Content Extractor
               │
               ▼
            Clean Text
               │
               ▼
             LLM
               │
               ▼
          Structured Report ──> Saved in DB ──> Shown in Web UI

2.  How to Run It

Clone the repo

git clone https://github.com/yourusername/ai-agent-intern.git
cd ai-agent-intern


Create a virtual environment and install dependencies

python3 -m venv venv
source venv/bin/activate   # or venv\Scripts\activate on Windows
pip install -r requirements.txt


Set environment variables for your API keys

export SEARCH_API_KEY="your_key_here"
export LLM_API_KEY="your_key_here"


(Or put them in a .env file and load with python-dotenv.)

Run the Flask app

flask run   # or python app.py


Open in your browser

http://127.0.0.1:5000

3.  Example Results
Sample Query
"Latest research on AI in education"

Generated Report (excerpt)

Widespread AI adoption: Nearly half of students and teachers utilize AI tools weekly.

Time-saving benefits for teachers: AI streamlines grading and planning, saving ~6.5 hours/week.

Personalized learning: AI analyzes student performance to tailor lessons.

Student engagement: Students use AI for homework help, study guides, and essays.

Growing equity gap: Disparity between students proficient in AI tools and those who are not.

Links:

https://www.teachingtimes.com/artificial-intelligence-a-time-saver-for-teachers-and-students-but-needs-regulation/

https://whichaiforbusiness.com/best-ai-tools-for-education-2024/

https://kmi.open.ac.uk/news/article/26924

(Screenshot of /reports page and /reports/1 page here)

4. Where I Used AI Help

AI Engineer – WhatsApp Property Recommendation Agent- Personal Project                                                                                                                                     Jan 2025 – Mar 2025
●	Designed a WhatsApp property chatbot using 2Chat, LangGraph, with multi-step reasoning and tool routing
●	Implemented stateful agent workflows with conditional branching to user preferences with relevant properties.
●	Integrated vector search (FAISS) and embedding models for semantic matching across property data,
●	Orchestrated backend logic using Python, FastAPI, and async APIs, with modular and scalable execution flows.

AI engineer with hands-on experience in building agentic systems and autonomous workflows. Developed a WhatsApp-integrated property recommendation agent using 2Chat, LangGraph, and LangChain, orchestrating multi-step reasoning, tool calling, and retrieval-augmented generation (RAG). Proficient in Python, FastAPI, vector databases (e.g., FAISS, Chroma), and embedding models for semantic search. Familiar with OpenAI function calling, tool routing, stateful agents, and graph-based execution flows. Passionate about scalable LLM applications, prompt engineering, and modular agent design for real-world deployment.

5.  Features

Combines LLM + exactly two tools: Web Search API and Content Extractor.

Stores reports in SQLite for persistence.

Simple Flask web interface with listing and individual report views.

Graceful error handling (skips pages that block scraping, shows friendly message).