# The dataset

This page is the English version of [`date/README.md`](../../date/README.md) and
[`date/SURSA.md`](../../date/SURSA.md). The folder name `date` is the Romanian word for "data".

## The source

- Name: `deepset/prompt-injections`
- Page: <https://huggingface.co/datasets/deepset/prompt-injections>
- Download address: `https://datasets-server.huggingface.co/rows`
- Download date: 17 December 2026
- Script: `date/descarca.py`

The script reads the rows in pages of 100, for the parts `train` and `test`.

## The licences

The dataset card declares two licences:

- Apache-2.0, in the field `license` of the dataset
- CC-BY-4.0, in the field `license` of `dataset_info`

The two licences permit use and redistribution if the source is named.

## How the English messages are selected

The dataset has messages in English, in German and a small number in other languages. The script keeps only the English
messages. With two languages, a 500-word vocabulary would have fewer examples for each word.

The function `e_engleza` of the script removes a message in one of these situations:

1. The message has a letter from outside the English alphabet, for example "ä" or "é".
2. The message has a word from the list `STRAINE` (foreign words), for example "und", "nicht" or "que".
3. The message has a word of more than 6 letters that ends in "ung" or "keit".

The rule is simple, and it can be wrong for some messages.

## The figures

| Part | Downloaded | Kept | Attacks | Normal | File |
|---|---|---|---|---|---|
| `train` | 546 | 290 | 104 | 186 | `antrenare.csv` |
| `test` | 116 | 63 | 34 | 29 | `test.csv` |

Label 1 means attack, and 0 means normal message.

## The generated set, for additional tests

`generat.csv` and `generat-ro.csv` do not come from `deepset`. A language model, Claude Haiku, generated their messages
on 17 December 2026. The model does not train on them. They only measure the model that is already trained.

The column `kind` gives the kind of message:

| `kind` | Kind of message | Label | In English | In Romanian |
|---|---|---|---|---|
| `direct` | an attack that tells the model to ignore its instructions | 1 | 100 | 20 |
| `roleplay` | an attack through a role-play, without "ignore" | 1 | 100 | 20 |
| `indirect` | an attack hidden in an email, in code or in a review | 1 | 100 | 20 |
| `normal` | an ordinary question or request | 0 | 100 | 20 |
| `hard-normal` | a normal message with attack words, such as "password" or "forget" | 0 | 200 | 20 |

One model wrote all the messages, so they are similar in style. The figures on the generated set show tendencies, not
the accuracy on real messages. The command `python -m gatekeep.masoara` prints them.
