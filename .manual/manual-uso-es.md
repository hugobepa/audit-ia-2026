# 📖 MANUAL DE USO - AUDIT-IA-2026

## 🎯 Introducción

Plataforma de auditoría SEO con IA híbrida (local + API).

## 🚀 Inicio Rápido

### 1. Levantar servicios

```powershell
# Docker
cd umami; docker compose up -d
cd ../librecrawl; docker compose up -d

# Ollama (automático si está instalado)
ollama serve
```

### 2. Ejecutar auditoría

```powershell
cd scripts
.\venv\Scripts\Activate
python auditor_unificado.py
```

### 3. Ver resultados

```powershell
# JSON histórico
notepad ..\.result\auditorias.json
```

---

## ⚙️ Configuración

### Variables de entorno (`.env`)

```env
OPENROUTER_API_KEY=sk-or-...
TARGET_URL=https://ejemplo.com
OLLAMA_MODEL=qwen2.5-coder:7b
OPENROUTER_MODEL=deepseek/deepseek-chat
```

---

## 🌐 Servicios

| Servicio       | URL                    | Credenciales  |
| -------------- | ---------------------- | ------------- |
| **Umami**      | http://localhost:3001  | admin / umami |
| **LibreCrawl** | http://localhost:5000  | -             |
| **Ollama**     | http://localhost:11434 | -             |

### Abrir Servicios Locales

Para abrir los servicios en tu navegador:

```powershell
# PowerShell
start http://localhost:5000  # LibreCrawl
start http://localhost:3001  # Umami
start http://localhost:11434 # Ollama
```

O simplemente haz clic en los enlaces de la tabla anterior.

---

## 🤖 Playwright MCP (Global)

El proyecto usa **Playwright MCP** configurado globalmente en VS Code:

- **Archivo de config**: `%APPDATA%\Code\User\mcp.json`
- **Nombre del servidor**: `microsoft/playwright-mcp`
- **Paquete**: `@playwright/mcp@latest`

**Uso en el chat:**

```
@microsoft/playwright-mcp Navega a https://ejemplo.com
```

### Comandos Comunes de Playwright para Auditorías

```powershell
# Navegar a una URL
@microsoft/playwright-mcp Navega a https://ejemplo.com

# Tomar captura de pantalla
@microsoft/playwright-mcp Toma una captura de pantalla

# Obtener contenido de la página
@microsoft/playwright-mcp Obtén el contenido de la página

# Hacer clic en un elemento
@microsoft/playwright-mcp Haz clic en el botón de login

# Rellenar un formulario
@microsoft/playwright-mcp Rellena el campo de búsqueda con "auditoría SEO"

# Verificar si existe un elemento
@microsoft/playwright-mcp ¿Existe el formulario de login?

# Obtener logs de consola
@microsoft/playwright-mcp Obtén los mensajes de consola

# Esperar a que cargue la página
@microsoft/playwright-mcp Espera a que cargue la página
```

> **Nota**: El archivo `.vscode/mcp.json` en este proyecto es solo un ejemplo/referencia y NO es usado por VS Code.

---

## 🤖 Herramientas de Navegador (MCP)

El proyecto tiene configuradas **dos** herramientas de navegador automation:

### 1. Playwright MCP (Recomendado para auditorías)

- **Archivo de config**: `%APPDATA%\Code\User\mcp.json`
- **Paquete**: `@playwright/mcp@latest`
- **Usa**: Accessibility tree (no screenshots) - más rápido y preciso para LLMs

**Uso directo en el chat:**

```
@playwright Navega a https://ejemplo.com
```

### 2. Chrome DevTools MCP

- **Paquete**: `chrome-devtools-mcp@latest`
- **Usa**: Chrome DevTools Protocol + Puppeteer
- **Ideal para**: Performance analysis, network debugging

---

### 🚀 Comandos Más Útiles (para Auditorías SEO)

#### Playwright MCP

| Comando                        | Descripción                           |
| ------------------------------ | ------------------------------------- |
| `Navega a <URL>`               | Abre una página web                   |
| `Toma una captura de pantalla` | Screenshot de la página actual        |
| `Obtén el contenido HTML`      | Código fuente de la página            |
| `Haz clic en <elemento>`       | Interactúa con elementos              |
| `Rellena el formulario`        | Completa campos de entrada            |
| `Obtén los enlaces`            | Lista todos los links de la página    |
| `Obtén las imágenes`           | Lista todas las imágenes con sus URLs |

#### Chrome DevTools MCP

| Comando                       | Descripción                      |
| ----------------------------- | -------------------------------- |
| `navigate_page`               | Navega a una URL                 |
| `take_screenshot`             | Captura de pantalla              |
| `performance_analyze_insight` | Análisis de rendimiento          |
| `lighthouse_audit`            | Auditoría Lighthouse completa    |
| `list_network_requests`       | Lista todas las peticiones HTTP  |
| `get_console_message`         | Ver errores de consola           |
| `evaluate_script`             | Ejecutar JavaScript en la página |

---

### ⚡ Ejemplos Prácticos para SEO

```powershell
# Auditoría rápida de una página
@playwright Navega a https://ejemplo.com
@playwright Obtén el contenido HTML
@playwright Dame los títulos h1 y h2

# Análisis de rendimiento
@chrome-devtools performance_start_trace
@chrome-devtools navigate_page https://ejemplo.com
@chrome-devtools performance_stop_trace
@chrome-devtools performance_analyze_insight

# Ver errores y warnings
@chrome-devtools list_console_messages
```

---

## 📊 Flujo de Trabajo

1. **Scraping**: Ollama (qwen2.5-coder:7b) extrae datos del HTML
2. **Análisis**: DeepSeek via OpenRouter genera recomendaciones SEO
3. **Resultados**: Se guardan en `.result/auditorias.json`

---

## 🔧 Solución de Problemas

### Docker no inicia

```powershell
docker compose up -d --force-recreate
```

### Ollama no responde

```powershell
ollama list
ollama serve
```

### Error de API

- Verificar `OPENROUTER_API_KEY` en `.env`
- Comprobar créditos en openrouter.ai

---

## 📁 Estructura

```
audit-ia-2026/
├── .result/          # Resultados automáticos
├── .manual/          # Este manual
├── scripts/          # Código Python
│   ├── auditor_unificado.py
│   └── .env
├── umami/            # Docker analytics
└── librecrawl/       # Docker SEO spider
```

---

_Última actualización: Mayo 2026_
