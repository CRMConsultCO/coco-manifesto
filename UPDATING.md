# Updating the Manifesto

Any COCO Systems Claude project (00 Hub, 01 Clients, 02 Engineering) may update this repo. Every change follows these steps, so all three projects stay on the same page.

## Read first
- `STATE.md`: the whole Manifesto as plain text. Read it before any work that touches a workflow. Raw link: https://raw.githubusercontent.com/CRMConsultCO/coco-manifesto/main/STATE.md
- `CHANGELOG.md`: what changed, when, and which project changed it.

## Who changes what
- SOPs, lessons, tools, and the scoping guide: any project, with Coco's yes.
- Prices and hard rules (MISSION → rules): only after a decision-log entry in the 00 Hub project. Prices come from `Offerings_and_Pricing.md` there.

## Steps
1. Get Coco's yes. This repo is public, and a push goes live on GitHub Pages within a minute or two.
2. `git pull` (or clone fresh).
3. Edit only the data blocks in `index.html` (`const MISSION`, `const SOPS`, `const LESSONS`, `const TOOLS`, `const GUIDE`), and set `MANIFESTO_UPDATED` to today. Keep the data valid JSON.
4. `python3 tools/build_state.py` to refresh STATE.md.
5. `python3 tools/check.py`. It clicks every tab and item and must report 0 errors.
6. Add one line to the top of `CHANGELOG.md`: `YYYY-MM-DD · project · what changed`.
7. Commit, push, and confirm the live page serves the change.
8. If the change came from a decision, end the chat with a handoff note for the Hub's decision log.

## Never put here
This repo is public. No client contact details or private client notes (those live in `client-roster.md` in the Hub project), and no passwords, API keys, tokens, or card numbers.
