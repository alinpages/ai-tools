#!/usr/bin/env python3
"""
Cold Outreach Generator — AI-powered personalized cold emails.
Uses OpenRouter API for generating personalized messages.

Usage:
    python3 outreach.py --company "Acme Inc" --website "acme.com" --role "CTO" --service "AI automation"
    python3 outreach.py --bulk companies.csv
"""

import argparse
import json
import os
import sys
import csv
import time
from urllib.request import Request, urlopen
from urllib.error import URLError

OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

SYSTEM_PROMPT = """You are an expert cold outreach copywriter. Generate personalized cold emails that:
1. Are SHORT (under 150 words)
2. Reference something SPECIFIC about the company
3. Lead with VALUE, not features
4. Have a clear, low-commitment CTA
5. Sound human, not salesy
6. No buzzwords like "synergy", "leverage", "game-changer"

Output format:
---
Subject: [compelling subject line, under 10 words]

[email body]
---

Rules:
- Personalize based on company website/industry
- Reference a specific pain point for their industry
- Offer a concrete outcome (not "save time" but "cut response time by 60%")
- CTA: ask for 15 min call or offer free audit/analysis
- Sign as a generic name, no company name in signature"""


def research_company(website: str) -> str:
    """Fetch basic info about company from website."""
    try:
        url = website if website.startswith("http") else f"https://{website}"
        req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
        resp = urlopen(req, timeout=10)
        html = resp.read().decode("utf-8", errors="ignore")
        # Extract text (crude but works)
        import re
        text = re.sub(r'<[^>]+>', ' ', html)
        text = re.sub(r'\s+', ' ', text).strip()
        return text[:2000]  # First 2000 chars
    except Exception as e:
        return f"Could not fetch website: {e}"


def generate_email(company: str, website: str, role: str, service: str, 
                   website_content: str = "") -> str:
    """Generate personalized cold email using AI."""
    
    user_prompt = f"""Generate a cold email for:
- Company: {company}
- Website: {website}
- Target role: {role}
- What we offer: {service}
- Website content preview: {website_content[:500] if website_content else "N/A"}

Generate the email now."""

    payload = json.dumps({
        "model": "openai/gpt-4o-mini",
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 500
    }).encode("utf-8")

    req = Request(OPENROUTER_URL, data=payload, headers={
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    })

    try:
        resp = urlopen(req, timeout=30)
        data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Error generating email: {e}"


def process_single(company: str, website: str, role: str, service: str):
    """Process single company."""
    print(f"\n🔍 Researching {company} ({website})...")
    website_content = research_company(website)
    print(f"📝 Generating email for {role}...")
    email = generate_email(company, website, role, service, website_content)
    print(f"\n{'='*60}")
    print(email)
    print(f"{'='*60}\n")
    return email


def process_bulk(csv_file: str, service: str):
    """Process companies from CSV. Format: company,website,role"""
    results = []
    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            company = row.get('company', '')
            website = row.get('website', '')
            role = row.get('role', 'CEO')
            
            email = process_single(company, website, role, service)
            results.append({
                'company': company,
                'email': email
            })
            time.sleep(2)  # Rate limiting
    
    # Save results
    output_file = f"outreach_results_{int(time.time())}.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\n✅ Results saved to {output_file}")


def main():
    parser = argparse.ArgumentParser(description="AI Cold Outreach Generator")
    parser.add_argument("--company", help="Company name")
    parser.add_argument("--website", help="Company website")
    parser.add_argument("--role", default="CEO", help="Target role")
    parser.add_argument("--service", required=True, help="What you offer")
    parser.add_argument("--bulk", help="CSV file for bulk processing")
    
    args = parser.parse_args()
    
    if not OPENROUTER_API_KEY:
        print("❌ Set OPENROUTER_API_KEY environment variable")
        sys.exit(1)
    
    if args.bulk:
        process_bulk(args.bulk, args.service)
    elif args.company and args.website:
        process_single(args.company, args.website, args.role, args.service)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
