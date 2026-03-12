# Task 1 Report — AI-Based Automated News Video Generation

## Objective
Build an AI-based application that automatically generates a 30–60 second news video by scraping trending news articles and converting them into a visual video with scene images and text overlays.

---

## Pipeline Overview

```
Trending News (RSS)  →  AI Script Generation  →  Scene Image Generation  →  Video Compilation
```

---

## Step-by-Step Implementation

### Step 1 — Fetch Trending News
- Source: **Google News RSS Feed** (`https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en`)
- Library: `feedparser` to parse the RSS feed
- Library: `BeautifulSoup` to strip HTML tags from the article summary
- Output: Clean news `title` and `summary` text

### Step 2 — Generate Video Script (Hybrid AI)
- **Primary**: Google Gemini (`gemini-2.0-flash`) generates a 6-scene script
  - Prompt instructs the model to write exactly 6 plain-text sentences (one per scene)
  - Output is cleaned and split into a list of scene lines
- **Fallback**: Rule-based script generator using keyword matching
  - Detects keywords like `attack`, `fire`, `government`, `police`, etc.
  - Generates contextually appropriate sentences for each scene
  - Ensures the pipeline always produces output even when the API is unavailable

### Step 3 — Generate Scene Images (Hybrid)
- For each scene:
  1. **Scene Type Detection** — classifies the scene into: `breaking_news`, `police`, `emergency`, `leaders`, or `general`
  2. **Image Prompt Generation** — builds a descriptive prompt based on scene type + scene text
  3. **Primary**: Gemini image model (`gemini-2.5-flash-image`) generates a realistic news-style image
  4. **Fallback**: PIL (Pillow) renders a local image with:
     - Dark background (1280×720)
     - Scene text on the left side
     - News anchor image (`assets/lady.png`) on the right side

### Step 4 — Compile Video
- Library: `MoviePy`
- Each scene image is displayed for **6 seconds**
- 6 scenes × 6 seconds = **36-second video** (within the 30–60s requirement)
- Video exported as MP4 (H.264 codec, 24fps, `yuv420p`)
- Output saved with timestamp: `outputs/video/news_video_YYYYMMDD_HHMMSS.mp4`

---

## Tech Stack

| Library | Purpose |
|---|---|
| `feedparser` | Parse Google News RSS feed |
| `beautifulsoup4` | Clean HTML from news summaries |
| `google-generativeai` | Gemini API for script + image generation |
| `Pillow` | Local scene image generation with text overlay |
| `MoviePy` | Stitch scene images into final MP4 video |

---

## Key Design Decisions

| Decision | Reason |
|---|---|
| Hybrid script pipeline (LLM + rule-based) | Resilient — works even when API quota is exhausted |
| Hybrid image pipeline (Gemini + PIL) | Always produces a video regardless of API availability |
| Scene-type detection | Generates contextually relevant image prompts per scene |
| Timestamped output filenames | Prevents overwriting previous runs |
| Google News RSS | No scraping rate limits, clean and legal data source |

---

## Project Structure

```
Task 1/
    code/
        main.py          ← Full pipeline (fetch → script → images → video)
        requirements.txt ← Python dependencies
    outputs/
        video/           ← Generated MP4 videos
        images/          ← Generated scene images
        temp/            ← Temporary frames used during compilation
    assets/
        lady.png         ← News anchor image overlay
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

- **Video**: `outputs/video/news_video_YYYYMMDD_HHMMSS.mp4`
- **Duration**: ~36 seconds (6 scenes × 6s each)
- **Resolution**: 1280 × 720 (HD)
- **Format**: MP4, H.264, 24fps, no audio

---

## Sample Run Output

```
Fetching trending news...
News Title: Dubai Creek Harbour strike: Drone hits luxury residential building...
Generating video script (Hybrid: Gemini + Rule-based)...
Scene 1: Breaking news update: ...
Scene 2: The incident involved a violent attack causing panic in the area.
...
Generating images (Hybrid: Local + Optional API)...
[Scene 1] Type: general
[Scene 2] Type: breaking_news
...
Generating video (final stable version)...
MoviePy - Done!
Video saved at: outputs/video/news_video_20260312_150512.mp4
```

---

## Limitations & Future Improvements

| Limitation | Improvement |
|---|---|
| Free tier API quota limits Gemini usage | Use paid tier or rotate API keys |
| No audio/voiceover | Add TTS (e.g., gTTS or ElevenLabs) for narration |
| Static 6-scene structure | Make scene count dynamic based on article length |
| No transitions between scenes | Add fade/slide transitions in MoviePy |
