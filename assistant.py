import sys
import os
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from groq import Groq
import urllib3

# Suppress insecure request warnings if we disable SSL verification
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Load environment variables from .env file
load_dotenv()

# Initialize Groq client using API key
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("Error: GROQ_API_KEY not found in environment or .env file.")
    sys.exit(1)

client = Groq(api_key=api_key)

def fetch_text_from_url(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
        }

        try:
            response = requests.get(url, headers=headers, timeout=20)
        except requests.exceptions.SSLError:
            print("SSL Certificate Error. Retrying without verification...")
            response = requests.get(url, headers=headers, timeout=20, verify=False)

        response.raise_for_status()

        print(f"Status Code: {response.status_code}")

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove unwanted elements
        for element in soup(["script", "style", "nav", "footer", "header", "aside"]):
            element.decompose()

        # Try to find the main content area
        content_area = soup.find("article") or soup.find("main") or soup.find("div", {"class": "content"}) or soup.body

        if not content_area:
            return None

        # Get all text with reasonable spacing
        text = content_area.get_text(separator='\n', strip=True)

        # Basic cleaning: remove excessive empty lines
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        clean_text = "\n".join(lines)

        print(f"Extracted Content Length: {len(clean_text)} characters")

        # Limit to context window (approx 12k chars)
        return clean_text[:12000]

    except Exception as e:
        print(f"Network Error: {e}")
        return None


def summarize(text):
    try:
        if not text or len(text.strip()) < 50:
            return "Article text is too short to summarize effectively."

        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional research assistant that creates high-quality, concise summaries. Focus on key arguments, data points, and the main conclusion."
                },
                {
                    "role": "user",
                    "content": f"Please provide a concise but comprehensive summary of the following content:\n\n{text}"
                }
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.3,
            max_tokens=600
        )

        return chat_completion.choices[0].message.content

    except Exception as e:
        print(f"LLM Error: {e}")
        return None


def main():
    if len(sys.argv) < 3:
        print("\n\U0001F916 Terminal Assistant")
        print("Usage: python assistant.py <command> <url>")
        print("Commands: summarize, fetch")
        return


    command = sys.argv[1].lower()
    url = sys.argv[2]

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    if command == "summarize":
        print(f"\nFetching article from: {url}...")
        text = fetch_text_from_url(url)

        if not text:
            print("\u274C Failed to fetch article text.")
            return

        print("\u23F3 Summarizing content...\n")
        summary = summarize(text)

        if summary:
            print("=" * 20 + " SUMMARY " + "=" * 20)
            print(f"\n{summary}\n")
            print("=" * 49)
        else:
            print("\u274C Failed to generate summary.")
    elif command == "fetch":
        print(f"\nFetching article from: {url}...")
        text = fetch_text_from_url(url)

        if not text:
            print("\u274C Failed to fetch article text.")
            return

        print("=" * 20 + " EXTRACTED TEXT " + "=" * 20)
        print(f"\n{text}\n")
        print("=" * 56)
    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()
