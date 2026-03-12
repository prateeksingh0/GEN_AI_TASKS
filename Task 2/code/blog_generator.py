import google.generativeai as genai

genai.configure(api_key="YOUR_GEMINI_API_KEY")  # Replace with your Gemini API key

def generate_blog(product, keywords):
    """
    Generates SEO blog content
    """
    try:
        model = genai.GenerativeModel("gemini-2.0-flash")

        prompt = f"""
Write a 150-200 word SEO blog post.

Product Name: {product['name']}
Category: {product['category']}
Keywords: {", ".join(keywords)}

Rules:
- Natural tone
- No keyword stuffing
- Promotional but informative
"""

        response = model.generate_content(prompt)
        return response.text.strip()

    except Exception as e:
        print(f"⚠️ Gemini failed, using fallback blog. Reason: {e}")
        kw_str = ", ".join(keywords)
        return (
            f"Looking for the best {product['name']}? You've come to the right place.\n\n"
            f"The {product['name']} is one of the most popular products in the {product['category']} category. "
            f"{product['description'][:200]}...\n\n"
            f"Whether you're searching for {keywords[0] if keywords else product['name']} or comparing options, "
            f"this product delivers outstanding value. Don't miss out — shop now and experience the difference.\n\n"
            f"Key highlights: {kw_str}."
        )
