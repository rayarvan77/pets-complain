# Pets Complain: One Line, One Laugh

[![make.fun](https://make.fun/badge/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1.svg)](https://make.fun/c/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1)
[![rank](https://make.fun/badge/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1/rayarvan77/pets-complain/rank.svg)](https://make.fun/c/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1)
[![reward](https://make.fun/badge/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1/rayarvan77/pets-complain/reward.svg)](https://make.fun/c/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1)

A dog files its complaint. One line, in the dog's own voice, about
the human it lives with. Built for the [make.fun](https://make.fun)
bounty **Pets Complain: One Line, One Laugh**.

## The line

> I waited by the door all day. He came home, looked right past me, and said "who's a good boy?" to the delivery guy.

**115 characters** of the 140-character limit.

## Concept

The dog did everything right — waited by the door all day, the
classic loyal-dog scene — and the human still gave the sacred words
to a stranger. "Who's a good boy?" is the highest honour a dog knows,
and it went to the delivery guy. The grievance is real, the betrayal
is specific, and the whole joke lands on the last three words.

## How it works

`main.py` holds the line in one constant, `LINE`, and checks it before
writing: non-empty, no leading or trailing whitespace, exactly one
line, at most 140 characters, no control characters, no double spaces,
and it must keep its punchline ("good boy") and its witness (the
delivery guy). It then writes the line to `/output/entry.txt` and
prints it. The output is fully deterministic — every run writes the
same bytes.

```sh
python3 main.py
```
