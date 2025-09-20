import os
import trafilatura
from tavily import TavilyClient
import google.generativeai as genai

# Load Gemini API key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=GOOGLE_API_KEY)

# Tavily setup
tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# Gemini setup
model = genai.GenerativeModel("gemini-1.5-flash")


def search_web(query):
    """Search the web and return top URLs."""
    try:
        results = tavily.search(query, max_results=3)
        urls = [r['url'] for r in results.get('results', [])]
        if not urls:
            print("No search results found.")
        return urls
    except Exception as e:
        print(f"Search failed: {e}")
        return []  # return empty list gracefully


def extract_text(url):
    """Fetch URL and extract readable text."""
    try:
        downloaded = trafilatura.fetch_url(url)
        text = trafilatura.extract(downloaded) if downloaded else ""
        if not text:
            print(f"No extractable content at: {url}")
        return text
    except Exception as e:
        print(f"Failed to fetch/extract {url}: {e}")
        return ""  # skip failed URL gracefully


def summarize_text(text):
    """Summarize text using Gemini."""
    if not text.strip():
        return "No content available to summarize."

    prompt = f"Summarize the following text in 5-6 bullet points:\n\n{text[:9000]}"
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"Failed to generate summary: {e}")
        return "Summary could not be generated due to an error."


def run_agent(query):
    """Full pipeline: search → fetch → extract → summarize."""
    urls = search_web(query)
    if not urls:
        return "No search results found for this query.", []

    texts = [extract_text(u) for u in urls]
    combined_text = "\n\n".join([t for t in texts if t])  # skip empty texts

    if not combined_text:
        return "No usable content could be extracted from the URLs.", urls

    summary = summarize_text(combined_text)
    return summary, urls
