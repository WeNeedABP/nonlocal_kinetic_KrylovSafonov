# A growing-receiver upper-bound test: centered flux, smoothing, and the lost moment

Date: 2026-11-04. Author: /root/counterexample.
Status: complete upper-bound test with an exact scoped calibration.
Abbreviation: GAF.

GCD requires order R_alpha complete temporal crossings of its growing
receiver average. This note tests whether broad averaging can supply
an o(R_alpha) upper bound. It proves a vanishing centered flux on the
controlled law's own weighted population, identifies the best direct
smoothed estimate from the zeroth moment, and exhibits exactly the
pointwise information that this moment can discard. It does not prove
the required upper bound.

## GAF1. Exact growing moments and their signs

Fix one even nonnegative smooth psi supported in [-1,1], with integral
one, and set psi_R(v)=R^(-1)psi(v/R), R>=1. Use the same full sharp
field U_alpha as GCD and write

    F_R=integral psi_R(v)U_alpha(t,x,v)dv,
    J_R=integral v psi_R(v)U_alpha(t,x,v)dv,
    S_R=integral v^2 psi_R(v)U_alpha(t,x,v)dv.             (GAF1)

The positive sampling estimate in GAF2 requires only this continuous
field and its verified Q law. For the DIFFERENTIAL upper-bound test
in GAF1 and GAF3--4, separately suppose a classical field U obeys

    (partial_t+v partial_x)U=epsilon L_k U+g,
    epsilon in {+1,-1}.

Within that test use F_R,J_R,S_R for the moments of this classical U.
The true exterior velocity values are retained. The forward physical
equation uses epsilon=+1; the forward reflected ancient martingale
convention uses epsilon=-1. An actual classical realization may have
a nonzero residual g, which must be retained. The continuous MRP
limit is a viscosity Pucci-sandwich profile, and no classical or
Lebesgue weak equation for it is asserted here merely from its
martingale realization. Under the stated classical premise, the
exact first two weak identities are

    partial_t F_R+partial_x J_R=epsilon A_R+G_R,
    partial_t J_R+partial_x S_R=epsilon B_R+H_R,          (GAF2)

    A_R=integral psi_R L_k U,
    B_R=integral v psi_R L_k U,
    G_R=integral psi_R g,
    H_R=integral v psi_R g.

For |g|<=H on the source receiver ball, |G_R|<=H and |H_R|<=RH.
The identities follow from finite mark cutoffs and the actual local
classical derivatives plus the full true tail, exactly as in WAI.
No derivative of k is taken in this source-side formula.

## GAF2. A genuine vanishing centered flux on Q's own population

Let b=clip_[0,1] U_alpha, m_R=integral psi_R b, and
J_R^b=integral v psi_R b. Evenness gives integral v psi_R=0.
For either bit i,

    |J_R^b(t,x)|
      =|integral v psi_R(v)(b(t,x,v)-i)dv|
      <=R |m_R(t,x)-i|.

In particular the deterministic pointwise bound is

    |J_R^b|<=R min(m_R,1-m_R).                            (GAF3)

Retain GCD's weight a_R(v)=(1+|v|/R)^(-1-sigma) on the CURRENT
ORIGINAL velocity of TSC's actual law Q. UCT/GCD's weighted deficit
therefore gives, on a fixed time-space rectangle J x B,

    E_Q integral_J 1_(X_t in B)a_R(V_t)
                                  |J_R^b(t,X_t)|dt
                         <=C alpha R^(1+sigma).          (GAF4)

At GCD's optimized R_alpha=alpha^(-1/(1+2sigma)), this is

                         C R_alpha^(-sigma)->0.          (GAF5)

This conclusion is stronger than merely bounding the flux by R.
It uses the centered broad receiver distribution and the SAME
verified Q population, with no transfer to P or to Lebesgue measure.

For the unclipped flux, the true growing-ball range estimate gives

    |J_R-J_R^b|<=C_Q alpha R[1+log(2+R)](2+R)^alpha

on that rectangle. At R_alpha its right side is
O(R_alpha^(-2sigma)log(2+R_alpha))=o(R_alpha^(-sigma)).
Thus (GAF5), after changing its constant, also holds for J_R.

The exact weak identity (GAF2), however, is integrated against
Lebesgue dt dx. No domination has been proved that converts
(GAF4) into a Lebesgue L1 bound for J_R. Inserting the occupation
weight into (GAF2) instead would differentiate that rough measure.
That operation is not justified by (GAF4).

## GAF3. Source-velocity-independent rows: the true averaged action decays

For this section only assume k(t,x,v,w)=k(t,x,w), even in w and in
the fixed stable interval. The operator is self-adjoint in velocity
at each (t,x), so

    A_R=integral U L_k psi_R,
    B_R=integral U L_k(v psi_R).                          (GAF6)

For globally bounded U, exact scaling and the ordinary small/large
mark split give

    |A_R|<=C M R^(-sigma),
    |B_R|<=C M R^(1-sigma).                              (GAF7)

The bound is also uniform for any CLASSICAL field satisfying the
normalized sharp range envelope at the polynomial radii used in GCD,
despite its nonconstant true exterior. This is an estimate conditional
on that envelope and the differential premise, not an identification
of a classical operator on the continuous MRP limit.
Indeed a direct split into |v|<=2R and |v|>2R proves

    |L_k psi_R(v)|
      <=C R^(-1-sigma)(1+|v|/R)^(-1-sigma),              (GAF8)

and the same right side times R bounds L_k(v psi_R).
Inside |v|<=2R, use the fixed shape's second derivative and sup
norm after scaling. Outside, psi_R(v)=0 and only jumps landing
in its support contribute; their density is at most C|v|^(-1-sigma).
The L1 norm of v psi_R is O(R), giving the second version.

The true range bound on a fixed time-space rectangle is

    |U_alpha(t,x,v)|
      <=1+C_Q alpha[1+log(2+|v|)](2+|v|)^alpha.

Substitution v=Ry in (GAF8) therefore gives

    |A_R|<=C_Q R^(-sigma)
                     {1+alpha[1+log(2+R)](2+R)^alpha},

with its corresponding R^(1-sigma) bound for B_R. The integrals
in y are uniformly finite for alpha<=sigma/4. At every radius
R bounded by a fixed power of 1/alpha, the braces are uniformly
bounded. This explicitly pays the complete true exterior.

For the unrestricted row, (GAF6) becomes instead the second
difference of the PRODUCT psi_R(v)k(t,x,v,w), and similarly for
v psi_R. The scaling in (GAF7) is then unproved and may not be
inferred from boundedness of k. Products are defined as zero
off the source support, as in the corrected WAI4 convention.

## GAF4. What the zeroth moment actually gives after spatial smoothing

Still under that CLASSICAL, source-velocity-independent premise,
let phi be one fixed nonnegative smooth function supported in [-1,1]
with integral one, and put phi_ell(x)=ell^(-1)phi(x/ell).
Thus ||phi_ell'||_1=ell^(-1)||phi'||_1. Choose ell so its support
fits inside a fixed spatial buffer. Set F_(R,ell)=phi_ell*F_R.
Since ||J_R||_infinity<=C_Q R at polynomial sharp radii, the first
identity in (GAF2) and (GAF7)--(GAF8) yield

    ||partial_t F_(R,ell)||_infinity
                    <=C_Q(R/ell+R^(-sigma))+H.          (GAF9)

For a globally bounded general U, replace C_Q by C M.
The complete-crossing count for this SMOOTHED average is at most
twice its ordinary temporal variation, because the band has gap 1/2.
On a fixed rectangle,

    integral_B C(F_(R,ell)(.,x);J)dx
                 <=C_Q(R/ell+R^(-sigma)+H).             (GAF10)

At any fixed admissible ell, this is O(R), not o(R). Moreover it
is a statement about a different spatially smoothed observable.
The sharp same-time spatial modulus only gives

    ||F_(R,ell)-F_R||_infinity<=ell^(alpha/(1+sigma))     (GAF11)

for a kernel supported in [-ell,ell]. To make this particular
bound <=1/32, one must take

    ell<=exp[-(1+sigma)log(32)/alpha].                   (GAF12)

Preserving fixed middle-band crossings by this deterministic
comparison therefore costs an exponential factor in (GAF10).
This upper estimate does not contradict GCD's order-R_alpha debt.
There is no claim that (GAF12) is necessary for the actual field;
it is the requirement of the available modulus-based bound.

For arbitrary rows even (GAF9) retains the unpaid averaged small-mark
action. Thus the favorable cancellation in (GAF7) has been tested
in its genuinely valid scope, rather than silently assumed in the
full target.

## GAF5. Exact broad-average calibration with full-amplitude crossings

The following smooth fields show that the zeroth averaged identity,
centered flux bound, and even EXACT cancellation of averaged collision
and forcing do not imply any complete-crossing upper bound. They are
NOT bounded-forcing solutions of the full target.

Let s(y)=tanh(y), fix k_0>0, take the constant stable operator
L=k_0 L_nu, and put

    kappa=1/4,       A=2/5,
    m_s=integral y psi(y)s(y)dy>0,
    mu_2=integral y^2 psi(y)dy>0,
    c_R=kappa R m_s.

For any N>=1 define the globally bounded smooth field

    U_(N,R)(t,x,v)
       =1/2+A[1+kappa s(v/R)]sin(N(x-c_R t)).           (GAF13)

Since A(1+kappa)=1/2, it takes values in [0,1] everywhere.
Evenness of psi and oddness of s give EXACTLY

    F_R=1/2+A sin(N(x-c_R t)),
    J_R=c_R(F_R-1/2),
    S_R=R^2 mu_2[1/2+A sin(N(x-c_R t))].               (GAF14)

In particular

    partial_t F_R+partial_x J_R=0.                     (GAF15)

The stable operator preserves oddness and L(1)=0. Hence

    integral psi_R L U_(N,R)=0                        (GAF16)

exactly, with the full velocity tail retained. The function s is
bounded with bounded second derivative, so Ls is bounded for every
0<sigma<2; all source integrals are legitimate. Defining the true
pointwise forcing h=(partial_t+v partial_x)U_(N,R)-L U_(N,R),
one therefore also has

    integral psi_R h=0.                               (GAF17)

Every fixed nondegenerate time interval contains at least
c N R-C complete [1/4,3/4] crossings of F_R(.,x), uniformly in
x. This follows from its temporal angular frequency N c_R and
its range [1/10,9/10]. Thus even the exact zero right side of
the averaged equation permits arbitrarily many FULL crossings.
The centered pointwise bound (GAF3) holds automatically for this
field, since U_(N,R) lies in [0,1].

This is not a PDE counterexample. At a phase with sin=0 and
|cos|=1, take v=0, which lies inside the original target velocity
core for every R. Since s(0)=0, the collision term vanishes and

    |h|=A N c_R=A kappa m_s N R>=c N R.                (GAF18)

Such phases occur in every fixed spatial interval once N is large.
The pointwise forcing is therefore unbounded when N R diverges.
Only its signed zeroth velocity average was zero.

## GAF6. The first moment detects exactly what that calibration discarded

For (GAF13)--(GAF14), direct differentiation gives

    partial_t J_R+partial_x S_R
       =A N R^2[mu_2-kappa^2 m_s^2]
                                  cos(N(x-c_R t)).     (GAF19)

Cauchy--Schwarz and |s|<=1 imply m_s^2<=mu_2. Thus the bracket
is at least (1-kappa^2)mu_2>0. The collision first moment has the
form C_(psi,s,k_0) R^(1-sigma) sin(N(x-c_R t)); at the phases used
in (GAF18) it is exactly zero. The first moment of h is then of
order N R^2. A pointwise forcing bound H would instead give
|integral v psi_R h|<=RH, immediately ruling out this calibration
when N R is large.

Thus the large term lost in the zeroth moment is an actual
velocity-dependent transport residual, detected already by the
next moment. This observation does not close the hierarchy for
general fields: S_R is an additional unknown, and in the full
rough-row class B_R also retains the unpaid coefficient-product
difference. A proof must use such retained kinetic information,
or another source-sensitive estimate, rather than only (GAF15).

## GAF7. Outcome and exact dependencies

The new positive bound is (GAF5): at the GCD scale the centered
flux is O(R_alpha^(-sigma)) on Q's own naturally weighted actual
occupation. Its Lebesgue counterpart has not been established.
The source-independent calculation gives only the stated smoothed
O(R/ell) crossing estimate, and the explicit calibration shows
why signed zeroth-moment cancellation cannot by itself strengthen it.

Sources reconstructed:

- GCD, counter_growing_receiver_complete_crossing_debt.md,
  2867182933f15fa13f006ba6c7fcb4619baad6a6, and its independent
  audit comm_audit_growing_receiver_crossing_debt.md,
  3e31b22d8e410a41192b32f888bb5eca7fc7fc9c.
- WAI, counter_weak_average_time_derivative_test.md,
  0f2c79bdc9c7b69d0d3a92c39ac95963a585e73e: cutoff identity,
  full true exterior and original source-domain convention.
- UCT, defect_controlled_curvature_uncapped_spatial_trace.md,
  1efa64a567829cba3b575c59c958dcdd58a5fbd6: own-Q receiver budget.
- AHB, ../2026-10-30-window/current_ancient_horizon_curvature_budget.md,
  1f03dfed40ed048469ae409ca9921d6bc36be82c: global sharp range and
  actual-law budgets; GCD6 records its expanding-ball specialization.

No o(R_alpha) upper bound for the SAME faithful growing proxy is
proved. The unrestricted exact Holder target remains open.
