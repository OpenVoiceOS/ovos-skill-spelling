# Languages
<!-- agent-hint
covers: the languages of the skill, one request for each, the state of the spoken lines
source: locale/
generated: no
verify: python3 docs/check_examples.py
see: docs/voice-commands.md
-->

This page lists the languages of the skill, with one request for each.

Put your word in place of `{word}`. Text in `[ ]` is optional.

The column "Spoken lines" shows the state of the `.dialog` files.
"Machine translation" means that the files carry the line `# machine translation from en-US, unvouched`.
"No mark" means that the files do not carry that line.
The column "Pronoun list" shows if the language has a `word.blacklist` file.

| Language | Request | Spoken lines | Pronoun list |
| --- | --- | --- | --- |
| pt-PT | `soletra {word}` | machine translation | yes |
| pt-BR | `[a] soletração de [a palavra] {word}` | machine translation | yes |
| es-CO | `deletrea {word}` | machine translation | yes |
| fr-FR | `épelle {word}` | machine translation | yes |
| it-IT | `[l'] ortografia di [la parola] {word}` | machine translation | yes |
| de-DE | `buchstabiere {word}` | machine translation | yes |
| nl-NL | `hoe zeg je [het woord] {word} letter voor letter` | machine translation | yes |
| da-DK | `stav {word}` | no mark | yes |
| kab | `tira n [wawal] {word}` | no mark | no |
| hi-IN | not supported | | |
| bn-IN | not supported | | |
| mwr | not supported | | |
| ca-ES | `lletreja {word}` | machine translation | yes |
| en-US | `[the] spelling of [the word] {word}` | no mark | yes |
| es-ES | `deletrea {word}` | machine translation | yes |
| eu-ES | `letreiatu {word}` | machine translation | yes |
| fa-IR | `هجی کلمه {word}` | no mark | yes |
| gl-ES | `soletrear {word}` | machine translation | yes |
| oc-FR | `espèla {word}` | machine translation | yes |
| pl-PL | `przeliteruj {word}` | no mark | yes |
| ru-RU | `как пишется слово {word}` | no mark | yes |
| sv-SE | `stavningen av [ordet] {word}` | machine translation | yes |

To see all the templates of a language, read `locale/<language>/spell.intent`.

The skill registers its intent for the `lang` of your `mycroft.conf` and for each language in `secondary_langs`.

---
[← Prev](voice-commands.md) · [Home](index.md)
