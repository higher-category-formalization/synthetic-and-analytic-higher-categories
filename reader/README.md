# HTT Reader · proposal and offline prototype

A mathematician should be able to start at a printed reference, understand
the exact claim and find a reusable declaration or a counterexample.
The first route runs from the section test (4.1.1.1) to Joyal’s Theorem A
(4.1.3.1) to filtered diagonals (5.3.1.22). Compare the literal reading and
the fixed-section repair at 2.1.2.11.

From a Hub checkout with the Book submodule initialized, choose a new file.

```sh
python3 scripts/htt_reader.py /tmp/reader.html
# Optionally join a local checkout of the public organization profile
python3 scripts/htt_reader.py /tmp/reader-reports.html --profile /path/to/.github
```

Open the file locally. Search by reference, declaration, keyword or linked
issue number. Bookmark a fragment such as `#4.1.3.1`. All search and reading
work offline. Following an external evidence link requires internet access.

## Evidence and revision policy

- Read the committed Hub gitlink and Book objects, including the ledger.
  Short-name links are lexical leads. Ambiguous names stay unlinked.
- Join only explicit HTT references in the Findings passage column.
  An issue is a report. The join infers no resolution, range expansion,
  endorsement or human check. Some reports will have no match.
- Four editorial outlines are pinned drafts. Authors can generate the
  surrounding pages automatically. A new Book pin suppresses the guides
  until the statements, examples, proof steps and related links are rechecked.
  The related links are a reading path. For example both directions of
  5.3.1.22 invoke 4.1.3.1, while 4.1.3.2 is a nearby alternative.
- For review, compare 4.1.3.1 with Chapter4/QuillenTheoremA.lean lines 62–111
  and the [locked shared proof](https://github.com/higher-category-formalization/lean-formalizations/blob/add9228c0df77a23adcc9653d123929c556bdde1/LeanFormalizations/Quasicategories/QuillenTheoremA.lean#L81-L101).
  Check 5.3.1.22 against Chapter5/DiagonalCofinal.lean lines 388–397 and
  543–560. Check 2.1.2.11 against Chapter2/SectionHomotopies.lean lines
  65–71 and 221–395. No human verification is asserted.

## Decision before hosting

Pilot four tasks with readers. Find a hypothesis, follow a proof step into
Lean, locate a use of the theorem and distinguish a corrected statement from
its refuted source. Record failures and time per task. Accept the first public
snapshot only after reviewing these guides, checking links at the advertised
pins and reproducing the build. Keep the previous verified snapshot available.

A future static site could serve immutable revision directories and a
maintainer-selected current version. Add separate evidence links for build,
axiom audit, independent review and human source checks at matching revisions.
A dependency graph would need elaborated references and model-aware edges.
This proposal deploys nothing and creates no automatic publishing job.
