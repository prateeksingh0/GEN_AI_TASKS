# Task 2 Report — SEO Blog Post Creation Tool

## Objective
Build an AI-based tool that scrapes trending products and automatically generates a 150–200 word SEO-optimized blog post with relevant keywords.

---

## Pipeline Overview

```
Fetch Product (FakeStoreAPI)  →  Generate SEO Keywords (Gemini)  →  Generate Blog Post (Gemini)  →  Save as .md
```

---

## Step-by-Step Implementation

### Step 1 — Fetch Trending Product
- Source: **FakeStore API** (`https://fakestoreapi.com/products`) — scraping-safe public e-commerce API
- Library: `requests` to call the API
- A random product is selected from the catalog
- Output: product `name`, `category`, and `description`

### Step 2 — Generate SEO Keywords (Hybrid AI)
- **Primary**: Google Gemini (`gemini-2.0-flash`) generates 4 high buying-intent SEO keywords
  - Prompt asks for short, comma-separated keywords with high commercial value
- **Fallback**: Rule-based generator
  - Produces keywords like `best <product>`, `buy <product>`, `top <product>`
  - Ensures pipeline always continues even when API is unavailable

### Step 3 — Generate Blog Post (Hybrid AI)
- **Primary**: Google Gemini (`gemini-2.0-flash`) writes a 150–200 word SEO blog post
  - Prompt enforces natural tone, no keyword stuffing, promotional but informative
  - Keywords are naturally incorporated into the content
- **Fallback**: Template-based blog generated from product name, category, and description
  - Ensures a blog post is always saved even when the API quota is exhausted

### Step 4 — Save Output
- Output directory: `../outputs/` (created automatically if missing)
- Saved as `blog_post_YYYYMMDD_HHMMSS.md` with timestamp to prevent overwriting
- File includes: blog title, full content, and SEO keywords at the bottom

---

## Tech Stack

| Library | Purpose |
|---|---|
| `requests` | Fetch product data from FakeStore API |
| `google-generativeai` | Gemini API for SEO keyword + blog generation |

---

## Key Design Decisions

| Decision | Reason |
|---|---|
| FakeStore API instead of Amazon/eBay | No rate limits, no scraping restrictions |
| Gemini for both keywords and blog | Single API handles the full content pipeline |
| Fallback on keyword + blog steps | Pipeline always completes even if quota is hit |
| Timestamped output filenames | Prevents overwriting previous blog posts |
| Modular file structure | Each concern in its own file for clarity |

---

## Project Structure

```
Task 2/
    code/
        main.py            ← Entry point — orchestrates the pipeline
        scraper.py         ← Fetches product from FakeStore API
        seo_keywords.py    ← Generates SEO keywords via Gemini
        blog_generator.py  ← Generates blog post via Gemini
        requirements.txt   ← Python dependencies
    outputs/
        blog_post_YYYYMMDD_HHMMSS.md  ← Generated blog posts
```

---

## How to Run

```bash
# Install dependencies
pip install -r requirements.txt

# Run the pipeline
cd code
python main.py
```

---

## Output

- **File**: `outputs/blog_post_YYYYMMDD_HHMMSS.md`
- **Word count**: 150–200 words
- **Format**: Markdown with title, body, and SEO keywords section

---

## Sample Run Output

```
Fetching trending product...
Product: Mens Casual Premium Slim Fit T-Shirts
Generating SEO keywords...
Keywords: ['slim fit t-shirt', 'buy mens t-shirt', 'casual t-shirt deals', 'premium slim fit']
Generating blog post...
Blog generated: ../outputs/blog_post_20260312_153012.md
```

---

## Limitations & Future Improvements

| Limitation | Future Improvement |
|---|---|
| FakeStore API has limited product variety | Integrate real Amazon/eBay API with auth |
| No actual publishing to Medium/WordPress | Add Medium API or WordPress REST API integration |
| Free tier quota limits Gemini usage | Use paid tier or rotate API keys |
| Single blog per run | Batch mode — generate blogs for multiple products at once |
