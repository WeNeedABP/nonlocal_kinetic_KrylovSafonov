# Independent audit of the same-kernel relative small-core theorem

Date: 2026-11-19. Auditor: `/root`.

Frozen candidate:
`../notes/mollification_same_kernel_relative_small_core.md`,
Git blob `d41d440b1aee4ac2af1810e6693742dfc296e6ca`.

Verdict: **NO_GAP_FOUND in W1--W21 within their stated auxiliary scope.**
This is written mathematical scrutiny, not formal verification. The
native source/common-mass parameter gate remains unresolved.

## 1. Sources actually checked

I read the complete candidate and the complete global guard/source note
`8640beed086a04e7a13c4191372426f749e8aa2b`.
The remaining-time copy and its extracted constant component are S's
construction at `c4d19502b439f8e5c936203ae15d5316093458c6`,
with its already matching audit.

I reopened the PRIMARY Hou--Zhang article
https://arxiv.org/html/2410.18614v2 and inspected Theorem 1.1,
Lemma 2.2, Lemma 2.7, the small/big-jump decomposition, and the proof
of the two-sided profile in Section 2. The relevant normalized profile is
\[
 (1+|z|)^{-d-\sigma}
       \int_0^1(1+|x-sv|)^{-d-\sigma}\,ds.
\]
Reflection changes the slope sign and preserves all required estimates.
Only the constant isotropic homogeneous copy is used. No variable-state
or unproved time-dependent heat-kernel theorem is imported.

## 2. Local affine approximation and the Schwartz bound

Both W2 identities are exact because the chosen compact mollifier and
its second derivatives are even, and the derivatives have zero integral.
Their ratios to the full stable mark density have the stated powers
\(R^\sigma\) and \(R^{\sigma-2}\). The full receiving values, including
those outside the ball on which a later norm is taken, are retained.

The twice-applied ordinary L1 Poincare inequality to the smoothed
function supplies an affine function on B_R. Combining its Hessian
bound with the approximation error proves W3. It does not assert that
a local second-difference form with deleted outer receivers has the
same estimate.

For nested balls, norm equivalence for affine functions gives the
constant- and linear-coefficient estimates W6. I independently summed
the linear tail:
\[
 2^{l(\sigma-d-1)} E_{l+1}
        \sum_{j\geq l}2^{j(d+1-L)}
       \leq C2^{l(\sigma-L)}E_{l+1}
\]
for L>d+1. The constant term and direct approximation have the same
power. Tonelli converts the resulting dyadic sum into the asserted
polynomially weighted curvature integral. Since the test is Schwartz,
one can choose L large enough for every prescribed finite N. There
is no hidden dependence on f in the constants.

## 3. Fiberwise use and the same-kernel comparison

The small-jump kinetic characteristic function has coercive
\(|(\xi,\eta)|^\sigma\) decay after a bounded subtraction, and its
frequency derivatives grow at most polynomially before multiplication
by that decay. This proves the required Schwartz property. It is
also consistent with the primary Lemma 2.2.

For fixed transverse x, the velocity Hessian of the small-jump density
annihilates constants and affine velocity functions. The affine
approximation may depend on x. Its cancellation remains fiberwise, so
only \(R_\sigma^v f\), not an unproved full-phase curvature quantity,
enters W8.

The normalized profile gives W10 directly by two triangle inequalities:
both the radial factor and every integrand in the time integral change
by at most \((1+C|u|)^{d+\sigma}\) under translation by u. Thus an
exponent \(L_0=2d+2\sigma\) is sufficient.

The positive small-ball lower bound for q gives
\(\mu_{\rm big}(B_{\delta_0}(z-u))\leq Cp(z-u)\).
Partitioning the variable \(u=z-a\) into sufficiently small cubes,
then using W10, bounds
\[
 \int(1+|z-a|)^{-N}\,\mu_{\rm big}(da)
 \leq Cp(z)\sum_{\rm cubes}(1+|u|)^{L_0-N}.
\]
This is finite for \(N>L_0+2d\), proving W12. The compound-Poisson
law may have an atom at zero; the ball argument explicitly includes it.

Commuting positive convolution through the absolute second difference
then proves W13 with exactly p. No inverse-fractional multiplier with
an uncontrolled receiving tail is used.

## 4. Scaling, core absorption, and actual law

Under the specified coordinates \((Y-cV,V)\), a J_c-mark is vertical.
Scaling the extracted component by \(((c/2)\ell,\ell)\) gives a
factor \(\ell^{-2}\) for its Hessian and \(\ell^{-\sigma}\) for the
physical curvature form. Their quotient is exactly
\(\ell^{\sigma-2}\), as in W15. The bounded normalized translation
bound survives the independent remainder convolution. Taylor's
centered-difference formula and the full radial integral over
\(|w|<r\) therefore give W17.

The guard's unaveraged G9 supplies
\(\mathcal R\geq(\lambda/8)R_{\sigma,J_c}F\); after the SAME copy this
is the stronger form of W18 needed here. The midpoint-core
replacement incurs exactly one half the midpoint half-width times
the core absolute curvature. The stated structural choice of delta
leaves at least half of the reserve. The additive stable-copy
generator is retained through the \(a(c)\) term in every value of the
row W19. Hence W20 has no missing sign-regularization source.

For precision in the finite interlacing assertion, on [0,t0] take
\(r_{\min}=\min r_c>0\). A deterministic baseline equal to
\(m+a(c)\) for \(|w|\leq r_{\min}\), and \(\ell_0+a(c)\) outside,
is below the selected row. Its remaining nonnegative proposals lie
on the finite-intensity region \(|w|>r_{\min}\). This constructs the
same Borel row without a smooth phase-selector assumption. The
preterminal square-action and the common terminal extension are
within the previously proved focusing-law scope.

Finally, the candidate correctly does NOT apply the relative-sign
BMO estimate to this hard outer sign: arbitrarily small nonzero
curvature can still trigger the full row change. The action estimate
still contains a negative power of the observation length. The new
proved result is the exact source-reserve payment of the small core,
not closure of the target.

