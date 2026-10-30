# Audit of actual Stein-bridge endpoint information contraction

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Audited file: `root_stein_bridge_endpoint_information.md`, Git blob
`f8afd8a14ecfd53f86260429ac199ab7586c5f84`.
Verdict: **NO GAP FOUND in the stated within-one-bridge conditional scope.**
In particular, these estimates do not contract the incoming-history
posterior or establish an unrestricted kinetic communication theorem.

## 1. Spectral gap and logarithmic Sobolev constants

The comparison argument for variance is valid with an arbitrary Gaussian
mean as trial constant. Since `E_f=.5 integral grad h.tau grad h p`, it
indeed gives `Var_p h <= [2b/(a ell)]E_f(h,h)`. Variance differentiation
under the smooth reversible semigroup is `-2E_f(P_t h,P_t h)`, so the
L2 norm decay is `exp(-kappa t)` for `kappa=a ell/(2b)`. For an even
function, its Gaussian expansion has no odd degree and the first
nonconstant degree is two, giving exactly the factor-two improvement.
Parity preservation follows from the even coefficient and invariant law.
Mixed correlations with an even endpoint function therefore have the
stated improved decay even when the other test is arbitrary.

For entropy, the integrand in the scalar variational formula is
nonnegative, so comparison of p and g is legitimate before minimizing.
The Gaussian logarithmic Sobolev constant gives
`Ent_p(h^2)<=[4b/(a ell)]E_f(h,h)`. Entropy differentiation for r_t=P_t r
is `-.5 integral grad r_t.tau grad r_t/r_t p=-4E_f(sqrt(r_t),sqrt(r_t))`.
Consequently the entropy decay coefficient is `2 kappa`, as stated.
Truncation, positive regularization and normalization extend the smooth
identity to finite-entropy densities without a lower bound on r itself.

## 2. Passing conditional inequalities through the one joint subsequence

The two-point covariance argument correctly retains the parameter as a
coordinate. For bounded continuous state tests, all means and variances
converge in L1(pi) from the joint L1 convergence of p_(f,n) to p_f and
the fixed Gaussian domination. Continuous parameter weights localize the
weak path limit. Approximation in L1(pi) then permits bounded Borel
weights, since the tested quantities are uniformly bounded. A countable
state class and rational time pairs give one full parameter set. Path
continuity extends the bounded continuous tests to every real time pair;
L2 density and the conditional-expectation contraction extend to all L2
tests on that same parameter set. Duality proves EIC4 and rescaling gives
EIC5. Neither step requires a final Markov semigroup.

The entropy argument requires the stated JOINT localization, rather than
a pointwise liminf assertion about disintegrations. Here are the relevant
normalization details. For a nonzero bounded nonnegative continuous r,

    E_(p_(f,n))r >= a E_g r >0

uniformly in f,n. The normalizers converge in L1(pi), so replacing the
n-dependent normalizer in a tilted joint measure by the limiting one
costs o(1) in total variation. The limiting normalizer is continuous in
f in its L1(g) topology. Thus the remaining bounded continuous endpoint
tilt passes through joint weak convergence. Restricting to a Borel
parameter set is allowed by L1(pi) approximation of its indicator; all
these normalized tilt densities are uniformly bounded. The reference
joint measures have the same restricted parameter marginal.

Relative entropy is lower semicontinuous under joint weak convergence
of its two arguments, by the bounded-continuous variational formula.
The endpoint entropy converges directly, since r and r log r are bounded
and the normalizers have a uniform positive lower bound. Chain-rule
disintegration gives the integral of the conditional relative entropies,
with no extra parameter entropy term. Applying the inequality on every
parameter set yields its pointwise-a.e. form. A countable positive
continuous class may be chosen dense in Gaussian L1 and in the entropy
approximation sense; the common bounds a<=f<=b then make it adequate for
each p_f. Truncation followed by bounded continuous approximation gives
both L1 convergence and convergence of r log r. Conditional expectation
is L1 contractive, and entropy lower semicontinuity supplies the final
extension. Rational-to-real time extension follows again from path
continuity and weak convergence of tilted two-time laws. This proves
EIC8 on a common full parameter set.

Applying it to each label's conditional endpoint likelihood and summing
with the label probabilities gives EIC9. Zero-probability labels are
omitted. For finite labels the total input information is bounded by the
discrete entropy, so no additional density-integrability assumption is
introduced.

## 3. Actual attachment and the meaning of the conditioning

SDR's positive weighted-atom parameter measure guarantees that its null
parameter sets occur at no actual atom, almost surely. SLC's Palm law,
including conditioning on the complete common clock and strict original
past, gives the prescribed endpoint density p_f. The independent bridge
attachment depends only on that frozen parameter and actual endpoint.
Hence after conditioning on the incoming history, clock, and endpoint,
it reveals no additional original-future information. For an original
path functional F, its projection is exactly the endpoint function psi
in EIC4 of the note, followed by the two-point bridge channel. Conditional
Jensen bounds the variance of psi by the conditional variance of F.
This proves EIC10 with the stated direction of conditioning. Integrating
u^(2 kappa) against du/u gives EIC11 exactly.

The bridge's physical affine velocity scaling leaves these information
inequalities unchanged. Observing auxiliary bridge data beyond the single
current state, or allowing the label to depend on that auxiliary path,
would require an additional argument. Likewise the mean conditional on
the incoming history is not a universal constant after that history is
observed through another channel. The note explicitly preserves both
limitations.
