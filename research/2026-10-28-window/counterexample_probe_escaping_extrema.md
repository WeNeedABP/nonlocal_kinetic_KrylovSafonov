# Escaping extrema close the superunit Riccati profile problem

Date: 2026-10-28. Author: `/root/counterexample_probe`.
Status: written auxiliary theorem, author checked; fresh reconstruction
requested. The external Hölder interface was inspected in its primary
source, with exact parameter conversion below.

Dependencies: RRM actual profile realization; REX finite explosion;
ROS all-order overshoot estimate. These are auxiliary one-dimensional
profile results. No assertion of the unrestricted kinetic target follows.

## EEX1. Statement

Let 1<sigma<2, a>0 and 0<lambda<=Lambda. If bounded F in C2(R)
satisfies

       M^-F(z)<=-a z^2 F'(z)<=M^+F(z)       for every z,       (EEX1.1)

then F is constant. No endpoint limit, monotonicity, derivative-growth
bound, or uniform continuity at infinity is assumed.

The mechanism supplies the missing critical-scale modulus only along
an escaping sequence approaching the GLOBAL supremum. That is enough
for the fixed-prefactor outflow estimate.

## EEX2. Primary-source compactness input and hypothesis check

Primary source: H. Chang-Lara and G. Dávila,
*Hölder estimates for non-local parabolic equations with critical drift*,
arXiv:1408.0676v1 (4 August 2014),
https://arxiv.org/pdf/1408.0676 . Inspected Definition 2.3 (PDF page 5),
the extremal/viscosity definitions, and Corollary 7.1 (PDF page 37).

The used consequence is local C^alpha compactness for globally bounded
functions satisfying both extremal inequalities with order sigma>=1,
stable kernel bounds, and uniformly bounded scale-adjusted drift.
Apply Corollary 7.1 to a function constant in its time variable, with
zero right-hand side. Its required weighted tail norm is controlled
by the global bound. No kernel derivatives or coefficient continuity
are hypotheses of this corollary.

In the source normalization, set lambda_*=lambda/(2-sigma) and
Lambda_*=Lambda/(2-sigma). An even kernel has zero annular first
moment. A drift bounded by B satisfies Definition 2.3 with beta=B,
because r^(sigma-1)<=1 for r<1. Enlarging from the even family to
the source's full admissible family preserves both required
extremal inequalities. This verifies the interface for the rescaled
functions below, with constants independent of their sequence index.

No claim about the original kinetic theorem is imported from this
ordinary, fully elliptic one-dimensional estimate.

## EEX3. The global supremum is approached at positive infinity

RRM gives an actual harmonic realization from every finite starting
point, and REX gives finite explosion only to +infinity. For
tau_R=inf{t:Z_t>=R}, bounded optional stopping gives

       F(z)=E_z F(Z_(tau_R))<=sup_(y>=R) F(y).

Let R tend to infinity and then take the supremum over finite z.
Writing S=sup_R F, we obtain

       S=limsup_(R->infinity)F(R).                           (EEX3.1)

The reverse inequality is immediate from the definition of S.
The same reasoning applies to the infimum, although it is not needed.
Choose R_n->infinity with F(R_n)->S.

## EEX4. Blow up at the critical outflow scale

Set

       delta_n=R_n^(-2/(sigma-1)),
       g_n(y)=F(R_n+delta_n y).

All g_n have the same global bound as F, and g_n(0)->S. Scaling
the centered extremals in (EEX1.1) gives

       M^-g_n(y)<=-b_n(y)g_n'(y)<=M^+g_n(y),
       b_n(y)=a delta_n^(sigma-1)(R_n+delta_n y)^2
             =a(1+delta_n y/R_n)^2.                         (EEX4.1)

On each fixed compact interval, b_n converges uniformly to a and is
at most 4a for all sufficiently large n. Apply the source-checked
estimate from EEX2 on unit intervals in a finite covering of that
compact. The global bound pays every receiving tail. This gives
uniform local C^alpha bounds for g_n. A diagonal subsequence converges
locally uniformly on R to a bounded continuous g with

       g(0)=S,       g<=S       on all of R.                 (EEX4.2)

The limit satisfies

       M^-g+a g'<=0<=M^+g+a g'                              (EEX4.3)

in the patched viscosity sense. Here is the relevant limiting
check. A smooth strict local upper or lower test gives nearby
contacts for g_n. In a fixed small increment ball use that test;
outside it, local uniform convergence passes every fixed bounded
increment region, while the common global bound controls the
remaining tail by C A^(-sigma) beyond radius A. Send A to infinity.
The drift coefficients converge locally uniformly, so their tested
first derivatives also pass. Thus no uncontrolled receiving tail
or diverging drift is hidden in (EEX4.3).

## EEX5. Strict maximum principle at the limiting extremum

Use the constant upper test S at y=0, patched into g on a radius
rho ball. It has derivative zero. Every centered increment of
the patched function at zero is nonpositive, because g<=S globally.
The upper inequality in (EEX4.3) therefore gives

       0<=M^+(patched g)(0)
         =-(lambda/2) integral_(|w|>=rho)
                   [2S-g(w)-g(-w)] |w|^(-1-sigma)dw <=0.

The nonnegative deficit integral is zero. Continuity forces g=S
outside the rho ball. Since rho>0 is arbitrary, g is constant
everywhere. This is a direct nonlocal maximum-principle calculation;
it does not invoke a regularity estimate at the original kinetic
degeneracy or presume a Markov uniqueness property.

Every convergent subsequence has this same limit. Local compactness
therefore proves, along the chosen near-supremum sequence,

       sup_(0<=h<=L delta_n)|F(R_n+h)-F(R_n)| ->0
                    for each fixed finite L.               (EEX5.1)

Indeed a subsequence violating (EEX5.1) would have a locally uniform
subsequence whose limit is the constant S, a contradiction.

## EEX6. Insert the obtained modulus into the outflow estimate

Fix L>=L_* from ROS and use ell_n=L delta_n. ROS4.1 yields, for
each fixed finite starting point z,

       |F(z)-F(R_n)|
         <=omega_F(R_n,L delta_n)
             +C||F||_infinity[R_n^(-sigma)+L^(1-sigma)].

The equality delta_n^(1-sigma)=R_n^2 explains the fixed-prefactor
term. Let n tend to infinity, using (EEX3.1) and (EEX5.1):

       |F(z)-S|<=C||F||_infinity L^(1-sigma).

Now let L tend to infinity. Since sigma>1, F(z)=S for every z,
which proves EEX1.

## Exact scope

Together with REX8/RRM, bounded C2 Riccati Pucci profiles are now
excluded for 0<sigma<1 and 1<sigma<2 by the written arguments,
subject to their recorded audits. The critical order sigma=1 is
not covered: its drift does not become bounded by a spatial
rescaling, so EEX4's compactness input cannot be reused there.
At that order ROS provides a fine actual overshoot scale but still
needs a corresponding profile trace or another argument.

These are restrictions on a degree-zero stationary one-dimensional
profile architecture. They do not settle arbitrary x/t-dependent
kinetic solutions, and no novelty claim is made relative to the
repository's existing restricted-case theorems.
