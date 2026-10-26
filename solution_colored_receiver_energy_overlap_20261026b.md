# Paid receiver energy and a two-population overlap reduction

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: auxiliary derivation, self-checked; independent audit pending.
This is a solution-specific positive result. It uses no uniform receiving
density or exit-law domination and does not prove the target.

Inputs: the original LCO low/high color compensators, BIR's adapted
boundary-injection construction and its exact classical testing interface.
The generic original-record exit-law route is obstructed by ASB. The
present conclusion instead pays energy along the actual receivers.

## SRE1. Full receiver energy is paid by the injected solution color

Let 0<=f<=1 solve the original kinetic equation with source h on the
admitted receiving region. Use backward physical time S_r=t_star-r and
the finite original receiving cutoff K^epsilon=1_(|w|>epsilon)K.
For a particle launched at a predictable time a from an admitted incoming
boundary state, stop at b<=T, retaining its spatial, velocity and
source-triggered terminal records. Set F_r=f(S_r,X_r,U_r). Then

    dF_r=dM_r+b_r dr,
    |b_r|<=e_epsilon:=||h||infinity+C M_2 epsilon^(2-sigma),
    d<M>_r=Gamma_(K^epsilon)(f)(S_r,X_r,U_(r-))dr.       (SRE1.1)

Here M_2 is the finite second velocity derivative bound of this individual
classical f on the compact receiving region. The original equation and
increment evenness give the displayed consistency error. No derivative
bound uniform over solutions is asserted. Terminal velocity overshoots
keep their actual f values in [0,1].

Stopped Ito, F_b^2<=F_b, and the first-moment identity yield

    E integral_a^b Gamma_(K^epsilon)(f)dr
       =E[F_b^2-F_a^2-2 integral_a^b F_r b_r dr]
       <=E[F_a-F_a^2]+3e_epsilon E(b-a)
       <=E F_a+3e_epsilon E(b-a).                    (SRE1.2)

The same reasoning applied to 1-f gives the high-color version with
initial cost E(1-F_a). Also, for the alive occupation,

    E integral_a^b F_r^2dr
       <=E integral_a^b F_r dr
       <=T E F_a+e_epsilon T E(b-a).                 (SRE1.3)

For SRE1.3 extend the stopped F after b and integrate the conditional
first-moment inequality; its nonnegative terminal value permits dropping
the post-b interval on the left. This avoids multiplying a fixed-time
martingale identity by a future survival event.

Integrate these identities over a predictable finite injection intensity.
If its total expected mass is m and its low initial color cost is c_0,
the total receiver energy is <=c_0+3e_epsilon Tm and its integrated
F^2 is <=Tc_0+e_epsilon T^2m. High receivers have the corresponding
bounds for 1-f. In BIR/LCO, c_0<=delta, m<=1/16 and T||h||<=delta.
Thus both quantities are O(delta), plus the displayed individual cutoff
error. The source, receiver and injection processes are in their joint
natural filtration. No optional identity is performed after conditioning
on a future favorable source event.

The full original receiving energy is also paid, since

    0<=Gamma_K(f)-Gamma_(K^epsilon)(f)
                   <=C M_1^2 epsilon^(2-sigma),     (SRE1.4)

where M_1 is the individual first velocity derivative bound. This is a
comparison of generators at the SAME visited receiving states; it does
not require taking a limit of the rough receiver laws.

For the essential source norm, a finite cutoff receiver injected with
bounded time/velocity density and strict incoming speed has absolutely
continuous alive phase law. The flight-map argument in BIR1 gives the
first-flight density; each finite-rate gain step preserves absolute
continuity. Its bound may grow exponentially in the cutoff rate, which
is immaterial for this use. Killed finite-rate velocity jumps likewise
have densities. Thus spatial/velocity Lebesgue-null sets do not invalidate
the essential h bound. Source stopping preserves domination by the
unstopped positive law. This statement supplies existence of densities,
not a cutoff-uniform density estimate.

## SRE2. Velocity energy controls a fixed receiving color average

Let J be a fixed bounded velocity set of positive measure and let H be
a probability density supported in J with finite essential supremum.
All alive receivers have velocities in a second fixed bounded set J_0.
Choose D>0 strictly larger than the diameter of J union J_0. The full
kernel lower bound gives, for every admitted (S,x,u), u in J_0,

    Gamma_K(f)(S,x,u)
      >=lambda D^(-d-sigma) integral_J[f(S,x,v)-f(S,x,u)]^2dv.

Consequently, with A(S,x)=integral H(v)f(S,x,v)^2dv,

    A(S,x)<=C Gamma_K(f)(S,x,u)+2 f(S,x,u)^2,       (SRE2.1)

and with B(S,x)=integral H(v)[1-f(S,x,v)]^2dv,

    B(S,x)<=C Gamma_K(f)(S,x,u)+2[1-f(S,x,u)]^2.    (SRE2.2)

The constants depend only on the displayed compact velocity sets, H and
ellipticity. If only Gamma_(K^epsilon) is retained, the omitted set
|v-u|<=epsilon contributes at most C||H||infinity epsilon^d. SRE1.4
instead allows the full energy formulation with the individual vanishing
consistency error.

## SRE3. Low and high projected occupations have small overlap

Construct two populations on the SAME original source-record probability
space: low receivers injected at the original low boundary with their
LCO-paid initial f, and high receivers injected at the high boundary
with their LCO-paid initial 1-f. Both use the original receiving kernel
and retained stops. Their inward velocity sets may differ. Define finite
positive measures nu_0 and nu_1 on (omega,r,x) by projecting each alive
receiving occupation onto its complete source record omega, physical
clock r and spatial location x; integrate out its receiving velocity.

SRE1--2 give

    integral A(S_r,x)dnu_0<=C delta+o_f(epsilon),
    integral B(S_r,x)dnu_1<=C delta+o_f(epsilon),   (SRE3.1)

with finite structural mass/time bounds. Different finite cutoffs for
the two populations are allowed, and their separate errors are retained.
Although A,B do not depend on omega, retaining omega in the measures is
legitimate and makes the same-record meaning explicit. One may also
project BOTH measures onto (r,x): SRE3.1 remains unchanged, and the
overlap inequality below remains valid for those projected measures.
That weaker comparison can be enough, because f is a deterministic
function of the shared physical time and spatial location. This is an
explicit common projection of two populations already integrated in
the original source law, not a reweighting or conditioning of that law.

Let nu_0 wedge nu_1 be their maximal common submeasure: relative to
nu_0+nu_1 its density is the minimum of the two Radon--Nikodym densities.
Pointwise, because H is a probability density,

    A+B=integral H(v)[f(v)^2+(1-f(v))^2]dv>=1/2.

Therefore

    ||nu_0 wedge nu_1||
       <=2[integral A dnu_0+integral B dnu_1]
       <=C delta+o_f(epsilon).                    (SRE3.2)

This is an exact solution-specific restriction on two receiver laws.
It remains valid when their velocity laws concentrate on tiny Lebesgue
sets. The microscopic jumps that create those concentrations contribute
to the same paid Gamma budgets.

## SRE4. Remaining obligation and scope

A structural positive lower bound for the overlap in SRE3.2, uniform in
the individual receiver cutoffs, would give a genuine near-extremal
exclusion after the individual classical errors tend to zero. Such a
bound has NOT been proved here. Transverse crossings of individual
spatial paths do not themselves imply positive measure overlap of their
space-time occupation laws. Nor does closeness to ballistic motion in
a weak distance imply the required overlap.

This route replaces the impossible generic high-exit domination by a
different quantitative receiving-law question. Its positive new content
is that both receiving energy budgets and the color-average estimates
are already paid on the original clock, with full microscopic jumps and
retained exits. It is not permissible to assume uniform density bounds
or infer the overlap bound solely from a pictured crossing. Both the
full-record and explicitly projected (r,x) overlap questions are open
at this point.
