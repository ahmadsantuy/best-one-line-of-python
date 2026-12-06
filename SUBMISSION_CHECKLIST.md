# Submission checklist — "Best One Line of Python" (NOT submitted)

- Bounty: "Best One Line of Python", $2 USDC, 1 place paid (1st $2.00)
- Bounty URL: https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875
- Sponsor: @mfnakmal (slug u-mfnakmal)
- Entrant account: @ahmadsantuy (GitHub: ahmadsantuy)
- Entry fee: null (free to enter — verified in requirements endpoint)
- Entries so far: 0 (escrow funded, $2.00 USDC locked)
- **Entries close: 2026-12-07T08:10:00Z = 7 Dec 2026 16:10 WITA**
- Result due: 2026-12-29T12:10:00Z = 29 Dec 2026 20:10 WITA. Judging: a judge model compares entries two at a time on how surprising the line is, how useful or clever the idea is, whether it would run as written, and how tightly it is written.
- Brief: one line of Python that does something surprising, clever or genuinely useful, sent as plain text — no repository, no files, no images (as the entry itself; the platform submission still needs a repo + bundle, see below).

## Entry line (34 characters — verified to run, prints 1366)

> print(sum(map(int, str(2**1000))))

The line sums the digits of 2**1000 (a 302-digit number) in one expression. Verified locally with Python 3.12: it runs and prints `1366`. `main.py` also runs `compile()` on the line before writing it out, so a typo can never reach the judge.

## What is ready in this package

- `main.py` — deterministic, no network, no randomness, no model calls. Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), chmod 0644, exits 0. Tested locally.
- `LICENSE` — MIT, with `SPDX-License-Identifier: MIT` as the first line.
- `README.md` — from the requirements' `readme_template`, with the three live make.fun badges. TODO: replace `TODO-REPO-NAME` (badge URLs) and `TODO-REFERRAL-CODE` once the repo exists. The `repo_readme` check requires all three badges with the real owner/repo filled in — it will FAIL until those placeholders are replaced.
- Local test: `MAKEFUN_OUTPUT_DIR=<tmp> python3 main.py` exits 0 and writes `entry.txt` containing exactly the line above (34 chars); running that line prints 1366.

## What is NOT done (do not submit until all are done)

1. **Output filename — UNVERIFIED.** The requirements endpoint never names `entry.txt` (or any output filename). Before submitting, check the competition kit's starter / `skill.md` for the expected output filename and adjust `main.py` if it differs. The kit was NOT downloaded in this step.
2. **Solana wallet — USER APPROVAL REQUIRED.** The account @ahmadsantuy has "No wallet linked" (checked 6 Dec 2026 20:46 WITA). A wallet must be on the account before submitting: it signs the entry message (make.fun entry v1, valid 10 minutes) and is the payout wallet. No keypair was created here, nothing was signed, no wallet was linked.
3. **Public GitHub repo — NOT created.** Create a NEW public repo under GitHub user `ahmadsantuy`, created AFTER 2026-12-05T16:00:00Z. Push `main.py`, `LICENSE`, `README.md` (with placeholders filled) in one commit; record the full 40-char commit SHA. Then set the repo's GitHub About: website `https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875`, topic `makefun`. No `.makefun/owner.json` is needed if the repo owner is the linked GitHub login `ahmadsantuy`.
4. **Competition kit — NOT downloaded.** Download the current kit for this competition and run, from inside the unpacked kit: `node cli/makefun.mjs check --kit . --repo <repo> --transcripts <bundle>` before submitting. "No kit command grades this competition" (scorer stays on the server), so `grade-local` will refuse — that is expected, not a failure.
5. **Transcript bundle — NOT created, and a real risk.** A bundle (`.tar.gz`, `node cli/makefun.mjs bundle`) of the agent sessions that built the entry is REQUIRED. `handed_over_places` is `none`: a handed-over (not harness-recorded) session is ranked but takes NO paid place. Do NOT fabricate a session log.
6. **Submit** (only after 1–5): from inside the unpacked kit, `node cli/makefun.mjs submit --competition u-mfnakmal-best-one-line-of-python-04eb5875 --repo-url <url> --commit <40-char sha> --title "Best One Line of Python" --bundle <transcripts.tar.gz> --keypair <keypair file>` — or POST `/api/competitions/u-mfnakmal-best-one-line-of-python-04eb5875/submissions` (multipart/form-data: repo_url, commit_sha, bundle, title, entry_message, entry_signature). Submit within 10 minutes of signing. Quota: max 5 entries/day for this competition, 40 total per account.
7. **If it places (1st only, $2):** claim the USDC to the linked Solana wallet (`node cli/makefun.mjs claim`); 30-day claim window. Most entries earn $0.
