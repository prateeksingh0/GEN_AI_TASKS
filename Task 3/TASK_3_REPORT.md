# Task 3 Report — AI-Based High-Level to Low-Level Architecture Generator

## Objective
Build an AI-based tool that takes a high-level business requirement and automatically generates a full low-level technical specification — including system modules, database schema, REST API endpoints, and pseudocode.

---

## Pipeline Overview

```
Business Requirement  →  Analyze  →  Modules  →  Schema  →  APIs  →  Pseudocode  →  Save as .md
```

---

## Step-by-Step Implementation

### Step 1 — Analyze Business Requirement
- Input: Hardcoded plain-text business requirement (food delivery app)
- **Primary**: Google Gemini (`gemini-2.0-flash`) rewrites it as a structured technical summary
- **Fallback**: Raw requirement string passed as-is to all downstream steps
- Output: Cleaned, structured requirement text

### Step 2 — Generate System Modules
- **Primary**: Google Gemini (`gemini-2.0-flash`) identifies all logical system modules from the requirement
  - Prompt asks for one module name per line
  - Output is parsed into a clean Python list
- **Fallback**: Default generic modules — User Management, Product/Service, Order Management, Payment, Notification, Admin
- Output: List of module name strings

### Step 3 — Generate Database Schema
- **Primary**: Google Gemini (`gemini-2.0-flash`) designs a relational database schema
  - Each table is returned as `table_name(field1, field2, ...)` on one line
  - One table generated per module
- **Fallback**: Pre-defined schema with 6 standard tables (users, products, orders, order_items, payments, notifications)
- Output: List of schema definition strings

### Step 4 — Generate REST API Endpoints
- **Primary**: Google Gemini (`gemini-2.0-flash`) generates REST API endpoints per module
  - Format: `METHOD /endpoint — description` (one per line)
- **Fallback**: 8 common CRUD endpoints (POST /users/register, GET /products, POST /orders, etc.)
- Output: List of endpoint definition strings

### Step 5 — Generate Pseudocode
- **Primary**: Google Gemini (`gemini-2.0-flash`) writes high-level application pseudocode
  - Uses IF, ELSE, LOOP constructs covering the main user flow
- **Fallback**: Template pseudocode covering login → browse → add to cart → place order → payment → delivery → notification
- Output: Single multi-line pseudocode string

### Step 6 — Save Output
- All sections compiled into a single Markdown file
- Saved as `technical_spec_YYYYMMDD_HHMMSS.md` — timestamped to prevent overwriting
- Sections: Business Requirement, System Modules, Database Schema, API Endpoints, Pseudocode

---

## Tech Stack

| Library | Purpose |
|---|---|
| `google-generativeai` | Gemini API for all 5 generation steps |

---

## Key Design Decisions

| Decision | Reason |
|---|---|
| Fallback on every generator | Pipeline always completes even when API quota is exhausted |
| One file per pipeline step | Each generator can be improved or swapped independently |
| Timestamped output filenames | Prevents overwriting previous specification runs |
| Single Gemini model across all steps | Consistent language and output style throughout |

---

## Project Structure

```
Task 3/
    code/
        main.py              ← Entry point — orchestrates the full pipeline
        analyzer.py          ← Step 1: Analyzes and restructures the requirement
        module_generator.py  ← Step 2: Generates system modules
        schema_generator.py  ← Step 3: Generates database schema
        api_generator.py     ← Step 4: Generates REST API endpoints
        pseudocode_gen.py    ← Step 5: Generates pseudocode
        requirements.txt     ← Python dependencies
    outputs/
        technical_spec_YYYYMMDD_HHMMSS.md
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

- **File**: `outputs/technical_spec_YYYYMMDD_HHMMSS.md`
- **Sections**: Business Requirement, System Modules, Database Schema, API Endpoints, Pseudocode
- **Format**: Markdown with bullet lists and fenced code block for pseudocode

---

## Sample Run Output

```
Analyzing requirement...
Generating modules...
Generating schema...
Generating APIs...
Generating pseudocode...
✅ Technical specification generated: ../outputs/technical_spec_20260312_160512.md
```

---

## Limitations & Future Improvements

| Limitation | Future Improvement |
|---|---|
| Business requirement is hardcoded in main.py | Accept requirement via CLI argument or web UI |
| Free tier API quota limits Gemini | Use paid tier or rotate multiple API keys |
| No validation of generated schema or APIs | Add post-processing to validate and format output |
| Single requirement per run | Batch mode — process multiple requirements at once |
