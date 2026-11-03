# A quantitative OU oscillation estimate and the exact Euler-residual gate

Date: 3 November 2026. Author: `/root/copy_current`.
Status: complete auxiliary candidate; independent audit requested.
Inputs: AHO, blob `deac493c48f58a4eedffa7ce84dcab077b2ead56`, and the
explicit one-sided viscosity transfer VHO, blob
`e4c9dc400ff1cdd2345cc0a583c4d008dc44d89c`.
This gives a robust conditional reduction. No small Euler residual is
assumed to follow from the original sharp-family construction.

## ERF1. Weighted residual controls oscillation on a fixed compact

Use AHO's one-position/arbitrary-velocity geometry, OU drift B,
smooth rho, and extremals. There are structural gamma_0>0 and R_0>1
such that the following holds. Fix any R>=R_0. Let F be a continuous
patched-viscosity profile with

    |F|<=N rho^gamma,       0<gamma<=gamma_0,
    M^-F-H rho^gamma <= BF-(gamma/sigma)F
                         <=M^+F+H rho^gamma,      (ERF1)

where N,H>=0. Then

    osc_{rho<=R} F <= C_R (gamma N+H).            (ERF2)

The constant depends on d,sigma,lambda,Lambda,R, and is independent
of gamma,N,H. Classical profiles are included. In particular a family
with uniformly bounded N and a fixed positive compact oscillation
cannot have both gamma->0 and H->0. The residual need not be o(gamma)
for this compact conclusion: any vanishing weighted residual suffices.

## ERF2. Exterior comparison without a positive zeroth-order shortcut

Choose 0<beta<min(1,sigma), decrease gamma_0 so 2gamma_0<=beta, and
enlarge R_0 so AHO's Lyapunov calculation gives, for rho>=R_0,

    (M^+-B)rho^(2gamma)
                       <=-(gamma/sigma)rho^(2gamma). (ERF3)

Put C_R={rho<=R}, M=max_(C_R)F, m=min_(C_R)F, and, when N>0,

    A=2N+2sigma H/gamma.

Then the following GLOBAL range enclosure holds:

    m-A(rho^(2gamma)-1) <= F
                     <= M+A(rho^(2gamma)-1).      (ERF4)

For the upper inequality set `W=M+A(rho^(2gamma)-1)`. It dominates
F on C_R and eventually at infinity, since 2gamma>gamma. If F-W
had a positive global maximum d, it would be attained outside C_R.
The smooth upper test W+d has the same velocity second differences
and drift as W. Keeping the actual central value F in the positive
zeroth-order term, the right inequality of ERF1 would imply

    -H rho^gamma
       <=M^+F-BF+(gamma/sigma)F
       <=A(M^+-B)rho^(2gamma)+(gamma/sigma)N rho^gamma
       <=-(2gamma N/sigma+2H)rho^(2gamma)
                                  +(gamma N/sigma)rho^gamma
       <-H rho^gamma.                            (ERF5)

This is a contradiction. At a viscosity contact the outside receivers
are at most the global test, so the same patched inequality applies.
The last strict inequality uses N>0, gamma>0 and rho>=1. Applying the
same argument to -F proves the lower enclosure. If N=0, F=0 and
ERF2 is immediate. This argument does not use a maximum principle
for a positive zeroth-order coefficient; the global bound on F is
explicitly retained in ERF5.

Since 2gamma<=beta,

    rho^(2gamma)-1<=2gamma rho^beta log rho.

Thus ERF4 pays every positive receiving-tail excess over [m,M] by

    (F-M)_+ +(m-F)_+
                       <=C (gamma N+H)rho^beta log rho. (ERF6)

On a fixed compact this is O(gamma N+H). On every receiving strip
over bounded y and bounded base z, its part separated from w=0 is
integrable against the stable kernel, with the same order. This is
why a weighted source in ERF1 is allowed in the compact theorem.

## ERF3. Fixed-set hitting proves the quantitative estimate

Take AHO4's starting box C containing C_R, comparison box D, fixed
horizon, and coefficient-uniform fixed-set hitting constant. Choose
compact smooth cutoffs equal to one near D. By ERF4--6 there is

    eta=C(gamma N+H)

such that F lies in [m-eta,M+eta] on their whole support. One of
`{F<=(M+m)/2}` or `{F>=(M+m)/2}` occupies at least half of C.

In the first case use the globally nonnegative cutoff
`G=chi(M+eta-F)` and start at an actual maximizer in C_R. The tested
right inequality of ERF1 and the full receiving-cutoff calculation
give

    M^-G-BG<=C(gamma N+H)                    on D.

Indeed the uncut source is at most
`(gamma/sigma)F+H rho^gamma`, bounded by C(gamma N+H) on D,
and ERF6 pays its possible positive cutoff error. VHO's nonnegative
one-sided approximation and the actual fixed-set hitting/Dynkin
comparison therefore yield

    eta>=p_*(M-m)/2-C(gamma N+H)T_0,

where p_*>0 is fixed. If the upper level set has half the volume,
use `G=chi(F-m+eta)` and an actual minimizer instead. Rearranging
proves ERF2 in either case. All true post-exit receivers are retained.

No homogeneous tangent, physical phase density, or two-sided smooth
approximation preserving an Euler derivative appears in this proof.

## ERF4. An absolute residual also controls the weighted norm

There is a complementary, stronger-at-infinity assertion. For some
structural gamma_1>0 and a fixed epsilon_*=1/8, no nonzero profile
with

    N_gamma(F):=sup |F|/rho^gamma<infinity,
    M^-F-epsilon_* gamma N_gamma(F)/sigma
       <=BF-(gamma/sigma)F
       <=M^+F+epsilon_* gamma N_gamma(F)/sigma       (ERF7)

exists when 0<gamma<gamma_1. This assertion uses an UNWEIGHTED
uniform residual, unlike ERF1. Equivalently, if the unweighted
source bound is H_abs, then

    N_gamma(F)<=sigma H_abs/(epsilon_* gamma).     (ERF8)

To verify this, normalize N_gamma(F)=1 and choose the sign so
`sup F/rho^gamma=1`. Write epsilon=epsilon_*. The one-sided
inequalities for F+epsilon and -F+epsilon have zero error in
`M^+-B+gamma/sigma`. AHO3's exterior comparison with
`c_gamma=(rho^gamma-1/4)/(3/4)` gives

    F<=(M+epsilon)c_gamma-epsilon,

where M is the maximum on its fixed compact. Necessarily
`M+epsilon>0`, and taking the weighted supremum gives
`M>=3/4-epsilon`.

Let m be the minimum there. If m>=epsilon, the same exterior
comparison for -F+epsilon gives F>=epsilon globally. But
`F-epsilon>=0` satisfies
`(M^--B+gamma/sigma)(F-epsilon)<=0`.
AHO7/VHO5 force F=epsilon, contradicting its weighted norm one.
Hence m<epsilon, and the lower comparison is

    F>=m-(-m+epsilon)(c_gamma-1).

The compact gap is therefore at least `3/4-2epsilon=1/2`. Its
global receiving excess is O(gamma rho^beta log rho), and its
ordinary source on the comparison box is O(gamma). The same
one-scale argument as AHO5 contradicts sufficiently small gamma.
This proves ERF7--8. The constant shifts are why an absolute
residual can control even a profile whose nontrivial weighted norm
would otherwise escape to infinity.

## ERF5. The exact dilation defect of an actual kinetic function

For a classical kinetic function U in a neighborhood of t=-1 define

    E_gamma U
       =sigma t partial_t U+(1+sigma)x partial_x U
                             +v dot grad_v U-gamma U.

On the slice F(y,z)=U(-1,y,z), direct algebra gives

    (partial_t+v_1 partial_x)U(-1,y,z)
       =BF-(gamma/sigma)F-(1/sigma)E_gamma U(-1,y,z). (ERF9)

Suppose the original kinetic extremal sandwich has source bound
H_source on a neighborhood of this slice, and |F|<=N rho^gamma.
The sandwich here is assumed pointwise classically, or in the
patched-viscosity sense for the subsequent viscosity formulation.
If it was initially given only almost everywhere, promoting it to
this form requires continuity of the classical transport derivative
and of the receiving extremals, with a uniform integrable tail
envelope on the neighborhood. An a.e. source bound by itself does
not select a prescribed time slice. Use H_source rather than a
value of an a.e. source representative at that time. ERF2 gives

    osc_{C_R} U(-1,.)
       <=C_R[gamma N+H_source
                    +(1/sigma)||rho^(-gamma)E_gamma U(-1,.)||_infinity].
                                                        (ERF10)

The absolute version ERF8 gives, for gamma<gamma_1,

    epsilon_* gamma N_gamma(F)
       <=||E_gamma U(-1,.)||_infinity+sigma H_source. (ERF11)

Thus a normalized nontrivial compact slice would be ruled out if
its weighted Euler defect tended to zero and its ordinary source
did too. Uniform o(gamma) relative to the nonzero weighted norm is
more than enough for the absolute statement, but has NOT been
proved for the actual sharp family.

For continuous viscosity U, one must establish the slice inequality
ERF1 rather than formally differentiate U. One sufficient interface
is a verified weighted Lipschitz bound in logarithmic dilation time
for

    F_s(y,z)=exp(-gamma s)
          U(-exp(sigma s),exp((1+sigma)s)y,exp(s)z).

Its transformed kinetic equation has the extra term
`-(1/sigma)partial_s F_s`. A uniform bound on this derivative in the
viscosity/Lipschitz sense is a bounded source in the slice inequality.
It can be justified by a quadratic penalty in s at a phase test;
the touching time slope is bounded by the stated Lipschitz constant.
Neither such a bound nor differentiability along dilation is inferred
from continuity or small-power Holder growth.

## ERF6. Why the weighted norm needs compact noncollapse

The compact normalization in ERF2 cannot be omitted in favor of an
unqualified weighted-norm conclusion. Here is an explicit auxiliary
calibration, not an original-solution counterexample.

Take gamma_n->0, L_n=1/gamma_n, W_n=1/gamma_n^2, and a fixed smooth
nondecreasing chi equal to zero on (-infinity,0] and one on [1,infinity).
Set

    F_n=rho^gamma_n
                  chi((log rho-L_n)/W_n).         (ERF12)

Then `N_(gamma_n)(F_n)=1`, F_n>=0, and F_n vanishes on every fixed
compact for all sufficiently large n. For any fixed admissible
constant even stable row L_a,

    sup rho^(-gamma_n)
       |L_a F_n-BF_n+(gamma_n/sigma)F_n|=o(gamma_n). (ERF13)

For completeness, the drift bound is
`C gamma_n exp(-2L_n)+C/W_n`, using AHO4 and the logarithmic cutoff
derivative. For rho>=exp(L_n/2), the first two directional derivative
bounds of F_n are at most C rho^(gamma_n-j), j=1,2, uniformly in n.
The usual split at |w|=rho/8, followed by the global bound
`F_n(receiver)<=C(rho+|w|)^gamma_n`, gives
`|L_aF_n|<=C rho^(gamma_n-sigma)`.
For rho<exp(L_n/2), F_n=0 and a nonzero receiver requires
`|w|>=c exp(L_n)` by AHO's directional Lipschitz bound for rho.
Its full integral is at most `C exp(-(sigma-gamma_n)L_n)`.
Combining the two regions bounds the weighted generator by
`C exp(-sigma L_n/2)`, which is o(gamma_n). This proves ERF13.

This example has no fixed compact oscillation and no small
UNWEIGHTED residual. It is consistent with both ERF2 and ERF8.
It diagnoses exactly why a weighted o(gamma) assertion must retain
the actual normalized anchors or another compact noncollapse input.

## ERF7. Saved Liouville provenance and the unpaid extraction step

The following exact sources were read in full before this reduction:

* `../../fixed_order_viscosity_liouville_openness_20261027.md`,
  blob `3d79af22f49d055ee66e6a83bee95404edfe07cb`, FVO1--4;
* `../../good_parameter_openness_liouville_equivalence_20261027a.md`,
  blob `71809348f85f612e0ac976abf217aff3200f60c5`, GPO1--4;
* `../../global_holder_viscosity_liouville_near_two_20261026b.md`,
  blob `ca7835d60e0cd05002a15c3d3d10de8bf4a5c1e0`, GVL1--5.

FVO's weighted blowup and GPO's exact equivalence produce nonconstant
ancient viscosity witnesses with small-power growth. They do not
produce exact or approximate dilation invariance. The old FVO5
classical-to-viscosity issue is already resolved by the checked TVA
construction, as GPO records; it must not be presented as still open.
TVA does not assert an estimate for the Euler derivative of its
approximants.

A global C^gamma modulus by itself gives no dilation derivative
bound: even a fixed smooth nonconstant compactly supported function
has uniformly bounded such seminorms as gamma decreases, while its
Euler derivative at a fixed phase point can be of order one. This
is only a functional calibration, not a claimed kinetic solution.
The actual equation controls physical transport; the Euler field is
a different vector field and its missing components are not paid by
that observation alone.

Logarithmic dilation averaging can make an Euler defect a small
endpoint difference divided by the averaging length. It need not
preserve compact nonconstancy, and it does not preserve a two-sided
Pucci sandwich. The latter failure is concrete even for genuine
constant-row forward solutions: take smooth nonconstant initial
data phi and -phi evolving under the two different constant rows
Lambda L and lambda L. Their mean starts at zero but has initial
time derivative `(Lambda-lambda)L phi/2`, nonzero at a suitable base.
Its velocity second differences are O(t) near that time, while its
time derivative is O(1), so the mean fails every allowed zero-source
Pucci sandwich there for small positive times. Thus a coefficient/
second-difference covariance must be paid before averaging is used.
This calibration does not assert an ancient target counterexample.

The next actual extraction obligation is therefore precise: retain
a nonzero compact oscillation of an original sharp profile or a
legally approximated slice, and prove a vanishing weighted Euler
residual while preserving its two-sided original-row inequalities
and all source/tail bounds. No such estimate is supplied by the
currently saved hypotheses. ERF is a proved conditional exclusion
and a quantitative necessary defect for a failure family, not a
resolution of the unrestricted target.
