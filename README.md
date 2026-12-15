# BoloBench

Bangla speech recognition needs error counts that a reader can check clip by clip.
BoloBench will compare open speech models on 300 FLEURS Bangla test clips and on 300 Common Voice Bangla test clips once the account holder accepts the Mozilla Data Collective terms.
Status on 15 Dec 2026 is narrow: data notes, 1 fixed FLEURS manifest, the Bangla normaliser, word alignment and scoring code are ready, and GitHub Actions run 7 passed 23 tests on 15 Dec 2026, while model results and a live demo are not ready yet.
The FLEURS manifest holds 300 rows picked with seed 20261215 from 920 test rows.
Audio stays out of this repo, so each manifest row stores clip file name, sentence identifier, reference text and sample count only.
Common Voice download stopped on 15 Dec 2026 because Mozilla Data Collective needs an account, an API key and dataset terms acceptance before download.
No Common Voice manifest is claimed in this repo today, and no leaderboard number is claimed today.

## Rules for this repo

1. Public data only will be used, with licence and source recorded in data/DATA.md before any model run.
2. Every reported number will come from a result file saved in this repo, with the model name and date beside it.
3. No public post will point here until a live demo, green CI and a README table with real results all exist.
4. Any future upload tab will store nothing, so a visitor clip will be processed in memory and then dropped.
5. If work runs late, the launch date will move rather than the evidence standard dropping.

## Layout on 15 Dec 2026

1. data/DATA.md records source, licence, version and access state for FLEURS and Common Voice.
2. data/manifest_fleurs_bn.csv holds the 300 row FLEURS sample picked with seed 20261215.
3. src/bolobench holds the normaliser with 6 switchable cleaning rules, word alignment with 4 labels and scoring with word and character error rates.
4. tests holds 23 tests covering the 300 row manifest, nukta letters, Bangla digits, joiner marks, punctuation, swaps, missing words and extra words.
5. results holds no result file on 15 Dec 2026, so this README reports no accuracy number.

## Next step

Model runs start only after the Common Voice access question is settled or the first version scope is recorded as FLEURS only with that limit stated.
No public post will point here until a live demo, green CI and a README table with real results all exist.

## Licence notes

Code in this repo uses the MIT licence in LICENSE.
FLEURS data uses CC BY 4.0, so attribution to the FLEURS authors stays in data/DATA.md.
Common Voice language data uses CC0, with a condition that users must not try to determine speaker identity.
