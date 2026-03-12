import google.generativeai as genai

def generate_pseudocode(requirement: str) -> str:
    try:
        model = genai.GenerativeModel("gemini-2.0-flash")

        prompt = f"""
Write high-level pseudocode for this system.

Requirement:
{requirement}

Rules:
- Use IF, ELSE, LOOP
- Plain text
"""

        response = model.generate_content(prompt)
        return response.text.strip()

    except Exception as e:
        print(f"⚠️ Pseudocode generator fallback used. Reason: {e}")
        return (
            "START\n"
            "  user = GET user input\n"
            "  IF user is authenticated THEN\n"
            "    LOOP through available items\n"
            "      Display item details\n"
            "    END LOOP\n"
            "    order = CREATE new order with selected items\n"
            "    payment = PROCESS payment for order\n"
            "    IF payment successful THEN\n"
            "      CONFIRM order and send notification\n"
            "    ELSE\n"
            "      CANCEL order and notify user\n"
            "    END IF\n"
            "  ELSE\n"
            "    REDIRECT user to login\n"
            "  END IF\n"
            "END"
        )
