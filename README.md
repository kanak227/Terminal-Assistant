# 🤖 Terminal Assistant

A simple, lightweight CLI tool to summarize articles and fetch raw text directly from your terminal using Groq's high-performance AI models.

## ✨ Features

- **Quick Summarization**: Summarize articles from URLs in seconds.
- **Raw Text Fetching**: See the extracted content of an article before summarizing.
- **Smart Scraper**: Robust content extraction that ignores scripts, styles, and navigation menus.
- **Auto-Retry & SSL Support**: Automatically handles common SSL certification issues with fallbacks.

## 🚀 Installation

### 1. Clone the repository
```bash
git clone https://github.com/kanak227/Terminal-Assistant.git
cd "Terminal Assistant"
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up Environment Variables
Create a `.env` file in the root directory and add your [Groq API Key](https://console.groq.com/keys):
```env
GROQ_API_KEY=your_api_key_here
```

## 🛠️ Usage

### Summarize an Article
```bash
python3 assistant.py summarize <URL>
```
*Example:*
```bash
python3 assistant.py summarize https://en.wikipedia.org/wiki/Artificial_intelligence
```

### Fetch Raw Content (Debugging)
```bash
python3 assistant.py fetch <URL>
```
*Example:*
```bash
python3 assistant.py fetch https://example.com
```

## 📝 Technologies Used

- **Python**: Core logic and CLI.
- **Groq API**: Powered by `llama-3.3-70b-versatile` for fast, intelligent summaries.
- **BeautifulSoup4**: For robust HTML parsing and text extraction.
- **Requests**: For fetching article content.

## 📄 License
This project is licensed under the MIT License.
