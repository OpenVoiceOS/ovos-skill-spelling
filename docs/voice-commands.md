# Voice commands
<!-- agent-hint
covers: the spell intent, the spelled output, the follow-up question, the suppression phrases
source: __init__.py, locale/en-US/spell.intent, locale/en-US/spell.blacklist, locale/en-US/dialog/
generated: no
verify: python3 docs/check_examples.py
see: docs/languages.md
-->

This page gives the sentences that the skill answers, and what the skill does with them.

## Example

You say "spell banana". The skill says `B; A; N; A; N; A`.

## The intent

The skill has one intent, `spell.intent`, with one slot, `{word}`.
The `en-US` file holds these templates:

```text
(how do you|how to|how would i) spell [(out|word|the word)] {word} [letter by letter] [for me]
(can|could|would) you spell [(out|word|the word)] {word} [letter by letter] [for me]
spell [(out|word|the word)] {word} [letter by letter] [for me]
how (is|are) {word} spelled [letter by letter]
[can you] (what is|what's|what) the spelling of {word}
[(can|could|would) you] (tell me|give me) the spelling of {word}
[the] spelling of [the word] {word}
```

Text in `[ ]` is optional. In `(a|b)`, you say one of the parts.
The intent engine of your device decides which utterance matches.

## How the skill spells

The skill puts `; ` between the characters of the word and makes them uppercase.
A space in a phrase is also a character.
The skill speaks the result and waits for the speech to end, for 15 seconds at most.

The skill also sends these messages, for a face plate such as the one of the Mark 1:

| Message | When | Purpose |
| --- | --- | --- |
| `enclosure.mouth.events.deactivate` | before the speech | stops the mouth movement |
| `enclosure.mouth.text` | before the speech | shows the word |
| `enclosure.mouth.events.activate` | after the wait | starts the mouth movement again |
| `enclosure.mouth.reset` | after the wait | clears the display |

## When the skill asks for the word

The skill asks when the intent gives no value for `{word}`.
For example, you say "how do you spell it".
The `word.blacklist` file of a language lists pronouns that must not fill the slot.

The skill asks "What word would you like me to spell?" or "Which word should I spell?".

```mermaid
flowchart TD
    A[The intent gives no word] --> B[The skill asks for the word]
    B --> C{Is the answer usable?}
    C -->|yes| D[The skill spells the word]
    C -->|no, first time| B
    C -->|no, second time| E[The skill gives up]
```

An answer is not usable in these cases:

- You give no answer.
- You say "cancel". This answer does not stop the question ([issue #108](https://github.com/OpenVoiceOS/ovos-skill-spelling/issues/108)).
- The answer is a word from `word.blacklist`, such as "it".

After the second unusable answer, the skill says "Sorry, I did not catch which word to spell." or "I still do not know which word you mean."

The skill removes the words around your answer.
It compares the answer with the `spell.intent` templates of your language and with `[the] word {word}`.
For example, the answer "the word banana" gives `banana`.
When no template matches, the whole answer is the word.

## Phrases that the skill leaves alone

The `en-US` file `spell.blacklist` lists phrases that suppress the intent.
The skill sends this list to the intent engine with the intent.

| Phrases | What the request wants |
| --- | --- |
| `spell check`, `spellcheck`, `spell checker`, `spell checking` | proofreading |
| `word of the day` | the word of the day |
| `wordnet`, `word net` | a definition |

---
[Home](index.md) · [Next →](languages.md)
