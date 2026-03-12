import google.generativeai as genai

def generate_schema(modules: list) -> list:
    try:
        model = genai.GenerativeModel("gemini-2.0-flash")

        prompt = f"""
Design a simple database schema.

Modules:
{', '.join(modules)}

Rules:
- Use table format
- table_name(field1, field2, field3)
- One table per line
"""

        response = model.generate_content(prompt)

        schema = [
            line.strip()
            for line in response.text.split("\n")
            if line.strip()
        ]

        return schema

    except Exception as e:
        print(f"⚠️ Schema generator fallback used. Reason: {e}")
        return [
            "users(id, name, email, password_hash, created_at)",
            "products(id, name, description, price, category, stock)",
            "orders(id, user_id, total_amount, status, created_at)",
            "order_items(id, order_id, product_id, quantity, unit_price)",
            "payments(id, order_id, amount, method, status, paid_at)",
            "notifications(id, user_id, message, is_read, created_at)",
        ]
