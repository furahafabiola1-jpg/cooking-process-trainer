import os
from genai_client import generate_text

# Test the genai client
try:
    # Test with a simple prompt
    result = generate_text("Say hello", model="gemini-2.5-flash")
    print("GenAI Client Test Result:", result)
except Exception as e:
    print(f"Error testing genai client: {e}")
    import traceback
    traceback.print_exc()