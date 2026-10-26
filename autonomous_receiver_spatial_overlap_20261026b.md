# Autonomous receiving kernels: positive overlap despite singular velocity laws

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: auxiliary quantitative near-extremum comparison, self-checked;
independent audit pending. This does not claim the unrestricted target
or supply the separate oscillation/scaling iteration for this subclass.

Inputs read: original LCO common-record/color construction, its BIR
enlargement to B*=(-11/16,11/16), and SRE1--3 in
`solution_colored_receiver_energy_overlap_20261026b.md`.

The new premise is autonomy of the ORIGINAL receiving kernel:

    K(t,x,u,u+w)=k(u,w).                              (ASO0.1)

The coefficient k may be an arbitrary measurable increment-even,
stable-comparable function of both u and w. No pair symmetry or bounded
invariant reference density is assumed. The construction includes the
autonomous ASB kernels for which generic high-exit domination fails.
We use finite original cutoffs k^epsilon=1_(|w|>epsilon)k, whose path laws
are elementary finite-rate Markov laws. Individual classical consistency
errors are sent to zero only at the end.

## ASO1. Two adapted inflows on the original source record

Retain BIR2's original source law, q=q*, H*=1_(B*)/|B*|, T=40h and
g=13h. Its physical-path event C has probability at least p_c>0 and

    tau_ex>T, theta>T, Y(g)>=h, Y(T)<=-h,
    Y=X0-X1, Y'=-W, 13/32<=W<=19/32 on [g,T],
    |V_i|<=35/64, |X_i|<5/8 on [g,T].               (ASO1.1)

All original low/high common-mark color costs on g<=r<tau,
tau=min(theta,tau_ex,T), are at most delta. In particular T||h_f||<=delta.
These statements are proved in the original source filtration, before
adding receivers or restricting any lower-bound integral to C.

Choose 0<L<=h/16, to be decreased by a structural noise bound below.
Let a_* be the first r>=g, r<tau with Y(r)=L, with a_*=infinity if this
does not occur. Positions are continuous, so this is a stopping time.
Use the observation duration D=33L/32 and receiving mark intervals

    J_+=(5/8,21/32), J_-=(-21/32,-5/8), J=B*.

During a_*<=r<a_*+D, before tau, and while Y(r)>0, inject low particles
at X0(r) with intensity

    beta_0(r,u)=q H*(u)1_(u in J_+)1_(u-V0(r)>=1/16),

and high particles at X1(r) with intensity

    beta_1(r,u)=q H*(u)1_(u in J_-)1_(V1(r)-u>=1/16).

The displayed time, survival and gap gates multiply both expressions.
These intensities are predictable up to irrelevant dt-null jump times.
Their total expected masses are each at most qT<=1/16. Their low/high
initial color costs are at most delta because each is bounded by the
corresponding FULL original common-mark compensator.

Each receiver uses the original finite cutoff k^epsilon and backward
transport X'=-U. Stop at first spatial contact after entrance, velocity
exit from J, source stop tau, or a_*+D, retaining every terminal value.
The strict incoming speeds define entrance exactly as in BIR1. The two
populations can use different cutoffs. Their extra randomness is fresh
and independent of the source record.

On C, a_* is finite. Moreover a_*+D<T, since the remaining decrease of
Y from L to -h takes at least (L+h)/(19/32), which exceeds D for
L<=h/16. Throughout this window Y remains positive, because

    Y(a_*+s)>=L-(19/32)s>0 for 0<=s<=D.             (ASO1.2)

Every injection gate is therefore one on C for its respective J_+ or
J_- mark, and the entire receiver tube lies inside |x|<5/8.

## ASO2. A fixed velocity path can be reused across launch times

Fix a complete source record omega in C, a launch velocity u in J_+,
and a finite receiving cutoff. By ASO0.1, the receiver velocity path law
from u is independent of its launch clock and spatial position. Let
(U_s)_(0<=s<=D) denote ONE path with that law. Reusing that path for
every launch time a is a coupling of a population integral only: for
each a separately its marginal is the correct original receiving law.
No claim of a new joint marginal source law is made after conditioning.

The even-kernel small/large-jump maximal estimate gives, uniformly in
the cutoff and launch velocity,

    P(E_u)>=1-C_noise D,
    E_u={sup_(0<=s<=D)|U_s-u|<=1/64}.               (ASO2.1)

It follows from the large-jump counting bound and the small-jump
compensated L2 maximal inequality. The latter has zero drift because the
cutoff retains increment evenness. Choose L structurally small enough
that C_noise D<=1/2. If a global velocity extension is needed to define
this unstopped path, extend k outside J by an admissible stable kernel;
on E_u the path never leaves J, so that extension is irrelevant.

Fix t=a_*+s with L<=s<=D. For a in [a_*,t], the particle position at t
under this reused path, before imposing killing, is

    x_0(a)=X0(a)-integral_0^(t-a) U_z dz.

On E_u, 39/64<=U<=43/64. The launch-to-position map is absolutely
continuous and, almost everywhere,

    1/16<=x_0'(a)=U_(t-a)-V0(a)<=78/64.             (ASO2.2)

Its range therefore contains

    [X0(a_*)-(39/64)s, X0(t)].                     (ASO2.3)

Pushforward of Lebesgue launch time has spatial density at least 64/78
on this range. This is the elementary monotone change-of-variables
formula; it requires no derivative of k or stochastic-flow regularity.

For any launch whose final x lies strictly between X1(t) and X0(t),
the path survives every earlier spatial time. Indeed its distance from
the right boundary is strictly increasing at rate U-V0>=1/16, while
its distance from the left boundary is strictly decreasing at rate
-(U-V1)<=-1/16. Final positivity of the latter therefore ensures earlier
positivity. E_u also excludes velocity exit. All source/time stops are
later than t on C, except the irrelevant final endpoint t=a_*+D.

For high launch velocities u in J_-, the same argument gives

    -78/64<=x_1'(a)=U_(t-a)-V1(a)<=-1/16,
    x_1(a)=X1(a)-integral_0^(t-a) U_z dz,

and its range contains [X1(t),X1(a_*)+(39/64)s], with the same lower
spatial density 64/78 and the analogous retained-survival argument.

## ASO3. A common interior interval has uniformly positive length

For omega in C and L<=s=t-a_*<=D define

    A=X0(a_*)-(39/64)s, B=X1(a_*)+(39/64)s,
    I_(omega,t)=(max{X1(t),A}, min{X0(t),B}).        (ASO3.1)

Each of its four relevant endpoint differences has a structural lower
bound:

    X0(t)-X1(t)>=L-(19/32)s>=397L/1024,
    X0(t)-A>=s/16>=L/16,
    B-X1(t)>=s/16>=L/16,
    B-A=(78/64)s-L>=7L/32.

The difference between the minimum of the two upper endpoints and the
maximum of the two lower endpoints is the minimum of these four
differences. Hence

    |I_(omega,t)|>=L/16.                            (ASO3.2)

Apply ASO2 to a nonnegative spatial test supported in this interval.
For each u in J_+ or J_-, restrict the reused velocity-path integral to
E_u, which has probability at least 1/2. On C the injection intensity is
q/|B*| throughout its full launch window. Consequently the conditional
spatial occupation density at each such t for EACH population is at
least

    c_pop=(q/|B*|)|J_+|(1/2)(64/78)=4q/429.         (ASO3.3)

This is a lower bound on the surviving spatial law, after integrating
out receiving velocity. It asserts no bound on its velocity density or
on its outgoing spatial boundary law.

## ASO4. Positive overlap closes the scalar comparison

Let nu_0 and nu_1 be SRE3's finite occupation measures on the SAME
complete source record, physical time and spatial location. ASO3 gives
the common measure lower bound

    nu_i >= c_pop 1_C(omega)
       1_(a_*(omega)+L<t<a_*(omega)+D)
       1_(x in I_(omega,t)) P(domega)dt dx,
       i=0,1.                                     (ASO4.1)

Thus even the full-record overlap satisfies

    ||nu_0 wedge nu_1||
       >= c_pop p_c (L/32)(L/16)
       =c_pop p_c L^2/512.                         (ASO4.2)

There is no use of optional identities under C: the lower bound is a
conditional receiver-law calculation after the original source and
injection budgets have already been proved unconditionally.

SRE1--3 pay both original receiving Gamma budgets from those injection
colors and imply

    ||nu_0 wedge nu_1||<=C delta+o_f(epsilon_0)+o_f(epsilon_1).

Combining and sending the receiving cutoffs to zero for this fixed
classical f yields

    delta >= c L^2>0                               (ASO4.3)

for one fixed structural L satisfying the above restrictions. Constants
depend only on the original structural data and the explicitly fixed
LCO/BIR geometry. There is no dependence on coefficient regularity or
an invariant-density bound. The source approximant's own individual
classical consistency error can subsequently be sent to zero through
the existing LCO interface; no rough-process limit for the receivers
is required.

## Scope

ASO proves a d=1 near-extremum exclusion for autonomous receiving
kernels with arbitrary measurable velocity dependence. It is distinct
from BIR's bounded common-reference subclass and applies to the ASB
autonomous examples whose high-exit laws have no uniform absolute
continuity modulus relative to the original common-mark record.

The full target permits arbitrary dependence on t and x. In that class
the velocity path law depends on launch time/position, so reusing ONE
path across launch times does not give the required marginal laws and
ASO2.2 cannot be asserted. No freezing or continuity of those coefficients
is available. Extending the positive overlap to that setting, or finding
a different solution-specific transfer estimate, remains open.
