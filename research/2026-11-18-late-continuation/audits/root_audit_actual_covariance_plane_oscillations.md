# Audit of genuine covariance-plane oscillations

Date: 18 November 2026 UTC. Reviewer: `/root`.
Candidate CPO31 v1: `../notes/alternative_actual_covariance_plane_oscillations.md`,
Git blob **`8c0a384e1fe653f3657c015182a07248aad782db`**.

**Verdict: NO_GAP_FOUND for the stated actual-law obstruction to a common
continuity/material modulus.** It is not a counterexample to the original
classical Hölder estimate, projected uniform integrability, or a modulus
after deleting a quantitatively small occupation set.

## Source and actual-law reconstruction

The complete candidate, FPD (`8350879cc0c1e6c8a60f0c1bdb0469baff87df56`),
its root audit (`79319114003d3f09a26744179fc19324324907f2`), and ODF
(`26f0baa47e3f371b0808a1996816069b6e59013d`) were read. Only the one-cycle
microscopic Doeblin/nonzero-digit input is imported. The infinite cascade,
dense singular endpoint theorem, and any backward regularity corollary
are not needed for CPO31.

For a representative shift `(xi,eta)->(xi+2pi k,eta+2pi l)`, the cycle
path shifts by `(2pi k+2pi l u,2pi l)`. Its focal cosine is unchanged;
the endpoint shift is an integer torus translation. Thus the one-cycle
chain genuinely descends to the two-torus. The finite positive proposal
construction over the translation-invariant reference gives the same
kernel on the no-proposal event. The reference contains a full stable
component; its integrated phase increment has a continuous density by
the coercive Fourier symbol, full support by two separated true jumps,
and an everywhere positive density by convolution of half-interval
increments. A finite-subcover argument on the compact torus supplies
a strictly positive uniform minorant. No false fractional-time torus
quotient or conditioned residual characteristic is needed.

ODF's parity expansion supplies a strictly negative invariant cosine
mean: every surviving word at spatial frequency one has odd length and
negative sign, and the final-cycle first-order source is strictly
negative uniformly in the number of cycles. The uniform mixing then
passes this bound to the invariant probability. This uses the special
initial product only to determine the invariant sign; uniform mixing
from arbitrary incoming states removes that initial restriction in CPO.

For each physical `n`, CPO's single shell is a finite-rate perturbation
of a genuine stable reference, with the same fixed bounds and no drift.
The change in each smooth test generator is `O(M_n^(sigma-2))`; the
actual upper-row estimates give tightness. Every subsequential limit
solves the unique additive kinetic problem, proving the stated whole
sequence weak limit from the fixed smooth compact entrance.

## Two-scale passage and the conditional identity

The scale equalities `n tau_n=M_n` and `tau_n M_n^sigma=1` identify
each complete microscopic cycle exactly. Choosing `L_n->infinity`
with `L_n tau_n->0` gives conditional mixing while every fixed bounded
Lipschitz macroscopic phase test changes by `o(1)` in expectation. This
proves CPO7 including velocity-dependent tests. It does not assume
incoming fine coordinates independent of the macroscopic phase.

Over the shorter interval `a/n`, the kinetic identity gives

`n(X_T-X_(T-a/n))-aV_T = n int_(T-a/n)^T(V_u-V_T)du`.

The conditional stable maximal estimate bounds its beta moment by
`C a^beta (a/n)^(beta/sigma)`. The error vanishes uniformly for `a`
in a fixed compact interval. Moving the macroscopic test on the same
short interval yields the genuine phase factor `exp(-ia v)` in CPO9.

The conditional mean is defined for the bounded predictable weight
`chi(V_-)`; replacing the left velocity by the ordinary-time velocity
does not alter occupation. The identities are integrated over the
prefocal time interval, so no arbitrary value of a conditional version
at one deterministic time is used. A common continuity modulus would
give uniform convergence on a smaller fixed rectangle. The ordinary
identity identifies its limit with the additive conditional mean `m(x)`;
the oscillatory identity then requires the nonzero conditional sine
covariance in CPO16 to vanish. Positivity of the additive phase density
and a nontrivial smooth velocity cutoff give positive conditional
variance. The sine is strictly increasing on the chosen velocity range,
so its covariance with velocity is strictly positive. Since the focal
coefficient is nonzero, the complex identity is impossible.

## Material modulus, current bounds, and scope

With bounded means, the declared material displacement control implies
ordinary equicontinuity by comparison of nearby ordered times and a
common slightly later point for same-time pairs. Normal orientation
does not change the scalar geometric plane. This rules out the stated
uniform TGE premise for the full family.

The moment-current row divergences are the actual pushforwards of
`L_q chi` and `L_q(v chi)`. The stable upper bound and smooth compact
cutoffs bound these uniformly, as well as the finite time faces. Thus
the obstruction preserves the claimed PWI current bounds and is caused
by genuine centered stable marks, not by an added small drift.

Finally, CPO18 has physical-time weight `1/n`. The proof does not
produce a nonvanishing bad occupation set or small conditional
covariance. Its failure of a common modulus on a fixed rectangle cannot
be promoted to a failure of projected uniform integrability. The next
route must either permit and pay such short layers or supply a statement
restricted to a nonvanishing small-covariance population.
