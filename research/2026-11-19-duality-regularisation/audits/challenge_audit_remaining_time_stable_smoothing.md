# Independent audit: shrinking stable smoothing and its actual source law

Date: 19 November 2026 UTC. Reviewer: `/root/regularisation_challenge`.

CANDIDATE_VERSION: `../notes/mollification_remaining_time_stable_smoothing.md`,
Git blob `c4d19502b439f8e5c936203ae15d5316093458c6`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the complete candidate, reconstructed
its metric moment, full-mark Jensen integral, kernel extraction, selector,
source cutoff and limiting-order calculations. Read the complete EAD source
`c768eb6483a15983af4500de266b21f73296f129`, its matching audit
`98eacc08d2872bed4f008be97ed77cd23c348f98`, SDE32
`1a0d1f018dca1e6deb955d016ff10a3530c8b92e`, and ZBU32
`13364903477669cc33c67f721b252a011b191c57`. The inverse-Gramian input is my
separate frozen source `b4de799641688913e86d9eed0c8eb0ff447a529f`, already
independently audited by the candidate's author in
`e395e3d832681cd6d38b039db6c435f0b3586766`. I reopened the external
Hou--Zhang primary theorem on this date and checked the precise derivative
orders, amplitude and coordinate transformation used below. No candidate
status label was used as mathematical evidence.

SCOPE_CHECKED_AND_NOT_CHECKED: S1--S31, with the inherited full original
contact comparison explicitly retained in S3, its native realization in
Section 7, fixed declared parameters, and the prescribed classical-index
limit first at fixed native exponent. The fixed-stage actual conservative
law, its bounded stopped/terminal source inequality, and the EAD
phase-TIME conclusion are covered. No terminal density, uniform terminal
trace in the outer native-exponent limit, common-colour component or
unrestricted target conclusion is inferred.

VERDICT: **NO_GAP_FOUND in this stated scope.** This is mathematical review,
not formal verification.

## 1. The cap and the exact metric charge

Write `u=U+Sc`. The quadratic envelope comparison makes `sqrt(U)`
1-Lipschitz in the H metric. Both the map `x -> sqrt(x^2+Sc)` and the scalar
cap preserve the required modulus; the power `2 beta<1` is subadditive.
This proves S5 globally, including far receivers. The concave tangent at a
nonflat sender and the quadratic upper support of U give S6 with
`K_F=beta(Sc)^(beta-1)K`. At a plateau sender every receiving increment of
F is nonpositive.

For any admissible row, the power-chain remainder has its full original
receivers and is nonnegative. The lower ellipticity bound pays it. The
gradient-ball lower bound uses only receivers below the sender value, so
capping the power does not remove that lower bound. The decreasing offset
Sc cancels the deterministic source S before the power is taken. Applying
the audited inverse-Gramian Young inequality with `u<=M` on the active
region gives `a_0 F`, with

    a_0 <= C M^gamma Q0^(-gamma)c^(-1)L(c)^(-p gamma).

At plateau senders, half of the negative generator still pays the retained
concavity remainder, while `phi' R=0`. The downward jump in the scalar
derivative at the cap cannot introduce a positive distributional source.
Equivalently, smooth concave caps followed by Fatou retain the same
inequality. The integral of a_0 is finite because `p gamma>1`.

## 2. The shrinking kernel derivative and its metric moment

The characteristic exponent in S12 differentiates to
`partial_c P_c=a(c)L_(J_c)P_c`; hence physical differentiation contributes
`-a(c)L_(J_c)V`. Adding the deterministic row a(c) to the actual generator
has exactly the canceling sign in S18. It is not an omitted transport
commutator.

For `s<=c`, the inverse-Gramian comparison gives

    |H(c)^(1/2)J_s w|^sigma
       <= C Q0^(sigma/2)c^(-1)L(c)^(p sigma/2)|w|^sigma.

Together with `int_0^c a(s)ds<=c a(c)`, this bounds the total stable
spectral mass of the transformed copy by `C epsilon^sigma c^(r sigma)`.
The usual split into jumps above radius R and the centered smaller-jump
martingale bounds its tail by
`C min(1,epsilon^sigma c^(r sigma)R^(-sigma))`. This argument does not
require a density or a nonsingular spectral measure. Integrating the tail
at exponent `2 beta<sigma` proves S14, and S5 then proves S15 uniformly in
the center.

## 3. The full-mark Jensen calculation

For the centered second difference b_A, the bound
`b_A<=2K_F|w|^2` gives
`E|b_A|-|Eb_A|<=4K_F|w|^2` by the positive-part formula. Comparing b_A to
b_0 and using the global modulus gives the second bound
`8E|A_c|_H^(2 beta)`. Both bounds apply on the entire increment space.
The radial integral of their minimum is a constant times

    K_F^(sigma/2) [E|A_c|_H^(2 beta)]^(1-sigma/2).

Its c exponent is exactly

    -1 -(1-beta)sigma/2 +r beta(2-sigma) = -1+delta_*.

The Q0, epsilon, S and logarithmic powers in S16 follow as written. Thus
`delta_*>0` is the correct source-integrability condition, with no
small-mark-only estimate or uncharged outer tail. The concave extremal
operator's discrepancy after averaging has the adverse sign but is
bounded by this Jensen integral; its fixed ellipticity factor is absorbed
into C in S18.

## 4. Primary-source check of the relative Hessian

Primary source: Haojie Hou and Xicheng Zhang, *Heat kernel estimates for
nonlocal kinetic operators*, arXiv:2410.18614v2, Theorem 1.1, equations
(1.4), (1.10), (1.13)--(1.14), reopened at
<https://arxiv.org/html/2410.18614v2> on 19 November 2026. The theorem's
upper estimate covers every pair of nonnegative integer derivative
orders, and its lower estimate uses the identical tail profile. For the
constant isotropic multiplier, taking zero spatial derivatives and one
or two velocity derivatives therefore yields relative bounds of orders
`(a t)^(-1/sigma)` and `(a t)^(-2/sigma)`. Only this homogeneous theorem is
used; the suggested time-dependent extension in Remark 1.2 is unnecessary.

The extraction in S21 is legitimate since a(s) is increasing. From the
noise on `[c/2,c]`, retain constant intensity a(c/2); all remaining noise is
an independent convolution. In coordinates `(Y-cV,V)`, the retained
component is

    (int_(c/2)^c (s-c)dL_s, int_(c/2)^c dL_s),

which is the spatial reflection of the ordinary additive kinetic stable
law of duration c/2. A vertical derivative in those coordinates is exactly
the J_c derivative in forecast coordinates. Reflection and convolution
preserve the pointwise relative derivative inequalities. The resulting
velocity length is precisely `l=[(c/2)a(c/2)]^(1/sigma)`.

Convolution with nonnegative F transfers these inequalities to V. The
first relative derivative controls the density ratio on the segment
`|w|<=l`; the second derivative then yields S22. Splitting the critical
radial measure `dr/r` at `min(l,1)` proves S23. Its temporal cost is
logarithmic: both `int_0^T log(1/c)dc` and
`int_0^T log L(c)dc` have the bounds used in S24. The cap `V<=1` is used
here; no original classical Hessian occurs in the action constant.

## 5. Actual law and terminal source passage

At a fixed classical stage, minimizers on bounded preterminal sets remain
compact. The classical input and finite H there give local time
regularity; spatial convolution gives smooth phase dependence. The
inverse-Gramian contact estimate, continuity of the original field, and
S15 give local uniform convergence to the literal capped terminal field
in S25. This also makes q continuous in time and phase for each fixed
nonzero mark, since its denominator has the strictly positive regularizer
`e psi(w)`.

For finite annuli, bounded continuous-in-phase rows have the elementary
Poisson-thinning construction. The uniform stable upper bound controls
large jumps and the second moments of omitted small jumps. It gives
tightness, and the omitted paired core contributes
`C r^(2-sigma)` to each smooth compact test. Continuous annulus generators
therefore pass in the martingale limit, giving a conservative law with
the stated original transport and no added continuous velocity noise.
Uniqueness or a common Markov selection is not needed.

On each preterminal buffered source region, spatial convolution turns the
distributional upper inequality into a pointwise-in-phase inequality for
almost every time. The time exceptional set is independent of the
sender, so no spatial a.e.-to-path inference occurs. Dynkin and discount
by the integral of a_0 give S26 first before `T-delta`. Bounded continuity
passes the actual terminal or exit observation, including a jump
overshoot; nonnegative contact costs pass by Fatou. Any remaining
deterministic source B is retained as the displayed convolved charge.

After an honest exit the continuation row `m+a(c)` is deterministic. The
history flag can be averaged in the actual forward marked flux; Jensen
can only reduce the squared residual action. EAD then applies with a
one-dimensional bounded factor `m+a(c)` and the finite S24 residual, under
its explicit spare positive initial moment. The stable upper bound
propagates that moment. EAD proves phase-TIME occupation absolute
continuity and LlogL, not density at the prescribed terminal time.

## 6. Inward cutoffs and the noncompact-copy source

The modified radial nondecreasing cutoff in S28 increases ZBU's original
correction, so its global nonnegativity is preserved. For native alpha
sufficiently small, a full `2M_j` correction at `|x|>=R_j/2` or
`|v|>=R_j/2` dominates the possible `-M_j` raw value and the fixed lower
barrier deficit. Consequently every contact of height below M lies
strictly inside the original equation box.

The velocity cutoff has full stable generator bounded by
`C M_j R_j^(-sigma)`. The spatial cutoff has no velocity-jump generator;
its only new cost is the material derivative on its transition. On a
nonflat contact, `|v|<R_j/2`, so that derivative is bounded by
`C M_j/alpha` and is supported where `|x|>=R_j/4`. This proves S29 without
using a derivative of the approximating field outside its equation box.

At such contacts the penalty bounds the original-to-center displacement
by a constant uniform in time, since `Sigma(c)<=Sigma(T)`. Thus the
additional active source is bounded by S30 in either coordinate system.
Outside an expanded finite box the transformed field is at its global
cap, where a source comparison is unnecessary.

For a center in any fixed bounded actual region, the copy's Euclidean
stable spectral mass is bounded by `C int_0^c a(s)ds`. Its tail therefore
pays S30 by
`C(M_j/alpha)R_j^(-sigma) int_0^c a(s)ds`. Multiplication by
`beta(Sc)^(beta-1)` gives exactly the integrable c power
`c^(beta+r sigma)` in S31. This charge vanishes as j increases at fixed
alpha because `M_j<=C(1+R_j)^alpha` and `alpha<sigma`.

The correction disappears on every fixed receiver compact; full stable
tails cost `M_j R_j^(-sigma)/alpha`. Classical limits are consequently
taken first at fixed alpha. Contact variables can be retained as marked
occupation variables on compact sets; their limits remain supported on
the minimizing set, so a unique contact selector is not required to pass
nonnegative finite-annulus costs. Expanding annuli then uses Fatou. This
does not justify an outer-alpha terminal expectation limit. The
candidate explicitly leaves that trace issue open and keeps every
declared metric, smoothing and sign parameter fixed in that outer limit.

## 7. Surviving boundary

The construction pays three distinct effects simultaneously: the complete
time-dependent metric charge, the extremal averaging defect, and the
selector's critical residual action. It gives a legitimate focusing
source law at the stated stages. A phase-time entropy bound alone cannot
control the shrinking terminal layer needed to recover raw native
profile fidelity uniformly as alpha decreases. Nor does it provide a
common component for separately selected rows. These are correctly
retained as the next obligations, rather than treated as consequences of
S26.

ISSUES: no material issue found within the declared scope. The above
finite-annulus and contact-mark expansions make the construction's limit
order explicit; they do not add a terminal-density premise.
