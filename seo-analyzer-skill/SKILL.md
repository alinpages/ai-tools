---
name: seo-analyzer
description: Analyze any website's SEO performance and generate actionable optimization report. Checks meta tags, headings, content structure, keywords, mobile readiness, page speed signals, and provides improvement recommendations. Use when user asks to check SEO, analyze a website, or optimize for search engines.
---

# SEO Analyzer Skill

Analyze and optimize websites for search engines.

## Usage

User says: "check SEO for [url]" or "analyze [website]" or "how to rank for [keyword]"

## Workflow

### Step 1: Fetch the page
```
web_fetch [url] (extractMode: "markdown")
```

### Step 2: Analyze structure
Check for:
- **Title tag** — present, length (50-60 chars optimal), contains keyword
- **Meta description** — present, length (150-160 chars), compelling
- **H1 tag** — exactly one, contains primary keyword
- **H2/H3 hierarchy** — logical structure, keyword variations
- **Content length** — minimum 300 words, ideal 1500+
- **Internal links** — present, descriptive anchors
- **Images** — alt tags present, descriptive
- **URL structure** — clean, keyword-rich, no params

### Step 3: Content quality signals
- Keyword density (1-2% for primary keyword)
- Semantic keywords present (LSI)
- Readability (short paragraphs, lists, headers every 200-300 words)
- Freshness signals (dates, "2026", recent references)
- E-E-A-T signals (author info, sources cited, expertise shown)

### Step 4: Technical signals (from fetch response)
- Response time
- Content-Type headers
- Canonical URL
- robots.txt presence

### Step 5: Competitor comparison
```
web_search: "top results for [primary keyword]"
```
Compare top 3 results:
- Content length
- Topic coverage
- What they do better
- Gaps you can fill

### Step 6: GEO signals (Generative Engine Optimization)
Check if content is optimized for AI citation:
- Structured data (Schema.org)
- Factual claims with sources
- FAQ sections
- Clear definitions
- Statistics and numbers
- Comparison tables

### Step 7: Output
```
# 📊 SEO Report: [URL]
**Date:** [today]
**Overall Score:** X/100

## Critical Issues 🔴
- [issue 1]
- [issue 2]

## Warnings 🟡
- [warning 1]
- [warning 2]

## Good ✅
- [what's already good]

## Quick Wins (implement today)
1. [action — expected impact]
2. [action — expected impact]

## Content Strategy
- Primary keyword: [keyword]
- Secondary keywords: [list]
- Content gaps to fill: [list]
- Recommended word count: X

## GEO Optimization
- [ ] Schema markup
- [ ] FAQ section
- [ ] Statistics with sources
- [ ] Comparison tables
- Score: X/10

## Competitor Analysis
| Metric | You | Competitor 1 | Competitor 2 |
|--------|-----|-------------|-------------|
| Word count | | | |
| Keywords | | | |
| Backlinks (est.) | | | |

## Priority Action Plan
1. 🔴 [most impactful fix]
2. 🟡 [second priority]
3. 🟢 [nice to have]
```

## GEO-specific advice
GEO (Generative Engine Optimization) is the new SEO. AI assistants like ChatGPT, Perplexity, and Claude cite sources. To get cited:
- Write definitive, factual content
- Include original data/research
- Use clear, quotable definitions
- Add structured data markup
- Allow AI crawlers in robots.txt
- Be the most comprehensive resource on the topic
