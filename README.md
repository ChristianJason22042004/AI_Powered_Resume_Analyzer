# 📄 AI Resume Analyzer

> An intelligent resume analysis tool built with **MCP (Model Context Protocol)**, **Groq LLM**, and **Streamlit** — giving you instant, structured feedback on any resume.

---

## ✨ Features

- 📤 Upload resumes in **PDF** or **TXT** format
- 🤖 AI-powered analysis via **Llama 3.3 70B** (Groq)
- 🏷️ **Role Classification** — Developer, Manager, Designer, Data Scientist
- 🛠️ **Key Skills Extraction**
- 📊 **Confidence Score** (0–100%)
- ✅ **Hiring Decision** with justification
- ⚡ Real-time results via a clean Streamlit UI
- 🔌 **MCP architecture** — server and client are fully decoupled

---

## 🏗️ Architecture

```
┌─────────────────────┐        stdio (MCP)        ┌──────────────────────┐
│   Streamlit Client  │ ◄────────────────────────► │    MCP Server        │
│  (client_streamlit) │                            │    (server.py)       │
│                     │                            │                      │
│  - File Upload UI   │                            │  - PDF/TXT Parsing   │
│  - Async MCP calls  │                            │  - Groq LLM (Llama)  │
└─────────────────────┘                            │  - Tool: analyze_resume│
                                                   └──────────────────────┘
```

The client spawns the MCP server as a subprocess over `stdio`, calls the `analyze_resume` tool, and streams the result back to the UI.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- A [Groq API Key](https://console.groq.com/)

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/ai-resume-analyzer.git
cd ai-resume-analyzer
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### 4. Run the App

```bash
streamlit run client_streamlit.py
```

Then open your browser at `http://localhost:8501`.

---

## 📦 Requirements

Create a `requirements.txt` with the following:

```
streamlit
mcp
PyPDF2
langchain-groq
langchain-core
python-dotenv
```

---

## 📁 Project Structure

```
ai-resume-analyzer/
│
├── client_streamlit.py   # Streamlit frontend + MCP client logic
├── server.py             # MCP server with resume analysis tool
├── .env                  # Environment variables (not committed)
├── requirements.txt      # Python dependencies
└── README.md
```

---

## 🔧 How It Works

1. **User uploads** a resume (PDF or TXT) via the Streamlit UI.
2. The **MCP client** saves the file temporarily and calls the `analyze_resume` tool on the MCP server via `stdio`.
3. The **MCP server** extracts text from the file using `PyPDF2` (for PDFs) or plain file reading (for TXT).
4. The extracted content is sent to **Groq's Llama 3.3 70B** model with a structured HR recruiter prompt.
5. The AI response — including role, skills, score, and decision — is returned and displayed in the UI.

---

## 🧠 AI Prompt

The LLM is instructed to return the following structured output:

| Field | Description |
|---|---|
| **Role Classification** | Developer, Manager, Designer, or Data Scientist |
| **Key Skills** | Extracted technical and soft skills |
| **Confidence Score** | 0–100% match confidence |
| **Status** | Hired or Rejected, with justification |

---

## ⚙️ Configuration

| Variable | Description | Required |
|---|---|---|
| `GROQ_API_KEY` | Your Groq API key | ✅ Yes |

The LLM model (`llama-3.3-70b-versatile`) and temperature (`0.0`) can be adjusted in `server.py`.

---

## 🛡️ Notes

- Uploaded files are saved **temporarily** and deleted after analysis.
- The MCP server runs as an **isolated subprocess** and does not persist between requests.
- Environment variables are passed securely from parent to child process via `os.environ.copy()`.

---

## 🤝 Contributing

Contributions are welcome! Please open an issue or submit a pull request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add your feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">
  Built with ❤️ using MCP · Groq · Streamlit
</div>
