# Actual receiver overlap after erasing time, and its exact information cost

Date: 2026-10-26. Author: `/root/assignment_coupling`.
Status: auxiliary d=1 geometric proof, self-checked; independent audit
requested. The coefficient may depend arbitrarily on time and position.
This does NOT prove the time-visible projected overlap required by SRE.

Inputs read completely: SRE
`solution_colored_receiver_energy_overlap_20261026b.md`, ASO
`autonomous_receiver_spatial_overlap_20261026b.md`, the older ESO/AP
projection notes, and CRP `common_reset_projection_information_20261026b.md`.
The exact posterior-square decomposition below is CRP's conditional
variance algebra applied to the time coordinate. The geometric lower
bound uses actual pathwise occupation, not ASO's reuse of a velocity path
under different launch times. Thus its t,x-dependent scope is different.

## TER1. Keep the established source tube and restrict early births

Use the original BIR/SRE source, with common complete source record omega,
event C of probability at least p_c, and the first clock a_* at which the
source gap equals L. On C throughout [a_*,a_*+D], D=33L/32,

    X0(a_*)-X1(a_*)=L,
    X_i'=-V_i,  |V_i|<=35/64,
    X0(r)>X1(r),
    13/32<=V0(r)-V1(r)<=19/32.                         (TER1.1)

All source stops occur after this window on C. The tube is contained in
the admitted physical domain. These are the existing ASO1/BIR facts;
no source optional identity is taken after conditioning on C.

Retain the same original uniform channel qH*, H*=1_(B*)/|B*|,
B*=(-11/16,11/16), |B*|=11/8. Restrict SRE's low and high births to

    a_*<=a<=a_*+L/128,
    J_+=(40/64,42/64),   J_-=(-42/64,-40/64).          (TER1.2)

All SRE's predictable source-survival and incoming gates remain. On C
they equal one for these mark intervals: the incoming margin is at
least 5/64>1/16. This population is a subpopulation of the already paid
original boundary injection. It inherits the original first-color and
receiver-energy bounds.

Each receiver follows its fresh ORIGINAL t,x,v-dependent kernel, with
backward transport X'=-U, and is stopped at spatial contact after entrance,
velocity exit from B*, the original source stop, or a_*+D. Every exit
value is retained. An admissible global extension may be used to define
the unstopped velocity path; on the events used below it is irrelevant
before crossing the target interval.

## TER2. Each good receiver sweeps one common spatial interval

Fix omega in C, set B=X1(a_*), and define

    I_omega=(B+31L/64, B+33L/64),    |I_omega|=L/32.    (TER2.1)

For each launch a in TER1.2 and u in J_+, use the actual path event

    E_(a,u)={sup_(0<=s<=D)|U_(a+s)-u|<=1/64}.

The even-kernel maximal inequality, uniformly over starting time and
phase and the admitted approximations, gives

    P(E_(a,u)|omega)>=1-C_noise D>=1/2               (TER2.2)

for one sufficiently small structural L. There is no coupling of the
paths belonging to different launch times. For each separate launch
its marginal is the correct original law, including arbitrary t,x
dependence. On this event,

    39/64<=U<=43/64.

The low receiver reaches the left endpoint of I_omega no later than

    a_*-clock elapsed
       <= L/128+[L+(35/64)(L/128)-31L/64]/(39/64)
       =(2149/2496)L <(7/8)L.                         (TER2.3)

It starts to the right of the whole interval. Until this time the source
left boundary is at most

    B+(35/64)(7L/8)=B+245L/512
                          <B+31L/64=B+248L/512.

Therefore the receiver has not hit that boundary before traversing
I_omega. More explicitly its distance from the right boundary increases
at rate U-V0>=1/16, while its distance from the left boundary decreases
at rate -U+V1<=-1/16. Positivity of the latter when it reaches the left
endpoint proves positivity at all earlier times after entrance.
The good event also excludes velocity exit, and (7/8)L<D excludes the
time/source stop before the traversal.

For u in J_- the argument is reflected. The high receiver starts left
of I_omega and reaches its right endpoint before a_*+7L/8. At those
times the source right boundary is at least

    B+L-(35/64)(7L/8)=B+267L/512
                            >B+33L/64=B+264L/512.

The analogous monotone distance statements retain the entire crossing.
Thus BOTH actual receivers, on their own respective good events, sweep
all of I_omega before killing.

Along every such path, X is absolutely continuous and strictly monotone,
with 39/64<=|X'|<=43/64. The one-dimensional change of variables therefore
gives, for every nonnegative Borel psi supported in I_omega,

    int_(launch)^(receiver stop) psi(X_r)dr
                         >=(64/43) int_(I_omega) psi(x)dx. (TER2.4)

This pathwise occupation inequality is the reason time can be erased
without any autonomy assumption. It is not a density statement at a
fixed physical clock.

## TER3. A common spatial submeasure for the full coefficient class

Let nu_i(domega,dr,dx) be the finite surviving space-time occupation of
these restricted low/high receiver populations, with velocity integrated
out. Define the time-erased measures

    bar_nu_i(domega,dx)=int nu_i(domega,dr,dx).

Condition on omega only for the geometric lower bound. Integrate TER2.4
over actual receiver randomness, use TER2.2, then integrate the original
birth intensity q/|B*| over a launch interval of length L/128 and a mark
interval of length 1/32. For i=0,1,

    bar_nu_i >= (qL/7568) 1_C(omega)1_(I_omega)(x)
                                      P(domega)dx.       (TER3.1)

Indeed (q/|B*|)(L/128)(1/32)(1/2)(64/43)=qL/7568.
Consequently

    ||bar_nu_0 wedge bar_nu_1||
                           >=q p_c L^2/242176.           (TER3.2)

All microscopic original jumps and the full measurable coefficient
dependence remain in the laws. The event C is used only after the
unconditional source/color budgets have been established. No optional
identity or favorable survival conditioning is inserted into those
budgets.

## TER4. The missing clock has a quantitative reveal defect

Put nu=nu_0+nu_1, let a(r,omega,x)=dnu_1/dnu, and let
bar_a(omega,x)=dbar_nu_1/d(bar_nu_0+bar_nu_1). The exact conditional
variance decomposition for these finite measures is

    V_full=int a(1-a)dnu,
    V_erased=int bar_a(1-bar_a)dbar_nu,
    D_time=int |a-bar_a|^2 dnu=V_erased-V_full.          (TER4.1)

The binary posterior variance is between one half and one times its
two-measure overlap. SRE's original color and energy budgets still give

    ||nu_0 wedge nu_1||<=C delta+individual consistency errors.

Together with TER3.2, this forces

    D_time >=q p_c L^2/484352-C delta
                                -individual consistency errors. (TER4.2)

Thus any hypothesized near-extremal configuration must encode a positive
amount of its surviving label in the PHYSICAL TIME at a spatial point,
even though erasing time creates a structural common spatial measure.
This is an actual dynamic constraint for the full t,x-dependent class.

## Scope and next action

A random final observation time does not automatically remove this
problem. If its value is retained, the observation is still (r,x) and
TER3 supplies no lower overlap there. If its value is erased, the actual
solution or backward predictor f(r,x,u) or h_r(x,u) is no longer a
function of the common observation. The additional uncertainty is
exactly D_time; equation TER4.2 shows that it cannot be silently dropped.

The next useful obligation is a structural UPPER bound for this temporal
reveal defect from the actual stopped-posterior/backward-predictor
dissipation, using transport and original velocity noise together. A
bound o(1) as the original near-extremal deficit tends to zero would
contradict TER4.2. This note provides neither that bound nor the requested
time-visible overlap, and makes no claim to solve the target theorem.
