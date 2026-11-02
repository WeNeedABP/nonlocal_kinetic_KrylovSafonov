# A Borel time factor is paid by stochastic Sobolev parameter estimates

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: complete proper-class extension candidate; self-checked,
independent audit requested. It covers K(t,v,w)=A(t)B(v)j(w), not a
nonseparable time/velocity amplitude or any spatial dependence.

The new receiving estimate is a lower POWER hitting bound on a common
physical space-time-phase box. It follows from a genuine operational
path, bounded predictable switch derivatives, and a Sobolev image-volume
estimate. No pathwise Lipschitz dependence of position on switch times
is asserted for a merely Borel time factor.

Historical scope: the inherited XIH theorem in
`research/2026-10-28-continuation/position_independent_exact_holder.md`
already includes arbitrary position-independent rows, and has a saved
independent audit conditional on its separately audited label-reduction
inputs. ASC additionally treats one affine spacetime coefficient
argument. STV is an independent constructive stopped-law proof within
a narrower class, avoiding that reduction chain; it does not enlarge
the inherited position-independent theorem scope.

## STV1. Exact class and the physical clock

Assume A and B are Borel with fixed positive lower and upper bounds,
and j is one fixed even Levy density satisfying

    lambda_0 |w|^(-d-sigma)<=j(w)<=Lambda_0 |w|^(-d-sigma),
    0<sigma<2.

Let W_u=v0+L_u, where L has the fixed generator L_j. For a starting
physical time t0, set

    q_u=integral_0^u 1/B(W_s)ds,
    C_(t0)(T)=integral_0^T A(t0-s)ds,
    Phi_(t0)=C_(t0)^(-1),
    T_u=Phi_(t0)(q_u),
    Y_u=x0-eps0 integral_0^u W_s dT_s.               (STV1.1)

Here eps0=+1 gives backward-age spatial transport X'=-V; using the
opposite sign only reflects the spatial output and leaves the estimates
unchanged. We use eps0=+1 below. The inverse U(s)=T^(-1)(s) changes the operational process to physical
age: V_s=W_(U(s)) and X_s=Y_(U(s)). Thus Y is the operationally indexed
position and X is the physical-age-indexed position. Since

    T'_u=1/[A(t0-T_u)B(W_u)]

almost everywhere, its physical velocity generator is exactly
A(t0-s)B(V_s)L_j, and its spatial derivative is -V_s. This is the
original backward generator for T f=A(t)B(v)L_j f+h.

Both C_(t0) and Phi_(t0) are uniformly bi-Lipschitz. Their regularity
uses only the positive bounds of A. No derivative or variation bound
for A is assumed, including in later switch differentiation.

## STV2. Channel split and fixed switching parameters

Use the simplex plateaus, nuisance offsets, first-jump band, final
reset mark, and operational horizon of SAC, with n=d+1 plateaus and
N=d+2 selected jumps. Choose a fixed finite constant mark channel
mu<=j on a ball large enough to contain every selected mark. Decompose

    j=mu+j_small+j_tail,
    j_small=(j-mu)1_(|w|<=R_cut),
    j_tail=(j-mu)1_(|w|>R_cut),

where R_cut is a fixed finite radius at least the selected mark-ball
radius. The three channels are independent operational Levy processes.
The tail channel has finite rate. Restrict to its event of no jump
before H, of probability at least exp(-C H R_cut^(-sigma))>0.
The small residual Z is an even square-integrable martingale with
bounded jumps and all finite moments. It still has the stable upper
maximal bound, so H and r can be chosen with

    P(sup_(u<=H)|Z_u|<=r)>=3/4.                      (STV2.1)

Fix the first-jump time s0, the nuisance plateau offsets b_0,...,b_d,
and the starting point. Only the intermediate switch times
s1,...,sd and the final operational time u are parameter variables.
For each such deterministic parameter tuple, the residual is the SAME
independent operational path and its plateau offsets are deterministic.
There is no differentiability requirement in the nuisance offsets.

Define

    W_s(s1,...,sd)=Z_s+b_k

on plateau k, with the original v0 offset before s0 and the last
b_d offset after sd. Define q_s and T_s by STV1 for this path. The
output Y_u is the original time integral in STV1. The final reset mark
only changes receiving velocity; it does not change T_u or Y_u.

## STV3. Switch derivatives of the clock are bounded and predictable

Put F_k(u)=integral_0^u B(Z_s+b_k)^(-1)ds. These are fixed bi-Lipschitz
functions of u on each residual path. For a switch sk, k>=1,

 partial_(sk) q_s
   =[B(Z_(sk)+b_(k-1))^(-1)-B(Z_(sk)+b_k)^(-1)]
                                                     1_(s>sk) (STV3.1)

for almost every parameter sk and residual path. This is differentiation
of two absolutely continuous endpoint integrals. The bound is uniform.
The corresponding weak derivative

    partial_(sk) T_s=Phi_(t0)'(q_s) partial_(sk)q_s   (STV3.2)

is also bounded uniformly. The ordinary Lipschitz chain rule suffices;
an arbitrary measurable derivative version on the null exceptional
set of Phi does not affect the weak derivative.

For each fixed parameter tuple the coefficient in brackets in STV3.1
is measurable at the actual deterministic switch time sk, and vanishes
before that switch. The process Phi'(q_s) is predictable because q is
continuous and adapted and Phi' is a deterministic Borel function.
Thus (STV3.2) has a bounded predictable version for stochastic
integration against Z after the switch. Equivalently one can obtain
that version as a weak L2 limit of predictable difference quotients.
All formulas hold for almost every tuple, which is precisely the
parameter scope needed in the Sobolev estimate.

Both q_s and T_s are pathwise uniformly Lipschitz in the switch tuple.
The same is true for each endpoint T_(sk), where one additionally
differentiates the time at which the Lipschitz clock is evaluated.
These observations do NOT imply that Y_u is pathwise Lipschitz in
the switches.

## STV4. The position map has uniform W^(1,p) moments

For fixed switches and a terminal u>sd, integration by parts against
the continuous finite-variation clock gives the EXACT identity

 -[Y_u-x0]=(Z_u+b_d)T_u
             -integral_0^u T_s dZ_s
             -sum_(k=0)^d (b_k-b_(k-1))T_(sk),       (STV4.1)

where b_(-1)=v0 and the first switch s0 is fixed. There is no quadratic
covariation term with T. This formula is applied before the final reset
mark; that mark does not alter X.

For derivatives in an EARLIER switch sk, differentiate T_s in the
stochastic integral using STV3. This is justified by stochastic Fubini
in the parameter weak formulation: for a compactly supported smooth
parameter test, integrate by parts in that parameter first, then use
the L2 continuity of the stochastic integral. The resulting derivative
is integral partial_(sk)T_s dZ_s, with the bounded predictable integrand
already identified in STV3.

Such stochastic integrals have uniform moments of every finite order.
For completeness, bounded jumps and a bounded predictable integrand
make their exponential compensator bounded by a structural constant:
use exp(y)-1-y<=y^2 exp(|y|)/2 and
integral_(|w|<=R_cut)|w|^2j(w)dw<infinity. Exponential-martingale
localization then bounds exponential moments in both signs, and hence
all polynomial moments. The same observation bounds moments of Z_u.
The remaining switch derivatives in STV4.1 are bounded clock endpoint
derivatives multiplied by fixed bounded plateau offsets.

For the TERMINAL parameter u, use the ORIGINAL integral instead:

    partial_u Y_u=-W_u T'_u                         (STV4.2)

almost everywhere. Differentiating the separate Z_u terms of STV4.1
would incorrectly leave an uncancelled jump distribution. Equation
(STV4.2), the bounded clock slope, and the finite moments of Z give
the terminal derivative budget.

Let D_op be the bounded ordered simplex of switch and terminal times,
with n=d+1 variables. For every fixed finite p>=2,

    E ||(T_u,Y_u)||_(W^(1,p)(D_op))^p<=C_p.          (STV4.3)

Constants are uniform in the starting compact, t0, all Borel A,B in
their displayed ranges, s0 in its fixed band, and each fixed nuisance
offset tuple in its allowed balls. The proof neither differentiates
B in its argument nor averages over an imagined independent physical
continuation.

## STV5. The actual pathwise map is the continuous Sobolev representative

For each fixed cadlag residual path, q and T depend uniformly
continuously, in fact Lipschitzly, on the switches. A bounded cadlag
function on [0,H] is regulated and admits uniformly accurate finite
step approximations. Apply this to Z in the Riemann--Stieltjes integral
integral Z_s dT_s. The error is at most the uniform approximation error
times the uniformly bounded total variation of T. For each finite step
approximation the integral is a finite sum of clock increments, hence
continuous in all switch and terminal parameters. This proves continuity
of the ACTUAL Y_u map. The finite plateau contribution is also continuous.

Stochastic Fubini and STV4 identify its weak derivatives for almost every
parameter and almost every residual path. Thus, after one common null
set is removed, this continuous actual map is the continuous Sobolev
representative. No separate topological coverage is attributed to a
potentially different version of the endpoint map.

## STV6. Physical durations are still a bi-Lipschitz parameter chart

Let theta_k=T_(s_(k+1))-T_(sk) denote the physical plateau durations.
Given their positive values, set the successive physical times by
addition, convert them to q endpoints through C_(t0), and recover each
operational endpoint by

    s_(k+1)=F_k^(-1)(F_k(sk)+q_(k+1)-q_k).           (STV6.1)

This is a triangular uniformly bi-Lipschitz map. Its own-endpoint
physical derivative is 1/[A(t0-T_(s_(k+1)))B(Z_(s_(k+1))+b_k)], between
the fixed two positive clock bounds. Repeated one-dimensional changes
of variable give a uniform lower and upper density for operational
Lebesgue time measure in physical duration coordinates. Joint
Lipschitz bounds follow from STV6.1 and the Lipschitz bounds of C,Phi,F_k.

Consequently (STV4.3) transfers to a fixed rectangular chart

    D=(T0,T1) x [-delta_y,delta_y]^d

of total physical age T and duration deviations y. Choose delta_y to
be a sufficiently small fixed multiple of S_min=7T0/8, so all physical
durations are positive for every T in this chart. The transformation
from (T,y) to the n durations has determinant one, as in SAC. The
bi-Lipschitz change and its uniformly bounded Jacobian transfer the
W^(1,p) moment bound to

    Psi(T,y)=(T,Y(T,y)).                             (STV6.2)

The chart and bounds are fixed before conditioning on residual events.
The initial clock value is a nuisance-dependent shift bounded by T0/8;
it does not change the uniform estimates.

## STV7. Coverage plus Sobolev image distortion gives a lower power law

On the event sup|Z|<=r, the exact physical position is still

    Y(T,y)=x_init-sum_k b_k theta_k+E(T,y),
    |E(T,y)|<=r(T-t_init).                          (STV7.1)

The minus sign is the backward transport convention. The map is
continuous by STV5. Choose the simplex, target position ball, and
rectangular chart with the strict version of SAC's affine-covering
margin: the inverse affine map sends the target residual error into
half the y cube. Brouwer's fixed point theorem then implies that at
EVERY T in (T0,T1), all target positions are covered by y in the
INTERIOR of the cube. No Lipschitz bound for E is used here.

Take p=2n>n. By STV4--6 and Markov's inequality, a structural K can be
chosen so that

    P(||Psi||_(W^(1,p)(D))>K)<=1/4.

Together with STV2.1, the small-residual and bounded-Sobolev-norm events
have intersection probability at least 1/2. These events may depend on
the nuisance offsets; their bound is uniform for each fixed offset
tuple, which suffices before the final nuisance integration.

We use the following elementary Sobolev image-volume estimate for a
continuous map F in W^(1,p) on a rectangle in R^n, p>n:

    |F(E)|^*<=C ||F||_(W^(1,p))^n |E|^(1-n/p)       (STV7.2)

for every measurable E, with outer measure on the left. To verify it,
reflect across the rectangle faces to obtain a local Sobolev extension.
Cover an open neighborhood of E by Whitney cubes with bounded overlap
of fixed enlargements. Morrey's inequality bounds each image diameter
by C |Q|^(1/n-1/p)||DF||_(L^p(cQ)). Sum the n-th powers and use Holder
across the cubes. This gives the displayed bound with the neighborhood's
volume, then let that volume decrease to |E|. In particular null sets
have null images (the required Lusin N property). The use of the full
W^(1,p) norm only enlarges the constant and avoids extension bookkeeping.

For a Borel target E in the common (T,x) box, its complete preimage
under Psi covers E by STV7.1. Applying STV7.2 on the good event, with
p=2n, gives

    |Psi^(-1)(E)|>=c_K |E|^2.                       (STV7.3)

The possible noninjectivity causes no problem: the inequality concerns
the whole preimage. The Sobolev estimate is applied in dimension
n=d+1, including physical time, rather than on an unproved fixed-time
Sobolev section.

## STV8. Actual full space-time-phase hitting and the Holder consequence

The selected channel has a positive constant joint density in all its
ordered times and marks. Its physical-duration change has a uniform
positive density by STV6. The final reset mark has unit receiving-
velocity Jacobian and does not affect the pre-jump clock or position.
The no-tail-jump probability is independent and strictly positive.
Integrating STV7.3 over the good residuals, the nuisance marks and s0
therefore gives, for every Borel target E in the common physical
(age,position,velocity) box,

    P((tau,X_tau,V_tau) in E)>=c_* |E|^2.           (STV8.1)

For the final velocity integration use
int |E_v|^2 dv>=|E|^2/|B_(V1)|. This keeps the same target subset and
actual source law, with no conditioning on a physical endpoint. The
stopping time is the actual selected-channel stopping time, bounded
by a structural physical horizon, exactly as in SAC. The same local
buffer conditions preserve (STV8.1) after exit stopping.

This quadratic hitting bound supplies a uniform overlap for any two
stopped laws on their common absolute-time box. One direct verification
is as follows. Let its Lebesgue volume be V_box. For a law mu satisfying
(STV8.1), write its absolutely continuous density as p and remove the
null support of its singular part when testing sets. For any c>0,

    |{p<c}|<=c/c_*.

Choose c=c_* V_box/4. For two such laws the set where BOTH densities
are at least c has volume at least V_box/2. Their common mass is
therefore at least c_* V_box^2/8. Alternatively the same oscillation
contraction follows by applying STV8.1 to whichever of the two sign
level sets of a shared bounded function occupies half the box.

Thus ASH2 is available with a new structural eta. ASH3's actual exit-
jump tail payment uses only the upper row bound, and ASH4--6 then apply
verbatim: the rescaled kernel is

    A(t0+rho^sigma t) B(v0+rho v) j_r(w),
    j_r(w)=rho^(d+sigma)j(rho w),

which remains in exactly the same proper class with uniform bounds.
This proves the full Euclidean interior Holder estimate of the saved
target for the proper subclass

    K(t,x,v,v+w)=A(t)B(v)j(w).                       (STV8.2)

If only the total ellipticity lambda nu<=K<=Lambda nu is specified,
normalize at reference t_*,v_*: j_*(w)=K(t_*,v_*,w),
A_*(t)=A(t)/A(t_*), and B_*(v)=B(v)/B(v_*). The fixed profile lies
between lambda nu and Lambda nu, while each scalar ratio lies between
lambda/Lambda and Lambda/lambda. All constants can consequently be
expressed through the original d,sigma,lambda,Lambda.

## STV9. Scope of the advance

The proof permits arbitrary Borel time and velocity factors separately,
all stable orders, all dimensions, and all finite ellipticity ratios.
It keeps actual transport, actual physical receiving time, and the
original source/exit comparison. Its stochastic parameter estimate
replaces a false pathwise Lipschitz claim by a checked weaker power
hitting bound sufficient for oscillation contraction.

For a nonseparable a(t,v), the clock T_u no longer has the form Phi(q_u)
with a uniformly bi-Lipschitz deterministic Phi and additive fixed
plateau integrals. For x-dependent rows, the later clock also reads the
altered physical position. The bounded predictable switch derivatives
used here have not been proved in either setting. General state- and
mark-dependent rows lose even the single fixed operational Levy path.
None of these remaining classes is included by STV8.2, and the exact
arbitrary-row target remains unresolved.
