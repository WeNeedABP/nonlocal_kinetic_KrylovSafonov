# A normalized universal kernel cannot have a nonnegative completed operator for every row

Date: 23 November 2026. Author: `/root/proof_frontier`.
Identifier: **NKM37**.
Status: **proved narrow auxiliary obstruction; independent audit requested**.
This concerns a stronger proposed kernel-level completion, not the actual
native weighted decision current and not the target Hölder theorem.

## 1. Motivation and exact scope

USP37, `potential_universal_score_superpotential_and_copy_defect.md`,
blob `066544f4eded3babe505acc900ebde741d4d5edb`, was read completely
and independently reviewed in this window. Its translated potential gives
a universal convolution kernel, with an actual boundary-copy defect. The
following elementary obstruction explains why merely normalizing such a
kernel cannot turn the full physical/time/copy operator nonnegative for
every physical row.

No statement below assumes that USP has made that invalid claim. USP
explicitly leaves the completed current open. The point is to retain a
precise diagnostic while testing future corrections.

Work in free kinetic coordinates e in R^(2d), d>=1, with physical mark
map L_t w=(-tw,w). Let k_N(t,e) be a positive random convolution kernel,
independent of the prospective physical coefficient row. Suppose that its
actual explicit-time and boundary-copy bookkeeping has been justified so
that the averaged completed operator for a constant stable row rho is

    D_rho(t,e)=partial_t kbar(t,e)+rho L_(1,t)kbar(t,e),
    kbar(t,e)=E_N k_N(t,e).                              (K1)

Here the derivative in K1 is the TOTAL derivative of the averaged
observation kernel, including the literal boundary removal of covariance
marks. It is not the explicit potential derivative with that copy omitted.
The unit full stable operator is

    L_(1,t)phi(e)=int delta_(L_t w)^2 phi(e) nu(dw)/2.

Assume kbar(t,.) is nonnegative, integrable, has positive mass, and that
the displayed operators are integrable with differentiation under the
mass integral permitted. Smooth finite-cutoff kernels satisfy these
conditions whenever their already declared time/copy bounds permit the
averaged passage. A distributional formulation gives the same qualitative
conclusion; no unproved passage is invoked here.

## 2. The mass-zero contradiction

Suppose that the averaged mass is constant on a time interval:

    int kbar(t,e)de=m_*>0.                              (K2)

This includes every normalized kernel, for which m_*=1. It also includes
an unnormalized family if its averaged mass is exactly stationary; such
stationarity must be established for the particular family before applying
this latter case.

Translation invariance and the full paired integral give
int L_(1,t)kbar de=0. Thus (K1)--(K2) imply

    int D_rho(t,e)de=0.                                 (K3)

Let rho_1 and rho_2 be two distinct positive constants in the admitted
ellipticity interval. If the proposed kernel completion asserted

    D_(rho_j)(t,e)>=0 for almost every (t,e), j=1,2,      (K4)

then (K3) would force both functions to vanish almost everywhere. At
almost every common time, subtraction would give

    L_(1,t)kbar(t,.)=0.                                 (K5)

This is impossible for a positive integrable kernel of nonzero mass.
Indeed the Fourier symbol of this operator is
-c_(d,sigma)|L_t^T xi|^sigma. Equation (K5) gives

    |L_t^T xi|^sigma khat(t,xi)=0.

The complement of the proper linear subspace {L_t^T xi=0} is open and dense.
The Fourier transform of an L1 function is continuous, so it vanishes
first on that complement and then everywhere. In particular khat(t,0)=0,
contradicting the positive mass in (K2).

Therefore a normalized universal convolution kernel cannot have a
nonnegative total physical/time/copy operator for every constant physical
row in a nontrivial interval. It already fails for two constant rows;
arbitrary rough source dependence is not needed for this obstruction.

## 3. A quantitative negative-mass diagnostic

When the operators in K1 belong to L1, write

    n_j(t)=int [D_(rho_j)(t,e)]_- de.

Because each D_(rho_j) has zero total mass, its L1 norm is 2n_j.
The triangle inequality applied to their difference gives

    (rho_2-rho_1)||L_(1,t)kbar||_1
       <=2[n_1(t)+n_2(t)],

    max(n_1(t),n_2(t))
       >=(rho_2-rho_1)||L_(1,t)kbar||_1/4.              (K6)

Thus the obstruction is a literal negative-output-mass cost, rather than
only a failure of a proof by positivity.

For a natural kinetic scale family, suppose additionally that in the
physical chart S_t e=(e_x+t e_v,e_v) one has

    kbar(t,e)=|det D_tau|^(-1) K_*(D_tau^(-1)S_t e),
    D_tau=diag(tau^(1+1/sigma)I,tau^(1/sigma)I),
    tau=T-t.                                           (K7)

Assume K_* is a fixed positive integrable profile with
0<||L_v K_*||_1<infinity. Since S_t L_t w=(0,w), stable scaling gives

    ||L_(1,t)kbar(t,.)||_1=tau^(-1)||L_v K_*||_1.        (K8)

Consequently the sum n_1+n_2 has a lower bound c/tau. Its integral to
age zero diverges. At least one of the two fixed constant rows therefore
has a nonintegrable negative-output-mass cost over that terminal interval.
No claim that a particular proposed corrected kernel satisfies K7 is
needed for this conditional scaling diagnostic.

## 4. What remains available to a genuine proof

The actual entropy current integrates a kernel operator against a specific
nonnegative old-decision loss L_0 depending on the native fields and prior.
It need not pay the entire negative output mass in K6. A retained decision
reserve, the actual source/curvature reserve, or the history-dependent
smallness of that loss may therefore still close the current.

The result also does not forbid a kernel with a genuinely changing total
mass, a row-dependent exact observation semigroup, an inequality with an
explicit signed mass/relative-clock term, or a completion valid only on
the actual selected native history. Each of those changes must retain its
own exact current and source identities.

In particular this note is not a counterexample to GRC/SLC, to CPC's
score-clock comparison, to USP's superpotential construction, or to the
original Hölder target. It rules out only replacing their remaining
weighted decision/source work by universal pointwise positivity of a
constant-mass convolution kernel.
