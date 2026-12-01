---
name: hormozi-outbound-qa
description: Drafts and audits zero-fluff B2B cold emails with strict anti-spam, human-approval, and zero-fabrication guardrails.
---

# Hormozi-Style B2B Outbound & Anti-Spam QA Skill

## Hard Rules (Zero Exceptions)
1. **Zero Fabrication**: Never invent client counts, revenue numbers, case studies, or personal observations. Every factual claim must be backed by a verified source.
2. **Email 1 Hygiene**:
   - Plain English, casual founder-to-founder tone, under 90 words.
   - **Zero links/URLs** in Email 1 (no LinkedIn URL, no calendly links).
   - No hype words (`guaranteed`, `free`, `!!!`, `10x`).
   - Physical mailing address + explicit plain-text opt-out (`Not relevant? Just reply "stop" and I won't email you again.`).
3. **Human-in-the-Loop Gate**: Every draft starts as `pending_approval`. Never auto-send without explicit human sign-off and independent QA review.
4. **Deliverability Circuit Breaker**: Pause immediately on bounce rate > 2% or any spam complaint.
