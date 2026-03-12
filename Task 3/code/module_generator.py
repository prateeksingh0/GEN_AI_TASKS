import google.generativeai as genai

def generate_modules(requirement: str) -> list:
    try:
        model = genai.GenerativeModel("gemini-2.0-flash")

        prompt = f"""
You are a software architect.

From the following business requirement,
list system modules.

Rules:
- Output only module names
- One module per line
- No numbering

Requirement:
{requirement}
"""

        response = model.generate_content(prompt)

        modules = [
            line.strip()
            for line in response.text.split("\n")
            if line.strip()
        ]

        return modules

    except Exception as e:
        print(f"⚠️ Module generator fallback used. Reason: {e}")
        return [
            "User Management Module",
            "Product/Service Module",
            "Order Management Module",
            "Payment Module",
            "Notification Module",
            "Admin Module",
        ]
