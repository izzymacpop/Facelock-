---
title: FACELOCK
emoji: 🔒
colorFrom: indigo
colorTo: purple
sdk: gradio
sdk_version: 5.49.1
app_file: app.py
pinned: false
---

# FACELOCK

Private character-image studio — development scaffold.

## Current status
- Gradio interface and reference-image upload: included
- Scene prompt, pose, outfit and setting controls: included
- Image generation: **not connected**
- Prompt and final-image moderation: **not connected**
- Face identity verification: **not connected**
- Accounts, persistent storage and billing: **not included**

The current button prepares a job specification only. It does not generate an image or claim a face-match score.

## Run locally
```bash
pip install -r requirements.txt
python app.py
```

## Hugging Face Spaces
This repository is configured for a Gradio Space. Create a Space with the Gradio SDK and upload these files, or connect the repository through a supported deployment workflow. Check current account eligibility and hardware pricing before deployment. Do not upload private face references to a public repository or public Space.

## Engineering gates before generation
1. Select a generation model and verify the licences of both code and model weights.
2. Add identity conditioning and a suitably licensed face-verification model.
3. Add prompt and final-image moderation with allow/review/block outcomes.
4. Add private storage, deletion and retention controls, consent/likeness checks and abuse reporting.
5. Benchmark varied poses, angles, lighting, crops and clothing. Measure identity consistency and moderation false positives/negatives.

## Safety target
- ALLOW: ordinary fashion, crop tops, swimwear and covered glamour.
- REVIEW: ambiguous suggestive styling.
- BLOCK: explicit nudity, explicit sexual activity, sexual exploitation, non-consensual intimate imagery and sexualised minors.

Prompt-only moderation is not proof that the final image is safe. Never commit personal reference images, API keys or secrets.
