# 📖 USER MANUAL - AUDIT-IA-2026

## 🎯 Introduction

Hybrid SEO audit platform (local + API AI).

## 🚀 Quick Start

### 1. Start services

```powershell
# Docker
cd umami; docker compose up -d
cd ../librecrawl; docker compose up -d

# Ollama (automatic if installed)
ollama serve
```

### 2. Run audit

```powershell
cd scripts
.\venv\Scripts\Activate
python auditor_unificado.py
```

### 3. View results

```powershell
# Historical JSON
notepad ..\.result\auditorias.json
```

---

## ⚙️ Configuration

### Environment variables (`.env`)

```env
OPENROUTER_API_KEY=sk-or-...
TARGET_URL=https://example.com
OLLAMA_MODEL=qwen2.5-coder:7b
OPENROUTER_MODEL=deepseek/deepseek-chat
```

---

## 🌐 Services

| Service        | URL                    | Credentials   |
| -------------- | ---------------------- | ------------- |
| **Umami**      | http://localhost:3001  | admin / umami |
| **LibreCrawl** | http://localhost:5000  | -             |
| **Ollama**     | http://localhost:11434 | -             |

### Opening Local Services

To open services in your browser:

```powershell
# PowerShell
start http://localhost:5000  # LibreCrawl
start http://localhost:3001  # Umami
start http://localhost:11434 # Ollama
```

Or simply click the links in the table above.

---

## 🤖 Playwright MCP (Global)

The project uses **Playwright MCP** configured globally in VS Code settings:

- **Config file**: `%APPDATA%\Code\User\mcp.json`
- **Server name**: `microsoft/playwright-mcp`
- **Package**: `@playwright/mcp@latest`

**Usage in chat:**

```
@microsoft/playwright-mcp Navigate to https://example.com
```

### Common Playwright Commands for Audits

```powershell
# Navigate to a URL
@microsoft/playwright-mcp Navigate to https://example.com

# Take a screenshot
@microsoft/playwright-mcp Take a screenshot

# Get page content
@microsoft/playwright-mcp Get the page content

# Click on an element
@microsoft/playwright-mcp Click on the login button

# Fill a form
@microsoft/playwright-mcp Fill the search box with "SEO audit"

# Check if element exists
@microsoft/playwright-mcp Does the login form exist?

# Get console logs
@microsoft/playwright-mcp Get console messages

# Wait for navigation
@microsoft/playwright-mcp Wait for the page to load
```

> **Note**: The `.vscode/mcp.json` file in this project is only an example/reference and is NOT used by VS Code.

---

## 🤖 Browser Automation Tools (MCP)

The project has **two** browser automation tools configured:

### 1. Playwright MCP (Recommended for audits)

- **Config file**: `%APPDATA%\Code\User\mcp.json`
- **Package**: `@playwright/mcp@latest`
- **Uses**: Accessibility tree (no screenshots) - faster and more accurate for LLMs

**Direct usage in chat:**

```
@playwright Navigate to https://example.com
```

### 2. Chrome DevTools MCP

- **Package**: `chrome-devtools-mcp@latest`
- **Uses**: Chrome DevTools Protocol + Puppeteer
- **Ideal for**: Performance analysis, network debugging

---

### 🚀 Most Useful Commands (for SEO Audits)

#### Playwright MCP

| Command              | Description                |
| -------------------- | -------------------------- |
| `Navigate to <URL>`  | Opens a web page           |
| `Take a screenshot`  | Screenshot of current page |
| `Get HTML content`   | Page source code           |
| `Click on <element>` | Interact with elements     |
| `Fill the form`      | Complete input fields      |
| `Get links`          | List all page links        |
| `Get images`         | List all images with URLs  |

#### Chrome DevTools MCP

| Command                       | Description                |
| ----------------------------- | -------------------------- |
| `navigate_page`               | Navigate to a URL          |
| `take_screenshot`             | Take screenshot            |
| `performance_analyze_insight` | Performance analysis       |
| `lighthouse_audit`            | Complete Lighthouse audit  |
| `list_network_requests`       | List all HTTP requests     |
| `get_console_message`         | View console errors        |
| `evaluate_script`             | Execute JavaScript in page |

---

### ⚡ Practical Examples for SEO

```powershell
# Quick page audit
@playwright Navigate to https://example.com
@playwright Get HTML content
@playwright Give me the h1 and h2 titles

# Performance analysis
@chrome-devtools performance_start_trace
@chrome-devtools navigate_page https://example.com
@chrome-devtools performance_stop_trace
@chrome-devtools performance_analyze_insight

# View errors and warnings
@chrome-devtools list_console_messages
```

---

## 📊 Workflow

1. **Scraping**: Ollama (qwen2.5-coder:7b) extracts data from HTML
2. **Analysis**: DeepSeek via OpenRouter generates SEO recommendations
3. **Results**: Saved to `.result/auditorias.json`

---

## 🔧 Troubleshooting

### Docker won't start

```powershell
docker compose up -d --force-recreate
```

### Ollama not responding

```powershell
ollama list
ollama serve
```

### API error

- Verify `OPENROUTER_API_KEY` in `.env`
- Check credits at openrouter.ai

---

## 📁 Structure

```
audit-ia-2026/
├── .result/          # Automatic results
├── .manual/          # This manual
├── scripts/          # Python code
│   ├── auditor_unificado.py
│   └── .env
├── umami/            # Docker analytics
└── librecrawl/       # Docker SEO spider
```

---

_Last updated: May 2026_
