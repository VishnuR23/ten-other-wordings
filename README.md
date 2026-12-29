# Ten other wordings

Most small studies of AI models use one wording. This project takes five findings from our own recent studies and checks whether they survive other wordings.

**Paper:** [paper/ten_other_wordings.pdf](paper/ten_other_wordings.pdf)

![Main result](figures/ten-other-wordings-fig1_findings.png)

- **New questions change little.** All 39 rewordings of the instruction kept the direction of the four positive findings, and all ten kept the null close to zero.
- **New evidence changes a lot.** We had reported that AI readers miss a test that does not name its version. With our phrase, "the assistant", they caught it in 5 of 60 cases. With "our AI assistant" they caught it in 53 of 60.
- **An average can hide a split.** One finding held for two GPT models and was slightly reversed for Claude Haiku in all 11 wordings.
- **Corrections.** Three earlier papers now say this: [right-claim-wrong-evidence](https://github.com/VishnuR23/right-claim-wrong-evidence), [apples-and-oranges](https://github.com/VishnuR23/apples-and-oranges) and [zero-of-twenty](https://github.com/VishnuR23/zero-of-twenty).

Limits: five findings, all ours; 20 tasks per wording; two or three models at low reasoning effort; marks by AI models.

## What is here

- `paper/`: the paper and the script that builds it
- `PLAN.md`, `CHANGES.md`: the plan written before the main run (not registered with an outside service), and what changed after it
- `effects.py`: the five findings as tasks and scores; `material.py`: the reworded evidence
- `reword.py`, `data/wordings.json`: how the rewordings were made, and all of them
- `run.py`, `followup.py`: the main run and the unplanned check
- `cache/`, `results/`: every model reply with its prompt and cost, parsed replies and analysis

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py main
python followup.py
python analyze.py
python figures.py
python paper/build.py
```

This uses the saved replies, so it needs no API keys.

## Disclosure

Claude, an AI model made by Anthropic, wrote the code, the new evidence sentences, the analysis and the first draft of the paper under the author's direction. It also built the five studies that are retested. Some of the tested models are Claude models.
