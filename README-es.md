# audit-ia-2026

Plataforma de auditoría SEO con IA híbrida (local + API) para análisis completo de sitios web.

## 🚀 Descripción

Este proyecto proporciona capacidades de auditoría SEO automatizadas usando una combinación de:

- **IA Local** (Ollama) para operaciones sensibles a la privacidad
- **IA en la Nube** (DeepSeek vía OpenRouter) para análisis avanzado
- **Rastreo web** con Crawl4ai y LibreCrawl
- **Análisis** con Umami (autoalojado)
- **Automatización de navegador** vía Playwright MCP

## 🛠️ Tecnologías

| Componente               | Tecnología          | Versión        |
| ------------------------ | ------------------- | -------------- |
| IA Local                 | Ollama              | Latest         |
| IA en la Nube            | DeepSeek R1         | vía OpenRouter |
| Rastreo Web              | Crawl4ai            | Latest         |
| Rastreo Web              | LibreCrawl          | Latest         |
| Análisis                 | Umami               | 2.x            |
| Automatización Navegador | Playwright MCP      | @latest        |
| Navegador                | Chrome DevTools MCP | @latest        |
| Runtime                  | Docker Desktop      | Latest         |
| Editor                   | VS Code             | Latest         |

## 📋 Requisitos Previos

1. **Docker Desktop** - Ejecutándose en Windows
2. **VS Code** - Con extensiones:
   - GitHub Copilot
   - Playwright Test Runner
3. **Ollama** - Instalado localmente para inferencia de IA local
4. **Git** - Para control de versiones

## 🏗️ Arquitectura

```
┌─────────────────────────────────────────────────────────────┐
│                     audit-ia-2026                           │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │   Umami     │  │  Crawl4ai   │  │    LibreCrawl       │  │
│  │ (Análisis) │  │  (Rastreo)  │  │    (Rastreo)        │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
├─────────────────────────────────────────────────────────────┤
│                    Scripts Python                           │
│  ┌─────────────────────────────────────────────────────┐    │
│  │            auditor_unificado.py                     │    │
│  └─────────────────────────────────────────────────────┘    │
├─────────────────────────────────────────────────────────────┤
│                        Capa IA                              │
│  ┌─────────────┐              ┌─────────────────────────┐    │
│  │   Ollama    │              │   OpenRouter (DeepSeek)│    │
│  │  (Local)   │              │      (API en la Nube) │    │
│  └─────────────┘              └─────────────────────────┘    │
└─────────────────────────────────────────────────────────��───┘
```

## 📦 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/tuusuario/audit-ia-2026.git
cd audit-ia-2026
```

### 2. Configurar entorno

Copia el archivo de entorno de ejemplo y añade tus claves API:

```bash
copy scripts\.env.example scripts\.env
```

Edita `scripts\.env` con tus claves:

- `OPENROUTER_API_KEY` - Obténla en [OpenRouter](https://openrouter.ai/)
- `DEEPSEEK_API_KEY` - Opcional (usa OpenRouter como respaldo)

### 3. Iniciar servicios Docker

```bash
# Iniciar todos los servicios
docker-compose up -d

# O iniciar individualmente
cd umami && docker-compose up -d
cd ../crawl4ai && docker-compose up -d
cd ../librecrawl && docker-compose up -d
```

### 4. Iniciar Ollama (IA Local)

```bash
# Instalar Ollama si no lo tienes
winget install Ollama.Ollama

# Descargar el modelo que necesites
ollama pull deepseek-r1:7b
```

### 5. Configuración de VS Code

El proyecto usa VS Code con MCP (Model Context Protocol) para automatización de navegador:

- **Playwright MCP** - Pruebas de automatización de navegador
- **Chrome DevTools MCP** - Depuración de Chrome

Estos están configurados en la configuración global de MCP de VS Code.

## 🚦 Iniciar Servicios

### Opción 1: Iniciar Todos los Servicios

```powershell
# Desde la raíz del proyecto
.\scripts\start-all.ps1
```

### Opción 2: Inicio Manual

```powershell
# Terminal 1: Ollama
ollama serve

# Terminal 2: Servicios Docker
docker-compose -f umami/docker-compose.yml up -d
docker-compose -f crawl4ai/docker-compose.yml up -d
docker-compose -f librecrawl/docker-compose.yml up -d

# Terminal 3: Ejecutar script de auditoría
python scripts/auditor_unificado.py --url https://ejemplo.com
```

## ✅ Verificación

### Verificar que todas las herramientas funcionan

```bash
# 1. Verificar que Docker está ejecutándose
docker ps

# 2. Verificar que Ollama está ejecutándose
ollama list

# 3. Probar automatización de navegador (vía VS Code Copilot)
# Usar Playwright MCP para navegar a una página

# 4. Verificar análisis de Umami
# Abrir http://localhost:3000
```

### Comandos de Prueba Rápida

```bash
# Probar Ollama
ollama run deepseek-r1:7b "Hola"

# Probar servicios Docker
docker ps --format "table {{.Names}}\t{{.Status}}"

# Probar rastreador
curl http://localhost:8000/health
```

## 📖 Uso

### Auditoría SEO Básico

```bash
python scripts/auditor_unificado.py --url https://tusitio.com
```

### Con Opciones Personalizadas

```bash
python scripts/auditor_unificado.py --url https://tusitio.com --depth 3 --ai local
```

## 🔐 Seguridad

- **Claves API**: Nunca hagas commit de archivos `.env`. Ya están en `.gitignore`
- **IA Local**: Ollama se ejecuta localmente, manteniendo los datos privados
- **Análisis**: Umami es autoalojado, sin seguimiento externo

## 📁 Estructura del Proyecto

```
audit-ia-2026/
├── .agents/           # Configuraciones de agentes
├── .manual/           # Manuales de usuario (EN/ES)
├── .vscode/           # Configuraciones de VS Code
├── crawl4ai/          # Servicio de rastreo web
├── librecrawl/        # Rastreador alternativo
├── scripts/           # Scripts de auditoría Python
│   ├── auditor_unificado.py
│   ├── .env           # Entorno (excluido de git)
│   └── requirements.txt
├── umami/             # Panel de análisis
├── README.md          # Este archivo
└── LICENSE            # Licencia MIT
```

## 🤝 Contribución

1. Haz fork del repositorio
2. Crea una rama de características
3. Haz tus cambios
4. Envía un pull request

## 📄 Licencia

Licencia MIT - Consulta el archivo [LICENSE](LICENSE) para más detalles.

## 🆘 Solución de Problemas

### Ollama no responde

```bash
ollama serve
```

### Los servicios Docker no inician

```bash
docker-compose logs <nombre-servicio>
```

### MCP no funciona en VS Code

Verifica la configuración de MCP en: `%APPDATA%\Code\User\mcp.json`

---

**Nota**: Este proyecto está configurado para excluir datos sensibles de Git. El archivo `.env` y cualquier archivo que contenga claves API son ignorados por git.

---

## 📋 Copia Rápida para GitHub

### Descripción (copiar y pegar)

```
Plataforma de auditoría SEO con IA híbrida (local + API). Basada en Docker con Ollama, DeepSeek, Crawl4ai, LibreCrawl, Umami y Playwright MCP.
```

### Tags (copiar y pegar)

```
seo, audit, ai, ollama, deepseek, crawler, docker, playwright, automation, analytics, umami, openrouter, browser-automation, python, hybrid-ia
```
