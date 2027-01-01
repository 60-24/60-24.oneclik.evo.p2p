# Foundational Source Recovery Register — P2P 60-24

**Date:** 2027-01-01  
**Status:** NON-NORMATIVE / SOURCE-PROVENANCE REGISTER  
**Purpose:** Preserve exact source status and prevent historical versions, summaries and drafts from being mistaken for approved current foundations.

## 1. User-reported approved source: Constitution v0.4.0

A prior conversation on 2026-12-30 records that the user provided a **CONSTITUTION v0.4.0 SUMMARY** with:
- Project: P2P 60-24 OneClick Evo;
- date: 2026-07-12;
- author: Tomek;
- status: Approved;
- named full source: `P2P_60-24_CONSTITUTION.md`.

The summary identified these elements:
- Hard Rule;
- OmniKernel five primitives;
- RealBond;
- AAOS;
- lifecycle;
- categories 1–5;
- unresolved AI-12 and D-1.

**Evidence class:** USER_REPORTED_APPROVED_SUMMARY.  
**Important boundary:** this is a record of the user's summary and source name, not the full primary document. The full file `P2P_60-24_CONSTITUTION.md` has not been recovered in the inspected repository or accessible Library search. Do not invent the missing text or expand undefined terms such as AAOS.

## 2. File supplied on 2026-12-30 — not v0.4.0

The file `Wklejony tekst(20261230-101624).txt` (66,004 bytes) was inspected.

Its internal first line identifies:
`Konstytucja Systemu · v0.2.5 · 2025-04-21`.

Its internal change history proceeds from v0.2.5 through v0.2.6, v0.2.7, v0.2.8, v0.2.9, v0.3.0, v0.3.1, v0.3.2 and v0.3.3. It contains no v0.4.0 header or the named full source `P2P_60-24_CONSTITUTION.md`.

Therefore this attachment is an older Constitution text/history, not the full v0.4.0 document.

## 3. Other recovered historical artifacts

| Artifact | Date in Library | What it is | What it is not |
|---|---|---|---|
| `CONSTITUTION-v0.3.3--2025-04-30.md` | 2026-09-15 | Older Constitution text; internal header says v0.2.5 / 2025-04-21 | Not proof of approved v0.4.0 |
| `konstytucja_wizualizacja.html` | 2026-09-15 | AI-D working interpretation; its interface labels it v0.3.3 | Not a primary constitutional source |
| `mapowanie_constitution_oes.html` | 2026-08-25 | Mapping of Constitution v0.3.3 to OES | Not proof that OES/runtime was implemented |
| `P2P_60_24_OneClick_Evo_Positiv_Constitution_Ontology.ttl` | 2026-05-24 | Earlier ontology sketch with classes/properties such as HappyCoin, LocalEconomy and TrustScore | Not a current approved ontology or v0.4.0 |
| `P2P_60-24_HISTORICAL_ONTOLOGY_RECONSTRUCTION_2026-12-21.zip` | 2026-12-21 | Historical reconstruction and source-availability audit | Not the full original export or a canonical source bundle |

The 2026-12-21 archive's own audit reports a selected corpus of 859 conversations from 2,896 export conversations and 105 Library metadata records, with 97 files carrying bytes in that selected archive. It explicitly warns that absence from the selection is not proof of nonexistence elsewhere.

## 4. Statute / Code and Manifest

The historical source audit records:
- early conversation material titled `Statut DAO Głównego` (2024-12-08);
- later discussion distinguishing a system Code from a Manifest;
- a Manifest draft in the 2025-04-24 conversation;
- later Manifest development in 2026 conversations.

It did not identify a separate file with an unambiguous title and status proving the final, approved current Statute/Code or Manifest in the selected archive.

**Evidence class:** HISTORICAL SOURCE / USER-REPORTED EXISTENCE / PRIMARY FILE NOT RECOVERED.  
This does not mean the documents do not exist. The user's assertion that the foundational layer was already developed must be preserved. The next task is recovery and provenance, not rewriting.

## 5. Constitution v0.1 DRAFT on an unmerged branch

Branch `phase/03-project-constitution` contains:
- `constitution/PROJECT_CONSTITUTION.md` — v0.1 DRAFT, CONTROLLED / NOT YET FROZEN;
- `constitution/INVARIANTS_FROZEN.md` — DRAFT / CONTROLLED;
- `constitution/AUTONOMY_ZONES.md`.

This is a later reconstruction/draft branch, not the approved v0.4.0 source. It is not on main and must not be promoted to canonical status by inference.

## 6. Engineering Constitution is a different document

P2P main contains `P2P_60-24_ENGINEERING_CONSTITUTION_v1.0.md`. It governs engineering process, roles, evidence and autonomy boundaries. It does not replace the Project Constitution that defines foundational meaning, values, rights and invariants.

## 7. Historical concepts requiring explicit reconciliation

The older v0.2.5/v0.3.3 artifacts and the 2026-05 TTL include concepts such as HappyCoin, LocalEconomy, TrustScore, RealBond-as-weksel and other economic/financial language.

Later user-established project boundaries exclude payment systems, financial guarantees, tokens, mining, exchange and financial operators. Therefore older terms are historical evidence only until the approved v0.4.0 source and later human decisions establish their current status.

Do not silently:
- reintroduce HappyCoin or a token economy;
- equate Trust with money or a global reputation score;
- treat old DAO/quorum/warrant mechanisms as current governance;
- treat AI-generated visualizations or ontology mappings as approved architecture.

## 8. Unverified lead

A prior conversation mentioned a trace of a file named `04_CONSTITUTION.md`. The actual file bytes, exact location, version and approval state have not been independently recovered in this audit.

Classify this as **LEAD / UNKNOWN**, not as a verified source.

## 9. Current source-status matrix

| Source | Reported status | Artifact recovered? | Safe current authority? |
|---|---|---:|---:|
| Project Constitution v0.4.0 full file `P2P_60-24_CONSTITUTION.md` | User-reported Approved | No | No — summary only |
| Constitution v0.2.5 / file named v0.3.3 | Historical | Yes | No |
| Constitution v0.1 DRAFT | Draft | Yes, on unmerged branch | No |
| Project Statute / Code | User-reported developed; historical mentions | No separate final file | No |
| Project Manifest 1.1 | User-reported developed; historical conversation content | No separate final file | No |
| Engineering Constitution v1.0 | Repository engineering authority | Yes, on main | Yes, for engineering process only |
| 2026-12-21 historical reconstruction | Historical audit | Yes, archive/branch | No — source map only |

## 10. Next recovery procedure

When the full source `P2P_60-24_CONSTITUTION.md` or the missing `04_CONSTITUTION.md` is recovered:

1. Preserve original bytes and filename; record SHA-256, file size and metadata.
2. Confirm internal version, date, author and approval statement.
3. Compare it with the v0.2.5/v0.3.3 historical file without overwriting either.
4. Extract exact changes: Hard Rule, OmniKernel, RealBond, AAOS, lifecycle, categories 1–5, AI-12 and D-1.
5. Link every claim to exact source lines/sections.
6. Recover Statute and Manifest as separate source artifacts and establish their version/approval/provenance.
7. Only then create a human-reviewed source hierarchy and synchronize copies into GitHub if authorized.

Until then, keep the full v0.4.0 source status **NOT RECOVERED** and preserve the user-reported Approved summary as a separate, incomplete source record.

**No new Constitution, Statute, Manifest, ontology or architecture has been created or approved by this register.**
