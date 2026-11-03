# The sharp weak tail of velocities at actual spatial crossings

Date: 2026-11-03. Author: `/root`.
Status: complete auxiliary derivation; independent audit requested.
This is an endpoint consequence of VCW, with a direct additive-row
sharpness example. It does not assign a sign to a binary crossing current.

## CWT1. Upper-row crossing tail

Let D be scalar and continuous, D'=W, where W is cadlag on [0,T].
Assume W has an actual predictable even jump row bounded above by
Lambda |w|^(-1-sigma), no continuous martingale part, and zero symmetric
truncation drift. Let |W_0|<=B. No lower row or position moment is needed.

Count the right-moving outgoing visits to D=z with W_t>R, and the
left-moving outgoing visits with W_t<-R, on [0,T). Denote their sum
by N_z(R). A visit is counted once; the right derivative of D is W_t.
An initial outgoing visit may be included. The fixed terminal time T
is excluded, since its outgoing interval is outside the observation
window. For R>=4B+1,

    E N_z(R) <= C(sigma,Lambda) T R^(-sigma),       (CWT1)

uniformly in every deterministic spatial level z. The same bound holds
conditionally after a genuine stopping time, for a remaining interval
of length at most T and a bounded starting velocity. A further genuine
stop only decreases the positive count; no future event is put into
a compensator.

Proof. Apply VCW1 to D-z,W and to a smooth nonnegative spatial
probability density eta_delta supported on (0,delta). Its flux form is

    E integral_0^T eta_delta(D_t-z)|W_t|
                                1_(|W_t|>=R)dt <= C T R^(-sigma).

At a right-moving outgoing visit t<T with W_t>R, right continuity
gives a strictly increasing outgoing segment on which W_s>R. Changing
variables from time to D on that segment shows that its contribution
to the displayed integral tends to one as delta decreases to zero.
For any finite collection of visits the outgoing intervals can be
chosen disjoint. Fatou and then exhaustion of the countable set of
transverse outgoing visits give the right-moving bound. A reflected
one-sided density gives the left-moving bound. Their sum proves CWT1.
Strict >R is intentional and avoids an unnecessary threshold convention.

The countable-visit assertion uses only that every such visit has a
nonempty right interval with no other zero. Assigning a rational point
in that interval gives the standard countability argument. Simultaneous
velocity jumps do not impair the outgoing statement. For independent
actual kinetic pairs, the separately established meeting/no-jump fact
identifies these visits with the ordinary transverse crossings.

## CWT2. Moment consequences and the exact endpoint

For 0<p<sigma and R_0>=4B+1, layer cake gives

    E sum_(t<T:D_t=z, |W_t|>R_0) |W_t|^p
       <= C T R_0^(p-sigma) [1+p/(sigma-p)].       (CWT2)

The sum has the same outgoing convention as CWT1. More generally an
increasing weight Phi is paid whenever its tail integral against
R^(-sigma) dPhi(R) is finite. In particular, for every epsilon>0,

    E sum_(crossings, |W|>R_0)
            |W|^sigma / log(e+|W|)^(1+epsilon) < infinity. (CWT3)

Only the high-speed part is asserted. Without a separate low-speed
estimate there may be infinitely many visits with W tending to zero.
The result strengthens neither BPT's low-gap conclusion nor its
physical-time localization by assertion; it supplies a complementary
upper-row high-speed endpoint.

## CWT3. Strong critical crossing moments fail for an additive row

Take an actual scalar symmetric sigma-stable Levy process W starting
at zero, with constant row a |w|^(-1-sigma), and set

    D_t=1+integral_0^t W_s ds.

There is a fixed small horizon T_0>0 such that, for every sufficiently
large R,

    E N_0(R) >= c(a,sigma,T_0) R^(-sigma).         (CWT4)

Here is an elementary event proof; no hitting-density formula is used.
Choose T_0<=1 so small that the upper-row maximal bound gives probability
at least 1/2 that a symmetric process with its jumps restricted to
|w|<=R stays within [-1/4,1/4] until T_0, uniformly for R>=1.
This bound is uniform because the restricted process has the same
upper row. It has zero symmetric drift and is independent of the
Poisson process of marks |w|>R.

In that large-mark process require exactly one mark on [0,T_0], with
time in [T_0/4,T_0/2] and mark in [-4R,-3R]. Its probability is

    exp[-T_0 integral_(|w|>R) a |w|^(-1-sigma)dw]
       (T_0/4) integral_(-4R)^(-3R) a |w|^(-1-sigma)dw
          >= c(a,sigma,T_0) R^(-sigma).

Intersect with the independent small-process event above. Before the
large mark, D remains between 1-T_0/4 and 1+T_0/4. Afterwards W is
between -4R-1/4 and -3R+1/4, throughout the remaining horizon.
Thus D decreases strictly and crosses zero before T_0 whenever
R is larger than a fixed multiple of 1/T_0. Its crossing speed is
greater than R. This proves CWT4.

Layer cake applied to CWT4 shows

    E sum_(0<t<T_0:D_t=0) |W_t|^sigma = infinity.   (CWT5)

The same is true for every larger power. This is compatible with
CWT1--2 and establishes the sharp weak exponent. The example is an
actual full stable row and can also be realized as the relative
velocity of two independent additive kinetic paths. It is not a
classical-solution counterexample to the target.

## CWT4. Removing the velocity stop from the binary ordered current

Use the original scalar sharp profile, independent immutable labels,
and martingales of FSG1, but stop each individual ONLY at

    theta_i = T wedge inf{t: |M_i(t)-i|>K alpha}.

Put theta=min(theta_0,theta_1). No velocity radius is imposed. The
true lost-mass bound is C_T/K. For alpha<=1/(4K), FSG's deterministic
clearance proof still gives, at every opposite-label meeting before
theta,

    |W_t|>=exp(-4K).

BPT's full-row source-moment version, with the original bounded initial
phase supports, therefore gives

    E # {0<t<theta:D_t=0} <= C_T exp(4qK),          (CWT6)

where 0<q<min(1,sigma) is the fixed BPT exponent. This step already
followed from the existing BPT/FSG inequalities; it is not a new
unweighted-crossing principle. CWT1--2 additionally pay its high-speed
weights without introducing a velocity exit.

Define the same positive collision-interval measure as FSG8,

    M^ord=E sum_(0<t<theta:D_t=0) delta_(t,X_t)
                       1_(min(V_0,V_1)<v<max(V_0,V_1)) dv.

It is finite on every compact observed velocity interval, since its
mass on |v|<=L is at most 2L times the count in CWT6. If sigma>1,
CWT2 with p=1, together with the bounded-speed count, gives finite
TOTAL mass as well. For sigma<=1, CWT5 shows that row bounds alone
cannot give a global first crossing-speed moment. It does not assert
divergence after every particular fidelity stop.

FSG9's exact ordered-pair Dynkin balance remains valid with theta in
place of kappa for smooth compactly supported phase tests. In fact
v partial_x phi is bounded for such tests, as is the full stable
generator of phi. The collision term is paid by compact velocity
mass. First truncate the count and localize the two actual paths,
then use these bounds and the original localized Dynkin formula to
pass the limits. The terminal face uses the true POST-stop phases;
there is no replacement by a bounded or projected exit velocity.

The binary-current approximation error remains

    E sum_(crossings before theta)
          |sgn(W)(M_1-M_0)-sgn(W)|
                          <= C_T K alpha exp(4qK),       (CWT7)

and the ordinary initial and true final faces are paid by optional
sampling of the same original martingales. Individual-stop nonmeeting
at positive death times follows from the same independence and
deterministic-time spatial atomlessness as FSG14.

This does not supply FSG5's UNIFORM conditional exponential count
potential: that stronger estimate used bounded phase variables at
every restart. No radius-free exponential estimate is inferred here.
Nor does the local finite ordered measure have a favorable binary
sign or identify the nonlinear source-age entropy weight in EMD.

## Sources

- VCW: `root_weak_critical_streaming_velocity_tail.md`, blob
  `ed5319f3f24534a10b8318dab3a1f6f96c8ef515`, especially VCW1--3.
- BPT: `../2026-11-01-window/carrier_packing_bellman_subquadratic_pair_trace.md`,
  blob `28148ced4a1c2442c0434694431d5f1527fc4dad`, especially BPT12.
- FSG: `trace_individual_fidelity_stops_cross_current.md`, blob
  `945d82144d96b02ee4b5684f609d5de56c9c48b5`, especially FSG1--4 and FSG14.

The unrestricted target and its fixed research deadline are unchanged.
