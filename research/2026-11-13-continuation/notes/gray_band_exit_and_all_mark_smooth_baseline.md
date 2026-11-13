# A rare gray-band exit permits a smooth baseline at every jump scale

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: **GSM**. Version 2.
Version 1, blob 21af13fd6d1ea596326c8b9d18366dff678e5820, is preserved
separately; this version clarifies the operator notation and initial-moment scope.
Status: **CANDIDATE auxiliary construction; independent audit requested.**
No uniform communication theorem or target Hölder estimate is claimed.

## 1. Purpose, scope and exact inputs

MBA used a constant small-mark core, paying an individual error
C||D_v^2 W_j|| rho^(2-sigma). The present construction removes that
core replacement. Instead it permits a new stopping event of
probability O(alpha): the raw native field enters a fixed gray band.

At a fixed CPB classical index j, use the same globally bounded W_j,
C^1 in time/position and C^2 in velocity, compact in phase on a fixed
strip [0,H+1]. Its joint velocity Hessian is continuous and hence
uniformly continuous on that strip and phase; all indicated fixed-j
first derivatives and velocity Hessian are bounded. No such norm
or modulus is assumed uniform in j.

Retain the original pointwise comparison, compact tagged initial law,
near-bit input, sharp range envelope, stable maximal moments and true
original-box exit errors of CPB. Write W=W_j,
H_W=min(W,1-W), r0(w)=min(|w|^2,1), nu(dw)=|w|^(-d-sigma)dw,
T=partial_t+v dot grad_x and L_q F=(1/2)int (delta_w^2 F) q nu.

Exact sources:

- CPB, research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md,
  Git blob 9c264371414cff9e6206dfe9c9abb6c36147c00d.
- RRP v2, research/2026-11-10-transport/notes/pointwise_folded_comparison_uniform_row_perturbations.md,
  Git blob af4902ae2fb3a7182a5275638cf8fa503bb8298c,
  matching audit 2bc2ff726f8528f99720c5a74737627548100c76.
- MBA v1, notes/smooth_finite_activity_baseline_and_simultaneous_adjoint_work.md,
  Git blob 8a54c4ffc99ad05eb74a10a4a251311700104f64.
- IRB v1, notes/integrated_reward_bellman_envelope_on_unchanged_baseline.md,
  Git blob cc549deae27a08acc7e6b4fc69692714527c0c41,
  independent audit d73c2f526d2606b3cbe66543ca6dbd7d3484bb5a.

The term "common" refers to a common generator/control rule for both
initial colors; their conditional initial phase laws need not coincide.

## 2. All-mark regularization of the selector away from the gray band

Let q be CPB's folded selector,

    q=m-(Lambda/2)psi(delta_w^2 H_W/[epsilon(t)r0(w)]),
    m=(Lambda+lambda)/2, psi(a)=a/sqrt(1+a^2).                      (GSM1)

At this fixed alpha and strip, epsilon(t)=alpha^2/(1+t)^2 has a
positive lower bound. Set a=1/4 and b=3/8. Choose a smooth
chi:R->[0,1] equal to one on (-infinity,a] union [1-a,infinity)
and equal to zero on [b,1-b]. Put

    q_pre=m+chi(W)(q-m).                                           (GSM2)

It is even in w and lies in [lambda/2,Lambda+lambda/2].
It equals q at every sender outside the open gray band (a,1-a).

### 2.1 Uniform phase continuity at every mark

There is one modulus omega_j(h)->0 such that, simultaneously for
all w!=0 and all phase/time points on the fixed strip,

    |q_pre(t,z,w)-q_pre(t',z',w)|<=omega_j(|t-t'|+|z-z'|).          (GSM3)

To prove it, let L_j bound the velocity gradient of W and choose
r_j>0 so small that L_j r_j<=1/16 and r_j<1.
At every sender where chi(W) is nonzero, W is at distance at least
1/8 from the fold cusp. Thus for |w|<r_j its two receivers are
on the same linear fold branch as the sender. If
s(u)=sign(1/2-u), then

    chi(W)psi(delta_w^2 H_W/[epsilon |w|^2])
       =chi(W)s(W)psi(delta_w^2 W/[epsilon |w|^2]).                 (GSM4)

The product chi(u)s(u) is smooth globally: chi vanishes on a
neighborhood of the sign change. For theta=w/|w|,

    delta_w^2 W/|w|^2
      =int_(-1)^1 (1-|r|) theta^T D_v^2 W(t,x,v+r w)theta dr.      (GSM5)

Joint uniform continuity of the fixed-j Hessian proves a common
phase modulus for GSM4 over all |w|<r_j. On |w|>=r_j the original
fold is globally Lipschitz in phase, and its denominator has a
positive floor. This proves GSM3. No third derivative of W or
uniform native Hessian bound is needed.

There is also a uniform MARK modulus under perturbations
|w-w'|<=zeta min(|w|,1), as zeta->0. For small marks this follows
from GSM5, the small change of direction and uniform Hessian
continuity; for marks bounded away from zero it follows from
the bounded velocity gradient of W and the positive denominator.
This statement is uniform over the phase/time sender.

### 2.2 Smooth phase and scaled-mark approximation

Let ell(w)=|w|/sqrt(1+|w|^2), a smooth positive even radius on w!=0.
First average q_pre in the mark variable using a nonnegative even
smooth kernel of radius zeta ell(w), with zeta<1/2. Written as an
integral in the receiving mark y, its kernel is

    [zeta ell(w)]^(-d) varphi((y-w)/[zeta ell(w)]).

The support avoids y=0. The mark modulus just proved permits
uniform approximation of q_pre within lambda/16 by taking zeta
small enough. The resulting function is smooth in w!=0, preserves
evenness and the structural interval, and has derivative bounds
C_{k,j} min(|w|,1)^(-k).

Next convolve phase and time with a positive compact smooth
mollifier. Freeze endpoint values in time first. GSM3 permits a
uniform additional error at most lambda/16. Denote the result
by q_s. Then

    lambda/2<=q_s<=Lambda+lambda/2,
    |q_s-q|<=lambda/8 whenever W<=a or W>=1-a,                     (GSM6)

and, for every phase/time derivative order A and mark order B,

    |D_(t,z)^A D_w^B q_s(t,z,w)|
                  <=C_(A,B,j) min(|w|,1)^(-|B|).                  (GSM7)

All constants here may depend on the individual regularization.
Evenness in w survives both averaging operations. No interval of
marks has been replaced by a constant, and no core-curvature
error is incurred.

## 3. Native work with the new actual gray-band stop

For any actual common predictable even row q_s+b_c with
|b_c|<=lambda/8, the total deviation from the ORIGINAL q is at
most lambda/4 on the good sender set. Thus RRP's pointwise
coercivity applies there with its original structural constants.

Let tau_box be this new law's OWN original-box true exit, and let
tau_gray be the first exit of the space-time good set

    {W<a} union {W>1-a}.

Set tau=min(tau_box,tau_gray). A direct jump from the lower good
component to the upper good component does not hit the gray band;
its full concavity remainder and field jump are still included
in the native folded clock. If tau_gray occurs first, its actual
receiving field value belongs to [a,1-a], so H_W>=a there.
Initial gray states are included as tau_gray=0.

Before tau, the exact native fold gives

    H_W(t cap tau,Z_(t cap tau))
       =H_W(0,Z0)+N_t-K_t+int_0^(t cap tau)(h_j+eta_W(s))ds,
    dK>=c A_W 1_(s<tau)ds,                                        (GSM8)

with eta_W=O(alpha^2). All receiving velocities and the true
exit jump are retained. The structural row upper bound gives
the same CPB overshoot estimates on the original box, including
its O(alpha^2) overshoot square.

At any stopped endpoint H_W is bounded below by minus that
original raw overshoot, and it is at least a on the gray exit
when that exit occurs no later than the box exit. Taking
expectations in GSM8 therefore yields

    E K_H <=C_H alpha+o_j(1),
    P(tau_gray<=H, tau_gray<=tau_box)<=C_H alpha+o_j(1).             (GSM9)

This also bounds initially gray states, because their initial
bit error is at least a. Original box exits retain the separate
CPB probability error o_j(1).

The CPB raw drift, clock-square and clipping calculations now
apply at tau. They give the full stopped W/f package, with
budget C_H alpha+o_j(1), on this actual law. Continuing the
process globally after tau changes any bounded clipped-field
or spatial-decoder error by at most
P(tau_gray<=H, tau_gray<=tau_box)+P(tau_box<=H).
Hence the same global near-bit and integrated receiving
consequences hold, with only another O(alpha)+o_j(1) error.

In particular MBA's weighted product receiving argument and
moment truncation apply to the SAME decoder
theta0(t,x)=int r(v)clip(W(t,x,v))dv on every actually constructed
predictable controlled law:

    E int_0^H |theta0(t,X_t)-I|dt
                    <= C_H alpha^kappa+o_j(1),                    (GSM10)
    kappa=beta/(d+sigma+beta).

This statement retains CPB's order: first j->infinity at fixed
alpha, then alpha->0. It contains no rho-dependent core term.
It does not say that the paths avoid all gray receiving values;
it pays their actual first-entry probability.

## 4. Direct construction of the smooth all-mark baseline

The following argument supplies actual laws and classical tests
for q_s, rather than assuming smoothness of a new Markov value.

Reserve q0=lambda/4 and put c=q_s-q0. Then c is even, bounded
above and below by positive structural constants, and satisfies
GSM7. Split physical marks at |y|=1.

### 4.1 A radial inverse for the small physical residual

For direction theta in S^(d-1), define

    Psi_(t,z,theta)(R)
        =int_R^1 c(t,z,r theta) r^(-1-sigma)dr,  0<R<1.

It is strictly decreasing from infinity to zero. For an auxiliary
stable mark w=r theta, r>0, let R=R(t,z,r,theta) be the unique solution

    Psi_(t,z,theta)(R)=r^(-sigma)/sigma,
    F(t,z,w)=R theta.                                              (GSM11)

The radial tail identity proves that the pushforward of nu(dw)
under F is exactly c(t,z,y)1_(|y|<1)nu(dy). Evenness of c gives
F(t,z,-w)=-F(t,z,w).

Structural bounds on c imply
R comparable to min(r,1), and, when r is large,
1-R comparable to r^(-sigma). For every fixed phase/time
derivative order k,

    |D_(t,z)^k F(t,z,w)|<=C_(k,j) min(|w|,1).                      (GSM12)

Here is the derivative estimate. The first derivative of Psi
in R is -c(R theta)R^(-1-sigma), bounded away from zero on
each compact radial interval. Every phase derivative of Psi
is bounded by C(R^(-sigma)-1). Its m-th radial derivative,
and mixed derivatives, are bounded by C R^(-sigma-m) near zero
using GSM7; they are bounded near R=1. Implicit differentiation
therefore gives D_z R=O(R) near zero and O(1-R) near one.
Induction in the implicit formula gives the same bound for every
higher phase/time derivative: in the zero-end regime each lower
R derivative supplies a factor O(R), and in the one-end regime
every phase differentiated term retains at least one O(1-R)
factor. This proves GSM12. Smoothness in phase follows from
ordinary implicit differentiation at every fixed nonzero w.

In particular all squared and higher moments of those derivative
bounds are nu-integrable:

    int min(|w|^2,1)nu(dw)<infinity.                                (GSM13)

### 4.2 The bounded-jump kinetic flow

Use an independent additive q0-stable process restricted to
physical marks |y|<1, and a compensated Poisson random measure
on auxiliary w with amplitude F(t,Z_(t-),w). Add X'=V.
The amplitude F and all its phase derivatives are bounded by
GSM12 in L2(nu), and the physical jumps are bounded by one.

Picard iteration in the mean-square maximal norm, using the
global L2 Lipschitz bound of F and the linear kinetic drift,
constructs a unique nonexplosive strong solution for each birth.
The Lipschitz/stability constants are uniform over initial phase on
finite strips; path-moment estimates retain the usual initial moment.
The generator is exactly

    v dot grad_x+(1/2)int_(|y|<1)delta_y^2 q_s(t,z,y)nu(dy).

Indeed the pushforward identity gives the residual c, and
oddness of F supplies zero symmetric-truncation drift. The
compensated L2 integral is used even when small jumps lack
absolute first moment.

For clarity, smooth dependence needed below can also be obtained
directly. The first initial-state derivative J of the flow solves

    dJ=A J dt+int D_z G(t,Z_-,w)J_- dN_tilde,
    A=[[0,Id],[0,0]],   G=(0,F),   J_birth=Id.                      (GSM14)

For every p>=2, the integrals of both |D_z G|^2 and |D_z G|^p
are bounded. The Poisson maximal inequality and Gronwall
therefore give bounded p-moments of sup|J|. At order k the
highest derivative solves the same linear equation with
inhomogeneous terms
D_z^r G[J_(k1),...,J_(kr)], r>=2, sum k_l=k, k_l<k.
GSM12 and the previously obtained higher moments bound these
terms by the same argument. Difference quotients converge in
L2, and then in the moments needed for each derivative, by
Taylor's formula with GSM12 and the maximal inequality.
This proves the recursive derivative formulas rather than
assuming a differentiable inverse stochastic flow.

The small-jump two-parameter semigroup P^sm_(t,s) consequently
maps C_b^k to C_b^k with finite norm C_(k,j,H), by differentiation
of the expectation and the flow moment bounds. Joint local
time/phase continuity follows from the same difference and
increment estimates. No inverse-flow Jacobian is required.

### 4.3 The full large-mark law and classical backward values

The remaining operator is

    B_t f(z)=int_(|w|>=1)[f(x,v+w)-f(z)]q_s(t,z,w)nu(dw).

It is nonnegative as a jump kernel, has bounded total rate,
and is bounded on every C_b^k by the phase derivative bounds
GSM7 and the finite tail mass. Interlacing its actual proposals
with the small-jump strong flow gives one common full q_s law.

For any smooth bounded terminal datum theta(x), construct U by
the time-inhomogeneous Duhamel series

    U_0(t)=P^sm_(t,Theta)theta,
    U_(n+1)(t)=int_t^Theta P^sm_(t,s)B_s U_n(s)ds,
    U=sum U_n.                                                    (GSM15)

Each C_b^k norm has a factorial bound
C_(k,j,H)^(n+1) M_k^n (Theta-t)^n/n!.
Thus all phase derivatives converge uniformly. Local generator
differentiation is legitimate for the small-jump flow: its
velocity increments have finite second moment, the kinetic
drift is linear, and the test derivatives are bounded. One may
localize first and use its mean-square increment bound in the
smooth-test jump formula. This proves

    (T+L_(q_s))U=0,    U(Theta,x,v)=theta(x)                         (GSM16)

pointwise, with locally continuous time derivative.
Only local-in-phase differentiation is used for the unbounded
free-flight term. The finite large-mark Duhamel terms do not
require a first moment of the full tail.

Bounded local martingale verification under the actual full
interlaced law identifies U with E_(q_s;t,z)theta(X_Theta).
For 0<=theta<=1, U stays in [0,1] globally, including all
receivers and true-exit states.

## 5. Predictable controls and the integrated Bellman extension

For controls b_c of size at most lambda/8, zero below delta>0,
the decomposition

    q_s+b_c=(q0+b_c)+c,    q0=lambda/4

has a positive even first term. Below delta it is constant
q0; above delta it has finite activity and may be realized
by a common predictable proposal construction. The c small
part retains the Lipschitz Poisson flow just constructed;
its large physical marks have finite activity. This constructs
the predictable common control class needed in GSM10.

The finite-cutoff nonlinear Duhamel construction of IRB applies
with P^sm in place of its constant small-jump semigroup and the
finite large B above. The exact convex duality, verification,
range, native reward initialization and unchanged-law Dynkin
identity are otherwise identical. They again pay truncated
absolute curvature on the ONE q_s baseline, uniformly in the
control cutoff delta and sign smoothing epsilon.

The uniform fixed-j phase continuity required to remove delta
also survives, but needs a modified coupling. Copy the same
predictable control to two initial states and share the entire
noise with row q0+b_c. Its increments cancel in the difference.
Couple the c small part by the same auxiliary Poisson marks
and the two amplitudes F(t,Z,w), F(t,Z',w). Their L2 Lipschitz
bound and the linear kinetic drift give, before the first
unmatched c large proposal,

    E sup |Z-Z'|^2 <= C_(j,H)|z-z'|^2.                             (GSM17)

The finite large-proposal mismatch intensity is bounded by
C_j|Z-Z'|, since its phase derivatives have finite mark integral.
Its probability is therefore <=C_j|z-z'| by GSM17. Before
mismatch use the fixed reward Lipschitz bound; afterward use
its bounded total mass. Copied penalties cancel identically.
Taking suprema over controls gives the same cutoff-independent
fixed-j phase Lipschitz estimate as IRB16. Structural even-row
maximal p-moments give the same local time modulus.

Thus the monotone Bellman control-cutoff limit and full-mark
Fatou argument of IRB give on this unchanged all-mark baseline

    E_(q_s) int_0^H A_(V_infinity)(t,Z_t)dt <=C D,
    D=C alpha^kappa+o_j(1)+e_theta,                                (GSM18)

together with IRB's pre-reward full jump energy, near-bit and
bounded supermartingale conclusions. No classical transport
derivative of V_infinity is asserted.

In particular the ORIGINAL constant-core cutoff rho and its
Hessian error have disappeared from this interface. The remaining
regularization constants and stochastic-flow bounds can still
depend on j and alpha. This is not a uniform Feller or overlap
estimate.

## 6. Exact gain and remaining mathematical action

GSM permits a genuine smooth, all-mark, common baseline and
classical backward tests while retaining the native error
O(alpha)+o_j(1). It pays the new gray-band exit directly by the
folded clock, including jumps that enter or skip the band.
The approximation is uniform over marks on the good senders,
so there is no uncontrolled infinite-activity commutator.

The uncontrolled issue is now spatial communication for these
smooth stable-like baselines, with constants independent of
their individual phase/mark regularization norms. Positivity
or smoothness at each fixed j does not establish that uniform
statement. The source/birth identities and fixed-law Bellman
budget may be used on this law, but they still do not bound
GAC8/LFB22 or supply a target counterexample.

Next executable test: use the direct small-jump flow representation
and the paid gray stopping event to estimate actual source-born
spatial overlap, retaining every large jump and the full receiving
kernel. A bound that merely contains C_(j,H) from GSM17 is not a
closing result; its coefficient dependence must itself be paid.
