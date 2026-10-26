# A graph-completed clock lift of an existing original approximating law

Date: 2026-10-26. Author: `/root/fresh_target_attack`.
Status: complete auxiliary candidate, self-checked; independent review
requested. One spatial and one velocity dimension. No occupation estimate
or Holder conclusion is claimed.

The lift below starts with the actual SCI process. It does not solve a
new SDE with an arbitrary measurable state coefficient. Its operational
filtration deliberately withholds a physical jump endpoint until the
inserted Brownian interval has ended.

Complete sources read: SCI `steering_classical_interface_20261026.md`,
blob `764547c3adad09528467d3acd4cd30ac93844a29`; TTC
`tail_transport_coupling_20261025b.md`, blob
`3b6ece9789691c29829dfffcb14e6fb679b1f8b0`; LTB
`linear_tail_baseline_bridge_20261025b.md`, blob
`7aa3f460d998b45104addb522d2fe085391c19ee`; CCS
`conditional_clock_spread_entropy_20261025b.md`, blob
`490b50db8b957cee4918349b89425c83233226df`; and TCG
`two_clock_gaussian_smoothing_20261025b.md`, blob
`861db9db54b33cb30c83610f8904eae8525c6709`.

## GCL1. Existing process and exact predictable tail maps

Fix one SCI cutoff epsilon>0, and use its globally extended Borel kernel

    K_epsilon(r,x,v,w)
      =[lambda+(k(r,x,v,w)-lambda)1_(|w|>=epsilon)] |w|^(-1-sigma).

Here 0<sigma<2, the coefficient is even in w, and the original constants
lambda,Lambda are retained. SCI constructs an actual nonexplosive process
by interlacing the additive lambda-stable process with a finite proposal
process. Work with its causal physical filtration, enlarged below only
by marks revealed at their own event times. Its velocity jump measure N
has predictable compensator

    K_epsilon(r,X_r,V_(r-),w) dw dr.

There are no simultaneous distinct jumps almost surely. In backward age,
X_r=X_0-integral_0^r V_z dz. The argument also applies to the forward
transport sign, with the corresponding sign change below.

At each pre-jump state define the TTC odd increasing tail map T_r by

    integral_(T_r(z))^infinity K_epsilon(r,X_r,V_(r-),w)dw
                         =z^(-sigma)/sigma,       z>0.

It is predictable as a function of the state, measurable in all its
arguments, and bi-Lipschitz, with

    ell<=T_r'<=L  almost everywhere,
    ell=lambda^((1+sigma)/sigma)/Lambda,
    L=Lambda^((1+sigma)/sigma)/lambda.

Its pushforward of j(z)dz=|z|^(-1-sigma)dz is exactly K_epsilon dw.
Write alpha=sigma/2 and

    nu(dq)=c_sigma q^(-1-alpha)dq,
    c_sigma=sqrt(pi)/(2^(sigma/2) Gamma((1+sigma)/2)).

The exact scalar subordination identity is

    integral_0^infinity phi_q(z) nu(dq)=j(z),

where phi_q is the centered Gaussian density of variance q.

## GCL2. Marking actual jumps produces a state-independent Poisson clock

At an actual nonzero jump w at physical time r set z=T_r^(-1)(w).
Independently mark this jump, conditionally on the actual path and all
previous added marks, with q according to the probability kernel

    Q_z(dq)=phi_q(z) nu(dq)/j(z).                  (GCL2.1)

Then set G=z/sqrt(q). Independent auxiliary uniforms and a measurable
inverse distribution function realize these marks. A countable
enumeration by physical bounded intervals and increment-size annuli
provides a usual measurable marking of the countably many jumps; marks
are revealed only when their jumps occur.

The transformed random measure P on (r,q,G) has compensator

    dr nu(dq) phi_1(G)dG.                         (GCL2.2)

Indeed predictable change of variables first sends K_epsilon dw to
j(z)dz; multiplying by GCL2.1 cancels j, and z=sqrt(q)G gives GCL2.2.
This compensator is deterministic. Moreover P is a Poisson random
measure in the enlarged causal filtration, not merely a point measure
with the correct first intensity.

For clarity, the latter assertion can be proved directly. For a
nonnegative deterministic mark test F with support of finite intensity,
the jump formula and GCL2.2 make

    exp[-integral_(s,t] F dP
         +integral_s^t integral (1-exp(-F))nu(dq)phi_1(G)dG dr]

a martingale starting at one at time s. It is bounded above on a fixed
finite-intensity time window, so it is a true martingale. Its conditional
expectation gives the Poisson Laplace functional of the increment,
independent of the physical history at s. Taking finite step tests and
then exhausting mark space proves the PRM assertion and independent
increments relative to that history. The same argument at stopping
times follows by bounded stopping and localization. In particular P is
independent of the initial sigma-field.

Consequently

    S_t=sum_(r<=t) q_r

is a positive alpha-stable subordinator. On every bounded physical
interval, S_t<infinity almost surely, since integral(1 wedge q)nu(dq)
is finite. Conditional on the entire q-clock, its G marks are independent
standard Gaussians. More particularly, a current G mark is standard
normal independently of the physical pre-event information, even after
conditioning on that clock. This follows from the preceding conditional
Laplace functional: past clock marks belong to the pre-event history,
the current Gaussian mark has the product mark law, and future clock
increments are independent of the history through the current event.
Finite clock cylinder events suffice, followed by a monotone class
argument. This conditional innovation statement will also allow any
silent SCI proposal information already revealed in the physical past.

## GCL3. Symmetric q-truncations recover the existing velocity

For a>0, retain actual jumps whose newly attached q is at least a. There
are finitely many such jumps on a bounded physical interval. As a tends
to zero, their ordinary sums, plus V_0, converge locally uniformly in
probability to the existing SCI velocity V.

Here is the truncation check, which is needed because the original SCI
construction used physical increments rather than q. For each frozen
state the law T_r(sqrt(q)G) is symmetric. Every bounded symmetric
increment truncation therefore has zero compensating drift. Changing
between symmetric physical-increment truncation and q truncation adds
no drift. The omitted q<a increments have predictable quadratic
variation bounded by

    integral_0^T integral_0^a E|T_r(sqrt(q)G)|^2 nu(dq)dr
       <=L^2 T integral_0^a q nu(dq)
       =C L^2 T a^(1-alpha).                     (GCL3.1)

Thus their compensated sum, equal to their symmetric zero-drift sum,
tends to zero by Doob's inequality. Large q events are finite in number;
localization handles their potentially infinite unconditional moments.
This identifies the q-truncated limit with the process already
constructed by SCI, without a new martingale-problem existence claim.

There is also a useful conditional version. Given the full q-clock on
[0,T], the sum of its q sizes is finite. Conditional orthogonality of
successive Gaussian innovations gives the small-q bound

    E[ sup_(t<=T) |sum_(r<=t,q_r<a) Delta V_r|^2 | clock]
                              <=4L^2 sum_(r<=T,q_r<a)q_r. (GCL3.2)

The sums here are understood as their L2 martingale limits. GCL3.1
identifies that limit with the original physical process. The right
side of GCL3.2 tends to zero for almost every clock.

## GCL4. Insert Brownian bridges, withholding the endpoint

For each clock jump (r,q,G), attach an independent standard Brownian
bridge beta on [0,1], independent of all original variables and other
bridges, and put

    B_s=(s/q)sqrt(q)G+sqrt(q) beta_(s/q),  0<=s<=q.

Conditionally on the clock and the physical pre-event history, B is a
standard Brownian motion on [0,q]. Define

    M_s=(P_(q-s)T_r)(B_s),  0<=s<q,
    M_q=T_r(sqrt(q)G)=Delta V_r.                  (GCL4.1)

Oddness gives M_0=0. The heat equation gives

    dM_s=A_s dB_s,
    A_s=(P_(q-s)T_r')(B_s),  ell<=A_s<=L.        (GCL4.2)

The endpoint is reached in L2 and continuously. No derivative of the
state dependence of T_r is taken, and the frozen map is not reevaluated
inside this auxiliary interval.

Set C_t=t+S_t and replace its jump at r by the operational interval
[C_(r-),C_r]. Inside that interval, the available information consists
of the physical information strictly before r, the clock, all completed
bridge paths, and the current Brownian path only through its current
time s=u-C_(r-). The contemporaneous physical information at r,
including the actual endpoint and any original channel/proposal marks,
is withheld until C_r. Outside inserted intervals reveal the physical
history through the corresponding physical time. Take the generated
filtration and its usual completion.

This is an increasing filtration. It is important that it is not the
original physical filtration simply evaluated at the inverse clock:
that filtration would expose G at the beginning of its Brownian interval.
The conditional innovation statement in GCL2 and independent bridges
show that every current B remains Brownian in this operational
filtration. Additional information revealed at an interval's end cannot
predict future Gaussian innovations, because the original physical
history has the PRM independent-future property from GCL2.

Equivalently, first condition on the entire q-clock. All inserted
intervals then have deterministic endpoints; the preceding construction
is a successive revelation of Brownian paths and physical pasts along
those intervals. This conditional construction will suffice for all
the martingale and conditional-law statements below.

## GCL5. Continuous lift and its exact two-clock characteristics

Let t(u) be the continuous graph inverse of C_t, and put s(u)=u-t(u).
Both are absolutely continuous and nondecreasing. On a finite physical
horizon, the inserted intervals have total length S_T and their
complement has length T. Since t is 1-Lipschitz, constant on the
inserted intervals, and increases by T in total, almost everywhere

    b(u)=t'(u)=1 outside the inserted intervals and 0 inside,
    a(u)=s'(u)=1-b(u).                            (GCL5.1)

There is a continuous operational velocity Vhat with

    Vhat_u=V_(r-)+M_(u-C_(r-))  if C_(r-)<=u<=C_r,
    Vhat_(C_t)=V_t.                              (GCL5.2)

For a rigorous construction condition on the clock and fix T. For a>0
sum only the finitely many heat-martingale segments belonging to q>=a,
plus V_0. Each segment is kept constant before its interval and after
its terminal value. Every frozen map is still evaluated at the
EXISTING actual prestate. These finite sums are continuous martingales
in the operational filtration. Conditional Doob gives, for b<a,

    E[ sup_(u<=C_T) |Vhat^a_u-Vhat^b_u|^2 | clock]
                  <=4L^2 sum_(r<=T,b<=q_r<a)q_r. (GCL5.3)

They converge uniformly in conditional L2, and along a subsequence
almost surely uniformly, to a continuous martingale. GCL3 identifies
the endpoint values, yielding GCL5.2; the formula inside a fixed
inserted interval then follows by retaining that interval in every
sufficiently fine truncation. In particular this construction does not
require a chronological enumeration having a first small jump.

Its quadratic variation is exactly

    d[Vhat]_u=a(u) A_u^2 du,
    ell<=A_u<=L on {a=1}.                        (GCL5.4)

This follows either by orthogonality of the disjoint interval
martingales or by passing in their quadratic variations using GCL5.3.
On {a=0} assign A any value in [ell,L]. A Brownian representation can
be added if desired: integral_(a=1) A^(-1)dVhat has quadratic variation
s(u); add an independent Brownian stochastic integral on {b=1} to get
a continuous martingale of quadratic variation u, hence a Brownian
motion W. Then

    dVhat_u=sqrt(a(u)) A_u dW_u.

This is a representation of an existing lifted process, not an
existence argument for the corresponding rough SDE.

Set Xhat_u=X_(t(u)). Physical position is continuous, so Xhat is
continuous and, almost everywhere,

    dXhat_u=-b(u) Vhat_u du.                      (GCL5.5)

During a noise interval physical position is frozen. On its complement
the original velocity and Vhat agree at the relevant physical times.

## GCL6. Conditional local diffusion equation and exact scope

Given the q-clock, let mu_u be the law of (Xhat_u,Vhat_u). Define,
on noise intervals, a measurable conditional projection

    mathcal_A(u,x,v)
      =(1/2) E[A_u^2 | clock,Xhat_u=x,Vhat_u=v].

Regular conditional expectations give a version for du mu_u-almost
every point. It lies between ell^2/2 and L^2/2. Assign any value in
that interval on the remaining null sets and on {a=0}. The conditional
Ito formula for compactly supported smooth tests gives

    partial_u mu=b(u) partial_x(v mu)
                         +a(u) partial_vv(mathcal_A mu). (GCL6.1)

Thus GCL supplies an actual law for TCG's assumed two-clock equation,
with the backward transport sign used by SCI; the forward convention
has the opposite transport sign. The law at completed physical times
is EXACTLY the original fixed-epsilon SCI law, not the LTB modified
kernel. Its physical occupation measure is b(u)du=dt. Conditional
expectations and the displayed equations may be localized to finite
physical horizons; the random completed horizon C_T is finite almost
surely.

This result is only for one coordinate. It does not assert that
independently given original coordinates share the same q-clock, or
that such a coupling preserves conditional iid. CCS/LTB already
construct a different shared-clock approximating law for that purpose.
Nor does GCL permit ordinary local kinetic ellipticity in physical
time: a and b occupy disjoint operational sets. The TCG cross-scale
posterior comparison, physical occupation estimate, and target Holder
estimate remain unproved by this construction.
