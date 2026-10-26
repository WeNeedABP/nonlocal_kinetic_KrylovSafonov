# Boundary injection pays the initial color in a common-reference subclass

Date: 2026-10-26. Author: `/root/entropy_flux/tube_adjoint`.
The boundary-injection construction was proposed by `/root`.
`/root/entropy_flux` supplied the receiving mark intervals and application
derivation; the finite-rate inflow theorem and the written proof below
were reconstructed by the present author.
Status: auxiliary quantitative comparison, self-checked; audit pending.

This removes the unknown interior initial color in CRB's uniform-offset
receiver construction. It gives a strict scalar near-extremum exclusion
under an explicit common bounded detailed-balance premise. It does not
assert that premise for the full target kernel class, or substitute this
subclass result for the target in `launch_message.txt`.

Inputs read completely: LCO `linear_common_observation_20261026.md`, TSU,
and `common_reference_receiver_boundary_20261026b.md` (CRB). The LCO
actual source-law interface is used as stated, with its individual
microscopic consistency error. The receiver uses its own finite cutoff.

## BIR1. Finite-rate inflow density theorem

Let a(r),b(r) be absolutely continuous moving boundaries, with
a'=-V_a, b'=-V_b and bounded boundary velocities. Work on the open
components of {r:a(r)<b(r)}. Every particle is killed at collapse of
its own component; a later reopening permits fresh injections and does
not resurrect killed particles. Let J be a bounded receiving velocity
interval. Let K_r(x,u,u') be
a target-admissible increment-even kernel on the admitted receiving
states. Suppose there is a single Borel m:J->(0,infinity), independent
of r and x, with

    0<m_-<=m(u)<=m_+,
    m(u)K_r(x,u,u')=m(u')K_r(x,u',u)  for u,u' in J. (BIR1.1)

Use the finite jump kernel K^epsilon=1_(|u'-u|>epsilon)K. Jumps leaving
J are retained terminal events and their full exit values are kept.
There is no particle initially in the tube. Inject particles on the
RIGHT spatial boundary b(r), with intensity beta(r,u)drdu, supported on

    u in J,       u-V_b(r)>=kappa>0,
    0<=beta(r,u)<=B.

Each injected particle follows the original finite receiving generator
-u partial_x+L^epsilon until spatial exit, velocity exit or an admitted
terminal stop. The receiver randomness is fresh and independent of the
source boundary record. Then the alive occupation at each time has joint
density p_r(x,u), and

    p_r(x,u)<=M m(u),       M=B/(kappa m_-).           (BIR1.2)

The bound is independent of tube width, epsilon, total jump rate, and
coefficient regularity. Its left outgoing spatial exit law satisfies

    nu_a(dr,du)<=M m(u)(u-V_a(r))_+1_J(u)drdu.        (BIR1.3)

These are bounds for the total finite measure of all injected particles,
not for a normalized individual receiver. If the source record is random,
the bounds hold conditionally on it and hence retain the full record.

### Proof of the inflow bound without assuming a density trace

The finite jump process has bounded rates for each epsilon. Expand its
law by successive jumps and flights. During a flight with velocity u,
a particle injected at time s has position b(s)-u(r-s) at time r.
The derivative of this map in s is u-V_b(s). On the injection support
it is at least kappa. The absolutely continuous change-of-variables
formula therefore identifies the incoming density as

    p_in(s,b(s),u)=beta(s,u)/(u-V_b(s)),
    q_in=p_in/m(u)<=M.                              (BIR1.4)

For completeness, the map need not be globally one-to-one before killing.
However, for a fixed final (r,x,u), at most one preimage injection time
can survive along its last uninterrupted straight flight: if s1<s2 had
the same final x, the first trajectory would touch b(s2) at time s2 and
would already have been killed. Thus the sum over surviving preimages
has multiplicity at most one. Tangential contacts carry no injected
mass since injection has the strict speed condition. Exceptional times
where the boundary derivative is undefined have zero beta measure.

With q=p/m, detailed balance on J identifies the interior gain operator
with the same receiving kernel. Along a backward transport characteristic,
the finite-rate mild formula consists of its first backward inflow/initial
value multiplied by the positive no-jump factor, plus the integrated
gain from q at earlier times, also multiplied by no-jump factors.
The loss rate is the FULL rate to all u', including velocity killing;
the gain integrates only u' in J. Its row sum is therefore no larger
than the loss rate. Inflow is bounded by M, other inflow is zero, and
the initial interior value is zero. The constant M is consequently a
supersolution of this positive mild formula. Iteration of the finite
flight/jump expansion gives 0<=q<=M. Bounded rates justify convergence
and uniqueness on finite time intervals. This proves BIR1.2, including
for Borel coefficients, without postulating a boundary trace theorem.

At a boundary injection time the incoming speed is positive. The
particle enters the open tube immediately for almost every injection
time: this follows from the Lebesgue derivative of the boundary at that
time, or from right continuity when V_b is cadlag. It is killed at its
first subsequent boundary contact. This is the intended entrance
convention, rather than immediate killing at its initial boundary point.

Finally use CRB3's thin-strip first-hit lemma for every injected path.
Integrate first over injection intensity and receiver randomness. The
time-r density bound BIR1.2 yields BIR1.3. The proof includes tangential
outgoing hits; it does not assume a non-grazing trace. Every receiving
velocity exit is a separate retained terminal event. A source terminal
stop can only remove spatial exits. All constants remain uniform in
epsilon.

## BIR2. Enlarging the original common mark leaves LCO geometry intact

Use LCO's d=1 actual source pair, same T=40h, g=13h, and exit convention.
Change only its receiving common interval and rate to

    B*=(-11/16,11/16),      H*=1_(B*)/|B*|,
    D*=3/2,
    q*=min{lambda (D*)^(-1-sigma)|B*|/8, 1/(16T)}.    (BIR2.1)

For alive source velocities |Vi|<3/4 and u in B*, the jump distance
is less than 23/16<D*. Hence the common density q*H* is still at most
K_i/8. The original first-only/second-only residual kernels, actual
additive baseline construction, and three preliminary reset likelihood
bound of LCO remain valid. The same geometric event C therefore has

    P(C)>=p_c>0,
    tau_ex>T,             theta>T,
    Y(g)>=h,              Y(T)<=-h,
    13/32<=W=V0-V1<=19/32 throughout [g,T],
    |Vi|<=35/64,          |Xi|<5/8 throughout [g,T].  (BIR2.2)

The constants h and p_c are structural. Any common event would set W=0,
so C still excludes every common event. No optional identity is applied
after conditioning on C.

Let tau=min(theta,tau_ex,T). The FULL pre-common-event compensator,
without any spatial success restriction, obeys

    E integral_g^T q*1_(r<tau) integral H*(u) f(S_r,X0(r),u)du dr
                                                               <=delta,
    E integral_g^T q*1_(r<tau) integral H*(u)[1-f(S_r,X1(r),u)]du dr
                                                               <=delta. (BIR2.3)

Indeed both expressions are terminal gaps restricted to the first
common event before source exit/T; all gaps are nonnegative. LCO's
stopped original marginal identities bound them by delta. Here
0<=f<=1, delta=epsilon_gap+eta_source T, and eta_source includes the
actual source approximant's individual consistency error. In particular
delta>=T||h_f||infinity. These full-record inequalities are proved in
the original filtration before any receiver or future-event conditioning.

## BIR3. Adapted boundary injection has a paid low initial color

Set

    J=B*,      J+=(5/8,21/32),      kappa=1/16.

When Y=X0-X1>0, the low boundary is the RIGHT boundary b=X0 and the
high boundary is the LEFT boundary a=X1. For a width l>0 inject with

    beta_l(r,u)=q*H*(u)1_(u in J+)1_(g<=r<tau)
          1_(l<Y(r)<2l)1_(u-V0(r)>=kappa).          (BIR3.1)

This is an adapted predictable intensity up to irrelevant dt-null jump
times. It may be realized by a finite Poisson injection process with
fresh independent receiver randomness, or by integrating the corresponding
receiver transition kernels. Its total expected mass is at most
q*T<=1/16. Adding these independent receivers does not change either
source marginal law or its original gap estimates.

Every injected particle starts at its actual low-boundary receiving
state (S_r,X0(r),u). Since beta_l<=q*H*1_(g<=r<tau), BIR2.3 gives

    E integral beta_l(r,u) f(S_r,X0(r),u)du dr<=delta. (BIR3.2)

Thus there is no unknown interior initial color. Each receiver is stopped
at the first spatial boundary contact after entrance, exit from J, or
the source stop tau. A tube collapse also stops it through spatial
contact. These are genuine stops in the enlarged adapted filtration.

## BIR4. The high outgoing color is paid on the SAME original clock

Assume BIR1.1 for the ORIGINAL receiving kernel on the admitted tube
and velocity set J, with bounds m_-,m_+. The actual source approximant
need not satisfy this weighted symmetry; only its original source gap
and geometry are used. The separate finite receiver cutoff preserves
the original detailed balance on J.

Apply BIR1 with B=q*/|B*|. Then

    p_r(x,u)<=[q*/(|B*| kappa m_-)]m(u).

For the high LEFT exit, |V1|<3/4 and |u|<11/16 before the source stop,
so (u-V1)_+<=23/16. BIR1.3 consequently gives, on the full source record,

    nu_high^epsilon <= A q*H*(u)1_(g<=r<tau)drdu,
    A=(23/(16 kappa))(m_+/m_-)=23(m_+/m_-).          (BIR4.1)

At a source terminal time there is no spatial exit atom, by the phase
density bound and boundary continuity; that terminal record is retained
separately. Integrating the original high-gap inequality BIR2.3 gives

    integral [1-f(S_r,X1(r),u)]dnu_high^epsilon<=A delta. (BIR4.2)

The clock, source record and high-boundary position are unchanged. This
is a measure domination argument after the original optional estimates,
not a martingale assertion under a future-conditioned source law.

## BIR5. Uniformly positive high transfer on the original crossing event

Fix 0<l<=h/16, and decrease this structural upper bound below if needed.
On C the pair gap decreases monotonically from at least h to at most -h.
It spends at least

    l/(19/32)

units of time in l<Y<2l. For every u in J+ and every such time,
u-V0>=5/64>kappa, so the injection gate is one.

For an injected receiver, the usual even-kernel small/large-jump
maximal bound gives, uniformly in its cutoff epsilon, starting state
and fixed boundary record,

    P(sup_(0<=s<=5l)|U_(r+s)-u|>1/64)<=C_noise l.   (BIR5.1)

One direct proof splits jumps at a fixed fraction of 1/64. The larger
jump rate is bounded by C, and the smaller compensated jumps have zero
drift by increment evenness and quadratic-variation rate bounded by C.
The counting bound and L2 maximal inequality each cost at most C(5l).
Deleting jumps below epsilon only improves these rate/bracket bounds.
The estimate can be stopped at velocity exit and proves that no such
exit occurs on the displayed good-noise event.

On this event, until spatial exit,

    39/64<=U<=43/64,
    U-V0>=4/64=1/16,
    U-V1=(U-V0)+W>=15/32.                           (BIR5.2)

The receiver stays inside J, moves inward from the low right boundary,
cannot return to it, and reaches the high left boundary in at most

    (2l)/(15/32)=64l/15<5l.

It hits before any tube collapse, since its distance from the low
boundary is strictly increasing while it remains inside. The entire
interval of length 5l is before T on C: after injection the gap still
has to move from a positive value to -h, while its speed is at most
19/32; the available time is at least 32h/19>5l. Source exit and common
observation do not occur on C. All receiving positions before the hit
lie between source positions of magnitude less than 5/8.

Choose l small enough that C_noise l<=1/2. Integrating the transfer
probability over original source paths in C and over beta_l gives

    nu_high^epsilon(1)
      >=(1/2) q* (|J+|/|B*|) p_c l/(19/32)
      =c_* l,       c_*>0 structural.                (BIR5.3)

No receiver law is altered by restricting this lower-bound integral to
C. The individual receiver noise estimate is uniform for every boundary
record satisfying C, and the upper gap estimates remain unconditional.

## BIR6. Original classical testing closes this subclass comparison

Let M_f be the finite second-velocity-derivative bound for the individual
classical f on the compact alive receiving region. At a fixed l, the
receiver cutoff satisfies the exact stopped test

    E f(receiver terminal)
       <=f(injected state)
          +[||h_f||infinity+C M_f epsilon^(2-sigma)](terminal-r).

This includes every actual spatial, velocity and source-triggered exit,
with its retained f value. Integrate over all injection events. Using
BIR3.2 and total injection mass at most 1/16 gives

    integral f dnu_high^epsilon
      <=delta+T||h_f||infinity/16
                       +C T M_f epsilon^(2-sigma)/16
      <=(17/16)delta+C T M_f epsilon^(2-sigma).      (BIR6.1)

Other terminal channels were dropped only because 0<=f<=1. The alive
receiver density from BIR1.2 validates the essential source norm. The
finite original jump density validates bounded measurable exterior exit
values exactly as in CRB4; they are not replaced by artificial boundary
data.

Combining BIR4.2, BIR5.3 and BIR6.1 yields

    c_* l <= (17/16+A)delta+C T M_f epsilon^(2-sigma). (BIR6.2)

Send the receiver epsilon to zero for this individual f and fixed l.
No raw rough-process convergence or uniform derivative estimate is
needed. One obtains the genuine quantitative near-extremum exclusion

    delta >= [c_* /(17/16+A)] l.                    (BIR6.3)

In particular choose one structural l0 satisfying the preceding bounds.
Then delta has a positive structural lower bound, with additional
dependence only on m_+/m_-. The source microscopic cutoff can subsequently
be sent to zero through its own existing classical consistency interface.
Its weighted symmetry was never assumed or required.

## Scope and continuation

BIR proves a d=1 near-extremal comparison under a common bounded receiving
detailed-balance weight. Initial colors, outgoing colors, the original
clock, and the microscopic receiver consistency are all explicitly paid.
It supplies the missing initial-label step for CRB's boundary-law method;
it is stronger than a conditional exit-law reduction in this subclass.

The full target remains open because increment evenness does not give
BIR1.1. This note also does not write the separate oscillation-decay,
time-comparison and scaling iteration needed to turn this local scalar
comparison into a complete target-shaped Holder theorem for the subclass.
Such a theorem must keep the bounded-reference ratio among its constant
dependencies. The next unrestricted action is to replace BIR1.2's common-
reference inflow bound by a full-class receiving law estimate with a
usable dependence on the tube width.
