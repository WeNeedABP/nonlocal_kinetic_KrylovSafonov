# Independent audit of the one-dimensional arbitrary-prior heat gain

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic/audit_entropy`.

CANDIDATE_VERSION: `stable_diagnostic_one_dimensional_heat_gain.md`,
ODG1--8, final inspected Git blob
`49469018f184a147fbb85798ef24ab32e4470cb9`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent reconstruction of
positive-kernel normalization and Schur bound, the small-c derivative,
posterior variational reduction, quadratic-perspective representation
of logarithmic divergence, finite-cutoff debt, and fiber disintegration.
The initial overbroad infinite-energy claim was identified independently
by author and reviewer and withdrawn before this final verdict.

SCOPE_CHECKED_AND_NOT_CHECKED: The stated finite-total-quadratic-energy
one-dimensional theorem, its logarithmic consequence under the repaired
hypotheses, and fixed rank-one heat directions in arbitrary ambient
dimension. No actual-clock pair identification, upper-cutoff debt
payment, kinetic trace limit, or full target resolution is certified.

VERDICT: NO_GAP_FOUND in the repaired auxiliary theorem.

## 1. Exact positive-kernel coefficient

For compactly supported f away from the origin, expanding the square
in R_c yields precisely the positive symmetric kernel K_c of ODG3.
Scaling `(q,u,y,z)` by `(a^2,a,a,a)` gives homogeneity degree
`-2d-2alpha`; rotations commute with all three Gaussian factors.
For `phi(z)=|z|^alpha`, its z-integral therefore has degree
`-d-alpha`, so is a scalar multiple of `w_alpha(y)phi(y)`.

Finiteness is substantive and holds. Integrating the z Gaussian first
gives `(G_(cq)phi)(u)`. Conditional on the y endpoint, u is Gaussian
with mean `y/(1+c)` and covariance `cq/(1+c)`. Its alpha moment is
bounded by `C(|y|^alpha+q^(alpha/2))`. The remaining endpoint Gaussian
is `g_((1+c)q)(y)`. For y nonzero this gives an exponential small-q
cutoff and the large-q bound
`C q^(-1-d/2-alpha/2)`. Thus the ground-state integral is finite.

To determine its coefficient, multiply by
`phi(y)(exp(-epsilon|y|^2)-exp(-|y|^2))` and integrate. All factors
are nonnegative. In the kernel expression put
`Y=Z_0+sqrt(c)Z_1`, `Z'=Z_0+sqrt(c)Z_2`, with independent standard
Gaussian vectors. Scaling q produces q^(-1), and

    integral_0^infinity
       [exp(-epsilon q|Y|^2)-exp(-q|Y|^2)]dq/q
                                      =log(1/epsilon)

almost surely. Tonelli therefore gives the numerator
`E|Y|^alpha|Z'|^alpha=E[(G_c phi)(Z_0)^2]`.
On the weight side the same calculation gives
`lambda_c E|Z_0|^(2alpha)`. This verifies ODG6 exactly, including
its normalization. No divergent homogeneous integral was canceled.

The two-term weighted arithmetic-geometric-mean inequality in ODG3,
with this ground-state identity, gives
`R_c(f)<=lambda_c integral w_alpha f^2`. Applied to |f| it also
bounds the absolute kernel double integral. Thus approximation in
`L2(w_alpha)` extends the bound to every finite-J function. The
chosen ground state itself has logarithmically divergent J, but it
is only used in the finite integral identity and Schur weights; it
is never asserted to be an admissible L2 test.

## 2. Strict small-c contraction on the real line

For c>0, `F_c=G_c|.|^alpha` is smooth with polynomial growth and
`partial_c F_c=F_c''/2`. Differentiating its squared Gaussian norm
and integrating by parts gives

    b'(c)=-integral gamma |F_c'|^2
                            +integral gamma x F_c F_c'.

The factor of one is correct: differentiation of the square cancels
the heat equation's one-half. Gaussian decay pays both boundary
terms and differentiations at positive c.

For alpha>1/2, convolution of the locally integrable weak derivative
converges pointwise away from zero. The bound
`|F_c'(x)|<=C(|x|+sqrt(c))^(alpha-1)<=C|x|^(alpha-1)`
provides a Gaussian-L2 dominator. The cross term has an integrable
dominator as well, since `F_c<=C(1+|x|^alpha)`. Hence

    lim_(c->0) b'(c)
      =-alpha^2 E|Z|^(2alpha-2)+alpha E|Z|^(2alpha)
      =alpha(alpha-1)E|Z|^(2alpha-2)<0.

The Gaussian moment recursion used here is valid since
`2alpha-1>0`; integration by parts at zero has no boundary residue.

For 0<alpha<=1/2, the same pointwise derivative convergence and
Fatou show `E_c=integral gamma |F_c'|^2` tends to infinity. The
cross term is at most
`[integral gamma x^2F_c^2]^(1/2) sqrt(E_c)<=C sqrt(E_c)`.
Therefore `b'(c)<=-E_c+C sqrt(E_c)` is negative for all sufficiently
small positive c. This argument is valid also at alpha=1/2; no
finite value is assigned to the divergent limiting gradient energy.

Finally b is continuous at zero by polynomial Gaussian domination.
Strict decrease on a small interval then implies `b(c)<b(0)` there,
without integrating an unproved finite derivative at zero. This
establishes the claimed `0<lambda_c<1` for every 0<alpha<1.

## 3. Arbitrary-prior reduction and the repaired energy domain

For finite m, the actual posterior ratio r_q minimizes squared
prediction error under `X~m`, `Y=X+sqrt(q)Z`, with normalization of
m immaterial. The proposed estimator `G_(cq)r(Y)` is measurable and
bounded. Its risk is precisely ODG3. At each x, subtract r(x),
translate x to zero, and apply the finite-J pointwise Schur estimate.
Fubini and the stated total-J assumption ensure finite pointwise J
for m-almost every x. Thus `L_int<=lambda_c J_int`.

Orthogonal projection on the observed endpoint gives
`J_q=L_q+B_q` with both terms nonnegative. Since total J is finite,
all resulting integrated quantities are finite and subtraction is
legitimate:

    B_int>=(lambda_c^(-1)-1)L_int.

The original draft's proposed unrestricted infinite-energy passage
was not justified: `infinity<=lambda_c infinity` cannot exclude
finite B and infinite L. The corrected statement expressly assumes
finite J, and no such extension is now asserted. If L is finite
and J infinite, the separate elementary identity implies B is
infinite, but it does not settle the infinite-L case.

## 4. Logarithmic perspective: positive representation and domain

The scalar identity in ODG5 is correct. It can be checked by
partial fractions or twice differentiating with respect to n and
matching its value and derivative at n=m. For `0<=r<=C`, define
for each a>0

    m_a=n+a m=(r+a)m,
    n_a=n-m,
    u_a=(r-1)/(r+a).

These are a positive finite denominator and a bounded signed ratio.
The derivative bound `|u_a'|<=(1+a)/a^2` and
`m_a<=(C+a)m` imply the displayed finite-energy bound for each a.
Consequently every transformed pair belongs to the proved domain.

For extra clarity, the transformed reverse Bregman density equals

    m_q (1+a)^2 (r_q-r)^2/[(r_q+a)(r+a)^2].

Multiplying by `a/(1+a)^2` and integrating in a gives exactly

    m_q[r_q log(r_q/r)-r_q+r],

with the usual nonnegative extended interpretation at r=0.
The corresponding heat losses also have the positive representation;
the canonical entropy is finite for bounded r and finite m at each
q. Tonelli therefore integrates the already proved quadratic
inequalities. Infinite logarithmic scale integrals are allowed here
because it is an integral of nonnegative inequalities, not subtraction
of infinite total energies. Bounded ratios alone would not imply
the requisite quadratic energy, and the corrected text records this.

## 5. Finite upper cutoff

Write J_all=J_low+J_tail. Since
`L_low<=R_low<=R_all<=lambda_c J_all`, rearrangement gives

    B_low>=delta_alpha L_low-J_tail.

The coefficient of J_tail is exactly one, not lambda_c or delta_alpha.
For bounded |r|<=M, `J_q<=4M^2 mass(m)` proves ODG11 by integration.
The warning about an h-dependent cap M=1/h is justified: that
bound alone gives no age-uniform tail payment. The logarithmic tail
cannot be replaced by a mass-only bound without additional control
of ratios near zero.

## 6. Higher-dimensional estimator countertest

For d>=2, `Delta |y|^alpha=alpha(alpha+d-2)|y|^(alpha-2)` is a
strictly positive locally integrable distribution. There is no
origin delta term because its flux through radius epsilon tends
to zero. Thus Gaussian convolution strictly increases phi, and the
exact Schur coefficient is above one.

For beta>alpha sufficiently close to alpha, the bounded field
`1-exp(-|y|^beta)` has finite J. Its small-q expansions follow from
`1-exp(-u)=u+O(u^2)` and finite Gaussian moments. The leading
integrals diverge as `1/(beta-alpha)`, whereas the error exponent
`3beta/2-alpha` stays bounded below by alpha/2. Large-q tails are
uniformly finite. Their risk ratio therefore tends to the exact
lambda_(alpha,c)>1. The proposed smooth approximations are bounded
by `min(|y|^beta,1)` for beta<2, yielding the required dominated
convergence. This refutes contraction for that particular universal
estimator in d>=2; it does not refute the posterior comparison.

## 7. Rank-one fibers

Disintegrate m over projection onto e-perpendicular. Rank-one heat
leaves that transverse coordinate unchanged. On each conditional
fiber, the pair is exactly the same one-dimensional numerator and
denominator, and q rescales by |e|^2 if e is not unit. Every stable
scale integral acquires the same factor |e|^(2alpha), which cancels
in the gain. Fubini identifies full L,B,J with fiber integrals;
finite total J guarantees the fiber domain almost everywhere.
Thus ODG8 follows with the identical constant in every ambient
dimension. For singular transverse priors the reference measure is
the transverse marginal times one-dimensional Lebesgue measure,
not a claimed full-dimensional density.

Integrating over observed direction labels is valid only with the
stated common-pair and energy hypotheses for each direction. It
does not identify a nonlinear isotropic observation with an average
of rank-one nonlinear observations or pay actual terminal-weight
changes. Those remain explicit research obligations.

