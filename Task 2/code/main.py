from scraper import fetch_trending_product
from seo_keywords import generate_seo_keywords
from blog_generator import generate_blog
import os
from datetime import datetime

def save_blog_md(title, content, keywords):
    os.makedirs("../outputs", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"../outputs/blog_post_{timestamp}.md"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# {title}\n\n")
        f.write(content)
        f.write("\n\n---\n")
        f.write("SEO Keywords: " + ", ".join(keywords))

    return filename


if __name__ == "__main__":
    product = fetch_trending_product()
    keywords = generate_seo_keywords(product["name"])
    blog = generate_blog(product, keywords)

    filename = save_blog_md(product["name"], blog, keywords)
    print(f"Blog generated: {filename}")
