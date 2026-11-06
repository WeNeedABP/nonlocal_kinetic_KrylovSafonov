# Outflow concentration on the same original source/common-mark record

Date: 2026-10-26. Author: `/root/entropy_flux/tube_adjoint`.
The same-source construction, launch-clock averaging mechanism and
constants were proposed by `/root/entropy_flux`; the complete construction
and estimates below were reconstructed by the present author.
Status: auxiliary obstruction, self-checked; independent audit pending.

This strengthens BEO/TBO from prescribed deterministic boundary paths to
an ACTUAL coupled original source law, with the SAME kernel as the fresh
receiver and the SAME original common-mark boundary reference measure.
It still assigns no opposite near-extremal PDE solution colors. It is
not a counterexample to the Holder target in `launch_message.txt`.

Complete inputs read: `invariant_measure_probe.md` (IM1--3), BEO
`boundary_exit_uniform_integrability_obstruction_20261026b.md`, frozen
`0fd0fd2514a5b94ac9bf6fca83529fe8536c0f0e`, and TBO
`transverse_boundary_exit_obstruction_20261026b.md`, frozen
`1043bc310dec00c45d6ecc27cb7b9cab72acbc10`. The new steps below are an
explicit original common-pair realization and averaging the random
receiving hit clock over the original launch-time record.

## ASB1. Fixed parameters and the concentrating actual kernel family

Fix sigma in (0,2), 0<lambda0<Lambda0, and the IM2 finite-shell family

    k_(N,epsilon)(v,w)
       =b_N(v/epsilon,w/epsilon)|w|^(-1-sigma),

with all its base-velocity shell frequencies finite for each N. Let
E_N be IM2's circle sets, and m0>0 its fixed bias constant. The retained
facts are

    H_circle(E_N)<=2/(m0^2 N),
    mu_N(E_N)>=1-36/(m0^2 N),
    ||xi P_t^N-mu_N||TV<=2 exp(-gamma t),            (ASB1.1)

for EVERY initial phase probability xi, with fixed gamma>0. The actual
real-velocity processes exist by the additive-small-jump/finite-proposal
construction in IM1. All selected shells lie below real increment size
2 before the epsilon rescaling.

Fix

    B*=(-11/16,11/16),        H*=1_(B*)/|B*|,
    J=(19/32,11/16),         J0=(5/8,21/32),

and a single smooth probability density H0 compactly supported in J0.
Choose a single smooth a:R->(0,infinity), bounded between 1/8 and 1,
equal to v on a neighborhood of the closure of J. Set

    K_N(v,v+w)=a(v)k_(N,epsilon_N)(v,w).              (ASB1.2)

All these ORIGINAL kernels are increment-even, independent of physical
time and position, and have the same fixed ellipticity tuple

    lambda=lambda0/8,       Lambda=Lambda0.

The actual K_N velocity process is the bounded time change of the actual
base process Z: B(s)=integral_0^s a(Z_q)^(-1)dq, A=B^(-1), U_t=Z_(A(t)).
The clock is bi-Lipschitz and the change of variables in the original
test martingale gives exactly generator K_N, as in BEO3.

Below L>0 is chosen ONCE, sufficiently small depending only on these
fixed parameters and intervals. It remains fixed as N tends to infinity.
Put T=3L, D=3/2 and

    q=min{lambda D^(-1-sigma)|B*|/8,1/(16T)}>0.      (ASB1.3)

Thus q is independent of N and of epsilon_N. Later choose epsilon_N<=1/N
so small that

    eta_N:=36/(m0^2 N)
             +2 exp[-gamma (L/2)epsilon_N^(-sigma)] ->0. (ASB1.4)

For the base process Z started from H0, at EVERY deterministic base time
s in [L/2,2L], (ASB1.1) gives

    P(Z_s/epsilon_N mod2pi not in E_N)<=eta_N.        (ASB1.5)

Define A_N={u in J:u/epsilon_N mod2pi in E_N}. Then

    |A_N|<=|J| H_circle(E_N)+4pi epsilon_N ->0.       (ASB1.6)

## ASB2. Explicit actual original source pair with common marks

Start the two sources at

    (X0,V0)=(L,1/2),       (X1,V1)=(0,0),
    X_i'=-V_i.

Before the common source-domain exit tau_ex from |Xi|<3/4, |Vi|<3/4,
reserve the common rate-q channel with receiving density H*: both
velocities jump simultaneously to the SAME mark u. Each single-source
residual kernel is K_N(v,v+w)-qH*(v+w). It is nonnegative, because
|v|<3/4 and v+w in B* imply |w|<23/16<D, and ASB1.3 puts the subtracted
density below K_N/8.

Here is a direct existence construction rather than an appeal to a raw
rough martingale problem. Divide the residual by a(v). Write r_min>0
for the smallest rescaled shell radius; below r_min the coefficient b_N
is exactly the constant a0=(lambda0+Lambda0)/2. Put

    p(w)=[q/((1/8)|B*|)]1_(|w|<=D).

The rate choice makes p(w)<=lambda0|w|^(-1-sigma)/8 on its support.
On |w|<r_min use the additive symmetric Levy density

    [a0|w|^(-1-sigma)-p(w)]1_(|w|<r_min).

It is nonnegative. The remaining small-increment density is

    p(w)-qH*(v+w)/a(v)>=0,

and is bounded and integrable. Above r_min the entire divided residual
is nonnegative and has finite total dominating rate. Thus an additive
small-jump process plus finite accepted proposals constructs the divided
residual for all time. For definiteness the common subtraction is disabled
outside |v|<3/4; only the stopped alive construction is used. The resulting
physical residual process is its bounded time change by a(v).

Between independent physical rate-q common events, run two independent
copies of these residual processes. At a common event reset both velocities
to an independent H* mark and restart their residual evolutions. Integrate
their physical velocities to obtain positions and stop at tau_ex, retaining
its triggering jump. A continued common clock before tau_ex may be used
to define paths through T. The marginal generator of EACH coordinate in
the joint filtration is exactly its full original K_N.

Individual residual channels are not even; their drift is not set to
zero separately. Adding the common channel restores the original even
marginal kernel. This is what permits the source maximal estimates next.
All components are explicit finite-shell/time-change/interlacing objects;
no limiting rough-process existence is needed here.

## ASB3. A positive-probability original transverse source record

Let G be the event that, through T or its retained source-domain stop,

    sup |V0-1/2|<=1/64,       sup |V1|<=1/64.        (ASB3.1)

Uniform even-kernel maximal estimates give

    P_N(G)>=1-C_source L.                           (ASB3.2)

Indeed split each FULL marginal original jump measure at a fixed fraction
of 1/64. Large-jump counting costs O(T); the compensated smaller jumps
have zero drift and a bounded bracket rate, so their L2 maximal inequality
also costs O(T). The bounds depend only on the original stable upper
constant, not on N, epsilon_N, the shell frequencies or common-jump
correlations. A union bound handles the two coordinates.

Choose L<1/64 and C_source L<=1/2. On G the source velocities imply
|Xi|<3/4 throughout T, so tau_ex>T. Also no common event can occur:
that event would make V0=V1 immediately, contradicting their disjoint
velocity intervals in ASB3.1. Thus G subset {theta>T}, where theta is
the first common time. The first-common observation stop

    tau=min(theta,tau_ex,T)

equals T on G. On this same actual original record,

    15/32<=W=V0-V1<=17/32,
    Y=X0-X1,      Y(0)=L,      Y'=-W.              (ASB3.3)

In particular Y decreases from L through zero before T, with the same
kind of strictly transverse geometry as the original near-meeting route.

## ASB4. The SAME original marked reference and an adapted bounded inflow

On the full original source record omega, define the high-boundary
marked reference measure

    mu_N(domega,dr,du)
       =P_N(domega) q1_(0<r<tau(omega))H*(u)drdu.    (ASB4.1)

Its associated boundary position is exactly X1(r,omega), physical time
S=t_star-r. This is the original first-common-event compensator. No
replacement source law or prescribed deterministic boundary path is used.

When Y>0, use X0 as the right boundary and X1 as the left boundary.
Inject a fresh original K_N receiver from the RIGHT boundary with
the adapted intensity

    beta_N(r,u)=q H0(u)1_(0<r<4L/5)1_(r<tau)
           1_(L/2<Y(r)<L)1_(u-V0(r)>=1/16).        (ASB4.2)

This is bounded independently of N, and its incoming phase density is
at most 16q||H0||infinity. It is also at most a fixed multiple of the
same original common-mark intensity, since

    H0(u)<=|B*|||H0||infinity H*(u).

Every receiver has fresh driving randomness independent of the sources.
Kill it at its next spatial contact after entrance, at velocity exit
from J, or at the source stop tau. Keep every velocity-exit overshoot
as a separate terminal channel. Domain collapse kills surviving particles;
later reopening does not resurrect them. Let nu_N be the total high LEFT
exit measure, retaining omega, its actual exit time, and exit velocity.

On G, for 0<r<4L/5,

    23L/40<=Y(r)<L,
    u-V0(r)>=7/64>1/16  for u in supp H0.           (ASB4.3)

Thus every gate in ASB4.2 equals one there (apart from null endpoints).
The total injection mass on G is exactly q(4L/5).

## ASB5. Random hit clocks become harmless after launch-time integration

Fix ANY entire source record in G. Use a base receiver path Z started
with density H0 and set

    F={Z_s in J for every 0<=s<=2L},
    B(s)=integral_0^s 1/Z_q dq  on F.

The uniform original-base maximal estimate gives

    P(F)>=1-C_receiver L.                           (ASB5.1)

The same fixed L is decreased so C_receiver L<=1/8. Neither this estimate
nor its constants depend on the conditioned source record.

For a launch at physical time r in (0,4L/5), the kinetic receiver on F
has exact position

    X_receiver(r+B(s))=X0(r)-s,

because a(Z)=Z on J. Its high-boundary distance in base clock is

    D(r,s)=X0(r)-s-X1(r+B(s)).                       (ASB5.2)

It suffices to evaluate D for 0<=s<=38L/37: throughout that range

    r+B(s)<=4L/5+(32/19)(38L/37)=468L/185<3L.

Hence the source-record bounds on G are available at EVERY time used.
Do not evaluate this comparison over all s<=2L using only a 3L source
record; that larger range is used below solely as an integration bound.

The following derivative bounds hold almost everywhere, and equivalently
as two-sided Lipschitz difference-quotient bounds:

    -17/32<=D_r=-V0(r)+V1(r+B(s))<=-15/32,
    -39/38<=D_s=-1+V1(r+B(s))/Z_s<=-37/38.          (ASB5.3)

Here |V1|<=1/64 and Z>=19/32. In particular D(r,0)=Y(r)>0,
D(r,38L/37)<=0, and there is a unique root S_r. Using ASB4.3 gives

    437L/780 <= S_r <=38L/37,
    hence L/2<S_r<2L.                               (ASB5.4)

The map r->S_r is strictly decreasing and bi-Lipschitz. Directly compare
the two roots using the two slope intervals in ASB5.3 to obtain

    [(15/32)/(39/38)](r2-r1)
         <=S_(r1)-S_(r2)
         <=[(17/32)/(37/38)](r2-r1),   r1<r2.

Thus its inverse has Lipschitz constant at most

    (39/38)/(15/32)=208/95<3.                        (ASB5.5)

These are deterministic bounds for each fixed good base path and source
record. They do not apply phase mixing at a phase-dependent stopping time.

The receiver cannot hit the low right boundary first: its distance from
that boundary, in base clock, is

    s+X0(r+B(s))-X0(r),

whose derivative is at least

    1-(33/64)/(19/32)=5/38>0.

The high distance is positive until S_r. Hence on F its first spatial
exit is the high hit, at time r+B(S_r)<3L, before source stop and before
velocity exit. Its velocity is exactly Z_(S_r).

For every fixed base path in F, the bi-Lipschitz change of variables gives

    integral_0^(4L/5) 1_(Z_(S_r)/epsilon_N mod2pi not in E_N)dr
      <=3 integral_(L/2)^(2L)
                     1_(Z_s/epsilon_N mod2pi not in E_N)ds.           (ASB5.6)

The last integrand is now evaluated only at deterministic base clocks.
Taking expectations and using ASB1.5 bounds its right side by
(9/2)L eta_N. We may use one common base path in this calculation for
all launch times because only the integral of the individual receiver
laws is being computed. It is a Fubini/coupling device for that integral;
the actual injected population may equivalently use independent fresh
receiver paths at each launch.

## ASB6. Positive concentrated outflow on the actual source record

For the fixed source record in G, ASB5 gives

    nu_N(time times A_N | omega)
       >=q[(4L/5)(1-C_receiver L)-(9/2)L eta_N].     (ASB6.1)

Choose N sufficiently large that eta_N<=1/45. Since C_receiver L<=1/8,
the right side is at least qL/2. This lower bound is uniform over every
source record in G. Averaging over the ORIGINAL source law and using
P_N(G)>=1/2 yields

    nu_N({omega,0<r<3L,u in A_N})>=qL/4.            (ASB6.2)

Meanwhile the SAME original common-mark reference satisfies

    mu_N({omega,0<r<3L,u in A_N})
       <=[3qL/|B*|]|A_N| ->0.                       (ASB6.3)

The reference measure is not degenerating in total mass: on G, tau=T,
so (3/2)qL<=mu_N(1)<=3qL. Normalizing these finite measures therefore
does not repair the obstruction.

It follows that no modulus omega_ref(e)->0 depending only on the fixed
ellipticity tuple, fixed L, fixed inflow bound and these fixed geometry
parameters can satisfy nu_N(A)<=omega_ref(mu_N(A)) for all such source/
receiver configurations and all measurable full-record sets A. In
particular a uniform pointwise domination, or a uniform Lp bound with
p>1 for dnu_N/dmu_N when that density exists, is impossible. No assertion
that each individual joint exit law has a density is needed for this
measure-level failure of uniform absolute continuity.

## Admissibility and exact limit of the conclusion

All source and receiver kernels are the SAME original K_N, not truncated
or controlled substitutes. The source pair has exact original marginal
generators with a genuine shared finite common clock. The source boundary
geometry has positive ORIGINAL probability, and the receiving inflow is
adapted, uniformly bounded, and dominated by a fixed multiple of that
same common-mark inflow. All exterior receiving exits are retained as
separate channels. The source full record, physical clock and high
boundary position are retained in both compared measures.

Take backward start time t_star=3/4. For the fixed L<1/64, all relevant
physical times lie in (1/2,1). On the good source and receiver events,
positions and velocities remain in compact subsets of the literal
target cylinder. Every kernel is globally admissible with the one fixed
tuple stated in ASB1. The finite shell numbers/frequencies and microperiod
vary with N; no constant in the lower mass or small reference mass does.

No bounded classical solution f carrying opposite near-extremal source
colors is constructed. Indeed these autonomous kernels belong to an
already-studied backward regularity subclass. The result blocks a
GENERIC full-class receiver outflow estimate even on the same original
source/common-mark record. It does not block a solution-specific signed
or color-weighted estimate exploiting the missing PDE near-extremal
information, and it does not refute the unrestricted Holder target.
