# Structured Lead Extractor (Gemini + Pydantic)

An Applied AI pipeline that extracts structured JSON lead data (client needs, estimated budget, and recommended tech stack) from unstructured client messages using Google's `gemini-3.5-flash-lite` and `Pydantic`.

## Tech Stack
- Python 3.12 & `uv`
- Google GenAI SDK (`google-genai`)
- Pydantic (`BaseModel` schema validation)

## Setup & Run
1. Add `GEMINI_API_KEY="your_key"` to `.env`
2. Run `uv run python main.py`
