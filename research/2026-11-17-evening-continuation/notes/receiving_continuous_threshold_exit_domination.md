# Continuous threshold exits on the actual classical folded law

Date: 2026-11-17 UTC. Author: /root/receiving_exit.
Identifier: **CER28**, version 2.
Status: written auxiliary proof; independent review requested.
The unrestricted target and SGC27's positive-power debit premise remain open.

## 1. Statement and exact scope

Let 0<sigma<2. On a finite strip let (X,V) be an actual cadlag
semimartingale law with X'=V and predictable velocity jump compensator

    q_t(w)|w|^(-d-sigma) dw dt,
    0<lambda_0<=q_t(w)=q_t(-w)<=Lambda_0.

There is no continuous velocity martingale and no velocity drift in the
usual radially compensated convention. The row may depend on history.
Assume the corresponding stopped formula for bounded C^1_(t,x) C^2_v
tests. The fixed-j CPB Hunt law has precisely these properties, with
lambda_0=lambda/2 and Lambda_0=Lambda+lambda/2.

Let h(t,x,v) be C^1 in (t,x), C^2 in v, with continuous displayed
derivatives; local bounds suffice. Let Y_t=h(t,X_t,V_t), and let
M_t=sup_(0<=u<=t) Y_u. Stop inside a compact spacetime region first and
then localize. Write dM^c for the continuous part of its Stieltjes measure.

The following two conclusions are proved below.

**CER1 (regular-level non-creeping, sigma>=1).** For every fixed real a,

    P(tau_a<H, Y_(tau_a)=a, Delta Y_(tau_a)=0,
      grad_v h(tau_a,X_tau_a,V_tau_a)!=0)=0,

where tau_a is the first entrance into {Y>=a}, starting with Y_0<a.
The event means continuous first passage by the scalar field, with every
jump overshoot retained separately. A scalar increment Delta Y=0 need
not imply Delta V=0. Section 4 separately proves that actual nonzero
velocity jumps land on a regular fixed level with probability zero;
only after that exclusion is the continuous-velocity chart argument used. At sigma=1 the barrier power can depend
on fixed-profile transport and gradient bounds; no uniform derivative
bound in j is claimed or needed to conclude that the probability is zero.

**CER2 (critical continuous record bound).** For every 0<sigma<2,

    1_{grad_v h(t,X_t,V_t)=0} dM_t^c
        <=1_{grad_v h(t,X_t,V_t)=0} (T h)_+(t,X_t,V_t) dt,

where T=partial_t+v dot grad_x. For sigma<1 the stronger whole-measure
bound dM^c<=(T h)_+ dt holds, because V has finite variation with no
continuous part.

Consequently, for an independent threshold a uniformly distributed on
[delta,2delta], every bounded nonnegative jointly measurable true-receiver
weight F_a, and first-passage stops on the SAME full path,

    (1/delta) int_delta^(2delta)
       E[F_a(tau_a) 1_{continuous own-error first passage}] da
    <=(1/delta) E int_0^H
       1_{delta<h_t<2delta, h_t=M_t}
       F_(h_t)(t) (T h)_+(t,X_t,V_t) dt.                 (CER3)

Initial removals and original box exits are separate. The weight may be
the receiving Gaussian posterior square, integrated over an exact
removal secant if the colored removal has a time atom. It must be the
posterior of the threshold branch in question; averaging priors is not
part of this statement.

Applying CER3 with h_0=W_j and h_1=1-W_j and F<=1, CPB2 gives

    averaged continuous receiving debit
                <= C Delta_j/delta.                    (CER4)

At fixed alpha, j tends to infinity first. With the inherited
delta=alpha log log(1/alpha), CER4 is only
C/log log(1/alpha). It is NOT SGC10's positive-alpha-power bound.
The weighted form CER3 is retained because a stronger native estimate
for its actual posterior-weighted transport measure could still help.

## 2. A uniform flat negative-power barrier

For p in (0,1), let b_p(r)=r^(-p) for r>0 and b_p(r)=0 for r<=0.
At r=1 the paired second difference is

    D_p(z)=(1+z)_+^(-p)+(1-z)_+^(-p)-2.

Our convention assigns zero to the nonpositive arguments. For 0<z<1
this is nonnegative by convexity; for z>1 it is at most -1. Define

    A_sigma(p)=int_0^1 D_p(z) z^(-1-sigma) dz,
    B_sigma(p)=int_1^infinity [2-(1+z)^(-p)]z^(-1-sigma) dz.

Then B_sigma(p)>=1/sigma. For any fixed p_bar<1 there is
C_(sigma,p_bar)<infinity with

    A_sigma(p)<=C_(sigma,p_bar) p,  0<p<=p_bar.           (CER5)

To verify this without an invalid domination at z=0, split at 1/2.
On (0,1/2), twice differentiating r^(-p) on [1/2,3/2] bounds
D_p(z)<=C p z^2. On (1/2,1), integrate the p derivative from 0
to p and dominate it by

    C[1+(1-z)^(-p_bar)|log(1-z)|],

which is integrable. These two bounds prove CER5.

For a unit vector n, integration in the tangential directions gives

    int_R^d F(n.w)|w|^(-d-sigma)dw
      =c_(d,sigma) int_R F(r)|r|^(-1-sigma)dr,

with a positive finite structural constant. Hence the upper even-row
extremal applied to b_p(1+n.w) is at most

    c_(d,sigma)[Lambda_0 A_sigma(p)-lambda_0 B_sigma(p)].

Choose p_0>0 so small that Lambda_0 C p_0<=lambda_0/(2sigma).
For 0<p<=p_0 the displayed quantity is at most a negative constant
-c_*<0. This bound uses increment evenness only. It uses neither
source-receiver symmetry nor a spatial density of the law.

## 3. Curved levels and the actual singular receiver

Fix a compact regular-level chart for d(t,x,v)=a-h(t,x,v), with

    |grad_v d|>=a_0>0,

and choose a nonnegative smooth cutoff chi which is one on a smaller
chart and supported in the regular chart. After shrinking and rotating
the chart, one fixed velocity derivative of d is bounded away from zero
throughout its support. Set

    Psi(t,x,v)=chi(t,x,v) b_p(d(t,x,v)).

For senders in the smaller chart with d>0 sufficiently small,

    L_q Psi
       <= -(c_*/2)|grad_v d|^sigma d^(-p-sigma).          (CER6)

Here and below all chart-dependent radii are allowed to depend on the
fixed classical profile. The negative constant c_* comes from Section 2.

For completeness, the singular-receiver convergence needed for CER6
can be checked directly. At a sender write A=|grad_v d| and n=grad_v d/A,
rescale w=(d/A)y, and multiply the paired integral by d^(p+sigma)/A^sigma.
The rescaled distance is

    g_d(y)=d(t,x,v+(d/A)y)/d
          =1+n.y+O(d|y|^2)

on bounded y sets. Its derivative in a fixed normal direction is
bounded below near each limiting zero hyperplane. For |y|<1/2 the
paired integrand is bounded by C|y|^2, uniformly as d tends to zero.
Away from zero and the two receiving hyperplanes it converges uniformly.

Near a receiving hyperplane, the coarea change in its normal coordinate
gives a uniform bound C eta^(1-p) for the integral of b_p(g_d) over
an eta-thick slab, with an additional vanishing O(d) enlargement.
Since p<1, this proves uniform integrability of the true receiving
singularity. It is not legitimate merely to use pointwise convergence
there; the slab estimate is the needed justification.

For intermediate annuli R<|y|<c/d, the same normal-coordinate change gives

    int_{r<|y|<2r} b_p(g_d(y)) dy <=C r^(d-p),  r>=R>=2,

so the kernel-weighted tail is at most C R^(-p-sigma).
The constant sender term has tail C R^(-sigma). On the remaining
physical tail |w|>=c, chi has compact support, normal coarea bounds
the integral of chi b_p(d) uniformly, and the factor d^(p+sigma)
makes that part vanish. These bounds prove weighted L1 convergence
of the complete paired second difference to D_p(n.y), uniformly on
a compact subchart. Applying the upper even-row extremal then gives
CER6 for every admissible predictable row.

At these senders,

    T Psi=-p d^(-p-1) T d.

For sigma>1 the transport upper bound p|Td|d^(-p-1) is lower order
than the negative term in CER6 as d tends to zero. For sigma=1,
first choose p>0 even smaller, if necessary, so that

    p sup_chart|T d| <= c_* a_0/4.

The flat negativity remains valid after this reduction of p. Thus,
on a sufficiently thin smaller chart for every sigma>=1,

    (T+L_q)Psi<=0.                                       (CER7)

This explicitly explains the fixed-profile dependence at sigma=1.

## 4. Bounded tests, true overshoots, and optional stopping

The unbounded discontinuous-at-the-boundary barrier is not directly
inserted into the martingale formula. Fix an inner layer epsilon>0.
Choose a smooth capped function of b_p(d) which is exactly b_p(d)
for d>=epsilon, is at most b_p(d) for d>0, and is at least
epsilon^(-p) for 0<d<=epsilon. Such a cap can be formed by applying
a smooth bounded nondecreasing concave function to epsilon^p b_p(d),
equal to the identity on [0,1]. Explicitly, take kappa(u)=u for
u<=1 and kappa(u)=1+int_1^u exp[-(r-1)^2]dr for u>1. Its
first two derivatives match at 1, it is nondecreasing and concave,
and it is bounded above. Thus this gives a C2 capped velocity test.

Multiply it by a smooth normal cutoff which vanishes for d<=zeta
and equals one for d>=2zeta, where 0<2zeta<epsilon. Also retain chi.
Call the resulting bounded classical test Psi_(epsilon,zeta).
It is nonnegative and no greater than Psi at every receiver. At every
sender in the smaller chart with d>epsilon it agrees with Psi together
with its required derivatives. Consequently

    (T+L_q)Psi_(epsilon,zeta)<=(T+L_q)Psi<=0

before the layer or chart stop. This comparison retains ALL receiving
marks, including the exterior where the barrier is zero.

Start at an actual stopping time with d_0 in (epsilon,rho) inside the
smaller chart. Stop at the first d<=epsilon or at chart/horizon exit.
Optional stopping of the bounded test gives

    E Psi_(epsilon,zeta)(stopped state) <=d_0^(-p).

Let zeta decrease to zero. Bounded convergence at this fixed epsilon
is valid and gives

    P(first layer entrance occurs before chart exit,
      0<d_(layer entrance)<=epsilon)
                         <=(epsilon/d_0)^p.             (CER8)

A jump directly to d<=0 contributes zero to this event and is never
treated as an inside layer receiver. A jump into 0<d<=epsilon is
retained with its actual value. A continuous crossing of d=0 inside
the chart necessarily first enters every positive epsilon layer with
positive distance. Applying CER8 along epsilon decreasing to zero
shows that this continuous crossing event has probability zero.

For a fixed a, actual nonzero velocity jumps cannot land on
{h=a, grad_v h!=0}. For each fixed (t,x), this regular level set has
velocity Lebesgue measure zero by the implicit function theorem and
a countable chart cover. The predictable jump compensator has a
velocity density, so the expected count of such arrivals is zero,
first for finite annuli and then by exhaustion. This includes jumps
landing exactly at d=0 and those with Delta Y=0 but Delta V!=0.
Thus the remaining regular first hits occur at continuous V points.

Conditional optional stopping proves the same assertion after any
actual entrance time; Markov uniqueness is unnecessary. To cover all
regular first-passage points, take countably many charts compactly
inside the open set {grad_v h!=0}, with smaller rational rectangles
and rational times before the proposed continuous hit. Continuity of
the path at that hit puts it eventually inside one such chart with
positive distance before hitting. The preceding conditional estimate
excludes every event in this countable cover. This proves CER1.

## 5. Finite p-variation of the actual velocity

For every sigma<p<2, V has finite p-variation on compact time
intervals almost surely. This can be proved from the row bounds.

Uniformly at actual stopping times S, split the velocity jumps at
r/4. The probability of any larger jump during length ell is at most
C ell r^(-sigma). The smaller compensated martingale has conditional
quadratic variation expectation at most C ell r^(2-sigma).
Its maximal inequality therefore gives

    P(sup_(0<=u<=ell)|V_(S+u)-V_S|>r | F_S)
                    <=C ell r^(-sigma),  0<r<=1.        (CER9)

Increment evenness eliminates the compensator on each intervening
radial annulus. No unrecorded drift is discarded.

Let N_r(H) count successive exits from radius-r balls centered at
the last exit position. With ell=c r^sigma small enough, CER9 shows
that each waiting time, truncated at ell, has conditional expectation
at least ell/2. The sum of these truncated waits for exits initiated
before H is at most H+ell. Therefore

    E N_r(H)<=C(1+H r^(-sigma)).                         (CER10)

For a deterministic cadlag path, every partition increment larger
than 2r contains a radius-r greedy exit, apart from a harmless
endpoint convention; counts can be increased by one to cover it.
Dyadic grouping of partition increments bounds the fine-scale
p-variation by a constant times

    sum_(n>=0) 2^(-np)[N_(2^(-n-2))(H)+1].

Its expectation is finite by CER10 and p>sigma. The finitely many
coarse-scale excursions contribute finitely almost surely because
a cadlag path is bounded on a compact interval. This proves the
claimed p-variation statement for the actual law, including its
history-dependent row. For sigma<1, absolute summability of small
jumps and the zero drift give the stronger finite-variation claim.

## 6. A pathwise critical-record lemma

Here no stochastic theorem is needed. Suppose V is cadlag with
finite p-variation for some p<2, X'=V, and h has the regularity
stated in Section 1. On a compact path range define
g(t)=(T h)_+(t,X_t,V_t). Let t be a continuous path time such that

    Y_t=M_t,        grad_v h(t,X_t,V_t)=0.

For an interval [a,b] around t, let omega_I=osc_I V. Taylor expansion
in velocity about the critical velocity at time t, followed by the
fundamental theorem of calculus along X with a fixed endpoint velocity,
gives

    M_b-M_a
       <=int_a^b g(s)ds
           +2 C_h omega_I^2
           +(b-a) omega_h(omega_I).                     (CER11)

Here omega_h is a modulus of continuity of partial_t h and grad_x h
on the compact path neighborhood. No mixed t-v or x-v derivative
is assumed.

For the left half, use M_t=Y_t and M_a>=Y_a. Expand
h(t,X_t,V_t)-h(t,X_t,V_a) quadratically at V_t; the remaining
difference is the integral of
(partial_s+V_s dot grad_x)h(s,X_s,V_a).
Compare it with T h(s,X_s,V_s) using omega_h(omega_I).
For the right half, apply the same argument to every s in [t,b]
using fixed velocity V_s, then take the supremum. These are exactly
the two terms in CER11.

Let E be a measurable subset of critical record times excluding
the countably many jump times. Cover E by centered intervals
contained in an arbitrary open neighborhood O of E, with arbitrarily
small length and omega_I<=eta. The standard Vitali selection for
the finite nonatomic measure dM^c yields disjoint intervals covering
E up to dM^c-null sets. Summing CER11 and using superadditivity of
p-variation on disjoint intervals gives

    dM^c(E)
       <=int_O g(s)ds
          +2 C_h eta^(2-p) Var_p(V;[0,H])
          +H omega_h(eta).

Let eta decrease to zero and then let O decrease in measure to E.
This proves dM^c(E)<=int_E g dt. The continuous maximum measure
is supported on record times; its atoms at jump times are absent
by definition. CER2 follows.

When sigma<1, the ordinary finite-variation chain rule says that
Y's continuous variation is T h dt. The continuous part of a
running maximum is dominated by the positive continuous variation
of the underlying finite-variation path. This gives the stronger
whole-measure inequality claimed in Section 1.

## 7. Exact threshold disintegration

For any cadlag real path, the continuous part of the running
maximum pushes forward under its level value to Lebesgue measure
on levels first crossed continuously. More explicitly,

    int F_a(tau_a) 1_{continuous first passage} da
       =int F_(M_t)(t) dM_t^c,                           (CER12)

over any chosen open level interval, excluding initial levels.
This follows first for indicator functions of rectangles in
(time,level), from the Stieltjes measure of an increasing function
and its generalized inverse, and then by monotone classes.
Flat record intervals carry no dM^c mass. Levels that are attained
only as a left limit at a downward jump form a countable exceptional
set and have zero Lebesgue level measure. Actual upward jump
overshoots instead contribute their literal crossed-level intervals
to the separate jump formula; they do not enter CER12.

For sigma>=1, CER1 and Fubini remove the regular-gradient continuous
first-passage contribution in the expectation of CER12. Apply CER2
to the remaining critical part. For sigma<1 use its stronger
whole-measure version. Division by delta proves CER3.

All weights in this argument are literal receiver weights. If an
ordinary colored Gaussian prior loses mass at a deterministic time
atom, its Brier loss is the integral of the posterior square along
the exact removal segment. Take that integral as F_a before applying
CER12; 0<=F_a<=1 still holds. No final-posterior substitution or
averaging of distinct threshold priors occurs.

## 8. Native use, remaining gap, and next action

For the same fixed-j CPB law, CPB2 pays E int |T W_j|dt by C Delta_j.
The nonnegative continuous first-passage measure is a restriction
of that exact law; applying CER3 gives CER4, including true receivers
and the factor 1/delta. Full box/horizon errors remain separate and
vanish in the inherited fixed-alpha limit where stated by CPB.

This completes the two specific continuous-part lemmas left
unproved in the previous threshold checkpoint. It does not control
record-selected small jump first differences. It also does not turn
C alpha/delta into a positive power of alpha. To reach SGC10 one
still needs a genuinely stronger estimate for

    E int 1_{delta<h_i<2delta, h_i=M_i}
       F_(h_i)(t) |T W_j|(t,Z_t)dt

and an analogous actual small-jump receiving payment, or a different
same-law current which removes those obligations.

An immediate alternative test is a soft level weight rather than
first-record killing. Such a test must retain its full transport,
jump, and posterior-refit terms and cannot presume odd cancellation
after record selection.

## Sources and version provenance

- CPB v2:
  research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md,
  blob 9c264371414cff9e6206dfe9c9abb6c36147c00d.
  Its matching audit:
  research/2026-11-09-signed-current/audits/receiving_trace_audit_classical_prelimit_bridge.md,
  blob 790be0c49ec3f659b2bcf76c9f001b2d94eb2b86.
- SGC27 v2:
  research/2026-11-17-morning-continuation/notes/audit_pressure_gaussian_joint_cutoff_clock_and_small_gray_gate.md,
  blob c7d805706ca3e8d5ef6f011b11ea43845c3a13bf.
  Matching audit blob ef29976b6fa6469beb5770bddde8d2b2cb05a188.
- The prior unfinished argument:
  research/2026-11-17-morning-continuation/notes/audit_pressure_threshold_averaging_unfinished_checkpoint.md.
- GRD27 v1:
  research/2026-11-17-morning-continuation/notes/audit_pressure_gray_receiving_posterior_refit_and_denominator_gate.md,
  blob c8bc647796d48f2f3ba0612e2eca07560d3cfd91.

Version 1 is preserved at
../versions/receiving_continuous_threshold_exit_domination_v1.md,
blob 653fcff83ee7a6d8f71593fb7e5dff65b0e7159f. Version 2 makes the
regular-level jump-arrival exclusion and the C2 cap matching explicit,
following root review. Its native bound and remaining obligations are unchanged.

Sections 2--7 are new direct arguments. Their mathematical status is
a written auxiliary candidate pending independent review, not a target
proof or formal verification.
