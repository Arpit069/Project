# ============================================================
# services/claude_service.py
# Calls the Anthropic Claude API and parses the JSON response
# Model: claude-haiku-4-5 (fast + cost effective per the doc)
# ============================================================

import os
import json
import anthropic

# Load your Anthropic API key from environment variables
# Set this in your .env file as: ANTHROPIC_API_KEY=sk-ant-...
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

# Create the Anthropic client (SDK handles auth automatically)
client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)


def call_claude_ai(prompt: str) -> dict:
    """
    Send the prompt to Claude AI and return a parsed Python dict.

    Returns:
        dict with keys: schedule, mealPlan, workoutPlan, notifications, healthScore
        OR dict with key: error (if something went wrong)
    """
    try:
        # --- Call the Anthropic Messages API ---
        response = client.messages.create(
            model="claude-haiku-4-5",          # Fast + cheap model as per project doc
            max_tokens=2000,                    # Enough for full plan
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        # --- Extract the raw text response ---
        raw_text = response.content[0].text.strip()

        # --- Strip markdown code fences if present (```json ... ```) ---
        if raw_text.startswith("```"):
            lines = raw_text.split("\n")
            # Remove first line (```json) and last line (```)
            raw_text = "\n".join(lines[1:-1]).strip()

        # --- Parse the JSON string into a Python dict ---
        result = json.loads(raw_text)
        return result

    except json.JSONDecodeError as e:
        # Claude returned something that isn't valid JSON
        print(f"❌ JSON parse error: {e}")
        print(f"   Raw response was: {raw_text[:300]}")
        return {"error": "Claude returned invalid JSON", "raw": raw_text[:500]}

    except anthropic.APIError as e:
        # Anthropic API call failed
        print(f"❌ Anthropic API error: {e}")
        return {"error": f"Anthropic API error: {str(e)}"}

    except Exception as e:
        # Any other unexpected error
        print(f"❌ Unexpected error in claude_service: {e}")
        return {"error": str(e)}
