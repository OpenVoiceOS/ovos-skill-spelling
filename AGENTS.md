# AGENTS.md

This repository is the OpenVoiceOS skill that spells a word aloud.
The package is `ovos-skill-spelling`. The skill ID is `skill-ovos-spelling.openvoiceos`.

## Map

| Path | Content |
| --- | --- |
| `__init__.py` | `SpellingSkill`: the `spell.intent` handler and the follow-up question |
| `locale/<lang>/` | `spell.intent`, `spell.blacklist`, `word.blacklist`, `dialog/`, `skill.json` |
| `pyproject.toml` | dependencies, the `opm.skill` entry point, package data |
| `version.py` | the version. The release workflow writes it. Do not edit it |
| `test/unittests/` | skill behaviour and locale rules |
| `test/end2end/` | intent routing with ovoscope, and the `.jsonl` utterance rows |
| `docs/` | user pages, and `check_examples.py`, which compares them with the files |

## Setup and checks

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/pytest test/unittests          # build-tests.yml and coverage.yml run all of test/
uvx ruff@0.15.22 check .                 # lint.yml
uv pip install --python .venv/bin/python --prerelease=allow -e '.[end2end]' ovos-core
.venv/bin/pytest test/end2end            # ovoscope.yml
python3 docs/check_examples.py
```

The workflow files are in `.github/workflows/`.
`test/conftest.py` skips `test/end2end/` when `ovoscope` is not installed.

## Rules that tests and workflows enforce

- A locale with `what_word.dialog` has a `no_word.dialog` that is not empty (`test_locale_dialog_parity.py`).
- Each form of each `spell.intent` line has a spelling word of its language and does not start with `{word}`. A locale with a `spell.intent` needs an entry in `SPELLING_WORDS` (`test_spell_intent_anchors.py`).
- A locale with an `.intent` file has `test/end2end/cross_skill_<lang>.jsonl`. It holds 30 rows or more from 8 skills or more, each with a `source_sha` of 40 characters (`test_cross_skill_negatives.py`).
- The routing checks in `test/end2end/` are a rate gate. The run fails when the routing rate is below `ovoscope_min_routing_rate` in `pyproject.toml`.
- The `en-US` locale must exist (`skill-check.yml`).
- A merge to `dev` publishes an alpha release (`release_workflow.yml`). A merge that changes only documentation publishes nothing.
