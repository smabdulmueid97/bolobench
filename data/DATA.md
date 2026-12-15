# Data notes checked on 15 Dec 2026

## FLEURS Bangla

Source checked on 15 Dec 2026: https://huggingface.co/datasets/google/fleurs/blob/c6cda4f4fb1a8a049858fe4b23842a422add8e91/README.md
Dataset page named on that card: https://huggingface.co/datasets/google/fleurs
Licence on the card is CC BY 4.0, shown in card metadata with the identifier cc-by-4.0.
Attribution stays with the FLEURS authors named on the card, and the paper link on the card is https://arxiv.org/abs/2205.12446
Revision checked through the Hugging Face dataset API on 15 Dec 2026 was 70bb2e84b976b7e960aa89f1c648e09c59f894dd, last modified 15 May 2026.
The Bangla configuration is bn_in, and the test metadata file is data/bn_in/test.tsv inside that dataset.
Download on 15 Dec 2026 took only test.tsv at 1089017 bytes, with 920 rows and 7 columns per row.
Audio was not downloaded, and the test audio archive listed at 659700249 bytes stayed on the dataset host.
Manifest data/manifest_fleurs_bn.csv holds 300 rows picked from the 920 test rows with seed 20261215.
Picking used Python random.Random with seed 20261215, sampled 300 rows in file order, then sorted the picked rows by clip file name.
Each manifest row stores clip_file, sentence_id, reference_text and num_samples, with no audio and no speaker name.
No terms acceptance, gated access or login blocked the metadata download on 15 Dec 2026.
Rows were split on tab characters for sampling because 6 of the 920 rows carry quoted text that shifts columns under quote aware parsing.

## Common Voice Bangla

Source checked on 15 Dec 2026: https://common-voice.github.io/common-voice-docs/en/datasets/
Download home named there is Mozilla Data Collective at https://datacollective.mozillafoundation.org/
Official docs say that as of Common Voice 23.0, all Common Voice datasets are exclusively available through Mozilla Data Collective.
Latest release post checked on 15 Dec 2026 is https://community.mozilladatacollective.com/commonvoice-27/
That post names Scripted Speech v27.0 across 295 languages, published 21 Sep 2026.
Licence in official docs is CC0 for language datasets, with a warning to check the licence shown for the exact dataset downloaded.
Official docs also state a condition in plain words: users agree to not attempt to determine the identity of speakers.
Access guidance checked on 15 Dec 2026 is https://community.mozilladatacollective.com/fine-tune-a-speech-to-text-model-for-any-language-including-yours/
That guidance says a free Mozilla Data Collective account and API key are needed, and dataset terms must be accepted on the platform before API download.
Terms summary checked on 15 Dec 2026 is https://community.mozilladatacollective.com/faq-what-are-the-main-points-of-the-mdc-terms-of-use/
Download stopped on 15 Dec 2026 because account creation, API key creation and dataset terms acceptance belong to the account holder.
No Common Voice audio, test split, clip identifier or manifest was downloaded or invented on 15 Dec 2026.
Next access step is account holder acceptance on Mozilla Data Collective, then a fresh licence and version check on the exact Bangla listing before download.
