# audit-ia-2026

SEO audit platform with hybrid AI (local + API) for comprehensive website analysis.

## 🚀 Overview

This project provides automated SEO auditing capabilities using a combination of:

- **Local AI** (Ollama) for privacy-sensitive operations
- **Cloud AI** (DeepSeek via OpenRouter) for advanced analysis
- **Web crawling** with Crawl4ai and LibreCrawl
- **Analytics** with Umami (self-hosted)
- **Browser automation** via Playwright MCP

## 🛠️ Technologies

| Component          | Technology          | Version        |
| ------------------ | ------------------- | -------------- |
| Local AI           | Ollama              | Latest         |
| Cloud AI           | DeepSeek R1         | via OpenRouter |
| Web Crawler        | Crawl4ai            | Latest         |
| Web Crawler        | LibreCrawl          | Latest         |
| Analytics          | Umami               | 2.x            |
| Browser Automation | Playwright MCP      | @latest        |
| Browser            | Chrome DevTools MCP | @latest        |
| Runtime            | Docker Desktop      | Latest         |
| Editor             | VS Code             | Latest         |

## 📋 Prerequisites

1. **Docker Desktop** - Running on Windows
2. **VS Code** - With extensions:
   - GitHub Copilot
   - Playwright Test Runner
3. **Ollama** - Installed locally for local AI inference
4. **Git** - For version control

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     audit-ia-2026                           │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │   Umami     │  │  Crawl4ai   │  │    LibreCrawl       │  │
│  │ (Analytics)│  │  (Crawler)  │  │    (Crawler)        │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
├─────────────────────────────────────────────────────────────┤
│                    Python Scripts                           │
│  ┌─────────────────────────────────────────────────────┐    │
│  │            auditor_unificado.py                     │    │
│  └─────────────────────────────────────────────────────┘    │
├─────────────────────────────────────────────────────────────┤
│                        AI Layer                             │
│  ┌─────────────┐              ┌─────────────────────────┐    │
│  │   Ollama    │              │   OpenRouter (DeepSeek)│    │
│  │  (Local)    │              │      (Cloud API)       │    │
│  └─────────────┘              └─────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
```

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/audit-ia-2026.git
cd audit-ia-2026
```

### 2. Configure environment

Copy the example environment file and add your API keys:

```bash
copy scripts\.env.example scripts\.env
```

Edit `scripts\.env` with your keys:

- `OPENROUTER_API_KEY` - Get from [OpenRouter](https://openrouter.ai/)
- `DEEPSEEK_API_KEY` - Optional (uses OpenRouter fallback)

### 3. Start Docker services

```bash
# Start all services
docker-compose up -d

# Or start individually
cd umami && docker-compose up -d
cd ../crawl4ai && docker-compose up -d
cd ../librecrawl && docker-compose up -d
```

### 4. Start Ollama (Local AI)

```bash
# Install Ollama if not done
winget install Ollama.Ollama

# Pull the model you need
ollama pull deepseek-r1:7b
```

### 5. VS Code Configuration

The project uses VS Code with MCP (Model Context Protocol) for browser automation:

- **Playwright MCP** - Browser automation testing
- **Chrome DevTools MCP** - Chrome debugging

These are configured in VS Code's global MCP settings.

## 🚦 Starting Services

### Option 1: Start All Services

```powershell
# From project root
.\scripts\start-all.ps1
```

### Option 2: Manual Start

```powershell
# Terminal 1: Ollama
ollama serve

# Terminal 2: Docker services
docker-compose -f umami/docker-compose.yml up -d
docker-compose -f crawl4ai/docker-compose.yml up -d
docker-compose -f librecrawl/docker-compose.yml up -d

# Terminal 3: Run audit script
python scripts/auditor_unificado.py --url https://example.com
```

## ✅ Verification

### Check all tools are working

```bash
# 1. Verify Docker is running
docker ps

# 2. Verify Ollama is running
ollama list

# 3. Test browser automation (via VS Code Copilot)
# Use Playwright MCP to navigate to a page

# 4. Verify Umami analytics
# Open http://localhost:3000
```

### Quick Test Commands

```bash
# Test Ollama
ollama run deepseek-r1:7b "Hello"

# Test Docker services
docker ps --format "table {{.Names}}\t{{.Status}}"

# Test crawler
curl http://localhost:8000/health
```

## 📖 Usage

### Basic SEO Audit

```bash
python scripts/auditor_unificado.py --url https://yoursite.com
```

### With Custom Options

```bash
python scripts/auditor_unificado.py --url https://yoursite.com --depth 3 --ai local
```

## 🔐 Security

- **API Keys**: Never commit `.env` files. They are already in `.gitignore`
- **Local AI**: Ollama runs locally, keeping data private
- **Analytics**: Umami is self-hosted, no external tracking

## 📁 Project Structure

```
audit-ia-2026/
├── .agents/           # Agent configurations
├── .manual/           # User manuals (EN/ES)
├── .vscode/           # VS Code settings
├── crawl4ai/          # Web crawler service
├── librecrawl/        # Alternative crawler
├── scripts/           # Python audit scripts
│   ├── auditor_unificado.py
│   ├── .env           # Environment (excluded from git)
│   └── requirements.txt
├── umami/             # Analytics dashboard
├── README.md          # This file
└── LICENSE            # MIT License
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

MIT License - See [LICENSE](LICENSE) file for details.

## 🆘 Troubleshooting

### Ollama not responding

```bash
ollama serve
```

### Docker services won't start

```bash
docker-compose logs <service-name>
```

### MCP not working in VS Code

Check MCP settings in: `%APPDATA%\Code\User\mcp.json`

---

**Note**: This project is configured to exclude sensitive data from Git. The `.env` file and any files containing API keys are ignored by git.

---

## 📋 Quick Copy for GitHub

### Description (copy & paste)

```
SEO audit platform with hybrid AI (local + API). Docker-based with Ollama, DeepSeek, Crawl4ai, LibreCrawl, Umami, and Playwright MCP.
```

### Tags (copy & paste)

```
seo, audit, ai, ollama, deepseek, crawler, docker, playwright, automation, analytics, umami, openrouter, browser-automation, python, hybrid-ai
```
