# Ten other wordings

**We retested five of our own findings. They survived new questions, but two of them shrank or fell apart when we reworded the evidence.**

Most small studies of AI models use one wording. If the result depends on that wording, the study is about a sentence and not about the model. So we reworded our own studies and ran them again.

[Read the paper (PDF)](paper/ten_other_wordings.pdf). Haiku and Sonnet are Anthropic's Claude models. Luna and Terra are OpenAI's GPT models.

## New questions change little

We reworded the instruction ten times. All 39 rewordings of the four positive findings kept their direction, and all ten kept the "no effect" finding close to zero.

<img src="figures/ten-other-wordings-fig1_findings.png" alt="New questions change little" width="680">

*Each dot is one rewording. Dots that stay on the same side of zero mean that the finding held.*

## New evidence changes a lot

We had reported that AI readers miss a test that does not name its version. With our phrase, "the assistant", they noticed in 5 of 60 cases. With "our AI assistant", they noticed in 53 of 60.

<img src="figures/ten-other-wordings-fig3_phrases.png" alt="New evidence changes a lot" width="680">

*The version is missing in every row. When it was given, models raised a false alarm in only 10 of 300 cases.*

## A second finding shrank

We had reported that models treat human help during a test as a safety feature. Four other ways to describe the help gave the mistake less often.

<img src="figures/ten-other-wordings-fig4_help.png" alt="A second finding shrank" width="680">

*Orange is our first sentence. Purple bars are the new ones.*

## An average can hide a split

Luna and Terra trusted a report with no number more than one that admitted to 20 attempts, in all 11 wordings. Haiku did the opposite in all 11.

<img src="figures/ten-other-wordings-fig5_no_number.png" alt="An average can hide a split" width="680">

*Right of the line means that the missing number was trusted more.*

## What we corrected

Three earlier projects now carry a correction: [right-claim-wrong-evidence](https://github.com/VishnuR23/right-claim-wrong-evidence), [apples-and-oranges](https://github.com/VishnuR23/apples-and-oranges) and [zero-of-twenty](https://github.com/VishnuR23/zero-of-twenty).

## Limits

Five findings, all ours; 20 tasks per wording; two or three models at low reasoning effort; marks by AI models.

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

<!-- series -->
## More from this series

- [Apples and oranges](https://github.com/VishnuR23/apples-and-oranges): AI models rarely fall for unfair safety comparisons, except when a person was helping
- [What the approve button doesn't say](https://github.com/VishnuR23/approve-button): Claude agents mention side effects before you approve, unless eight actions share two sentences
- [One trader, one fake price](https://github.com/VishnuR23/fake-market-price): One small fake trade still moves AI forecasts part of the way
- [What gets lost when AI summarises safety reports](https://github.com/VishnuR23/lost-in-summary): AI summaries of safety reports keep the good news and drop the caveats
- ["Minor clarifications"](https://github.com/VishnuR23/minor-clarifications): AI models spot a weakened safety promise, but a short summary may not mention it
- [Does a model go easier on its own lab?](https://github.com/VishnuR23/own-lab-leniency): No sign that AI models go easier on the company that made them
- [Poisoned at the paste](https://github.com/VishnuR23/poisoned-paste): Pasting someone else's message into a request can put an attacker's step in an agent's plan
- [The price of letting agents look around](https://github.com/VishnuR23/price-of-looking): Agents can look inside your own files almost for free, and leaks come from steps that reach outside
- [Reviewing in bulk](https://github.com/VishnuR23/reviewing-in-bulk): An AI can check 100 actions in one call about as well as one by one, but 400 is risky
- [Right claim, missing evidence](https://github.com/VishnuR23/right-claim-wrong-evidence): AI readers catch wrong evidence every time, but may miss evidence that leaves a detail out
- [Same incident, three laws](https://github.com/VishnuR23/same-incident-three-laws): With the legal text AI models agree on what to report, and from memory they often don't
- [The warning that never reaches you](https://github.com/VishnuR23/warning-never-reaches): When a helper agent reports something suspicious, the lead agent may not tell you
- [Zero out of twenty](https://github.com/VishnuR23/zero-of-twenty): AI models know that "no failures in 20 tries" proves little
