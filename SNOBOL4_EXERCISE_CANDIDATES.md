# SNOBOL4 Exercise Candidates

This shortlist is based on a review of the 143 exercise specifications in
[exercism/problem-specifications](https://github.com/exercism/problem-specifications/tree/main/exercises).
It prioritizes tasks that benefit from SNOBOL4's pattern matching, string
scanning and transformation, and straightforward table-driven lookups.
Exercises already implemented in this track are omitted.

## Strong fits

| Exercise | Why it fits |
| --- | --- |
| [Anagram](https://github.com/exercism/problem-specifications/tree/main/exercises/anagram) | Normalize words and compare their character counts. |
| [Atbash Cipher](https://github.com/exercism/problem-specifications/tree/main/exercises/atbash-cipher) | Character-class matching and substitution while preserving digits and grouping output. |
| [Crypto Square](https://github.com/exercism/problem-specifications/tree/main/exercises/crypto-square) | Normalize text, arrange it into rows, then transform it by columns. |
| [Hamming](https://github.com/exercism/problem-specifications/tree/main/exercises/hamming) | Scan two strings position by position and count differences. |
| [ISBN Verifier](https://github.com/exercism/problem-specifications/tree/main/exercises/isbn-verifier) | Strip separators, validate the character pattern, and calculate a checksum. |
| [Luhn](https://github.com/exercism/problem-specifications/tree/main/exercises/luhn) | Normalize and scan a digit string to validate its checksum. |
| [Matching Brackets](https://github.com/exercism/problem-specifications/tree/main/exercises/matching-brackets) | Scan characters, ignore unrelated text, and track nested delimiters. |
| [Micro Blog](https://github.com/exercism/problem-specifications/tree/main/exercises/micro-blog) | Process text with length and word-boundary rules. |
| [Nucleotide Count](https://github.com/exercism/problem-specifications/tree/main/exercises/nucleotide-count) | Validate a character alphabet and tally each symbol. |
| [Nucleotide Codons](https://github.com/exercism/problem-specifications/tree/main/exercises/nucleotide-codons) | Match short nucleotide sequences against a translation table. |
| [OCR Numbers](https://github.com/exercism/problem-specifications/tree/main/exercises/ocr-numbers) | Recognize fixed-width digit patterns in multiline text. |
| [Phone Number](https://github.com/exercism/problem-specifications/tree/main/exercises/phone-number) | Normalize punctuation and whitespace, then validate positional digit constraints. |
| [Pig Latin](https://github.com/exercism/problem-specifications/tree/main/exercises/pig-latin) | Identify vowel/consonant prefixes, including `qu`, and move matched text. |
| [Protein Translation](https://github.com/exercism/problem-specifications/tree/main/exercises/protein-translation) | Scan codons in fixed-size groups and use a mapping table with stop conditions. |
| [Rail Fence Cipher](https://github.com/exercism/problem-specifications/tree/main/exercises/rail-fence-cipher) | Transform text by scanning and distributing characters across rails. |
| [RNA Transcription](https://github.com/exercism/problem-specifications/tree/main/exercises/rna-transcription) | Validate and translate a string character by character. |
| [Rotational Cipher](https://github.com/exercism/problem-specifications/tree/main/exercises/rotational-cipher) | Match letters and apply a position-based substitution while leaving other characters intact. |
| [Run-Length Encoding](https://github.com/exercism/problem-specifications/tree/main/exercises/run-length-encoding) | Detect repeated runs and encode or decode them with patterns. |
| [Scrabble Score](https://github.com/exercism/problem-specifications/tree/main/exercises/scrabble-score) | Normalize letters and accumulate scores from a lookup table. |
| [Series](https://github.com/exercism/problem-specifications/tree/main/exercises/series) | Extract consecutive substrings from a digit string. |
| [Word Count](https://github.com/exercism/problem-specifications/tree/main/exercises/word-count) | Tokenize text across punctuation and whitespace while preserving contractions. |

## Good fits with additional parsing or numeric logic

| Exercise | Why it fits |
| --- | --- |
| [Forth](https://github.com/exercism/problem-specifications/tree/main/exercises/forth) | Tokenize words and evaluate a small stack machine; user-defined words add dictionary and expansion complexity. |
| [Grep](https://github.com/exercism/problem-specifications/tree/main/exercises/grep) | Line-oriented searching fits pattern processing; file and flag handling add interface work. |
| [Wordy](https://github.com/exercism/problem-specifications/tree/main/exercises/wordy) | Parse a small natural-language arithmetic grammar and evaluate operations in order. |
| [Markdown](https://github.com/exercism/problem-specifications/tree/main/exercises/markdown) | Convert inline and block syntax to HTML; a useful parser exercise, though broader in scope. |
| [SGF Parsing](https://github.com/exercism/problem-specifications/tree/main/exercises/sgf-parsing) | Parse nested structured text; pattern matching helps, but recursion and tree representation add complexity. |
| [Transpose](https://github.com/exercism/problem-specifications/tree/main/exercises/transpose) | Split rows and reshape text into columns, including uneven lines. |
| [Roman Numerals](https://github.com/exercism/problem-specifications/tree/main/exercises/roman-numerals) | Format numbers using ordered symbol patterns and string concatenation. |
| [All Your Base](https://github.com/exercism/problem-specifications/tree/main/exercises/all-your-base) | Validate and convert digit sequences between bases. |
| [Binary](https://github.com/exercism/problem-specifications/tree/main/exercises/binary) | Validate a numeric string and convert it using positional values. |
| [Hexadecimal](https://github.com/exercism/problem-specifications/tree/main/exercises/hexadecimal) | Validate digit characters and convert a string to a number. |
| [Octal](https://github.com/exercism/problem-specifications/tree/main/exercises/octal) | Validate and convert an octal digit string. |
| [Trinary](https://github.com/exercism/problem-specifications/tree/main/exercises/trinary) | Validate and convert a trinary digit string. |
| [Say](https://github.com/exercism/problem-specifications/tree/main/exercises/say) | Convert numeric ranges into formatted English phrases. |

The second group is still suitable for SNOBOL4, but exercises in the first
group make more direct use of its string and pattern-oriented strengths.
