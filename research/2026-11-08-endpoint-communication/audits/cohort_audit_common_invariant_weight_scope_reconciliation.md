# Independent scope audit of the common-invariant-weight reconciliation

Date: 2026-11-08. Auditor: `/root/cohort_decoder`.

CANDIDATE_VERSION: `notes/common_invariant_weight_scope_reconciliation.md`
(ISR), frozen Git blob `886107959f96237cdb1ef3c25478a8358a88c257`.
The local bytes were read and their `git hash-object` result verified.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate LLM reviewer from the author.
The bounded reconciliation was independently checked against the exact
historical sources and matching written audits listed below, retrieved at
commit `572fc43cbc669f0d78357a9a74655971cf309b3c`. The dyadic exponents,
invariant product identity, and example's angular cancellation were
reconstructed directly. No formal proof assistant or numerical test was
used. No source or live navigation file was edited by this reviewer.

SCOPE_CHECKED_AND_NOT_CHECKED: OPEN-5 only: compatibility of the stated
CIW theorem hypotheses and bilinear-form mechanism with IWE. This is
not a fresh audit of every BAH/CIW localization, evolution, propagation,
or oscillation argument. The already recorded complete CIW audit remains
the evidence for those inherited steps. No invariant-weight existence
claim for arbitrary target kernels is reviewed or supplied.

VERDICT: **NO_GAP_FOUND** in ISR's bounded reconciliation and proposed
scope correction.

## 1. Exact historical sources

The connector returned these source identities, agreeing with ISR:

| Source | Git blob |
|---|---|
| `research/2026-11-03-evening/root_recovered_scope_reconciliation.md` | `4f959a921fed923de738aa06ea1e17f61404dd7c` |
| `research/legacy-root/notes/2026-10-25c/common_invariant_weight_holder_20261025c.md` | `f959beb32d7a3d1829592ef7bb332c602b36dae5` |
| Its matching complete audit | `c2978028050081cf390335657463986a5c88279e` |
| `research/2026-11-02-window/current_invariant_weight_dyadic_form.md` | `a0d9b9fb6d8b16c3e723e1af2b45b839e0a61666` |
| Its matching audit | `b0117366ccf338c7b5d2b2bec7af85e78cbde42c` |
| `research/2026-11-02-window/current_invariant_infinite_sector_example.md` | `f45bd91101f826f2b5f1c43dab8a1ee10c118616` |
| Its matching audit | `7694017cd1afba4bec29138e1c3ecac4cd60471e` |

The guardrail explicitly defers this compatibility question. CIW1 and
its matching audit explicitly require a globally admissible extension
and ONE velocity-only positive bounded invariant weight common to all
relevant spacetime parameters. The theorem constants retain the ratio
of its upper and lower bounds. CIW does not assume the pointwise
receiver-antisymmetric square-sector integral is finite. The scope
wording in ISR correctly retains these additional premises.

## 2. The two meanings of sector do not conflict

For `s=sigma/2`, increment evenness and the stable upper bound give

    ||q L f_j||_2 <= C 2^(2sj)||f_j||_2.

This follows by taking the coefficient upper bound before Minkowski
in the second-difference formula; it does not assume that the rough
coefficient or q preserves frequency support. When `j<=k`, pairing
against `g_k` and normalizing by `2^(sj)2^(sk)` gives
`2^(-s(k-j))`.

Distributional invariance on the smooth product gives the exact identity

    E_q(f,g)+E_q(g,f) = integral q Gamma_K(f,g).

For the reverse frequency orientation, use this identity before any
estimate. The mixed first-difference integral has radial factor

    integral min(2^j r,1)min(2^k r,1) r^(-1-sigma)dr.

When `j>=k`, splitting at `2^-j` and `2^-k` gives respectively
`2^(sigma k)`, `(1+j-k)2^k`, and `2^(k+(sigma-1)j)` in the three
ranges `sigma<1`, `sigma=1`, `sigma>1`. Their normalized frequency-gap
sequences have exponential decay rates `s`, `1/2` with a linear
factor, and `1-s`, all strictly positive. Discrete convolution on
`l2` proves the asserted homogeneous form bound. Invariance removes
the zeroth-order defect, so no negative-frequency defect sum is
hidden in this homogeneous statement. The separately quoted IWS
bounded-defect calculation is inhomogeneous, exactly as its source
and audit require.

The product identity with equal inputs gives the stated positive
quadratic form and its lower stable coercivity. These arguments use
neither a pointwise square-sector integral nor a uniform adjoint
first moment. They define the bounded form qL; they do not divide a
dual-space distribution by rough q or claim that q multiplies H^s.
ISR also correctly preserves the warning that arbitrary hard jump
truncations need not inherit distributional invariance.

## 3. The example satisfies the additional CIW premise

The projection construction makes the angular function a even,
bounded, nonzero, and orthogonal to `1-cos(theta_1)`. Nonzeroness
uses `d>=2` and the nonconstant ratio `theta_1 cot(theta_1/2)` on an
interval seen by the sphere. Its inner product with
`theta_1 sin(theta_1)` is strictly positive by strict Cauchy--Schwarz.

At each fixed radius the incoming adjoint phase is `z-theta_1`.
Expanding its sine yields two angular terms: one vanishes by the
displayed orthogonality, the other by oddness. Thus every radial
hard cutoff of THIS example preserves Lebesgue measure. This is a
special property of the example, not an inference about generic
distributionally invariant kernels. The paired smooth-test L1
bound passes to the full operator and gives `L^*1=0`.

The example is global, increment even, and satisfies the stated
two-sided stable bounds. The arbitrary Borel factor b(t,x) is fixed
during every velocity integral, so it does not alter the invariant
identity. The SAME weight q=1 works for every spacetime parameter.
It therefore meets CIW1, including its global-extension premise.

The exact IWE source separately proves divergence of the pointwise
square-sector integral for every bounded positive weight at almost
every interior velocity. Its proof expressly disclaims a conflict
with the bilinear form. Its first-moment formula and its essential
unboundedness for `sigma>=1` likewise test an additional cancellation
premise absent from CIW. ISR reproduces that formula with the correct
sign, radial power, and range of orders.

## 4. Status consequence and retained obligations

OPEN-5 may be closed as a compatibility/scope-audit task: the example
lies inside the common-invariant-weight class and outside the
bounded-square-sector class. No historical source requires alteration.
The live guardrail can be replaced by that statement while retaining
the globally admissible extension, a single velocity-only invariant
weight, its positive two-sided bounds, and dependence on their ratio.

The inherited complete CIW audit, not this bounded reconciliation,
continues to support its weighted evolution and regularity steps.
IWS alone remains a form/coercivity result. Spacetime-dependent or
parameter-dependent weights, unbounded or merely local weights,
and general target rows are not covered. The original unrestricted
Hölder target and the current actual-law communication obligations
remain unresolved.
