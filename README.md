# A line of Ovid on the ramp at Herculaneum? CIL IV 10695

**This work was done by an AI system (Claude, Anthropic) under the owner's direction. No specialist has checked it. Corrections are welcome through GitHub issues.**

**This is a conjecture about a disputed reading, not an established identification.** The editors doubted several words of the printed text, including *pastores*, on which much of the argument rests.


**Claim.** The graffito CIL IV 10695 (= EDR140980), printed as *Quam mita vis pastores ateque caste monit erga pugiles*, may be an imperfect copy of Ovid, *Metamorphoses* 3.408, *quem neque pastores neque pastae monte capellae*, from the description of the spring of Narcissus. Of the 41 letters of the verse we see 32 in place, 6 are unclear and 3 differ. No other wall text of its length comes as close to any line of Latin verse in our collection.

Status on 29 December 2026: a proposal, not peer-reviewed. The original has not been seen, and no epigraphist has checked the reading.

## Check it in five minutes

Open the drawings and photographs in the [AGP record](https://ancientgraffiti.org/Graffiti/graffito/AGP-EDR140980) and go through `data/letters.csv` letter by letter.

## Folders

| Folder | Content |
|---|---|
| `article/` | note in English (.docx, .pdf), Russian translation |
| `data/` | reading letter by letter and word by word; scores of the control texts; shuffled texts; see `data/README.md` |
| `code/` | programs of the control, from the download of the sources to the tables |
| `documents/` | `sources.csv`; translation of the passage |
| `verification/` | report of an independent check |

## Repeat it

`bash code/run_all.sh` in a copy of this folder: Python 3.12 or later, git, curl; downloads about 0.6 GB of public texts (pinned versions), then 20 minutes on 4 cores. Compare with `code/expected_output.txt`.

## How sure are we?

It is a conjecture. For it: the similarity of the *printed* text to the verse (0.630; best of 996 other texts 0.605), the order of the words, and the strokes of the second word, which allow *neque*. Against it, first of all: the editors write "pro PASTORES, fortasse CASTALES vel CASTORES" and call *vis*, *erga* and *pugiles* doubtful. **Without *pastores* the plain measure puts a line of Horace (0.474) ahead of Ovid (0.462)**; only with a discount for letters confused in cursive is Ovid first again (0.635 against 0.605).

We found no earlier identification (searches of 24 and 25 December 2026). Gaps: CIL IV Suppl. 4.3 (2023) seen only through a review, Solin 1973, Cugusi 1985, Varone's *Imagines* (2012), the live EDR and EDCS records, Trismegistos.

## Against it, and not checked

*Quam* for *quem*, *ateque* for *neque* and an extra I are unexplained. The end is damaged. We knew the verse when we read the strokes. One unrelated graffito reaches 0.605 by accident, so similarity alone proves little. Not seen: the wall, CIL IV Suppl. 4.3 (2023), Varone's *Imagines* (2012), Solin 1973, Cugusi 1985, the live EDR and EDCS records.

## Pictures that are not here

The CIL drawing, the drawing of 2016 and the photographs carry a ban on reproduction. Our schematic of the strokes (figure 1 of the draft) was redrawn after them, so it is left out of this public copy as well. See the [AGP record](https://ancientgraffiti.org/Graffiti/graffito/AGP-EDR140980); our reading letter by letter is in `data/letters.csv`.

## Citation and licence

See `CITATION.cff` and `LICENSE.md`. Text, search, programs and readings were made by Claude (Anthropic); Megachesya (independent researcher) set the task and is responsible for publication.
