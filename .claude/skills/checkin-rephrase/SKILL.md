---
name: checkin-rephrase
description: Proofread and rewrite any part of a Check-in — a goal statement, or the answer to any form question — into the form's structure and tone, applying the content rules. Use when the user asks to tighten, rephrase, rewrite, reword, or reformat any part of their Check-in / self-reflection. Pure text editing — no evidence gathering or lookups.
---

# Check-in Rephrase

Rewrites a piece of the user's Check-in (a goal, or the answer to a form question) into the
form's structure and tone. Wording only — no data gathering.

## Steps
1. Take the text to rephrase (from the user or `output/<cycle>/answers.md`) and
   note which section it is: a **Goal**, or one of the **form's questions** (the
   literal wording is in `config/form-templates.md`).
2. Read `config/content-preferences.md` and apply it — at minimum enforce the
   rules below (they are the ones that matter most and are easy to miss).
3. Rewrite:
   - **Goals** → **Goal** (what) / **Success metrics** (how measured) / **Impact** (why).
   - **Form answers** → answer that question's literal wording and cover every
     part it asks for; organize results by goal.
4. Present for review; save back only if the user confirms. Never invent facts.
   After saving, re-render: `python3 scripts/md2pdf.py "<file.md>"`.

## Rules to apply on every rephrase
- **Lead with impact/outcome**, not activity.
- **Preserve every fact, metric, and scope** the user gave — never invent numbers
  or drop details.
- **No vanity metrics in the prose** — no self PR counts ("I merged N PRs"), no
  brag denominators ("only 1 revert", "1 reopened ticket"). Granular numbers
  belong in the Evidence sheet, not here. If the form asks for metrics / "from →
  to" results, use milestones or before → after state changes, not counts.
- **No internal release version numbers / release counts** — say "took part in
  and owned various releases."
- **Don't call out routine ceremonies** (testathon, standups) as separate
  achievements — fold them into quality/release work.
- **Honesty** — don't let a rephrase turn in-progress work into "delivered."
- **Tone** — soft, professional, concise; not inflated.
- **Weak section?** You may **swap in a stronger example from
  `output/<cycle>/evidence-pool.md`** rather than only rewording — never invent.

## Section-specific
- **Manager-feedback question (if the form has one):** keep asks **level-appropriate**. For early-career,
  **no** asks to lead or mentor others, and **no** asks for more cross-team
  collaboration (reads as reaching / as wanting to leave the project). Frame
  growth as deepening skills and taking on more within the current team.
- **Goals:** outcome-shaped, with measurable success metrics.
- **Growth / reflection question:** genuine growth plus an honest development
  area. If it asks about Strategy / Execution / Leadership, cover all three with a
  real example each, and name the strongest axis and where to grow.
- **Results question:** if a goal shifted or wasn't met, say how you handled it.
