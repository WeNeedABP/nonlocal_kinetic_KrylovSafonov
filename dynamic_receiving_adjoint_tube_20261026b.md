# Dynamic receiving adjoints: exact cancellation and the boundary-law obligation

Date: 2026-10-26. Author: `/root/entropy_flux/tube_adjoint`.
Status: auxiliary derivation, self-checked; independent audit pending.

The complete target is the marked statement in `launch_message.txt`.
This note does not prove its Holder estimate. It identifies precisely what
a positive dynamic receiving adjoint removes from PET/SWO and what it must
replace. The final example rules out a uniform *small-time near-identity*
estimate for such adjoints, not a uniform density bound or the target.

Inputs inspected: the exact target, `solution_weighted_random_occupation_20261026.md`
and `pair_entropy_crossing_probe_20261026.md`. All generator identities below
are proved directly. Write sigma=2s in (0,2).

## DRA1. The moving-tube duality identity

First take deterministic absolutely continuous boundaries a(r)<b(r),
with a'=-V0 and b'=-V1. Write S(r)=t_star-r and

    F(r,x,u)=f(S(r),x,u),
    partial_r F=u partial_x F-L_r F-h_r.

Here L_r is the FULL original receiving generator at (S(r),x,u).
For the algebra initially use smooth data and an integrable density rho
for which all terms and boundary traces exist. Assume

    partial_r rho=u partial_x rho+L_r^* rho+q.       (DRA1.1)

The adjoint is defined by duality in the receiving velocity at each
fixed (r,x); no interchange of source and receiving kernels is made.
Set I(r)=integral_a^b integral_R rho F du dx. Reynolds' formula and
velocity duality give exactly

    I'(r)=integral_R [(u-V1)rho(r,b,u)F(r,b,u)
                    -(u-V0)rho(r,a,u)F(r,a,u)]du
             +integral_a^b integral_R [q F-rho h_r]du dx.  (DRA1.2)

Indeed the interior transport is integral u partial_x(rho F), and
the two collision terms are integral (L^*rho)F-rho LF=0. This cancels
the receiving collision operator regardless of its source dependence,
radial dependence or lack of pair symmetry. It is a dynamical duality
identity; it asserts neither existence nor uniform trace bounds for a
classical rho under the target's rough coefficients.

If rho is defined only on an admitted velocity interval J and is killed
on exiting J, full velocity duality must retain the velocity-exit flux.
It is not legitimate to extend rho by zero and erase the exterior values
of F. The weak/particle formulation below retains them automatically.

## DRA2. Positive realization and exact exit law

Suppose an original receiving process (Y_r,U_r) with generator

    -u partial_y+L_r

is available in the relevant filtration. Let theta be its first exit
from the open moving tube a(r)<Y_r<b(r), from an admitted velocity set,
or the terminal time. Retain the triggering velocity jump and its full
exterior value. The classical solution test is then

    E F(theta,Y_theta,U_theta)
       =E F(0,Y_0,U_0)-E integral_0^theta h_r(Y_r,U_r)dr. (DRA2.1)

This follows from the generator equation and stopped Dynkin formula.
It remains valid with an initial finite measure, by linearity. Its
occupation measure is a weak positive realization of (DRA1.1) with
q=0 and absorbing inflow boundary condition. No density is needed to
state (DRA2.1).

For the kinetic forward density, the relative physical velocity at the
right boundary is V1-u; outward flux there is (V1-u)_+ rho. At the left
boundary it is u-V0, giving outward flux (u-V0)_+ rho. Thus with zero
inflow, the displayed boundary term in DRA1.2 is MINUS the outflow
integral of F. This sign agrees with DRA2.1. Spatial exits are continuous
in position, whereas velocity exits retain their overshoots.

For adapted random source boundaries the same stopped particle formula
is legitimate if the receiving process has the asserted original
generator in the JOINT filtration. One must establish that construction
or work at an admitted actual approximating level. Conditioning on the
ENTIRE future boundary path does not establish it and is not used here.
At the source boundaries, their velocities may jump while their positions
remain continuous. That creates no spatial overshoot; the stopping rule
still retains any simultaneous receiving jump.

## DRA3. Exact entropy version

For C2 eta define the full receiving Bregman remainder

    R_eta(F)(u)=integral [eta(F(u'))-eta(F(u))
                              -eta'(F(u))(F(u')-F(u))]K(u,u')du'.

Then

    partial_r eta(F)=u partial_x eta(F)-L_r eta(F)
                                      +R_eta(F)-eta'(F)h_r.

Consequently DRA1.2 for eta(F) has the additional bulk term
integral rho R_eta(F) and source -integral rho eta'(F)h_r, as well as
q eta(F). For convex eta and positive rho the Bregman term is positive.
Equivalently,

    E eta(F_exit)-E eta(F_initial)
       =E integral_0^theta [R_eta(F)-eta'(F)h_r](Y_r,U_r)dr. (DRA3.1)

This is an exact positive receiving-energy identity. Its energy is along
the NEW receiving path, not the source Gamma budget in PET/TPF. A small
source near-extremal gap bounds the right side only after the initial
receiving law is itself shown to carry that small gap.

## DRA4. What quantitative bridge is actually required

Let mu_1 be the original high-label marked boundary measure, for example

    E integral w_r H(u) delta_(r,X1(r),u) du dr,

for the SAME clock and stopping convention used to prove
integral (1-F) dmu_1<=delta. Let nu_1 be the receiving process's exit
law on that boundary. If, for some finite A,

    nu_1 <= A mu_1,                                  (DRA4.1)

as positive measures on clock, boundary position, velocity AND retained
source record, then integral (1-F)dnu_1<=A delta. More generally a
decomposition nu_1=nu_good+nu_bad with nu_good<=A mu_1 and
mass(nu_bad)<=epsilon gives A delta+epsilon.

This implication is immediate for 0<=F<=1. Its hypotheses cannot be
replaced by mere absolute continuity at each fixed parameter, by weak
convergence, or by domination after discarding physical time/source
record. For a target argument one also needs nontrivial mass exiting
the high boundary, a low-gap initial receiving law, and control of the
other exit channels. An initial receiver launched independently from
an interior tube distribution has no inherited low-gap budget.

Thus dynamic adjoint cancellation exchanges the unpaid microscopic
collision flux for a QUANTITATIVE boundary harmonic-measure comparison.
It does not by itself prove that comparison. A successful construction
would be a genuine way around the fixed-receiver PET3 algebra, since
rho is dynamical and changes the boundary measure rather than merely
changing a local scalar entropy.

## DRA5. Uniform short-time adjoint freezing is false

Here is a quantitative obstruction to treating the evolved receiving
density as its original smooth density plus a uniformly vanishing error.
It already occurs in a simple factorized velocity kernel, without any
spatial dependence. Fix 0<gamma<1 and let

    a_n(u)=1+gamma cos(nu),
    L_n phi(u)=a_n(u) L_0 phi(u),
    L_0 phi=PV integral [phi(u+w)-phi(u)]|w|^(-1-sigma)dw.

All kernels have the SAME ellipticity tuple (1-gamma,1+gamma), are smooth
in u for each n, and are increment-even. Define

    c_sigma=integral_R (1-cos z)|z|^(-1-sigma)dz>0.

For phi_n(u)=cos(nu), exact Fourier algebra yields

    L_n phi_n=-c_sigma n^sigma a_n(u)cos(nu),
    L_n^2 phi_n=c_sigma^2 n^(2sigma) a_n(u)
                    [cos(nu)+gamma 2^(sigma-1)cos(2nu)]. (DRA5.1)

In particular ||L_n^2 phi_n||infinity<=C0 n^(2sigma), where
C0=c_sigma^2(1+gamma)(1+gamma 2^(sigma-1)) is independent of n.

Take a fixed smooth compactly supported probability density H in
(-1/4,1/4), and start the process U^n with this density. Such a process
can be constructed by a bounded time change of a symmetric stable process:
if Z is the unit stable process, set B(s)=integral_0^s 1/a_n(Z_q)dq,
let A be its inverse, and set U_t=Z_(A(t)). The clock is strictly
increasing and bi-Lipschitz; the usual stopped test-martingale change
of variables directly gives generator a_n L0.

Twice applying Dynkin's formula to the bounded smooth trigonometric
tests gives

    E phi_n(U_t)-E phi_n(U_0)
       =t integral H L_n phi_n+R_n(t),
    |R_n(t)|<=C0 t^2 n^(2sigma)/2.                   (DRA5.2)

No derivative bound uniform in n is needed; the displayed generator
bounds justify this identity separately for each n. Oscillatory
integration against the fixed H gives

    integral H a_n cos(nu)=gamma/2+o(1).

Choose a fixed b>0 small enough that C0 b/2<=c_sigma gamma/8 and set
t_n=b n^(-sigma). For sufficiently large n the last integral is at
least gamma/4. Therefore

    E phi_n(U_(t_n))-E phi_n(U_0)
                            <=-b c_sigma gamma/8<0. (DRA5.3)

If nu_n(t) is the velocity law, its total variation norm in the
convention ||nu||TV=sup_(|g|<=1)|integral g dnu| consequently obeys

    ||nu_n(t_n)-H(u)du||TV>=b c_sigma gamma/8.          (DRA5.4)

The time t_n tends to zero. Thus no function omega(t)->0 can bound
this TV difference uniformly over the target kernel class, even for
this fixed smooth initial receiver and even in this restricted family.

The example is unaffected by killing at |u|=1/2: choose a fixed smooth
nonnegative test g which vanishes on the support of H and is at least
one for |u|>=1/2. Its full stable generator is bounded uniformly, so
stopped Dynkin gives P(exit by t)<=C t, with the exit jump retained.
Removing these paths changes (DRA5.3) by at most C t_n. Hence the same
positive lower bound, slightly reduced, holds for the killed sublaw.

This is NOT an obstruction to mere uniform comparability of densities.
Indeed the factorized family has the explicit stationary reference
measure a_n(u)^(-1)du, comparable to Lebesgue measure. It is also not
an actual bounded-source near-extremal kinetic counterexample. It only
shows that a short receiving lifetime of order tube width does not,
under the target assumptions, justify replacing the evolved adjoint
weight by the originally sampled H with a vanishing relative error.

## Next exact obligation

Construct the positive joint receiving law and prove DRA4.1 (or a
quantitative good/bad variant) for its full boundary exit record, with
constants compatible with the shrinking tube. A fixed-receiver
near-identity perturbation cannot supply this in the full kernel class
by DRA5. The original PDE target remains unresolved.
