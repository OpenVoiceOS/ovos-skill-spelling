# Spelling
<!-- agent-hint
covers: what the spelling skill does, how to install it, what to say, settings
source: __init__.py, pyproject.toml, locale/
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill spells a word aloud.
It also sends the word to the face plate of a device such as the Mark 1.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-spelling
```

The stable release on PyPI does not ask for a missing word and does not use the `spell.intent` sentences, so the command permits a prerelease.

Run the command in the environment that runs OpenVoiceOS, then restart OpenVoiceOS.
The skill needs no API key, and its code calls no network service.
The skill ID is `skill-ovos-spelling.openvoiceos`.

## What to say

| You say | Result | It answers |
| --- | --- | --- |
| "spell banana" | The skill spells the word. | `B; A; N; A; N; A` |
| "how do you spell cat" | The skill spells the word. | `C; A; T` |
| "how do you spell it" | The skill asks for the word. | "What word would you like me to spell?" or "Which word should I spell?" |

You can also say "what is the spelling of bureaucracy" or "give me the spelling of onomatopoeia".

In other languages, put your word in place of `{word}`: `soletra {word}` (pt-PT), `épelle {word}` (fr-FR), `buchstabiere {word}` (de-DE).

## Settings

The skill has no settings.

## Documentation

| Page | What you get there |
| --- | --- |
| [Voice commands](docs/voice-commands.md) | The sentences, the follow-up question and the phrases that the skill leaves alone. |
| [Languages](docs/languages.md) | One request for each language. |
| [OVOS technical manual: skill examples](https://openvoiceos.github.io/beta-technical-manual/skill-examples-fun/) | The spelling skill next to other OVOS skills. |

## Credits

Mycroft AI (@MycroftAI)

## License

[Apache-2.0](LICENSE)
