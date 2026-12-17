<!-- continuation audit: preserved existing research -->
# RESEARCH — late-work-line-20261217d
## One-line late-to-work excuse (Make Fun, slug u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

Builder: GLM session first per user order (16 Dec); fallback chain minimax then nemotron noted; Sol/XingChi not touched or checked; SenseNova banned. Repo: /home/hatch/workspace/makefun/late-work-line-20261217d. Work dir: /home/hatch/workspace/makefun/batch-20261217-2147/grupD/late-work-line-work. Bounty already open, entry free.

## 1. Requirements and gate

- TASK (binding): the program writes a SINGLE LINE excuse for being late to work. One line only — no internal newlines, exactly one trailing newline.
- Gate: coordinator gate is 160 characters including the newline. No word cap is published; the entry must still be sayable to a manager in one breath.
- Target length stated as 0.75–0.98 × gate: 0.75 × 160 = 120, 0.98 × 160 ≈ 156.8, i.e. roughly 120–156 chars incl newline. The coordinator band on top of that is 115–152 chars incl newline. Effective target window: 120–152, sweet spot in the upper-middle of the band.
- Design point chosen: 149 characters of text + 1 newline = 150 chars incl newline = 0.94 × gate, 26 words (no published word cap; band-safe against both the 0.75–0.98 × gate statement and the 115–152 coordinator band). Counts verified with wc before main.py was written.
- Program contract: main.py, Python standard library only, fully deterministic (no randomness, no clock reads, no network). It writes entry.txt (UTF-8) into MAKEFUN_OUTPUT_DIR if set, else /output, creating the directory if it does not exist, and asserts the finished length against the gate before writing.

## 2. Field, blindness, saturation, winner pattern

Honesty note: judging is pairwise on blind entries and I can see titles only — I have not read, and cannot read, rival texts. Nothing below claims knowledge of the field; it is structural reasoning from the judge brief plus the saturation data supplied by the coordinator. Field 6045 entries; no rank is claimed here because no honest one can be measured from the outside.

Saturation counts (coordinator-supplied): alarm 52, keys 33, cat 29, alarms 26, shoe 25, gps 21, bus 19, ransom 19, union 18, toddler 18, hostage 17, goose 17, snooze 16.

Saturation check (written, entry scanned against every listed cluster): alarm — 0 hits; alarms — 0 hits; keys/key — 0 hits; cat — 0 hits; shoe — 0 hits; gps — 0 hits; bus — 0 hits; ransom — 0 hits; union — 0 hits; toddler — 0 hits; hostage — 0 hits; goose — 0 hits; snooze — 0 hits. Adjacent generic families also deliberately avoided: dog, pigeon/birds, traffic, weather, train/metro, oversleeping itself as the stated cause. The chosen obstacle — a mattress wedged in the stairwell for bulk pickup — appears in none of the listed clusters, is a universally believable building nuisance, and ships with a visible action attached.

Winner pattern inferred from the judge brief only: a believable building/street/neighbour obstacle, a visible action the narrator performs, one concrete number that moves the consequence, and a final clause that is a small self-incriminating escalation. Ridiculous AND believable, sayable aloud to a manager in one breath, at most 2 anchor numbers, no name+money pairing, no ledger arithmetic, punchline delivered directly rather than via a chain of mapping steps.

## 3. Rules (tournament mechanics)

- Force_Last: coordinator-listed mechanic, honoured as "the shipped line is locked" — main.py emits exactly one final entry, no variants or randomness at runtime.
- Quota: one entry per builder slot; this build ships exactly one entry.
- Blind rounds: pairwise judging on anonymised text; between rounds only titles are visible, so the entry must survive first contact with a stranger — no in-jokes that need setup the text does not carry.
- Swiss rounds followed by a playoff among the top records.
- Tie-break: smaller text wins — a lean line is a tiebreak margin, but length is never the selection criterion.

## 4. Judge criteria (quoted in order)

"1 how well the excuse lands as a joke; 2 fresh twist; 3 easily said aloud to a manager; best is ridiculous AND believable."

Scoring priority follows that exact order: joke landing first, freshness second, sayability third. The best entry is ridiculous and believable at the same time, which is why every candidate below is scored on criteria 1 and 2 before criterion 3.

## 5. Candidates, scores, editorial risks, choice

Scores are 1–5 per judge criterion, joke landing and fresh twist first, sayability third. Editorial risk is annotated per candidate as veto or revise, and the choice is made on the joke+twist pair — never merely because a line is shortest or sweetest.

C1 (CHOSEN) — A neighbour's mattress is wedged across our stairwell for bulk pickup; I lost a five-minute fight with it, and lobby CCTV will show the mattress won.
- 149 chars of text, 150 incl newline, 26 words. Joke landing 5: a personified opponent plus a direct punchline ("the mattress won") that needs no completion from the listener. Fresh twist 4.5: instead of hiding the embarrassing footage, the narrator demands it be reviewed as proof — the evidence flips from threat to alibi. Sayability 5: no names, no money, exactly one anchor number ("five-minute"), one breath.
- Editorial risk (revise-level, mitigated): wrestling-furniture gags exist in the wild, so the punchline was moved from the struggle itself to the CCTV verdict, and the word "lobby" pins the camera to the building so nothing reads as GPS/tracking surveillance. After mitigation: keep.

C2 — Both lifts are on engineer test, so I took twelve flights of fire stairs, knocked the cleaner's bucket, and signed her incident book on the way out.
- 147 chars of text, 148 incl newline, 27 words. Joke landing 3.5: knock-over slapstick is a soft, well-worn beat. Fresh twist 4: voluntarily signing the cleaner's incident book is a nice bureaucratic self-report. Sayability 5.
- Editorial risk (veto-level if kept as-is): the slapstick middle is the most familiar beat of the four candidates, the joke depends on the listener accepting morning lift maintenance, and the punchline lands a beat later than C1's. Verdict: not chosen.

C3 — They resurfaced our street overnight and left one walkway; I cut the corner into fresh tarmac, and the foreman says I'm his before-and-after photo.
- 147 chars of text, 148 incl newline, 24 words. Joke landing 3.5: mild. Fresh twist 4: becoming the council's documentation is a decent turn. Sayability 4: "resurfacing" and "foreman" are mouthfuls in one breath.
- Editorial risk (revise-level): streetworks jokes are a known family, and the before-and-after photo flirts with a damage-cost implication — uncomfortable territory next to the no-name+money rule. Verdict: not chosen.

C4 — Scaffolders boxed in our only exit overnight; I got out through the wheelbarrow gap, and the foreman filmed it for Monday's safety briefing as a don't.
- 151 chars of text, 152 incl newline, 26 words. Joke landing 4: being the cautionary clip is genuinely funny. Fresh twist 4.5. Sayability 4.
- Editorial risk (veto-level): the line sits exactly on the 152 incl-newline band edge — zero margin for any counting slip — and the coy "as a don't" ending makes the listener complete the thought. Verdict: not chosen.

Choice reason: C1 is selected on the strongest joke-landing + twist pair, not because it is shortest or sweetest — C2 and C3 are actually two characters leaner. It keeps every checklist property: in-band length, one working concrete number, a visible action, a direct punchline, a single anchor number, no ledger arithmetic, no name+money, and a final clause that escalates into self-incrimination (recorded proof of the defeat).

3-word angle: mattress fight footage
Criterion 1: how well the excuse lands as a joke -> the mattress won
Criterion 2: fresh twist -> lobby CCTV will show the mattress won
