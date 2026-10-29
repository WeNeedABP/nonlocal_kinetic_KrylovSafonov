# Independent audit of the exact near-two stable adjoint construction

Date: 2026-10-29. Auditor: `/root/receiver_trace`.

Audited source: `coupling_nonlocal_adjoint_non_l2_stationary_density.md`,
frozen Git blob `292227a25792001eea041490b653049cc5182ca5`.
The earlier blob `9c9b4c859b40a0179fa9278338e8ff5730b62a53` was read
in full; the sole requested repair renamed the full spatial-marginal
constant M_sigma, distinguishing it from the angular tail constant
C_sigma. The repaired source was checked before freezing this audit.

Verdict: **NO_GAP_FOUND in the stated exact nonlocal stationary-density
construction.** Its finite actual-law realization is a separate
interface. No smooth initial law, immutable tag, or Holder
counterexample is certified here.

## 1. Normalization and the translated zero

The operator's centered increment is divided by two and integrated over
both signs of the mark. Hence its normalized second-order mass is
(2-sigma) integral_{|h|<r}(h^2/2)|h|^(-1-sigma)dh=r^(2-sigma).
The local limit is exactly g'', with no missing factor two.

On the fixed neighborhood of zero, g_L'' is continuous and uniformly
Lipschitz, while its derivative is strictly negative almost everywhere
on both sides. Its derivative may jump at zero, which is harmless:
the centered difference of g_L' is still bounded above by -m h^2.
For source points in a smaller neighborhood, the remaining marks are
bounded uniformly and acquire the factor 2-sigma. This gives a negative
uniform upper bound on partial_z L_sigma g_L, and an absolute lower
bound follows from the same estimates. Differentiating the stable
integral is legitimate by local C1,1 regularity of g_L' and bounded
far-mark derivatives. Thus the unique small root exists and varies
continuously with L. The root tends uniformly to zero because the
limiting g_L'' has a unique uniformly transverse zero there.

## 2. Weighted integrals and exact tail matching

The tail estimate NSA6 follows from a split at half the source
distance. The small-mark Hessian term has size |z|^(-gamma-sigma);
the receiving mass near zero has size
(2-sigma)|z|^(-1-sigma) integral G. Both uniform constants are paid by
the explicit g family and its bounded translations.

After multiplication by r^(gamma-2), these tails have exponents
gamma-sigma-3 and -sigma-2, both strictly below -1 in the stated
parameter interval. Near zero the integrands are uniformly bounded
by an integrable power (and actually improve by one power after the
root translation). At every source away from the moving second-
derivative interface, the local-limit convergence holds. Dominated
convergence therefore gives the two coefficient limits along every
sequence sigma_n->2, L_n->L. Compactness gives the required uniform
convergence in L. The opposite endpoint signs then yield exact
equality of the two tail coefficients by the intermediate value
theorem, not merely an approximate match.

## 3. Positivity and regularity at zero

Direct differentiation of NSA8 gives
H+(z^2/p)phi'+(gamma z/p)phi=0 with the displayed signs on both
half-lines. The negative H' near zero gives the same positive limit
-p H'(0)/gamma from both sides, uniformly bounded above and below.
Away from zero the weighted-integral convergence gives the positive
local limit. Uniformly small tail integrals then give positivity
outside one fixed compact set. These three regions prove the global
two-sided profile comparison.

There is no need for uniform convergence across zero to the local
profile, which can have a jump. The construction uses only uniform
positive bounds in that region. Thus the continuity of each nonlocal
profile at zero causes no contradiction with the local limiting
profile's one-sided values.

## 4. Axes and the point-supported residual

The stable tail estimate integrated in NSA8 gives
phi(±z)=C_sigma z^(-gamma)+O(z^(-2-sigma)). The angular equation gives
the once-differentiated remainder with one additional inverse power.
Consequently the leading spatial traces match for every v!=0 and
the differentiated remainder has x size

    |x|^((1-gamma)/p).

That exponent is greater than -1. The stable adjoint term has the
same integrable size near the spatial axis away from v=0. Thus the
residual has no spatial-axis source and is supported only at the
phase origin. Its degree is -(gamma+sigma). A point-supported
derivative has degree -(sigma+2)-pm-n; equality would require
gamma-2=pm+n. Here gamma-2=3/4, whereas the right side is zero or at
least one. Hence the defect vanishes.

This establishes the equation on all of phase space in distributions.
The coefficient a=G/phi has fixed positive finite bounds, and its
stable kernel is increment-even in exactly the target's sense.

## 5. Interfaces to the finite-density lemma

The audited source supplies every analytic input to
`trace_nonlocal_tempering_bounded_potential.md`: gamma=11/4,
sigma sufficiently close to two with gamma<1+sigma, the uniform
profile comparisons, C1 regularity of G with locally Lipschitz
derivative, and the first two derivative bounds. Its spatial
exponent -(gamma-1)/(1+sigma) is strictly below -1/2, so the finite
tempered density from that lemma retains a non-L2 singularity.

The exact Holder target still requires the original hypotheses and
conclusion. An adjoint density singularity alone is not a failure of
backward solution Holder continuity; this audit makes no such inference.
