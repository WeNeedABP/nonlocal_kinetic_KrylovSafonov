# Independent reconstruction of the square-Dini entropy extension

Date: 28 October 2026, observed clock 09:26:54 UTC.
Reviewer: `/root/entropy_approximation/square_dini_audit`, an actual separate
worker. This is mathematical review, not formal verification or peer review.

CANDIDATE_VERSION: `entropy_approximation_square_dini.md`, local Git blob
`c768eb6483a15983af4500de266b21f73296f129`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the whole candidate and its FRA,
HFA, THF, ISS dependencies; independently reconstructed the new posterior
estimate, h integration, entropy splitting, regularization limit, and scaling.
Reopened Hou--Zhang arXiv:2410.18614v2 in the primary HTML source.

SCOPE_CHECKED_AND_NOT_CHECKED: the actual-law entropy and projected
uniform-integrability extension under EAD1.2, and its stated pointwise and
rescaling consequences. The original actual-law existence is a hypothesis.
No classical Hölder corollary, arbitrary-kernel approximation theorem, or
resolution of the unrestricted checkpoint target is asserted or audited here.

VERDICT: NO_GAP_FOUND in this scope.

## 1. The source-dependent score is applied within its hypotheses

The primary source is https://arxiv.org/html/2410.18614v2 , Theorem 1.1,
equations (1.4), (1.10)--(1.14), and Remark 1.3, inspected on this date.
For the additive isotropic multiplier, the same positive tail profile
controls both a lower density and the absolute first vertical derivative.
The resulting score has size C h^(-1/sigma). Reflection, fixed amplitude
rescaling, and convolution with an independent probability law preserve
this inequality. FRA's second oblique component is exactly of this form.
No state-dependent kernel extension of the external theorem is used.

## 2. Most fragile new step: posterior translation in the original L2 label norm

Write P_y for the conditional law of Z given Y=Z+G_h=y. Its score identity
is

    grad A(y)=E_y[(a-E_y a) grad log g_h(y-Z)].

The noise score is bounded pointwise by L_h. Therefore

    |grad A(y)|^2 <= L_h^2 Var_y(a),
    integral p |grad A|^2 <= L_h^2 integral a^2 d rho.

This retains the original squared label moment; no supremum norm is
substituted. The derivative identity is legal for bounded a and the smooth
positive copy density with its relative derivative bound.

For L_h|w|<=1, p(y)/p(y+theta w)<=e on the entire connecting segment.
The fundamental theorem of calculus and Jensen yield

    integral min(p,p')|A'-A|^2
       <= e|w|^2 integral p |grad A|^2.

For every w, the same left side is at most 4 integral p A^2, hence at
most 4 integral a^2 d rho. These bounds combine with a structural constant
to give EAD3.1, including the intermediate range where |w|h^(-1/sigma)
is between 1/C_0 and one. No prior density is assumed.

The auxiliary-time integral is exactly

    integral_0^1 min(1,u^2 h^(-2/sigma))dh
       =u^sigma+sigma/(2-sigma)(u^sigma-u^2), 0<u<=1.

Its upper bound is C_sigma u^sigma. Tonelli applies to the nonnegative
paired residual energy. This proves EAD4.2 with the actual occupation
moment of r and the logarithmic radial measure near zero. It does not
replace that measure by the weaker finite Levy measure.

## 3. The entropy proof keeps the full actual multiplier elliptic

At every w the smoothed flux is P_h(k_w rho)=p_h k_h. Thus the arbitrary
coefficient smoothed forward identity follows directly from the same
transport commutator used in FRA. Factorization of the full generator is
unnecessary for this identity. The lower bound belongs to k_h, which is a
conditional mean of k; it is not assigned to the factorized summand.

After symmetrizing the physical jump entropy, FRA2.2 controls the adverse
term by a constant times min(p,p')|Delta k_h|^2. Splitting k_h into its
Hilbert posterior part and residual introduces only a factor two. The
Hilbert small-leg bound has a density error proportional to R_H^2
epsilon^sigma. A fixed sufficiently small epsilon absorbs it into the
positive second-oblique Shannon dissipation. The other Hilbert terms are
paid by the frozen-time vector perspective identity. Its total potential
is at most B^2, with coefficient C^2, so the dependencies involve BC.

The residual paired energy is paid directly by EAD4.2; it is not identified
with any auxiliary jump energy. The constants multiplying that payment are
independent of the lower smoothing cutoff. The remaining initial/final
entropy and moment edges are those in FRA6 and are finite for the actual
law under the stated moment hypothesis. This gives the claimed bound
C(1+E_R), uniformly as the smoothing cutoff tends to zero.

## 4. Detailed reconstruction of the low-density limit

At fixed h_0>0, regularize by p_bar=p_h+delta g, with g the positive
reference density from FRA6. Use

    k_ref(t,w)=integral k(t,z,w)rho_t(dz),
    b_ref(t)=integral b(t,z)rho_t(dz),
    r_ref(t,w)=integral r(t,z,w)rho_t(dz).

Then k_ref is even and elliptic, k_ref=<b_ref,c>+r_ref, and the regularized
total coefficient is an elliptic convex average. No physical derivative
of any reference coefficient is taken. The extra physical equation terms
are delta times fixed-time bounded-even jump operators applied to g and
the transport/reference commutator; the weighted L1 bounds of FRA6 apply.

For clarity, the residual estimate EAD3 is first used for the unregularized
posterior. Passing the regularized residual entropy term to it is legal:
on h_0<=h<=1, both g_h and g have bounded vertical scores, and |r|,|r_ref|
are bounded by M=Lambda+R_H. Quotient differentiation gives a uniform
bound C_(h_0) M for the vertical derivative of the regularized residual
posterior, independent of delta in (0,1]. Its value is bounded by M.
Consequently the integrated paired residual term for each w is at most

    C_(h_0) M^2 (1 wedge |w|^2) (1+delta).

This is integrable in nu for 0<sigma<2, and also in t,h on the fixed
rectangle. Pointwise convergence plus this bound permits dominated
convergence as delta tends to zero. The Hilbert terms have the analogous
fixed-cutoff bound, or pass through their perspective identities. Only
after removing delta is EAD4.2 used uniformly in h_0. The order of limits
is therefore sound; no unproved regularized square-Dini estimate is needed.

Uniform entropy and the spare moment now imply absolute continuity of
the limiting phase occupation. Stopped measures are dominated by that
occupation. Projection retains uniform integrability after the velocity
moment cutoff, exactly as in FRA7.

## 5. Rescaling and limitations

Substitution u=ell w gives the split in EAD6.2 with prefactor ell^sigma
on the exterior region. On ell<=|u|<1 that factor is bounded by |u|^sigma,
and on |u|>=1 the bounded remainder pays the tail. Thus the pointwise
square-Dini class supplies a uniform remainder entropy budget at every
smaller kinetic scale.

This scaling check does not by itself prove a Hölder theorem. Closure
still requires its stated approximation, receiving-tail, and covering
interfaces. General bounded measurability does not supply EAD1.2 merely
because finite-rank approximation exists under a finite weighted increment
measure. These limitations are correctly retained in the candidate.

ISSUES: no material issue found. The fixed-cutoff domination argument in
Section 4 above is a useful explicit expansion of the candidate's compressed
weak-law justification; it does not add a new assumption.
