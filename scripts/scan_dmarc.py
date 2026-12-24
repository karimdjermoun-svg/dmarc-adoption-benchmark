#!/usr/bin/env python3
import csv, json, urllib.request

DOMAINS = [
  "github.com",
  "stripe.com",
  "cloudflare.com",
  "vercel.com",
  "linear.app",
  "supabase.com",
  "notion.so",
  "figma.com",
  "slack.com",
  "shopify.com",
  "twilio.com",
  "datadoghq.com",
  "sentry.io",
  "postman.com",
  "resend.com",
  "openai.com",
  "anthropic.com",
  "atlassian.com",
  "okta.com",
  "fastly.com"
]

if __name__ == "__main__":
    for d in DOMAINS:
        with urllib.request.urlopen(f"https://getdmarcpulse.com/api/check?domain={d}", timeout=20) as r:
            data = json.loads(r.read().decode("utf-8"))
        print(d, data.get("score"), data.get("grade"))
