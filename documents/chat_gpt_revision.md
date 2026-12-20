Here is the next narrowly scoped revision specification. It addresses only the remaining issues identified in `manuscript(8)`, with particular care not to reopen the SSA methodology or expand the simulation programme.

# Final Corrective Revision — Manuscript(8)

## Objective

Make the remaining corrections identified in the review of `manuscript(8)`.

This is a corrective pass, not a methodological revision. The SSA window-selection explanation is now mathematically sound. Preserve it, with only the small clarifications and cleanup specified below.

Do not redesign the SSA initialization, change thresholds, introduce new selection criteria, or expand the simulation studies.

Inspect the actual software implementation wherever requested. Do not infer implementation behaviour from the manuscript.

---

## 1. SSA window selection: final editorial cleanup and implementation verification

**Location:** Section 2.1, page 5; related implementation and documentation.

The revised explanation correctly establishes:

[\
\rho_L = \frac{\lambda_L}{\sum\_{j=1}^{L}\lambda_j}\
\leq \frac{1}{L}.\
]

It also correctly explains that with (\tau=0.10), the stopping condition is guaranteed for (L>10), regardless of spectral shape.

Do not change this mathematical explanation or attempt to defend the threshold as a general adaptive spectral criterion.

### 1.1 Remove duplicated explanation

The end of the current SSA discussion repeats the point that the selected window is a deterministic initialization rather than an optimal window or evidence of the underlying process.

Retain the complete explanation in the main window-selection paragraph.

Remove the redundant subsequent sentence beginning:

> The resulting eigenspectrum is used by the ordered process-assessment procedure described below\...

More precisely, retain any genuinely necessary citation to the SSA literature or implementation reference, but remove the repeated claims that:

- the window is a bounded deterministic initialization;
- it is not an optimal window;
- it is not evidence of the underlying data-generating process;
- the analyst may override it.

These points have already been established immediately above.

Do not remove the transition into Section 2.2 or any citation needed to support the process-assessment procedure.

### 1.2 Clarify the doubling constraint

Inspect the actual implementation and ensure the prose describes the distinction between:

- the admissible window range: (2 \leq L \leq N/2);
- the initial cadence-based window;
- the condition for allowing another doubling: (2L \leq N/2).

The manuscript should make clear that the implementation does not reduce an initial window to fit the admissible range, while further doubling is allowed only if the doubled window remains within the upper bound.

Use wording along these lines, provided it matches the implementation:

> The initial cadence-based window is not reduced if it falls outside the admissible range. Subsequent doubling is permitted only when the doubled window does not exceed (N/2).

Avoid implying that the upper bound automatically clamps or repairs an invalid initial value.

### 1.3 Verify out-of-range initial-window behaviour

Inspect the source code that computes and passes the initial SSA window.

Determine exactly what happens if the initial value violates either bound:

[\
L < 2 \quad \text{or} \quad L > N/2.\
]

Establish whether the software:

1. rejects the value with an explicit validation error;
2. returns a structured failure or diagnostic;
3. passes it to the SSA implementation and relies on a downstream exception;
4. handles it through another documented mechanism.

Do not assume that the manuscript's statement that no explicit clamp or reduction occurs means the behaviour is safe.

If the software already handles invalid windows cleanly:

- document the behaviour in the appropriate user-facing documentation;
- add a concise sentence to the manuscript if the behaviour is relevant to understanding the initialization.

If invalid values currently cause an opaque downstream failure:

- add deliberate validation at the appropriate boundary;
- provide a clear error explaining the admissible range;
- add a focused test for each invalid boundary;
- do not silently clamp or reduce the value unless that is already the intended software contract.

If a change to the software contract is necessary, report it separately in the change log.

### 1.4 Acceptance criteria

This section is complete when:

- The mathematical explanation remains unchanged and correct.
- The duplicated explanation has been removed.
- The initial-window and subsequent-doubling constraints are clearly distinguished.
- Out-of-range initial-window behaviour has been inspected in the implementation.
- The manuscript, implementation, tests, and user-facing documentation agree.
- No claim of general adaptive or optimal SSA window selection has been reintroduced.

---

## 2. Persistence-cutoff sensitivity: correct the remaining wording

**Location:** Page 17, Worked persistence-cutoff sensitivity.

The current text correctly says that none of the tested alternatives meets the predeclared false-structure criterion and that no alternative cutoff was selected.

However, the next paragraph says:

> The selected value is valid only for the stated series length, SNR, processes, and error costs.

This is inconsistent because no alternative value was selected.

Replace it with:

> The default value is retained as an operating choice for the stated example; it has not been validated for general use. Users should repeat the procedure with representative series and their own application thresholds.

Preserve the existing explanation of the decision rule and the reported results.

Do not imply that the default has passed the predeclared criterion. It has not.

### 2.1 Verify that the cutoff parameter is actually propagated

Table 7 reports identical results for all three settings:

| Setting      | AR(1) false structure | Mixed to structure |
| ------------ | --------------------- | ------------------ |
| Stricter 6.0 | 12/200                | 200/200            |
| Default 5.0  | 12/200                | 200/200            |
| Looser 4.0   | 12/200                | 200/200            |

Identical results may be legitimate, but verify that the experiment actually varies the intended parameter.

Inspect:

- the sensitivity experiment script;
- the configuration or function argument receiving the cutoff;
- the downstream decision rule using that cutoff;
- the paired-seed execution logic;
- the raw experiment outputs and summary-generation code.

Confirm that 6.0, 5.0, and 4.0 are actually passed through to the intended decision rule and that no default value overwrites the supplied setting.

Check whether the equality of results is explained by the tested cases or whether it reflects a parameter-propagation defect.

### 2.2 If parameter propagation is correct

If the cutoff is correctly varied:

- leave Table 7 unchanged;
- retain the finding that none of the settings meets the predeclared criterion;
- explain briefly that the tested settings produced identical observed routing counts;
- do not invent a reason for the identical results unless the implementation or raw outputs establish one.

### 2.3 If parameter propagation is defective

If the experiment does not vary the intended parameter:

- correct the experiment script;
- rerun only the affected sensitivity experiment;
- regenerate the affected raw outputs, summary, table, and prose;
- preserve the original predeclared decision rule;
- report the correction and its effect on the results in the change log.

Do not retain old results after discovering that they were generated with an incorrectly propagated parameter.

Do not broaden the study or add unrelated sensitivity dimensions.

### 2.4 Acceptance criteria

The sensitivity section is complete when:

- The wording no longer refers to an alternative selected cutoff.
- The default is described as an operating choice, not as a validated optimum.
- Parameter propagation has been verified.
- The table and prose agree with the actual experiment outputs.

---

## 3. Restore the complete reproduction commit identifier

**Location:** Appendix C, page 26.

The reproduction statement currently contains a truncated identifier:

`69234a2cb289ecd76629dfc9b68a4d`

The complete identifier is:

`69234a2cb289ecd76629dfc9b68a4dce3d95860c`

Verify this against the actual repository before editing.

Replace the truncated identifier in Appendix C with the complete hash.

Check consistency with the software reference on page 27.

Do not change the historical package version or associate historical simulation results with a newer commit.

Acceptance criterion: the reproduction appendix and software reference contain the same complete, verified commit identifier.

---

## 4. Final production check

After making the corrections, rebuild the manuscript PDF.

Inspect the rendered pages:

- Page 5: SSA window explanation, equation, and transition to Section 2.2.
- Page 9: active-regime look-back sentence and equation.
- Page 17: persistence-cutoff wording, table, and surrounding interpretation.
- Page 26: complete reproduction commit identifier.
- Page 27: matching software reference and JSS metadata.

Check that no new duplicated text, malformed mathematical notation, broken references, or line-wrapping defects have been introduced.

The JSS metadata placeholders may be expected at this stage. Do not invent submission dates, volume, issue, or DOI details. Report them as submission-stage fields requiring completion when appropriate.

---

## 5. Preserve the manuscript's contribution

Do not change the paper's central framing.

In particular, preserve:

- The cold-start workflow for analysts examining unfamiliar time series.
- The distinction between process assessment, decomposition suitability, and semantic interpretation.
- The three attribution errors: structural, scope, and semantic.
- The practical purpose of deciding whether decomposition is warranted before interpreting components.
- The appropriately qualified synthetic and real-world evaluations.
- The STL/MSTL comparison as a reconstruction-fit comparison, not a claim of component equivalence or universal superiority.
- The distinction between statistical evidence and domain interpretation.

Do not turn the SSA initialization heuristic into a separate methodological contribution.

Do not reopen the mathematical window-selection discussion unless inspection discovers a genuine mismatch between the implementation and the manuscript.

---

## 6. Deliverables

Return:

1. Revised manuscript source.
2. Rebuilt PDF.
3. A concise change log with page and section references.
4. Confirmation of the SSA initial-window boundary behaviour, with source-code location.
5. Confirmation that the sensitivity cutoff is propagated correctly, with source-code location.
6. If the sensitivity experiment required correction, the regenerated artifacts and a summary of changed results.
7. Confirmation that the reproduction commit hash was checked against the repository.
8. Confirmation that pages 5, 9, 17, 26, and 27 were visually inspected.
9. A short list of unresolved defects, if any.

## Definition of done

This is a final corrective pass.

The mathematical explanation of SSA window initialization is considered resolved. The task is to remove residual duplication, verify implementation behaviour, correct the sensitivity-study wording and provenance, and produce a clean PDF.

Do not begin another broad methodological revision. If a new substantive correctness defect is discovered, report it separately with evidence and a narrowly scoped proposed correction.

The most important instruction here is the verification of cutoff propagation. Identical sensitivity results are not automatically a defect, but we should establish that the experiment really varied the parameter before accepting that result.