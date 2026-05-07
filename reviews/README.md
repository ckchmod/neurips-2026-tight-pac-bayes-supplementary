# Methodology and review documentation

This directory contains the multi-round, multi-model, multi-agent
adversarial-review documentation referenced in the methodology section of
the main paper. All author identifiers (names, emails, filesystem
usernames, institutional affiliations) have been stripped.

## Layout

```
.
├── README.md                       # this file
├── early-debate/                   # Phases 1–13 (raw multi-model debate transcripts)
├── claim-checks/                   # per-sub-claim adjudication folders
└── per-phase/                      # phase-by-phase review materials
    ├── phase10–phase23 *.md        # individual review documents (loose)
    └── Phase-24 … Phase-32/        # later phases organized into directories
```

## Phase-by-phase index

The methodology evolved over 32 review rounds through three agent
adjudication setups: (i) pairwise debate (Opus 4.6 vs Gemini 3.1 Pro or
GPT-5.3-Codex), (ii) 3-agent independent adjudication panels on Opus 4.6,
(iii) 4-agent panel on Opus 4.7 (1M context) paired with GPT-5.5 Pro as the
external reviewer.

### Early phases — text-only multi-model debate

- **Phases 1–9** — initial proof drafting (Opus 4.6 / Codex). Materials
  preserved in `early-debate/` and as part of the proof history; not
  individually catalogued here.

### Phases 10–13 — first external adversarial-review rounds

- `per-phase/phase10-*` — Gemini 3.1 High and GPT-5.4 reviews; first
  Claude rebuttal; first adjudication.
- `per-phase/phase11-*` — GPT-5.4 Pro xHigh review and counter-rebuttal.
- `per-phase/phase12-gpt54pro-dobriban-review-2026-03-18.md` — Phase 12
  external review session (notable: correctly traced confabulated KL value
  in the Zhou-bridge sub-argument).

### Phases 14–17 — bridge removal and codex cross-validation

- `per-phase/phase14-gpt54pro-xhigh-continued-2026-03-19.md` — confirmed
  Phase 12 finding; Zhou-bridge removed in this phase.
- `per-phase/phase15-*` — final comprehensive review and Gemini 3.1 Pro
  preview endorsement.
- `per-phase/phase16-adjudication-2026-03-20.md`
- `per-phase/phase17-*` — GPT-5.3-Codex rigorous audit and adjudication.

### Phases 18–23 — empirical scaling and statistical certification

- `per-phase/phase18-gpt5.4proxhigh-audit-summary-2026-03-23.md`
- `per-phase/phase19-*`, `per-phase/phase20-*`, `per-phase/phase21-*` —
  cross-validation rounds (Opus ↔ GPT-5.4 Pro xHigh).
- `per-phase/phase22-*` — multi-document final-verdict / rebuttal exchange.
- `per-phase/phase23-gpt54-formal-tau-2026-04-03.md` — formal statistical
  Kendall τ certification.

### Phases 24–28 — proof-note hardening (3-agent panels)

- `per-phase/Phase-24-GPT5.4_Pro_xhigh/` — GPT-5.4 Pro xHigh review of the
  proof note.
- `per-phase/Phase-24-GPT5.4_xhigh_opencode_Sisyphus/` — parallel review
  via OpenCode.
- `per-phase/Phase-25-GPT5.4_Pro_xhigh/`
- `per-phase/Phase-26-GPT5.4_Pro_xhigh/`
- `per-phase/Phase-27-Opus4.7_max/` — large multi-round Opus 4.7 sync
  (33 files: rounds 1–7, multiple agents).
- `per-phase/Phase-28-GPT5.4_Pro_xhigh_Opus4.7_max/` — Phase 28 main
  review (kl(1‖q), ε_mc>0, B_env notation introduced); redo2.

### Phase 29 — audit-side closure run

- `per-phase/Phase-29-GPT5.4_Pro_xhigh_reorg/` — pre-run audit-script
  validation. The actual audit run produced
  `../../figures/final_audit.json` (3×H100, 38.24h, m_a schedule
  {1625, 2380, 8400, 7820, 1400}).

### Phases 30–32 — late-stage GPT-5.5 Pro × Opus 4.7 4-agent panel

- `per-phase/Phase-30-GPT5.5_Pro_Opus4.7_max/` — first GPT-5.5 Pro round
  (verbatim review + agent responses + final consensus).
- `per-phase/Phase-31-GPT5.5_Pro_v2_Opus4.7_max/` — second GPT-5.5 Pro
  round (95%-confidence reallocation, AMS-2009 citation correction, per-
  witness micro-table; 9 files including bib verification).
- `per-phase/Phase-32-GPT5.5_Pro_v3_Opus4.7_max/` — seven GPT-5.5 Pro
  rounds (v3 → v9). Subdirectories `round3-v5/`, `round4-v6/`,
  `round5-v7/`, `round6-v8/`, `round7-v9/` hold per-round verbatim review,
  4-agent (analyst / critic / verifier / scientist) responses, and
  end-to-end consistency checks. The terminal v9 round produced the boxed
  conclusion *"No remaining fatal mathematical defect found in the stated
  theorem chain."*

## Per-claim review folders (`claim-checks/`)

- `3. Monotonicity Properties/` — early sub-claim review of klinv
  monotonicity properties (Theorems 4.1, 4.3, 4.4 of the proof note).
- `5. Certificate Correctness/` — early sub-claim review of certificate
  envelope and returned numerical certificate (Theorem 6.1 / Corollary 6.2
  of the proof note).

## Excluded materials

The original `external review/conversation-archives/` directory (~5.7 MB
of raw chat-session transcripts and per-session message JSONs) has been
omitted from this supplementary package. The curated per-phase review
documents above contain the methodologically substantive content; the raw
session dumps are not required to follow the methodology trajectory and
were excluded to keep the supplementary bundle within the size constraints
of anonymous-mirror hosting.
