import google.generativeai as genai

def analyze_requirement(requirement: str) -> str:
    """
    Uses Gemini to analyze and rewrite the business requirement
    as a structured technical summary.
    """
    try:
        model = genai.GenerativeModel("gemini-2.0-flash")
        prompt = f"""Analyze the following business requirement and rewrite it as a clear,
structured technical summary suitable for architecture design.

Requirement:
{requirement}

Output only the structured summary, no extra commentary."""
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"⚠️ Analyzer fallback used. Reason: {e}")
        return requirement.strip()
