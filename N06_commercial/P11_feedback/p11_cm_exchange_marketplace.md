---
id: p11_cm_exchange_marketplace
kind: content_monetization
8f: F6_produce
pillar: P11
nucleus: n06
title: "CEXAI Exchange -- Marketplace Economics and Take-Rate Model"
version: 1.0.0
quality: null
tags: [exchange, marketplace, take-rate, royalty, escrow, gmv, two-sided-market, monetization, commercial]
keywords: [cexai exchange, marketplace economics, take rate, royalty, escrow, gmv, two-sided marketplace, contributor revenue share, listing fee, ai brain marketplace]
density_score: 0.92
related:
  - kc_intelligence_as_asset
  - p11_cm_cexai_monetization
  - subscription_tier_n06
  - roi_calculator_n06
  - kc_brand_monetization_models
  - kc_competitive_positioning
---

<!-- 8F: F1=content_monetization P11 F2=content-monetization-builder F3=whitepaper+kc_iaa F4=plan F5=scan F6=produce F7=gate F8=save -->

# CEXAI Exchange -- Marketplace Economics

## Position

The CEXAI Exchange is the commerce layer where N00 archetype units (kinds, builders, nuclei, crews, knowledge cards, workflows) are listed, traded, forked, and licensed between separate CEXAI repositories. It is the "X" in CEXAI made commercial: the protocol-level marketplace for typed knowledge.

This document specifies the two-sided market design: who pays, who earns, what the take rate is, how royalties flow, and how disputes resolve. The pairing artifact `kc_intelligence_as_asset` defines what is being valued; this document defines how it changes hands.

---

## 1. Marketplace Surface

### 1.1 What can be listed

| Listing type | Unit | Typical price band | Example |
|--------------|------|---------------------|---------|
| **Single artifact** | 1 file (KC, agent, workflow) | $5-$200 | A SOC2 compliance_framework artifact |
| **Bundle** | 5-50 artifacts on a topic | $50-$2,000 | "FHIR R4 starter pack" (15 artifacts) |
| **Vertical nucleus** | Full N0X with all 12 pillars | $2,000-$50,000 | "N09 fintech KYC nucleus" |
| **Crew template** | Multi-role recipe + role assignments | $200-$5,000 | "RFP response crew (4 roles)" |
| **Builder kind** | New kind + 12 ISOs + sub-agent | $500-$10,000 | "trade_strategy-builder" |
| **Subscription bundle** | Updated quarterly by author | $20/mo - $500/mo | "GDPR drift watch (auto-updated KC pack)" |
| **Licensed enterprise pack** | Custom scope + SLA | $10K-$500K/yr | "Healthcare provider compliance kit + monthly refresh" |

### 1.2 What CANNOT be listed

| Banned listing | Reason |
|---------------|--------|
| Customer PII / proprietary data | Privacy + IP exposure |
| Artifacts derived without attribution | License violation |
| Below-quality artifacts (< 8.0 mean) | Quality floor preserves marketplace trust |
| Unverified compliance claims (HIPAA, SOC2, PCI-DSS) | Liability without third-party audit |
| Forks that omit upstream attribution | Royalty integrity |

---

## 2. Take-Rate Architecture

The take rate is the percentage of GMV (gross merchandise value) the platform retains. Calibrated against comparable two-sided markets to balance contributor incentive with platform sustainability.

### 2.1 Headline take rates

| Listing type | CEXAI take | Contributor net | Comparable |
|--------------|-----------:|----------------:|------------|
| Single artifact | 20% | 80% | App Store (30%), Etsy (6.5% + listing) |
| Bundle | 15% | 85% | Gumroad (10%), Patreon (8-12%) |
| Vertical nucleus | 12% | 88% | Shopify Marketplace (15%) |
| Crew template | 15% | 85% | n8n marketplace (volume tiered) |
| Builder kind | 10% | 90% | npm (0%, but no monetization), HuggingFace (TBD) |
| Subscription bundle | 18% | 82% | Substack (10%), Memberful (4.9%) |
| Licensed enterprise | 8% | 92% | Direct enterprise sales norm |

### 2.2 Volume tiers (auto-applied)

| GMV (rolling 12mo) | Take-rate adjustment |
|--------------------|---------------------|
| < $10K | Base rate |
| $10K-$100K | -2 percentage points |
| $100K-$1M | -4 percentage points |
| > $1M | -6 percentage points (negotiated for top contributors) |

### 2.3 Reputation discount

Contributors with sustained > 9.0 mean quality across listings get -1pp reduction. Reinforces the quality flywheel.

---

## 3. Royalty Model (Forks and Composition)

CEXAI artifacts compose. A buyer often forks and extends. Royalties flow upstream so original authors earn from derivatives.

### 3.1 Royalty rates

| Derivative action | Royalty to upstream | Period |
|-------------------|---------------------|--------|
| Fork without modification | 0% (resale prohibited; private use only) | n/a |
| Fork with modifications, re-listed | 10% of derivative revenue | First 24 months |
| Compose into new bundle (cited) | 5% of bundle revenue, pro-rata across cited upstream | First 24 months |
| Cite in private repo (no resale) | 0% | n/a |
| Build new kind referencing upstream KC | 2% | First 12 months |

### 3.2 Royalty enforcement

- Listings declare upstream provenance via `lineage_record` artifact
- Marketplace verifies provenance hash matches
- Royalty calculated at sale, escrowed for 60 days (refund window), then disbursed
- Disputes route to arbitration tier (see Section 6)

### 3.3 Royalty caps

To prevent toxic stacking on highly composed artifacts: total royalty obligations on any derivative cannot exceed 25% of derivative revenue. If multiple upstreams claim, they share pro-rata.

---

## 4. Listing and Transaction Fees

### 4.1 Listing fees (one-time per listing)

| Listing type | Fee | Refund condition |
|--------------|-----|------------------|
| Single artifact | $0 | n/a |
| Bundle | $5 | 90 days no sale |
| Vertical nucleus | $50 | 180 days no sale |
| Builder kind | $25 | 180 days no sale |
| Licensed enterprise | $0 (deal-based) | n/a |

Listing fees fund spam and quality-floor enforcement infrastructure.

### 4.2 Payment processing

Pass-through at provider rates plus 1pp:

- Stripe: 2.9% + $0.30 per transaction
- PayPal: 3.5% + $0.49 per transaction
- PIX (Brazil): 0.5% per transaction
- Crypto (USDC on L2): 0.5% per transaction
- Net-30 invoicing (enterprise): 0.5% admin fee

### 4.3 Currency support

USD primary. EUR, BRL, GBP supported at point of sale with FX disclosed. Crypto (USDC, ETH on L2) for global reach. Settlement in contributor's native currency.

---

## 5. Escrow and Buyer Protection

### 5.1 Standard escrow

- Funds held 14 days post-purchase before disbursement
- Buyer can claim refund within 14 days for: artifact does not match listing description, artifact fails `cex_doctor.py` validation on import, attribution missing
- Refund rate < 5% triggers automatic 7-day escrow reduction for that contributor

### 5.2 High-value escrow (vertical nuclei, enterprise packs > $10K)

- 30-day escrow
- Buyer-side acceptance criteria signed at purchase
- Independent third-party validation available (paid add-on)
- Partial refunds proportional to acceptance-criteria failures

### 5.3 Subscription escrow

- First month: 7-day escrow
- Subsequent months: net-of-refund settlement
- Cancellation prorated to billing day

---

## 6. Dispute Resolution

Three-tier ladder. Most disputes resolve at tier 1.

### Tier 1 -- Automated

- Artifact provenance check
- Quality re-scoring via `cross_provider_council`
- Listing description match via embedding similarity
- Resolution: refund / partial refund / claim denied
- SLA: 72 hours

### Tier 2 -- Marketplace arbitration

- Human arbitrator from contributor council (rotating)
- Reviews artifact, listing, buyer evidence
- Issues written decision binding both parties
- Resolution fee: $50 paid by losing party
- SLA: 14 days

### Tier 3 -- External (rare, > $10K disputes)

- Contractual: governing law per listing (default Delaware for USD)
- Mediation first, arbitration second (AAA or LCIA)
- Costs allocated per arbitrator decision

---

## 7. Contributor Onboarding and KYC

### 7.1 Tiers

| Tier | Requirements | Permissions | Limits |
|------|-------------|-------------|--------|
| **Anonymous** | Email only | List up to 5 artifacts; receive in crypto only | $500 lifetime cap |
| **Verified** | Identity verification (Stripe Identity / Persona) | Full listing access; fiat payouts | None |
| **Enterprise** | Business verification + tax forms | License-tier listings; custom contracts | None |

### 7.2 Tax handling

- US contributors: 1099-NEC or 1099-K based on activity
- International: W-8BEN or equivalent collected at verification
- VAT/GST: collected at point of sale per buyer jurisdiction; remitted by platform (merchant of record)

---

## 8. Quality Gating at Listing Time

Every listing passes pre-listing validation. Bad listings never appear.

| Gate | Check | Action on fail |
|------|-------|---------------|
| H_M1 | Mean quality across listed artifacts >= 8.0 | Block listing |
| H_M2 | All artifacts pass `cex_doctor.py` | Block listing |
| H_M3 | Provenance / `lineage_record` declared if forked | Block listing |
| H_M4 | License tag matches listing terms | Block listing |
| H_M5 | No banned content (PII, unverified compliance) | Block + flag |
| H_M6 | Listing description matches artifact content (>= 0.7 cosine) | Warn; block if < 0.5 |
| H_M7 | Contributor not under suspension | Block listing |

---

## 9. GMV and Platform Revenue Projections

### 9.1 Maturity stages

| Stage | Active contributors | Active buyers | GMV/year | Platform revenue (15% blended take) |
|-------|---------------------:|--------------:|---------:|------------------------------------:|
| Year 1 (seed) | 50 | 500 | $200K | $30K |
| Year 2 (early growth) | 500 | 5,000 | $5M | $750K |
| Year 3 (network effect) | 5,000 | 50,000 | $50M | $7.5M |
| Year 5 (mature) | 50,000 | 500,000 | $500M | $75M |

Stage transitions are gated by contributor-side liquidity (10x buyer:contributor ratio sustained for 6 months).

### 9.2 Unit economics per transaction

| Metric | Value |
|--------|------:|
| Median listing price (mature) | $80 |
| Platform take (15% blended) | $12 |
| Payment processing cost | $2.62 (3.0% + $0.30) |
| Quality-gating + escrow cost | $0.40 |
| Net contribution per transaction | $8.98 |
| Contribution margin | 75% |

### 9.3 Revenue stack (mature, blended)

| Source | Share |
|--------|------:|
| Take rate (transactional) | 60% |
| Subscription bundles | 20% |
| Listing fees | 5% |
| Enterprise license deals | 10% |
| Verification + premium services | 5% |

---

## 10. Anti-patterns

| Anti-pattern | Why it fails |
|-------------|--------------|
| Take rate > 25% | Drives contributors to closed-Discord backchannels; kills liquidity |
| Take rate < 8% | Cannot fund quality-gating + dispute infrastructure |
| Skipping royalty enforcement | Top contributors stop publishing; flywheel breaks |
| Manual-only quality gating | Does not scale past 1,000 listings |
| Centralized identity (no anonymous tier) | Excludes early adopters who want to test before doxxing |
| Cross-currency settlement at platform-set rates | Silent margin grab; trust erodes |
| Listing-fee maximalism | Friction on supply side; blocks the long tail |

---

## 11. Integration with CEXAI core

### 11.1 Inbound (buyer side)

```
1. User runs:  cexai exchange search "FHIR compliance"
2. Marketplace returns ranked listings (relevance + quality + reputation)
3. User runs:  cexai exchange purchase <listing_id>
4. Payment + license terms displayed via GDP
5. On confirm: artifacts pulled into  .cex/exchange/incoming/
6. cex_doctor.py validates compatibility
7. User merges into local repo:  cexai exchange merge <listing_id>
```

### 11.2 Outbound (contributor side)

```
1. Contributor runs:  cexai exchange list <path-or-bundle.yaml>
2. Pre-listing quality gates fire (H_M1-H_M7)
3. Listing draft generated; contributor reviews/edits
4. Pricing + license + royalty terms set
5. Identity tier validated (KYC if needed)
6. Listing publishes; provenance hash committed
7. On sale: escrow opens, royalty calc runs, settlement at T+14
```

---

## 12. Source-of-truth links

- Valuation framework: `N06_commercial/P01_knowledge/kc_intelligence_as_asset.md`
- Core monetization plan: `N06_commercial/P11_feedback/p11_cm_cexai_monetization.md`
- Investor narrative: `N06_commercial/P05_output/pitch_deck_intelligence_as_asset.md`
- Whitepaper Exchange vision: `docs/WHITEPAPER.md` (Appendix F, §7.7-7.8)
- ROI calculator inputs: `N06_commercial/P11_feedback/roi_calculator_n06.md`

---

## Related Artifacts

| Artifact | Relationship | Score |
|----------|-------------|-------|
| [[kc_intelligence_as_asset]] | upstream | 0.55 |
| [[p11_cm_cexai_monetization]] | sibling | 0.50 |
| [[subscription_tier_n06]] | related | 0.45 |
| [[roi_calculator_n06]] | downstream | 0.40 |
| [[kc_competitive_positioning]] | related | 0.35 |
