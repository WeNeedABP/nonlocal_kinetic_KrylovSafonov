# Progressive kinetic occupation: recovered source scope and proof mechanism

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **PKR37**.
Status: fresh, explicitly nonidentical recovery after the local executor
became unavailable. This is a literature-scope and mechanism note, not
a new jump-occupation theorem.

## 1. Recovery provenance

The original local files were:

- PBK37, `challenge_progressive_brownian_krylov_mechanism.md`,
  hash `f6afd0069d7ed953608831acdc2a2518c567b57e`.
- KOS37, `challenge_kinetic_occupation_primary_source_scope.md`,
  hash `8e2996b9868ce0032934012d4e3de00ace1b4ffe`.

Their exact bytes were outside this agent's compacted context when
the executor failed. This document does NOT claim either original
hash, and no exact-version audit of either original is transferred.
The primary sources below were reopened through the web reader after
the failure; the conclusion is independently restated here.

## 2. Brownian result actually inspected

Primary source: Hao and Zhang,
[Harnack estimates for nondivergence kinetic equations, v1](https://arxiv.org/html/2609.15534v1),
Section 2.1, equations (2.1)-(2.6), Lemmas 2.3-2.5, Theorems 2.7-2.8.

Theorem 2.8 permits bounded progressively measurable drift and
uniformly elliptic progressively measurable diffusion matrices.
No Markov or state-continuity assumption is added. Its occupation
bound uses an exponent greater than 1+2d.

The proof first forms the actual matrix-valued measure
`q_t(E)=E[A_t 1_(Z_t in E)]`; its density relative to the actual law
is a conditional coefficient. Ito's identity supplies the weak
adjoint equation. Gaussian convolution is auxiliary: the adapted
stochastic integral is never asserted conditionally Gaussian.
Lemma 2.3 bounds density-power growth by gradients of the smoothed
coefficient. Lemmas 2.4-2.5 control those gradients through the
Gaussian-amplitude derivative of a finite matrix coefficient
variance. Theorem 2.7 integrates amplitude, uses kinetic covariance
leverage, telescopes an age dilation, and absorbs the boundary cost
by choosing the density exponent sufficiently close to one.
Holder and Girsanov then give Theorem 2.8.

This is a proof-level scope check, not an independent audit of the
entire paper. In particular no Brownian theorem is silently applied
to a jump process.

## 3. The nearest jump sources inspected

Primary source: Hou and Zhang,
[Heat kernel estimates for nonlocal kinetic operators, v2](https://arxiv.org/html/2410.18614v2),
Section 1.1, equations (1.4)-(1.8).
Their kernel is a function of the increment, with fixed two-sided
bounds and the stated annular cancellation. The driving noise is
a Levy process. The kinetic state is formed from that process and
its time integral. This includes nonsymmetric increment kernels
subject to cancellation, but does not supply an occupation theorem
for an arbitrary phase-dependent or predictable stable row.

Primary source: Marino and Menozzi,
[Weak well-posedness for a class of degenerate Levy-driven SDEs with Holder continuous coefficients, v3](https://arxiv.org/pdf/2107.04325),
Theorem 2.6 and Corollary 2.8.
Their mixed-norm Krylov estimate inherits the theorem's coefficient
assumptions. The diffusion coefficient has positive spatial Holder
regularity, the chain has specified nondegeneracy, and its drifts
satisfy anisotropic regularity thresholds. It is not an estimate for
arbitrary bounded measurable increment-wise rows.

These are applicability distinctions, not criticisms of either
result. This bounded search did not produce a directly applicable
uniform upper-occupation theorem for the repository's full rough
predictable, increment-even kinetic stable rows. It does not prove
that no such theorem exists.

## 4. Why a direct coefficient-variance substitution is insufficient

The following elementary calculation is an assessment of the
proposed transfer, independent of a claim in the cited papers.

For a stable radial mark measure, the naive coefficient-label norm
can already be infinite for a bounded nonzero constant row:
`int_(|w|<1) |q(w)|^2 |w|^(-d-sigma)dw=infinity`.
A finite-dimensional diffusion-matrix variance therefore cannot
simply be replaced by that unweighted mark-label square norm.

A natural finite scale-dependent weight is

    omega_tau(w)=tau min(|w|^2/tau^(2/sigma),1).

For a fixed nonzero physical mark w it equals tau when
`tau<=|w|^sigma`, and equals
`|w|^2 tau^(1-2/sigma)` when `tau>=|w|^sigma`.
Thus

    d_(log tau) omega_tau =
       omega_tau                         below the crossover,
       (1-2/sigma)omega_tau               above the crossover.

For sigma<2, the second coefficient is negative and nonzero.
Integrating this weighted coefficient budget across age therefore
produces a radial weight-variation term unless an additional
identity pays it. At sigma=2 that particular upper-branch
coefficient vanishes. This calculation identifies a missing term;
it is not a proof that every possible stable occupation argument
must fail.

## 5. Precise usable conclusion

The Brownian result is genuinely progressive in scope, so hidden
Markov regularity or conditional Gaussianity is not the reason it
fails to apply directly. The missing step for this project is an
honest jump analogue of the coefficient-variance/scale identity,
or another upper-occupation estimate for the same admissible law.

Native polynomial lower ball probabilities do not provide this
upper estimate. A lower bound on every small ball neither gives
a common density lower bound nor prevents concentration on thin
contact-transition sets. Those implications would need a separate
proof. No actual source law, observer law, or target regularity
claim is changed by this note.
