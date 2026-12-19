# 33RD PRIVATE — Private AI Session
v1 · 2026-12-13

| Item | Value |
|---|---|
| Price | $3,000 per session |
| Length | 90 minutes, online |
| Days | Saturday and Sunday |
| Languages | English, Japanese |
| Delivered by | Musashi Ide, personally, from preparation to follow-up |

## Flow
Private page → request (short form) → personal review by Musashi → private booking link (Calendly, unlisted event)
→ payment (Stripe Payment Link or Calendly's Stripe integration) → confirmation → session → written follow-up.

## Implementation (not live; needs approval)
- Request: an external form (Tally/Typeform/Google Form) or a dedicated email address. The preview uses
  `mailto:private@33rd.example` as a placeholder.
- Booking: Calendly event set to secret, 90 min, weekends, buffer 60 min, max one per day.
- Payment: collected before the session. Use Stripe **test mode** until the founder approves live payments.
- Terms to decide before launch: cancellation and rescheduling, recording policy, confidentiality, refunds,
  what is delivered in the follow-up, and the line between a session and ongoing consulting.

## Trust without invention
No testimonials until real clients agree in writing. Trust comes from: the depth of the Intelligence Brief,
a published sample of a follow-up document (anonymised template), the founder's real background on About,
and plain terms.

## Capacity and economics (internal)
Two sessions per weekend maximum. Each session ≈ 90 min + 2 h preparation + 1 h follow-up ≈ 4.5 h →
≈ $667 per hour before Stripe fees (≈ 2.9% + $0.30, to verify). PH1 target of 3 clients = $9,000.
