import os
import json
import hashlib
from pathlib import Path

# Load environment variables from a local .env file if present
try:
    from dotenv import load_dotenv
    # Load from the current directory where this script is located
    env_path = Path(__file__).parent / '.env'
    load_dotenv(dotenv_path=env_path, override=True)
except Exception as e:
    print(f"Warning: Could not load .env file: {e}")

# Simple on-disk cache path
_CACHE_PATH = Path(__file__).with_name('.genai_cache.json')
# Expose last raw error for diagnostics
last_error: str | None = None


def generate_text(prompt: str, model: str = "gemini-2.5-flash", **kwargs) -> str:
    """Generate text from Google Gemini via google-generativeai.

    Returns the response text on success or an informative error string on failure.
    """
    try:
        import google.generativeai as genai
        from google.generativeai.types import HarmCategory, HarmBlockThreshold
    except ImportError:
        try:
            from google import genai
        except ImportError:
            return (
                "ERROR: No Google GenAI package available.\n"
                "Install with: pip install google-generativeai\n"
                "Or: pip install google-genai"
            )

    try:
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            return (
                "ERROR: GOOGLE_API_KEY not found in environment variables.\n"
                "Please set your API key as an environment variable."
            )

        try:
            # New google-generativeai package
            genai.configure(api_key=api_key)

            generation_config = {
                "temperature": 0.7,
                "top_p": 0.95,
                "top_k": 64,
                "max_output_tokens": 8192,
                "response_mime_type": "text/plain",
            }
            generation_config.update(kwargs)

            model_instance = genai.GenerativeModel(
                model_name=model,
                generation_config=generation_config,
                safety_settings={
                    HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_NONE,
                    HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_NONE,
                    HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_NONE,
                    HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_NONE,
                },
            )

            response = model_instance.generate_content(prompt)

            if hasattr(response, "text"):
                result_text = response.text
            elif hasattr(response, "candidates") and response.candidates:
                candidate = response.candidates[0]
                if hasattr(candidate, "content") and hasattr(candidate.content, "parts"):
                    result_text = " ".join(
                        [part.text for part in candidate.content.parts if hasattr(part, "text")]
                    )
                else:
                    result_text = str(response)
            else:
                result_text = str(response)

        except AttributeError:
            # Old google-genai package fallback
            api_key = kwargs.pop("api_key", api_key)
            client = genai.Client(api_key=api_key) if api_key else genai.Client()

            # Only pass supported args
            response = client.models.generate_content(model=model, contents=prompt)

            if hasattr(response, "text") and isinstance(response.text, str):
                result_text = response.text
            else:
                result_text = str(response)

        # Cache handling
        try:
            cache_key_src = json.dumps({"prompt": prompt, "model": model, "kwargs": kwargs}, sort_keys=True)
            cache_key = hashlib.sha256(cache_key_src.encode("utf-8")).hexdigest()
            if _CACHE_PATH.exists():
                try:
                    with open(_CACHE_PATH, "r", encoding="utf-8") as f:
                        _cache = json.load(f)
                except Exception:
                    _cache = {}
            else:
                _cache = {}
            if cache_key in _cache:
                return _cache[cache_key]
        except Exception:
            _cache = {}

        try:
            _cache[cache_key] = result_text
            with open(_CACHE_PATH, "w", encoding="utf-8") as f:
                json.dump(_cache, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

        return result_text

    except Exception as e:
        error_msg = f"ERROR calling Google GenAI: {str(e)}"
        globals()["last_error"] = error_msg
        return error_msg