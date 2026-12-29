# Data dictionary

All tables: CSV, UTF-8, comma-separated, one header row.

## letters.csv
The 41 letters of *Met.* 3.408. `position` 1–41; `word_no`, `verse_word`, `letter_no`, `verse_letter`; `printed_word_cil`: the part of the printed text at this place; `letter_on_wall`: what we see in the drawings (empty: nothing assigned); `status`: match / unclear / different; `already_in_printed_text`: yes if the printed text has the same letter here; `note`. The letter E is written as two strokes, II.

## words.csv
The same by word: `proposed_reading`, numbers of letters `letters_in_place`, `letters_unclear`, `letters_different`.

## control_graffiti.csv
Every other CIL IV text of 38–56 letters in the EDCS snapshot, with the line of verse most similar to it. `edcs_id`, `publication`, `text` as in EDCS; `kind`: painted_notice (electoral and similar), other, known_verse (with a number in *Carmina Latina Epigraphica*), numerals (set aside); `letters`: length after normalisation; `sim_plain`, `plain_file`, `plain_line`: best similarity, source file and line, plain measure; `sim_plain_latin_library_only`: the same against the Latin Library lines alone; `sim_cursive`, `cursive_file`, `cursive_line`: with reduced cost for letters easily confused in cursive.
Similarity = 1 − edit distance / length of the longer string, between 0 and 1.

## target_matches.csv
The three best lines for the printed text of 10695, for the same without PASTORES, and for our reading, by both measures.

## wider_window_top.csv
The 40 best scores among all CIL IV texts of 34–60 letters (plain measure), including 10695 itself.

## shuffle_control.csv
2,000 random texts made from the printed text of 10695 (its words, or its letters, in random order) and their best similarity to any line.

Sources: inscriptions from EDCS through Zenodo 7072337 (CC BY 4.0); verse from the Latin Library (public domain) and Perseus (CC BY-SA 4.0). The verse files themselves are not included; `../code/1_fetch_sources.sh` downloads them.
