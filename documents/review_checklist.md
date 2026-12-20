Here is a clean, actionable refinement checklist followed by a ready-to-use section placement guide with exact copy-pasteable text to seal the regime-change and change-point argument for peer review.

Part 1: Manuscript Refinement Checklist


1. Structural & Narrative De-Bloating (Sections 3–7)

• Strip repetitive disclaimers: Delete recurring LLM boilerplate ("not universal accuracy," "does not prove true process") from the ends of paragraphs in Sections 4.1, 4.3, 4.4, 5.1, 5.2, 5.3, 5.5, and 7. Keep those boundaries concentrated in Table 1 and Section 6.3 (Limitations).
• Sharpen audience positioning (Sections 1, 2.5, 6.1): Frame tseda explicitly as a pre-modeling diagnostic gatekeeper for sophisticated modelers—guiding choices between GAMs/splines/smooths (proceed), Box-Jenkins/differenced models (stop), and preventing hallucinated trend extrapolations / sizing context windows in Time-Series Foundation Models (TSFMs).
• Tighten Section 7 (Conclusion): Cut redundant summaries of the simulation tables; end on the practical value of auditable inductive-bias verification in repeated operational workflows.

2. Technical & Empirical Consistency Fixes

• Reconcile simulation counts (Sections 3, 4.4, Appendix A, Appendix C): Clarify why Sections 3/A/C reference 9,000 cases (tseda 4.0.0) while Section 4.4 reports 25,500 cases (tseda 5.1.1)—either update all references to 25,500 or explicitly label the 9,000-case run as an earlier calibration/pilot benchmark.
• Explain the flat sensitivity curve in Table 7 (Section 4.4.1): Add 1–2 sentences explaining why cutoffs 6.0, 5.0, and 4.0 produced identical 12/200 routing (e.g., another Stage 2 condition governed those 12 series, or the tested range did not cross the active test-statistic boundary at \(N=150\)).
• Verify algorithmic self-containment (Appendix B): Add the exact equations/thresholds for the Stage 1 diffuse-spectrum criterion and Stage 2 persistence rules so reviewers do not have to click external GitHub markdown links ([tseda Development Team, 2026b,c,d]) to understand the core routing logic.

3. LaTeX & Formatting Cleanup

• Page 4: Fix τ = 0̇.10 → τ = 0.10.
• Page 7: Fix missing superscript k in \(w_k = \alpha(1-\alpha)^k\).
• Page 11: Fix evenly spaced from 3 to 3 → evenly spaced from -3 to 3.
• Page 12 (Table 6): Fix Random walkdrift/ → Random walk/drift.

Part 2: Sealing the Regime-Change & Change-Point Argument

To preempt any reviewer critique asking "Why wasn't PELT/change-point detection evaluated in your simulations?", place the argument across three coordinated touchpoints—keeping Sections 2.3 and 4.1 crisp while dedicating a standalone subsection in Section 6 to close the issue completely.

Touchpoint 1: Section 2.3 (Regimes and Analytical Scope) — Establish Necessity

Where to put it: At the very beginning of Section 2.3 (replacing or tightening the opening paragraph on Page 6).
Section 2.3 Opening Paragraph
Textbook treatments of time-series decomposition—such as those in Hyndman and Diebold—rightly begin with well-behaved or stationary segments to illustrate modeling mechanics. Operational time series rarely afford that luxury: production metrics evolve, break, and shift regimes as underlying systems, policies, or sensors change. Incorporating change-point detection is therefore an essential requirement of any practical cold-start workflow, not an optional add-on. However, tseda deliberately separates boundary proposal from boundary interpretation, treating regime selection as an explicit analytical scope decision rather than an automated classification rule.

Touchpoint 2: Section 4.1 (Simulation Purpose) — Bound the Simulation & Link to Sensitivity Methodology

Where to put it: Replace the final two sentences of the third paragraph in Section 4.1 (Page 10: "PELT, terminal regimes, active-scope selection, and change-point performance are excluded from this study...").
Section 4.1 Scope Exclusion & Sensitivity Link
PELT segmentation, active-regime selection, and change-point outcomes are deliberately excluded from this synthetic routing matrix. Evaluating process-routing boundaries requires holding the analytical scope fixed; introducing structural breaks into the primary matrix would conflate process-classification behavior with use-case-specific segmentation choices. Where an application requires tuning change-point sensitivity (such as PELT penalty scaling or active-regime look-back half-life), practitioners can evaluate those trade-offs directly using the paired sensitivity-calibration protocol demonstrated in Section 4.4.1.

Touchpoint 3: New Subsection in Section 6 — The Full Architectural Defense

Where to put it: Insert as a dedicated subsection Section 6.2: Regime Awareness and the Scope of Change-Point Analysis (immediately after Section 6.1 Analytical Contribution, renumbering current 6.2 and 6.3 to 6.3 and 6.4).
Section 6.2: Regime Awareness and the Scope of Change-Point Analysis

6.2 Regime Awareness and the Scope of Change-Point Analysis

A reviewer might reasonably ask why change-point detection is embedded in tseda's operational workflow yet excluded from the synthetic process-routing benchmarks. This separation reflects a deliberate architectural boundary rooted in how structural breaks behave in real modeling workflows.
First, change-point detection is operationally indispensable, yet nested. Unlike stationary textbook series, real-world signals routinely undergo level shifts and structural transitions, making regime awareness mandatory at the cold start. At the same time, change-point configuration and boundary interpretation form a nuanced "Russian doll" problem—a self-contained analytical problem nested inside the broader decomposition workflow. Expanding the manuscript to benchmark segmentation penalties, cost functions, and boundary accuracy would digress from tseda's central contribution: establishing an auditable pre-modeling gatekeeper that prevents analysts from misattributing stochastic persistence or diffuse noise to deterministic structure.
Second, the impact of a change point is an iterative modeling judgment, not a static label. In an initial exploratory pass, a historical level shift may be secondary to establishing whether the series exhibits coherent structure at all. In a subsequent iteration—when a modeler prepares a forecasting pipeline, sizes a context window for a time-series foundation model, or profiles current system behavior—that same boundary becomes decisive because only the most recent regime is relevant.
Third, change-point interpretation is inherently nuanced and component-specific. Once a series is decomposed, structural breaks do not carry uniform meaning across variance components:
• Trend components: Relevant breaks represent shifts in smooth trajectory, slope, or level.
• Periodic components: Relevant breaks involve changes in seasonal amplitude or phase alignment rather than mean level alone.
• Residual or noise components: Relevant breaks reflect changes in variance, dispersion, or tail behavior (heteroskedasticity).
Resolving how a break affects each variance component—and deciding whether to re-segment, filter, or re-specify a downstream model—depends tightly on the domain use case. tseda therefore surfaces candidate PELT boundaries alongside full-history diagnostics and exposes post-decomposition component segmentation in its Notebook API, while leaving boundary interpretation in the hands of the modeler. For practitioners who need to calibrate segmentation behavior for a specific production domain, the paired, predeclared-rule sensitivity design illustrated in Section 4.4.1 provides a direct template for studying change-point parameter effects on representative local data.

Why This Completely Seals the Issue for Reviewers

1. Validates necessity first: Reviewers see immediately that you didn't tack PELT on casually—you included it because real operational series aren't stationary textbook examples.
2. Protects paper focus: Calling out the "Russian doll" structure explains why benchmarking PELT would dilute the paper's core contribution without dodging the issue.
3. Demonstrates senior modeling depth: Distinguishing breaks across trend (trajectory), periodicity (amplitude/phase), and residuals (variance) proves that automated "change-point accuracy" is use-case dependent.
4. Gives a constructive path forward: Pointing back to Section 4.4.1 shows reviewers that your calibration methodology already generalizes to change-point parameters if a user needs to tune them.
Would you like to move on to polishing Section 4 (Simulation Studies) next—specifically reconciling the 9,000 vs. 25,500 run counts and tightening the Table 7 sensitivity explanation?
