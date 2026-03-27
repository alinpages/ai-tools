---
name: deep-research
description: Deep research on any topic using 10+ sources. Searches web, Hacker News, GitHub, Reddit, Product Hunt. Produces structured report with market analysis, competitors, and opportunities. Use when user asks to research a topic, analyze a market, find competitors, or explore a niche.
---

# Deep Research Skill

Perform deep research on any topic using multiple sources.

## Usage

User says: "research [topic]" or "analyze [market/niche]" or "find competitors for [product]"

## Workflow

### Step 1: Understand the request
Extract: topic, depth (quick/deep), focus (market/tech/competitors/all)

### Step 2: Multi-source search (use web_search + web_fetch)
Run these searches in parallel where possible:

1. **web_search**: `"[topic] market analysis 2026"` (count: 5)
2. **web_search**: `"[topic] competitors landscape"` (count: 5)
3. **web_search**: `"[topic] revenue pricing model"` (count: 5)
4. **web_fetch**: `https://hn.algolia.com/api/v1/search?query=[topic]&tags=story` (JSON → top 5 stories)
5. **web_search**: `"site:reddit.com [topic]"` (count: 5)
6. **web_search**: `"[topic] open source alternative github"` (count: 5)
7. **web_search**: `"[topic] startup funding revenue 2025 2026"` (count: 5)

### Step 3: Analyze and structure
For each finding, extract:
- **Name/Title**
- **What it does** (1 sentence)
- **Revenue/Pricing** (if available)
- **Strengths** (what they do well)
- **Weaknesses** (gaps = your opportunity)
- **Source URL**

### Step 4: Market sizing
Estimate:
- **TAM** (Total Addressable Market)
- **SAM** (Serviceable Addressable Market)
- **Entry price point** (what to charge initially)
- **Growth potential** (monthly trajectory)

### Step 5: Opportunity matrix
Rate each opportunity:
| Factor | Score (1-10) |
|--------|-------------|
| Market demand | |
| Competition level (inverse) | |
| Speed to market | |
| Revenue potential | |
| Technical complexity (inverse) | |
| **TOTAL** | /50 |

### Step 6: Output format
```
# 🔍 Deep Research: [Topic]
**Date:** [today]
**Depth:** [quick/deep]

## Executive Summary
[2-3 sentences: what's the opportunity, how big, how fast]

## Market Overview
- TAM: $X
- Key players: [list]
- Trends: [list]

## Top Opportunities (ranked)
### 1. [Opportunity Name] — Score: X/50
- **What:** [description]
- **Revenue model:** [how to monetize]
- **Competition:** [who and how strong]
- **Differentiator:** [your edge]
- **First step:** [concrete action]

### 2. ...

## Competitive Landscape
| Player | Revenue | Strengths | Weaknesses |
|--------|---------|-----------|------------|

## Action Plan
- [ ] Immediate (today): [action]
- [ ] This week: [action]
- [ ] This month: [action]

## Sources
- [list of URLs]
```

## Tips
- Always check GitHub stars/activity as proxy for demand
- Look for "Show HN" and "Launching on Product Hunt" posts — they reveal real pain points
- Reddit discussions show actual user frustrations (gold for positioning)
- If a market has 3+ funded competitors but no good open-source option — that's a gap
- Price at 10-20% of the market leader initially

## Quick mode
If user says "quick research" — skip steps 4-5, just do 3 searches and summarize findings.
