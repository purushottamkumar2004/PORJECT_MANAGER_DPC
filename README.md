# DPC Project Manager (sites)

Knowledge and site records for **running the DPC inspection system at all client sites**: client mails,
site visits, hardware, installation and commissioning, false-alarm investigations, and the status of
every site. The **code** lives in a separate repository (`purushottamkumar2004/DPC`); this repository
holds no code and **no secrets** (no passwords, tokens, mail secrets, personal phone numbers or
personal mail addresses).

## Layout
| Path | What it is |
|---|---|
| `PROJECT_INSTRUCTIONS.md` | paste into the Claude Project "Instructions" box |
| `CLAUDE.md` | the same rules for a Claude chat that works directly on this repository |
| `knowledge/01_DPC_MACHINE_AND_SYSTEM.md` | what a DPC is, the plate, how our system works end to end |
| `knowledge/02_HARDWARE.md` | cameras, network, lighting, cleaning, PLC, server, mounting, standard machine |
| `knowledge/03_SOFTWARE_AND_UI.md` | programs, checks and their thresholds, UI pages, alerts, updates, models |
| `knowledge/04_TROUBLESHOOTING.md` | symptom -> cause -> first check |
| `knowledge/05_NEW_SITE_CHECKLIST.md` | site data sheet, client requirements, install and acceptance |
| `knowledge/06_ONEDRIVE_SOURCES.md` | the team's OneDrive sheets, where remote logins live (not here), how to rebuild the tracker |
| `sites/REGISTER.md` | one line per site + links |
| `trackers/DPC_PLATE_MAGNET_STATUS.xlsx` | shareable one-page plate and magnet status, old and new sites (built by `trackers/build/plate_magnet.py`) |
| `trackers/DPC_SITE_TRACKER.xlsx` | every site's 13-step deployment timeline + summary (built by `trackers/build/`) |
| `sites/<site>.md` | everything about one site: hardware, release, history, open issues |
| `templates/mails/` | client mail templates |
| `templates/SITE_CHAT_OPENER.md`, `templates/SITE_VISIT_REPORT.md` | chat opener, visit report |

## Claude Project setup ("DPC Sites")
1. Create a Claude Project "DPC Sites". Paste `PROJECT_INSTRUCTIONS.md` into Instructions.
2. Connect this GitHub repository as the Project's knowledge (or upload `knowledge/`, `sites/`, `templates/`).
3. Start one chat **SITES-MASTER** (all sites). For each site start **SITE-<name>** with the opener from
   `templates/SITE_CHAT_OPENER.md` filled from `sites/<name>.md`.
4. When a chat ends an answer with a **Register update**, paste it into `sites/<name>.md` (and the
   one-line status in `sites/REGISTER.md`) and commit, so every chat sees the current state.
