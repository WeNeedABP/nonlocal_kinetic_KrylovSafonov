# Audit of the critical rare-pair relaxed reserve

Date: 23 November 2026 UTC. Reviewer: `/root/proof_frontier`.

Exact source: `../notes/potential_critical_rare_pair_relaxed_reserve.md`,
Git blob **63fc80e2a1965d27c440d0f304c80b46f93b8da2** (RPS37).

Verdict: **NO_GAP_FOUND in the fixed-parameter asymptotic stress-family
statement, its uniform limiting annulus constant, and its two-slot
fixed-mass extension**. No uniform finite-p or general-prior theorem
is inferred.

I read the entire note and the GBF/GRD/GMS interfaces used there.
The fixed-mass one-slot limit R18--R20 was independently derived
by me and shared before the note was written. That shared origin
is disclosed. I independently checked the rare-family formula,
the quantitative annulus arithmetic, and the complementary color.
The conclusions below rely on the analytic calculation, not on
floating-point quadrature.

## 1. Exact experiment and Laplace normalization

The likelihood R=r/(1+r) follows directly from the common
three-atom Gaussian prior. Differentiating gives R3 exactly.
The colored posterior probabilities of the two remote atoms sum
to one; symmetry therefore gives each source's identity
(epsilon_p/2)B_p(D_p)=I_p/2. This verifies R4 and the powers
in the complete relaxed formula R5.

The two elementary log-sum bounds in R7 give a uniform O(p)
error for each fixed a,ell,d. The Fisher integrand is bounded by
d^2 under each Gaussian component after multiplying p D_p^2.
Thus the central limit and the disappearing rare component in R8
are justified by bounded convergence. The field remains a genuine
Gaussian convolution ratio; no formal posterior is inserted.

For the backprojection, the factor R^(p-1) contributes
(1-p)h/p. Since h is bounded by A, replacing (1-p)h by h
changes the exponent numerator only by O(p). The Gaussian change
of variables contributes a logarithmic prefactor, negligible after
multiplication by p. A compact maximizer region and the quadratic
tail justify the elementary Laplace principle. The evaluated
supremum is exactly R11: x=0 for |s|<=d, then the stationary
point x=s-sign(s)d where its value is positive, followed by zero.
In particular H(d)=ell, as required by the independent exact
normalization R4.

## 2. Both quantitative mark regions

For 0<t<=d/2, dt<=d^2/2<=A. Substituting the two branches
of H gives R13 exactly. The term exp(-dt/2+t^2/4) is at most
one, while exp(min(dt,ell)/2)<=exp(dt/2). The lower bounds
exp(x)-exp(x/2)>=x/2 and >=x^2/8 prove R14.

For t>=2d, both arguments d+t and d-t lie in the outer branch
of H, giving R15 with its min(x-2b,ell), not min(x-b,ell).
I checked all three rarity ranges in R16. In the intermediate
range z=x-ell, the derivative is positive on [0,b/2] and
negative on [b/2,2b]. Its two endpoint values are at least
1-exp(-b) and exp(b/2)-1, respectively. Thus the stated
minimum is valid without a rarity-dependent constant.

For d<=1/8, E_1 lies in t>=2d and the minimum is at least
d^2/2. For d>=1, E_1 lies in t<=d/2 and the quadratic
R14 gives d^2/128. For 1/8<=d<=1, E_2 lies in t<=d/2,
and its linear bound gives d/128>=d^2/128. This reconstructs
R17 with the exact two fixed annuli.

## 3. Fixed mass and the complementary color

For ell=0 the remote mass does not disappear, so R8 must not be
used. R18 retains both source components. Its remote-source
backprojection remains fixed by I_p/a, while the rate H_0 is
(d^2-t^2)_+/2. Splitting R19 into its central and remote-mass
parts gives the stated b_0 B_(0,d) term. Since H_0>=h_0,
the remote-mass remainder is nonnegative by R20.

For the complementary central color, h_c=(d|t|-d^2/2)_+ is
unbounded but grows only linearly. Its Gaussian sup-convolution
is exactly d|s|; the quadratic tail still validates Laplace's
principle. Its sole source has old backprojection I_c/b_0.
This proves R21--R22 with the factor exp(-d|t|/2).

The d-Lipschitz bound for h_c gives I_(c,w)>=I_c exp(-d|t|),
so R23 follows. For d<=1 and t in E_1, dt/2<=1/4 and
1-exp(-dt/2)>=dt/4. Squaring gives at least V_c/256.
For d>=1, t<=d/2 and the exact receiving expression is
b_0+a exp(-A_0)cosh(dt). The nonnegative remaining term
leaves a exp(-A_0)(cosh(dt)-1)>=V_c/32. Both branches
therefore have the stated uniform constants.

## 4. Full measure, limiting constants, and quantifier order

At fixed p, positivity of the GBF relaxed expression and bounded
slot values give 0<=Bcal<=2. Its smooth O(w^2) behavior at
zero makes the full stable integral finite. Changing variables
w=t/sqrt(p) gives exactly the factor p^(sigma/2). Fatou on
the selected fixed annulus is sufficient; no unsupported global
dominated convergence is needed.

The one-sided stable mass of E_1 is
c_sigma(4^sigma-2^sigma)/sigma, and E_2 has larger mass.
This verifies R25's 128 constant. The complementary color may
use a different annulus, but each nonnegative integral has the
same common lower bound; adding them gives the stated 256
constant for the full binary experiment. The Gaussian version
likewise uses the smaller of the two positive annulus probabilities.

All limits take d,ell,a fixed before p tends to zero. A common
limiting constant does not supply a uniform convergence rate when
those parameters vary with p. The note explicitly keeps that
restriction, the auxiliary one-slice scope, and the absence of an
actual native selected/source-feasible history. No correction is
requested.
