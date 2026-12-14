# Setup — Gemini API (free)

Agent 1 designs dataset schemas with Google's **Gemini** API. The free tier
needs no credit card — just a Google account.

## One-time setup

1. **Get a free API key**
   Go to https://aistudio.google.com/apikey and click "Create API key".
   Copy the key.

2. **Put it in a file named `.env`** in the project root (same folder as
   `main.py`). Create the file if it doesn't exist, and put exactly this
   inside it (one line, your real key instead of the placeholder):
   ```
   GEMINI_API_KEY=your-key-here
   ```
   No quotes, no spaces around the `=`. This file is only read by the
   program on your own machine — it's never uploaded anywhere.

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run it:**
   ```bash
   python main.py
   ```

That's it — `main.py` reads `.env` automatically on startup.

## Notes

- Default model is `gemini-2.0-flash` (fast, generous free-tier quota).
  Override with a `GEMINI_MODEL` line in the same `.env` file if you want
  to try `gemini-2.5-flash` or another model.
- Free tier has a daily request cap — if you hit it, `pipeline/llm_engine.py`
  will raise a clear error telling you to check your quota at
  https://aistudio.google.com
- If you ever want to set the key the traditional way instead (a real OS
  environment variable, e.g. for a shared server), that still works too —
  `.env` is just read as a fallback default.
- If you use git, add `.env` to your `.gitignore` so your key never gets
  committed.
