# DMARC, SPF & BIMI Adoption Benchmark (20 Major SaaS & Dev Domains)

[![DMARCPulse Badge](https://getdmarcpulse.com/badge/getdmarcpulse.com.svg)](https://getdmarcpulse.com/badges) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25587691.svg)](https://doi.org/10.5281/zenodo.25587691)

Open-data (CC BY 4.0) passive DNS snapshot run on **2026-12-24 UTC** across **20/20** major SaaS & developer domains using the public [DMARCPulse API](https://getdmarcpulse.com/openapi.json).

- **Enforced (`p=reject`):** 15/20 | **Quarantine (`p=quarantine`):** 5/20 | **Monitor-only (`p=none`):** 0/20
- **Top score:** `cloudflare.com` (100/A) | **Lowest score:** `notion.so` (78/C)

## Live Snapshot Table (2026-12-24 UTC)

| Domain | Score | Grade | DMARC Policy | SPF Lookups | BIMI | Live Badge |
|---|---:|---|---|---:|---|---|
| `cloudflare.com` | 100 | A | `reject` | 7 | Yes | [![cloudflare.com](https://getdmarcpulse.com/badge/cloudflare.com.svg)](https://getdmarcpulse.com/badges) |
| `openai.com` | 100 | A | `reject` | 7 | Yes | [![openai.com](https://getdmarcpulse.com/badge/openai.com.svg)](https://getdmarcpulse.com/badges) |
| `atlassian.com` | 97 | A | `reject` | 6 | Yes | [![atlassian.com](https://getdmarcpulse.com/badge/atlassian.com.svg)](https://getdmarcpulse.com/badges) |
| `fastly.com` | 97 | A | `reject` | 3 | No | [![fastly.com](https://getdmarcpulse.com/badge/fastly.com.svg)](https://getdmarcpulse.com/badges) |
| `linear.app` | 97 | A | `reject` | 4 | Yes | [![linear.app](https://getdmarcpulse.com/badge/linear.app.svg)](https://getdmarcpulse.com/badges) |
| `resend.com` | 97 | A | `reject` | 1 | Yes | [![resend.com](https://getdmarcpulse.com/badge/resend.com.svg)](https://getdmarcpulse.com/badges) |
| `sentry.io` | 97 | A | `reject` | 5 | No | [![sentry.io](https://getdmarcpulse.com/badge/sentry.io.svg)](https://getdmarcpulse.com/badges) |
| `shopify.com` | 97 | A | `reject` | 4 | Yes | [![shopify.com](https://getdmarcpulse.com/badge/shopify.com.svg)](https://getdmarcpulse.com/badges) |
| `anthropic.com` | 94 | A | `reject` | 1 | No | [![anthropic.com](https://getdmarcpulse.com/badge/anthropic.com.svg)](https://getdmarcpulse.com/badges) |
| `datadoghq.com` | 94 | A | `reject` | 9 | No | [![datadoghq.com](https://getdmarcpulse.com/badge/datadoghq.com.svg)](https://getdmarcpulse.com/badges) |
| `stripe.com` | 94 | A | `reject` | 7 | No | [![stripe.com](https://getdmarcpulse.com/badge/stripe.com.svg)](https://getdmarcpulse.com/badges) |
| `supabase.com` | 94 | A | `reject` | 2 | No | [![supabase.com](https://getdmarcpulse.com/badge/supabase.com.svg)](https://getdmarcpulse.com/badges) |
| `vercel.com` | 91 | A | `quarantine` | 10 | Yes | [![vercel.com](https://getdmarcpulse.com/badge/vercel.com.svg)](https://getdmarcpulse.com/badges) |
| `slack.com` | 89 | B | `reject` | 3 | No | [![slack.com](https://getdmarcpulse.com/badge/slack.com.svg)](https://getdmarcpulse.com/badges) |
| `github.com` | 88 | B | `quarantine` | 10 | No | [![github.com](https://getdmarcpulse.com/badge/github.com.svg)](https://getdmarcpulse.com/badges) |
| `okta.com` | 88 | B | `reject` | 1 | Yes | [![okta.com](https://getdmarcpulse.com/badge/okta.com.svg)](https://getdmarcpulse.com/badges) |
| `figma.com` | 86 | B | `quarantine` | 4 | Yes | [![figma.com](https://getdmarcpulse.com/badge/figma.com.svg)](https://getdmarcpulse.com/badges) |
| `twilio.com` | 85 | B | `reject` | 2 | Yes | [![twilio.com](https://getdmarcpulse.com/badge/twilio.com.svg)](https://getdmarcpulse.com/badges) |
| `postman.com` | 79 | C | `quarantine` | 1 | Yes | [![postman.com](https://getdmarcpulse.com/badge/postman.com.svg)](https://getdmarcpulse.com/badges) |
| `notion.so` | 78 | C | `quarantine` | 0 | Yes | [![notion.so](https://getdmarcpulse.com/badge/notion.so.svg)](https://getdmarcpulse.com/badges) |

## Run It Yourself (Free, No API Key)

- **Web:** [getdmarcpulse.com](https://getdmarcpulse.com) | **OpenAPI:** [getdmarcpulse.com/openapi.json](https://getdmarcpulse.com/openapi.json)
- **CLI (npm):** `npx -y dmarcpulse-cli example.com`
- **Homebrew:** `brew install karimdjermoun-svg/tap/dmarcpulse` ([homebrew-tap](https://github.com/karimdjermoun-svg/homebrew-tap))
- **GitHub Action:** [DMARCPulse DNS & DMARC Check](https://github.com/marketplace/actions/dmarcpulse-dns-dmarc-check)
- **Full Suite:** [SlateRule](https://slaterule.com) | [BreachRate](https://breachrate.com)

## License & Disclaimer

Dataset licensed under **CC BY 4.0** (attribution: DMARCPulse). Passive public DNS observations only — not legal advice or an official security audit.
