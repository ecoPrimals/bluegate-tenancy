# Evidence Source Map — Documents\cases\evidence → bluegate-tenancy
## Created: Sep 20, 2026

This maps `C:\Users\mokke\Documents\cases\evidence\` to `bluegate-tenancy\02-evidence\`.
Documents\cases\evidence is the **original organized archive**. Bluegate-tenancy is the git-tracked working copy.

---

## FULLY SYNCED ✅ (no action needed)

| Documents Dir | Bluegate Dir | Files | Status |
|---------------|-------------|-------|--------|
| `banks-linkedin/` | `banks-linkedin/` | 24 | Exact match |
| `macomb-rod/` | `macomb-rod-sep6/` | 7 | Exact match |
| `ring-sep2-assault/` | `ring_sep2/` | 78 | Exact match |
| `wayne-rod-full/` | `wayne-rod-sep2/` | 595 | Exact match |
| `screenshots-windows/` | `screenshots-*/` (8 dirs) | 666 | All accounted for |
| `social-media-osint/` | `screenshots-social/` | 99/49 | Matched by name |
| `smith-texts/text-screenshots-full/` | `text-screenshots/` | 170 | Exact match |
| `pca-physical/` | `filing-ready/exhibits/PACKET_E/` (O1,O2) | 2 | Already in exhibits |

## IN BLUEGATE BUT DIFFERENT STRUCTURE

| Documents Dir | Bluegate Location | Note |
|---------------|------------------|------|
| `court-filings/` (175) | `court-filings/` (44) + `case-docs/` + `evidence/` | Split across multiple bluegate dirs |
| `property-photos/` (72) | `photos/` (78) | Bluegate has more (added 641samantha extraction) |
| `web-captures/` (32) | `web-captures/` (35) | Bluegate has 3 more |
| `misc-photos/` (17) | `text-screenshots/` (partial) | Some overlap |

## NOT IN BLUEGATE — REAL EVIDENCE (should import) ⚠️

| Documents Dir | Files | Size | Content | Import To |
|---------------|-------|------|---------|-----------|
| `banks-service/` | 27 | 60MB | Service packets, mail receipts, summons | `02-evidence/court-filings/banks/` |
| `banks-osint/` | 46 | 26MB | Regan v Banks case, PCA screenshots, phone/business OSINT | `02-evidence/case-docs/` (split) |
| `ppo-exhibits/` | 16 | 37MB | Ring keyframes for PPO, exhibit captions | `02-evidence/ppo-exhibits/` (new) |
| `ppo-filings/` | 6 | 1MB | Filed PPO documents (all 5 respondents) | `02-evidence/ppo-exhibits/` |
| `pca-charter/` | 31 | 18MB | Charter contract, budget, management agreement, supply lists | Mostly in `case-docs/` already |
| `eventbrite-cbc/` | 8 | 2MB | CBC event flyers and screenshots | `screenshots-web/` |
| `JTC/` | 6 | 9MB | JTC certified mail, notarized docs, return cards | `02-evidence/court-filings/` |
| `banks-property/` | 4 | 1MB | 1968 Severn permits, property, tax, utilities | `02-evidence/case-docs/` |
| `banks-public-record/` | 12 | 2MB | SOS PAC records, LARA, resident DB | `screenshots-web/` or `case-docs/` |
| `banks-pacer/` | 6 | 1MB | Banks PACER docket/notice | `pacer-docs/` |
| `smith-property-rod/` | 25 | 5MB | Smith ROD docs, Sabree property chain | `wayne-rod-sep2/` or new `smith-rod/` |
| `holland-records/` | 3 | 0.2MB | MDOC screenshots | Already in `case-docs/` ✅ |
| `ICHAT/` | 9 | 4MB | Holland ICHAT pages (4 new hi-res) | `screenshots/` |
| `mail-receipts/` | 31 | 12MB | Shipping labels, BF fax receipts | Already in `screenshots-correspondence/` ✅ |
| `cbcf-package/` | 10 | 5MB | CBCF outreach email + exhibits | `01-case/outreach/` |
| `dpd-counter-report/` | 21 | 36MB | DPD counter-report ring frames + video + analysis | New `02-evidence/dpd-report/` |
| `shayla-case/` | 6 | 4MB | Shayla filing screenshots (IMG_5951-5957) | Already in `01-case/evidence/` ✅ |

## NOT IN BLUEGATE — AGENT CONTEXT / DUPLICATES (skip) 🚫

| Documents Dir | Files | Content | Reason to Skip |
|---------------|-------|---------|---------------|
| `research-exports/` | 12 | OSINT briefs, RICO framework copies | All superseded by files in `01-case/research/` |
| `comms-aug2026/` | 6 | Kevin-Shayla protocol screenshots | Already in `screenshots-correspondence/` |
| `custody-exports/` | 4 | ZIP archives of custody photos | Raw data already extracted and sorted |
| `kevin-financial/` | 4 | Credit report, GitHub graph, deposits | Already in `01-case/evidence/` |
| `banks-cease-desist/` | 1 | Cease & desist PDF | Already filed |
| `text-exports/` | 18 | ZIP archives (raw phone exports) | Already extracted into sorted dirs |
| `pca-website/` | 3 | PCA site captures | Already in `screenshots-web/` |
| `ppo-hearing-requests/` | 9 | Venue motion drafts, filing guides | Agent context — already in `filing-ready/` |

## NOT IN BLUEGATE — NEW COMMS (should import)

| Documents Dir | Files | Size | Content |
|---------------|-------|------|---------|
| `smith-texts/dasean/` | 22 | 26MB | DaSean documents + phone screenshots |
| `smith-texts/kevin-dasean-comms/` | 98 | 134MB | Kevin↔DaSean text message screenshots |
| `smith-texts/leon/` | 1 | 1MB | Leon text screenshot |
| `smith-texts/leon_sep14-15/` | 3 | 4MB | Leon texts Sep 14-15 |

---

## PRIORITY IMPORTS

1. **PPO materials** (ppo-exhibits + ppo-filings) → Sep 29 hearing
2. **Banks service docs** → proof of service for default
3. **DPD counter-report** → assault evidence
4. **smith-texts subdirs** (dasean, kevin-dasean-comms, leon) → text evidence not yet in repo
5. **Eventbrite CBC flyers** → federal packet exhibits
6. **JTC originals** → filing proof
7. **Banks PACER** → Banks BK docket
8. **SOS PAC records** → campaign finance evidence
