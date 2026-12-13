# Membership architecture — The 33RD Society
v2 · 2026-12-13 · Internal.

## 0. Founder decision, 2026-12-13 (supersedes §1 where they differ)
| Tier | Price | Capacity |
|---|---|---|
| Observer | Free | — |
| Access | US$9/month · US$99/year | — |
| Society | US$33/month · US$333/year | no seat limit |

- **Founding 33** is a historical distinction attached to the first 33 qualifying Society memberships. It is not a tier.
  Each founding number is permanent and unique, is never reissued, and survives cancellation and rejoining
  (within the privacy and retention policy). Active benefits require an active subscription.
- **Society benefits:** everything in Access, a monthly personal letter, a quarterly group studio session, early screenings,
  unreleased artwork, director's commentary, a vote on selected future experiments. No individual sessions,
  no unlimited personal access, no guaranteed personal correspondence.
- **Private Sessions:** US$3,000, 90 minutes, separate application and booking.
- **Launch sequence:** public editorial launch, then Observer registration, Access, Society, Founding 33 allocation,
  and finally retention and economic validation.
- No SaaS-style pricing tables, no urgency, no artificial scarcity.
- **Founding number mechanism:** Ghost has no member number field and themes cannot read member labels.
  Founding numbers are allocated in order of the first qualifying Society payment. They are recorded in a private
  registry (option A in §3: a manual sheet plus a Ghost member label `founding-NN`) until the webhook service (option B)
  is built and tested. The theme does not show the number yet.
- Implemented in theme v0.2 (`partials/society.hbs`, tiers read from Ghost) and `04_AUTOMATION/site/migration_map.json`.

## 1. Tiers
| Tier | Price | Status | Why |
|---|---|---|---|
| Public | Free | **Launch** | Newsletter sign-up, selected essays, public films |
| Member | $33/month · $330/year | **Launch when Stripe is connected** | The core of the business |
| Inner Circle | $99/month · $990/year | Later: after ≥ 100 Members and 3 months of on-time briefs | Monthly group session needs proven delivery capacity |
| Patron | $333/month (proposal) | Later, by invitation | Art editions require production capacity |
| Sovereign | $999/month (proposal) | **Recommend not to launch** (see §6) | |

Only benefits that already work are listed for sale. Launch list for Member (implemented in Ghost or in the theme):
weekly Intelligence Brief (once 8 issues are banked), exclusive essays, Studio Diary, Behind the Creation, AI research
archive, unreleased artwork, members-only comments, digital membership card (name only, no number yet).
**Not for sale yet:** membership number, Founding 33 artwork.

Annual price equals ten months. That is a standard annual price, not a discount campaign, and it never changes for promotion.

## 2. Sign-up and account flow (standard Ghost Portal)
Visitor → "Receive the free letters" (free) or "Become a member" (tier, monthly) → Portal sign-up → Stripe Checkout →
welcome email (Ghost) → member sees paid content and the membership card on the Society page.
Account management, cancellation and receipts happen in Portal and Stripe; nothing custom.

## 3. Membership numbers (design; not built)
Requirements: unique, sequential, assigned once at first paid signup, never reused, restored on rejoin, never public.
Ghost has no sequential member number and theme templates cannot read labels reliably.

| Option | How | Fits |
|---|---|---|
| A. Manual (Founding 33 phase) | On each new paid member, the founder adds label `no-000001` in Ghost Admin and emails the card image | First 33 members; ~2 minutes each |
| B. Webhook service | Ghost webhook `member.edited` (status → paid) → small serverless function (e.g. Cloudflare Worker + KV) assigns `max+1`, writes label via Admin API, renders card at a signed URL `/card/{member-uuid}/{signature}` | From member 34 onward |

Rules for B: the number is keyed to the member's Ghost ID and email hash; on cancellation it is retired (not reassigned);
on rejoin with the same email the original number returns. The card URL is unguessable and not indexed.
Data held by the service: member ID, email hash, number, timestamps. No names, no payment data.
Build B only after A has been used for the Founding 33 and the founder still wants numbers.

## 4. Founding 33
The first thirty-three paying members. Benefits: founding number (`No. 07 of 33`), founding status on the card,
an original commemorative artwork (digital, made once for all 33), optional recognition.
- Recognition is opt-in, by explicit reply to an email. Default is anonymous.
- "Thirty-three" is a real, fixed count, not a manufactured scarcity: it is the number of the first cohort, and
  membership remains open after it closes at the same price. Say exactly that on the page when it launches.
- Card designs: `membership_card_concept.html` / `.png`.

## 5. Privacy
- Member names and emails never appear on public pages. The theme shows `@member.name` only to that member.
- Exports of the member list (CSV) never enter git (`backups/.gitignore`).
- Recognition lists are published only with written opt-in, first name or chosen name only.

## 6. Positions I disagree with, and alternatives
1. **$33/month at launch.** Higher than many independent newsletters charge. It works only if the Intelligence
   Brief is practical enough that a professional would pay for it alone. Keep the price (it is part of the brand)
   but measure free-to-paid conversion; if it stays under 1% after 1,000 free subscribers, change the offer
   (content of the brief), not the price and not with discounts.
2. **"Weekly" is a promise.** One person producing films, essays and a weekly brief is the main operational risk.
   Bank eight briefs before the first paid signup; publish "weekly" only once that buffer exists.
3. **Sovereign ($999/month).** "Private group screenings" and "New York events" make the founder's time the product
   at a price that invites expectations of access. It also reads as grandiose next to a quiet brand. Alternative:
   no fifth tier; annual art editions sold as Objects; screenings as occasional events for all Inner Circle members.
4. **Inner Circle research-topic voting** creates a public obligation to follow votes. Alternative: "suggest topics",
   with the founder choosing.

## 7. Launch checklist
- [ ] Ghost plan supports paid memberships (verify current plan in Ghost Admin > Settings > Billing)
- [ ] Stripe connected **in test mode first**, Member tier priced, test signup and cancellation done
- [ ] Eight Intelligence Briefs written and scheduled
- [ ] Society page text final; benefits list matches what exists
- [ ] Founder approval for enabling live payments
