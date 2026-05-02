import json
import os
from datetime import datetime, timezone

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from openai import OpenAI


ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULT_DIR = os.path.join(ROOT_DIR, ".result")


def load_config() -> dict:
    load_dotenv(os.path.join(os.path.dirname(__file__), ".env"), override=True)
    return {
        "openrouter_api_key": os.getenv("OPENROUTER_API_KEY", "").strip(),
        "deepseek_api_key": os.getenv("DEEPSEEK_API_KEY", "").strip(),
        "openrouter_model": os.getenv("OPENROUTER_MODEL", "deepseek/deepseek-chat"),
        "ollama_base_url": os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1"),
        "ollama_model": os.getenv("OLLAMA_MODEL", "qwen2.5-coder:7b"),
        "target_url": os.getenv("TARGET_URL", "https://example.com"),
    }


def fetch_page(url: str) -> dict:
    try:
        response = requests.get(url, timeout=20)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.title.get_text(strip=True) if soup.title else ""
        h1 = [el.get_text(strip=True) for el in soup.find_all("h1")][:10]
        links = [a.get("href", "") for a in soup.find_all("a")][:50]

        return {
            "url": url,
            "status_code": response.status_code,
            "title": title,
            "h1": h1,
            "links": links,
            "html_excerpt": response.text[:12000],
        }
    except Exception as exc:
        return {
            "url": url,
            "status_code": 0,
            "title": "",
            "h1": [],
            "links": [],
            "html_excerpt": "",
            "fetch_error": str(exc),
        }


def html_to_json_with_ollama(page_data: dict, cfg: dict) -> dict:
    client = OpenAI(base_url=cfg["ollama_base_url"], api_key="ollama")
    prompt = (
        "Extract structured SEO-ready JSON from this HTML excerpt. Return valid JSON only. "
        "Include: title, description, headings, internal_links_count, external_links_count, issues.\n\n"
        f"URL: {page_data['url']}\n"
        f"HTML:\n{page_data['html_excerpt']}"
    )

    try:
        completion = client.chat.completions.create(
            model=cfg["ollama_model"],
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
        )
        text = completion.choices[0].message.content or "{}"
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            return {"raw_model_output": text}
    except Exception as exc:
        return {
            "warning": "Ollama extraction failed, returning baseline scrape.",
            "error": str(exc),
            "title": page_data.get("title", ""),
            "headings": page_data.get("h1", []),
            "links_sample": page_data.get("links", []),
        }


def seo_analysis_with_openrouter(scraped_json: dict, cfg: dict) -> dict:
    if not cfg["openrouter_api_key"]:
        return {"warning": "OPENROUTER_API_KEY not set. SEO API analysis skipped."}

    client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=cfg["openrouter_api_key"])
    prompt = (
        "Analyze this JSON for technical SEO issues and provide prioritized actions. "
        "Return JSON with: score_0_100, critical, medium, low, quick_wins.\n\n"
        f"DATA:\n{json.dumps(scraped_json, ensure_ascii=True)}"
    )

    completion = client.chat.completions.create(
        model=cfg["openrouter_model"],
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1,
    )

    text = completion.choices[0].message.content or "{}"
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {"raw_model_output": text}


def append_result(filename: str, payload: dict) -> None:
    os.makedirs(RESULT_DIR, exist_ok=True)
    path = os.path.join(RESULT_DIR, filename)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(payload, ensure_ascii=False) + "\n")


def main() -> None:
    cfg = load_config()
    page_data = fetch_page(cfg["target_url"])
    scraped_json = html_to_json_with_ollama(page_data, cfg)
    seo_json = seo_analysis_with_openrouter(scraped_json, cfg)

    timestamp = datetime.now(timezone.utc).isoformat()
    append_result("auditorias.json", {"ts": timestamp, "page": page_data["url"], "scraped": scraped_json, "seo": seo_json})

    print("Audit completed")
    print(json.dumps({"target": page_data["url"], "title": page_data["title"]}, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
