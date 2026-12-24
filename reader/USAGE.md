# Search the HTT Reader offline

[Read three results on GitHub](README.md) without installing anything. To
search the complete ledger, use a Hub checkout with the Book submodule
initialized. Choose an output file that does not exist.

```sh
git submodule update --init external/higher-topos-theory
python3 scripts/htt_reader.py /tmp/reader.html
# Optionally include a local checkout of the public organization profile
python3 scripts/htt_reader.py /tmp/reader-reports.html --profile /path/to/.github
```

Open the HTML file locally. Search by reference, declaration, keyword or
linked issue number. Bookmark `#read`, `#path-2` or `#4.1.3.1`. Search and
reading work offline. External links require internet access.

## Read the checks

The ledger records the scope achieved for a numbered entry. A corrected
implication can have a checked proof while the printed claim stays
`refuted`. A construction can compile while its row remains `planned`.

| Field | What the link documents |
|---|---|
| Lean check | A build, test, axiom check or counterexample for the scope described in that record. |
| Independent review | A separate reviewer’s examination of a specified change or finding. This can be an AI agent. Check the revision and any qualifications. |
| Human source check | A person's comparison with the cited passage. The outcome applies to the reported discrepancy. It may be supported, partial, disputed or inconclusive. |

“No separate record here” describes the Reader’s evidence. No conclusion
about missing checks elsewhere follows. A Book build covers the combined
tree. It cannot by itself certify that all clauses match the printed text.
The Reader performs no Lean runs and makes no approval decisions.

## Trace the evidence

- `checks.json` records selected public checks. The build record comes from
  [Batch 11](https://github.com/higher-category-formalization/higher-topos-theory/pull/1877).
  Compare the Git trees of the tested commit and Book pin before renewing it.
  Individual reviews apply to their linked revision, even if a later file
  bears the same name. The [scope note for 5.5.3.1](https://github.com/higher-category-formalization/higher-topos-theory/pull/1551#issuecomment-7989745264)
  explains why the original review alone would be misleading.
- The example for [report #355](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/355#issuecomment-7892026179)
  uses the [proposed Findings classification](https://github.com/higher-category-formalization/.github/blob/26867bb9fe7a85a88c182656df4b2eed7171014d/profile/finding/README.md).
  No reviewer names are imported. No check is inferred from a login,
  issue closure, label, mention or ledger status.
- With `--profile`, the Reader reads committed objects at the profile's
  `HEAD`. It joins explicit HTT references from the passage columns of
  `profile/FINDINGS.md` and the structured source table in
  `profile/finding/README.md`. The latter's Checks column supplies
  report evidence where available and supersedes the example human record.
  Earlier profiles without this column still supply links.
  The filters count **entries**. A single report can name several entries,
  and several reports can concern one entry. The counts cannot estimate
  correctness across the Book.
- The generator reads the committed Hub gitlink. A different pin hides the
  old paths, outlines and curated Book checks until rechecked. Report links
  from a supplied profile describe the findings at that profile revision.
  Short-name links to declarations are lexical leads. Confirm the namespace,
  universes and assumptions in Lean.

## Maintain the reading paths

`guides.json` holds five editorial outlines and three paths. Verify
citations at the new Book pin, including the two uses of Theorem A and
the direction of the accessibility comparison. Check the [shared proof](https://github.com/higher-category-formalization/lean-formalizations/blob/add9228c0df77a23adcc9653d123929c556bdde1/LeanFormalizations/Quasicategories/QuillenTheoremA.lean#L81-L101)
against the Book's locked dependency. Keep exact review links and scope in
`checks.json`. Generate the GitHub page and inspect the diff before replacing
the previous snapshot.

```sh
python3 scripts/htt_reader.py /tmp/htt-results.md --highlights
diff -u reader/README.md /tmp/htt-results.md
python3 -m unittest discover -s scripts -p test_htt_reader.py
```

The GitHub page remains a dated snapshot when the Hub advances. No site,
background publication or automatic transfer of credit is configured.
