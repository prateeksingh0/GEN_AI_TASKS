import google.generativeai as genai

def generate_apis(modules: list) -> list:
    try:
        model = genai.GenerativeModel("gemini-2.0-flash")

        prompt = f"""
Generate REST API endpoints.

Modules:
{', '.join(modules)}

Rules:
- Format: METHOD /endpoint
- One API per line
"""

        response = model.generate_content(prompt)

        apis = [
            line.strip()
            for line in response.text.split("\n")
            if line.strip()
        ]

        return apis

    except Exception as e:
        print(f"⚠️ API generator fallback used. Reason: {e}")
        return [
            "POST /users/register",
            "POST /users/login",
            "GET /products",
            "GET /products/{id}",
            "POST /orders",
            "GET /orders/{id}",
            "POST /payments",
            "GET /notifications",
        ]
