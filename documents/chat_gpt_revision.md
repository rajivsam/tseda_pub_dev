# CSDA Manuscript Revision — Reposition the Contribution Around Exploratory Time-Series Assessment

## Source manuscript

Use the latest manuscript source corresponding to `manuscript(4).pdf` as the baseline. Do not reconstruct the manuscript from scratch.

The purpose of this revision is to improve the paper's methodological positioning and make its contribution clear to a *Computational Statistics & Data Analysis* (CSDA) audience.

This is a focused major revision, not a new research project. Preserve the existing technical work, simulation studies, real-world evaluation, software description, and reproducibility material unless a specific consistency change is required by the revised framing.

## 1. Central positioning: what tseda does

The paper should lead with the analytical problem that tseda addresses.

A practitioner or researcher receives an unfamiliar, regularly sampled time series. They need to understand the signal before using it for scientific investigation, operational decisions (such as inventory replenishment or staff allocation), or forecasting.

The questions are:

- Where should the analysis begin?
- How should the analyst characterize the sources and patterns of variation?
- Is the apparent structure supported by evidence, or could it arise from stochastic persistence or diffuse noise?
- Should the same analytical approach be applied to every input series?
- When is decomposition warranted, and when should the analyst stop or qualify the interpretation?
- How can this assessment be documented and repeated in a subsequent analytical iteration?

tseda addresses this problem through a systematic, reproducible methodology for exploratory assessment of regularly sampled time series.

**The principal contribution is the methodology, not a new statistical estimator or inferential test.**

The methodology integrates established inferential procedures, the mathematical properties and interpretation of Singular Spectrum Analysis (SSA), signal diagnostics, decomposition procedures, and analyst judgment into an ordered and auditable assessment process.

Do not characterize tseda as merely a collection of algorithms, a decomposition package, a forecasting tool, or a software wrapper.

The contribution is the systematic way in which established procedures are selected, sequenced, interpreted, and used to guide analytical decisions.

## 2. Revise the title

Replace:

"A Cold-Start, Regime-Aware Workflow for Time-Series Decomposition"

with:

"Exploratory Assessment of Time Series: A Reproducible Methodology for Evaluating Signal Structure"

Use this title consistently throughout the manuscript and its metadata.

The title should emphasize the function of the methodology rather than decomposition as the primary objective.

## 3. Rewrite the Introduction

Reorganize the Introduction to establish the practitioner problem before introducing tseda or its algorithms.

### 3.1 Opening motivation

Start with the situation in which a practitioner or researcher receives an unfamiliar, regularly sampled time series and needs to understand it for a particular analytical purpose.

Mention examples such as:

- Scientific or research investigation.
- Operational planning, including inventory replenishment and staff allocation.
- Forecasting and subsequent predictive modelling.

Establish that understanding the signal is an important step before deciding how to use it.

### 3.2 Establish the methodological problem

Explain that an analyst must distinguish apparent structure from supported structure.

In particular:

- Smooth low-frequency patterns can arise from stochastic persistence.
- Finite samples can exhibit repeated-looking patterns without stable deterministic periodicity.
- Diffuse noise can obscure meaningful structure.
- A decomposition algorithm can produce a numerically plausible reconstruction without establishing that the resulting components have meaningful interpretations.
- A decomposition method configured for one seasonal period may inadequately represent a signal containing multiple seasonalities.

Make the important point that the availability of a decomposition method does not establish that it is appropriate for every input series.

The analytical approach should be informed by an initial assessment of the signal.

### 3.3 Introduce the methodological gap

Explain that established statistical procedures address individual aspects of time-series analysis, but practitioners need a systematic and reproducible way to combine their evidence and determine what analysis is appropriate for a particular signal.

Do not claim that individual statistical methods are inadequate. The gap is in the integrated assessment methodology that precedes and informs decomposition and modelling.

### 3.4 Introduce tseda

Present tseda as an exploratory assessment methodology and its open-source implementation.

Explain that it:

- Assesses whether the observed signal supports further structural characterization.
- Uses SSA and established statistical procedures to evaluate evidence for diffuse noise, stochastic persistence, and organized structure.
- Guides the analyst through subsequent component characterization, periodicity assessment, residual diagnostics, and scope review when appropriate.
- Supports proceed, stop, and qualify decisions based on the available evidence.
- Records the analytical evidence and configuration so the assessment can be reviewed and repeated.

Do not imply that tseda proves the true data-generating process or replaces expert judgment.

### 3.5 State the contribution explicitly

Include a paragraph along these lines, refining the language to fit the surrounding Introduction:

"The contribution of this work is methodological rather than the development of a new statistical estimator or inferential test. It presents a systematic and reproducible approach to exploratory assessment of regularly sampled time series, integrating established statistical procedures and the mathematical properties of Singular Spectrum Analysis into an evidence-based process for evaluating signal structure. The methodology addresses the analytical decisions that precede decomposition and modelling: whether apparent structure is supported, which forms of variation warrant further examination, and whether the available evidence justifies proceeding with interpretation. The accompanying open-source implementation makes this process operational, traceable, and repeatable."

The Introduction should make clear that this is a computational statistical methodology contribution. Do not apologize for the absence of a new estimator or try to manufacture a conventional statistical-inference contribution.

### 3.6 Retain the existing motivating examples, but improve their role

Retain the monthly car-sales and coffee-price motivation where useful.

Use them to introduce the distinction between a series for which structural decomposition is warranted and one for which apparent smooth structure may be misleading.

Do not duplicate the detailed worked examples that will be inserted later.

## 4. Reorganize and clarify Section 2 — Methodology

Section 2 is the most important technical revision.

Its purpose is to explain the methodology as a coherent analytical process, rather than as a collection of independent procedures.

Retain the existing algorithmic detail, equations, parameter definitions, references, and technical explanations wherever they remain correct.

Improve the narrative and organization so the reader understands why each step exists and how its evidence contributes to the assessment.

### 4.1 Explain the overall assessment process

At the beginning of Section 2, introduce the overall sequence:

1. Receive and validate a regularly sampled input series.
2. Establish the SSA representation and selected analysis window.
3. Assess the signal for diffuse noise, stochastic persistence, or organized structure.
4. Where warranted, examine candidate components and their mathematical and empirical properties.
5. Assess periodicity, residual behavior, and relevant changes in scope or regimes.
6. Use the accumulated evidence to determine whether to proceed, stop, or qualify the interpretation.

This is one integrated assessment methodology.

Do not present the proceed/stop/qualify decision as an independent framework that is detached from process assessment.

### 4.2 Correct the relationship between process assessment and decisions

The current manuscript describes process assessment as distinct from decomposition suitability and the resulting proceed, stop, or qualify action.

Revisit this description.

The process assessment is the central analytical procedure through which the decision is made. Its initial routing evidence and, where applicable, subsequent component, periodicity, residual, and scope evidence inform the analytical action.

Preserve the useful distinction between:

- The evidence and route produced by the initial process-assessment stages.
- The downstream evidence obtained when structural characterization is warranted.
- The resulting analytical action: proceed, stop, or qualify.

However, these are connected parts of the same assessment process, not independent methodological layers.

In particular:

- Noise and persistence evidence can justify stopping deterministic decomposition.
- An organized structure route permits further structural characterization; it does not prove deterministic trend or periodicity.
- Downstream evidence may support proceeding, or may require qualification when the evidence is weak, contradictory, or sensitive to scope.
- `qualify` is an analytical action, not a fourth process class.

Make the terminology consistent throughout Section 2, figures, tables, abstract, and discussion.

### 4.3 Explain the role of SSA and inferential procedures

Strengthen the explanation of why SSA is central to the methodology.

SSA is not simply a convenient preprocessing algorithm. Its mathematical properties provide the basis for examining spectral concentration, eigentriples, reconstructed components, and the organization of signal variation.

Explain how these properties contribute to the assessment, while retaining appropriate citations to the SSA literature.

Explain how the established inferential procedures, including ADF and KPSS, provide complementary evidence about persistence and stationarity.

Make clear that the methodology integrates different forms of evidence. No single diagnostic or test is treated as definitive proof of the underlying process.

Do not imply that SSA alone establishes the process class.

Do not claim that the combined procedure is a formal statistical hypothesis test or that its routing scores are calibrated probabilities.

### 4.4 Explain why the assessment is ordered

Make the rationale for the sequence explicit.

The initial assessment screens for diffuse noise and stochastic persistence before the methodology proceeds to structural characterization.

This prevents the analyst from treating an apparent smooth component as meaningful merely because a decomposition method can reconstruct it.

The downstream stages examine whether the candidate structure is sufficiently supported for interpretation.

The methodology is therefore conditional: subsequent analytical work depends on the evidence obtained in earlier stages.

### 4.5 Retain existing technical content

Preserve the current descriptions and implementation details for:

- Input validation and preprocessing.
- SSA trajectory construction and window selection.
- Level-series and differenced-series spectral assessment.
- Persistence criteria and configurable score.
- Component grouping and reconstruction.
- Periodicity assessment.
- PELT and regime/scope analysis.
- Residual diagnostics.
- Evidence capture, configuration, and reproducibility.

Do not simplify away the technical substance.

The goal is to make the methodology understandable as a whole, not to replace technical explanation with general prose.

Retain the existing qualifications concerning configurable thresholds, application-specific calibration, and the limits of process classification.

Do not reopen the window-selection method or introduce new window-selection experiments. Preserve the existing explanation and limitations.

## 5. Add a comparative worked-example section with placeholders

Add a subsection in Section 2, or at the most appropriate location in the methodology narrative, titled provisionally:

"Worked examples: consequences of decomposition without prior signal assessment"

This section will contain two examples. I will supply the figures, detailed analyses, and final interpretation personally.

**Do not fabricate results, generate plots, run new experiments, or invent numerical findings.**

Insert clearly marked placeholders.

### 5.1 Example A — Coffee prices: misleading interpretation of a plausible decomposition

Purpose:

Demonstrate that a conventional decomposition method can produce a plausible-looking result even when the signal's apparent smooth structure should not be interpreted as a deterministic component.

The planned comparison is:

- Apply STL using the statsmodels implementation to the coffee-price series.
- Present the resulting decomposition.
- Explain what an analyst might infer from the decomposition if it were applied without prior process assessment.
- Present the tseda process-assessment evidence for the same series.
- Explain how the evidence changes or qualifies the interpretation.

The central point is not that STL fails computationally. It is that a numerically successful decomposition does not establish that the resulting components have meaningful interpretations.

Insert:

[AUTHOR PLACEHOLDER: Coffee-price STL decomposition figure and configuration.]

[AUTHOR PLACEHOLDER: tseda assessment evidence for the coffee-price series.]

[AUTHOR PLACEHOLDER: Comparative interpretation and discussion.]

Do not invent the STL output or imply that STL is defective. Preserve the existing evidence that coffee prices exhibit stochastic persistence.

### 5.2 Example B — A series containing three seasonalities: inadequate specification

Purpose:

Demonstrate the consequences of applying a decomposition method without adequate knowledge of the signal's seasonal structure.

The planned comparison is:

- Use a series containing three seasonalities.
- Apply conventional single-seasonal STL using statsmodels.
- Show how the single-period specification can inadequately represent the signal.
- Explain what information or prior knowledge is needed to configure a suitable decomposition.
- Relate this problem to the role of tseda's initial signal assessment and subsequent analytical workflow.

Important technical qualification:

STL is designed around a single seasonal period. Do not describe its single-period behavior as a software defect. Explain that the limitation follows from the model specification.

Do not claim that tseda automatically discovers all three seasonalities unless the existing implementation and evidence establish that claim. The example should demonstrate the need for appropriate assessment and analytical choices, not claim capabilities that the tool does not provide.

Also do not imply that MSTL and STL are interchangeable. If MSTL is mentioned, distinguish its multiple-seasonality capability from conventional single-seasonal STL.

Insert:

[AUTHOR PLACEHOLDER: Three-seasonality input series and known construction.]

[AUTHOR PLACEHOLDER: Single-seasonal STL configuration and decomposition figure.]

[AUTHOR PLACEHOLDER: Evidence of inadequately represented seasonal structure.]

[AUTHOR PLACEHOLDER: tseda assessment and subsequent analytical interpretation.]

### 5.3 Synthesize the examples

After both examples, add a short synthesis explaining that they demonstrate two different risks:

- Interpretation risk: a plausible decomposition can encourage an unsupported interpretation of stochastic variation.
- Specification risk: a decomposition configured for an incomplete representation of the signal can leave important structure inadequately represented.

Together, these examples motivate the need for an assessment methodology before selecting and interpreting decomposition methods.

Do not describe these examples as a comprehensive benchmark or formal ablation study. They are a comparative methodological demonstration of the practical problem addressed by tseda.

## 6. Revisit the Abstract

After revising the Introduction and Section 2, revise the Abstract to reflect the actual contribution.

The abstract should:

- Identify exploratory assessment of regularly sampled time series as the problem.
- Explain the risk of interpreting apparent structure without prior assessment.
- Present tseda as a reproducible methodology integrating SSA and established statistical procedures.
- Explain that the methodology guides the analyst's decisions about further structural characterization and interpretation.
- Summarize the existing simulation and real-world evaluation.
- State the methodological contribution without claiming a new estimator or universal process classifier.

Retain the existing numerical results and their qualifications. Do not alter reported evaluation