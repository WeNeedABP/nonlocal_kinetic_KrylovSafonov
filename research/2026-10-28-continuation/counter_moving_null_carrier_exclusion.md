# Rough moving frames and smooth moving null carriers are avoided

Date: 2026-10-28. Author: /root/counter_new.
Status: complete auxiliary derivation; independent audit requested.
This strengthens the AC moving-frame consequence of MFC and isolates a
partial-carrier obstruction. It does not exclude arbitrary Borel spatial
labels. The actual-law hypotheses are those of FCR1/MGE1: a conservative
kinetic semimartingale with X'=V, cadlag V, no continuous velocity
martingale, zero symmetric-truncation drift, and predictable even stable
jump multiplier between positive lambda and Lambda, of order sigma in (0,2).
No strict contrast, density, Markov property, or moment is required.

## MNC1. An elementary null-preimage lemma

Let f be a real function on a bounded interval, differentiable at almost
every point, with finite derivative there. If N is a Lebesgue-null Borel
set, then

    Leb{t:f(t) in N, f'(t) exists and f'(t)!=0}=0.       (MNC1.1)

This does not require f to be absolutely continuous or even BV. Indeed,
on the set where |f'|>=1/n, differentiability implies that for some k,

    |f(s)-f(t)| >= |s-t|/(2n),  0<|s-t|<1/k.

Partition those points according to n,k and then into intervals of
length less than 1/k. On each resulting set, the inverse of f restricted
to its image is 2n-Lipschitz. Its image is contained in N. A Lipschitz
map of a subset of a null set is null (extend it to the real line, or
cover its domain by intervals). Countable union proves (MNC1.1).
The statement can equivalently be applied to any measurable subset of
the points where f is differentiable with nonzero derivative.

## MNC2. Terminal exclusion of a Lipschitz velocity graph

In any dimension d, fix a unit vector e and write P_e for orthogonal
projection onto e-perp. Fix a deterministic t>0. Let D be a Borel subset
of R^d times e-perp and b:D->R be Lipschitz, with finite constant L.
Then

    P((X_t,P_e V_t) in D, e.V_t=b(X_t,P_e V_t))=0.       (MNC2.1)

The same holds for countably many such pieces, with different directions,
domains and constants. In particular a C1 phase hypersurface H(x,v)=0
is avoided at all of its points where grad_v H is nonzero.

First extend b from its domain to a finite L-Lipschitz function on the
whole base space by the infimum formula

    b_tilde(z)=inf_(y in D)[b(y)+L|z-y|].

For a nonempty domain this is finite: fixing y_0 in D gives both an
upper bound and, by Lipschitz continuity, the lower bound
b(y_0)-L|z-y_0|. The empty case is trivial. Thus it suffices to consider
a globally Lipschitz b, and no domain regularity is being assumed.

Put s=t-delta, A=delta^(1/sigma), x_0=X_s+delta V_s, and

    q=e.V_s-b(x_0,P_e V_s),   epsilon_q=sign(q),

using epsilon_q=1 when q=0. For any fixed eta>0 sufficiently small,
the selected-original-jump construction gives a conditional event of
probability at least p_eta>0 on which

    V_t-V_s=epsilon_q A e+R_v,     |R_v|<=eta A,
    |X_t-x_0|<=(1+eta)delta A.                           (MNC2.2)

For clarity, select an even finite channel in the two balls of radius
eta A/2 around +/- A e, below the actual stable intensity. Suppress
only residual jumps larger than epsilon A, by the mean-one likelihood
used in FCR2, bounded above by exp(C Lambda epsilon^(-sigma)). Under
this changed law the probability of exactly one selected jump in the
desired ball and no other selected jump is a fixed q_eta>0, because
delta A^(-sigma)=1. The retained small residual is a martingale with
expected bracket at most C Lambda epsilon^(2-sigma) A^2. Conditional
Doob, with threshold eta A/2, bounds its bad probability by
C Lambda eta^(-2) epsilon^(2-sigma). Choose epsilon so this is at most
q_eta/2, and use a union bound. Transferring the resulting probability
through the bounded likelihood gives p_eta>0, independent of delta and
the actual predictable coefficient. Time integration of the same
velocity estimate proves the position estimate. Both channels are even,
so no annular drift has been inserted. No independence between the
selected event and residual martingale is asserted or needed.

On this event, the Lipschitz property gives

    epsilon_q[e.V_t-b(X_t,P_e V_t)]
       >= |q|+A-eta A-L[eta A+(1+eta)delta A].           (MNC2.3)

Choose eta<1/[8(1+L)] and then delta<1/[8(1+L)]. The right side is
strictly positive, indeed at least A/2. Thus the exact terminal graph
event E has

    P(E|F_(t-delta))<=1-p_eta.

The actual compensator has no deterministic-time atom, so V_t has no
jump at t and E is F_(t-)-measurable. Upward conditional convergence as
delta decreases to zero yields 1_E<=1-p_eta, proving (MNC2.1).

For the C1 hypersurface statement, at each point where one velocity
partial derivative is nonzero the implicit function theorem writes that
velocity component as a C1 function of the other phase coordinates.
Restrict to countably many relatively compact local charts, on each of
which it is Lipschitz. Apply (MNC2.1) to each chart. This is a partial
carrier assertion; the entire law need not lie on the hypersurface.

## MNC3. Smooth scalar moving null layers in every dimension

Let U be an open subset of (0,T) times R^d, let phi be C2 on U, and let
N be a fixed Lebesgue-null Borel subset of R. Then almost surely

    integral_0^T 1_{(t,X_t) in U, grad_x phi(t,X_t)!=0,
                    phi(t,X_t) in N} dt =0.             (MNC3.1)

To prove this, freeze a deterministic t and set

    H_t(x,v)=partial_t phi(t,x)+v.grad_x phi(t,x).

This is C1 in phase space. Its velocity gradient is grad_x phi. MNC2
therefore gives

    P((t,X_t) in U, H_t(X_t,V_t)=0,
                    grad_x phi(t,X_t)!=0)=0.

Apply Fubini. On every path, the set of times with (t,X_t) in U is
open and hence is a countable union of intervals. On each relatively
compact subinterval the composition Y_t=phi(t,X_t) is absolutely
continuous and its derivative is H_t(X_t,V_t) for almost every t.
MNC1 now proves (MNC3.1), first locally and then by a countable cover.

In d=1, any C2 time-space coordinate change with partial_x phi nonzero
therefore cannot transport a fixed null carrier into a carrier of
positive spatial occupation. Countably many such moving carriers are
also excluded. The conclusion applies to arbitrary partial mass and
requires no transformed martingale, zero transformed drift, or whole-tag
focus premise. For d>1 the conclusion concerns scalar null layers;
it does not assert absolute continuity of the full spatial occupation.

## MNC4. Deterministic rough translations: BV is more than necessary

In d=1, let c:(0,T)->R be a deterministic Borel function differentiable
with finite derivative for Lebesgue-almost every t. For every fixed
Lebesgue-null Borel N,

    integral_0^T 1_{X_t-c(t) in N}dt=0 almost surely.      (MNC4.1)

This includes every deterministic BV frame, including one with a
nonzero singular continuous part or jumps. No chain rule for a singular
BV measure is needed. FCR2's actual-law escape proof gives P(V_t=a)=0
for every deterministic a and t>0. Since c'(t) is a deterministic
measurable finite value almost everywhere, Fubini gives V_t!=c'(t)
for almost every physical time, almost surely. The function X-c is
differentiable almost everywhere with derivative V-c'. Apply MNC1.

The proof extends to a jointly measurable frame c(t,omega), each of
whose evaluations is F_s-measurable at one deterministic starting time s,
on the interval (s,T), provided it is almost surely differentiable
almost everywhere with finite derivative. Difference quotients, with a
finite default where their limit fails, give the needed jointly measurable
F_s-measurable derivative version.
Use the same conditional one-jump escape proof for each F_s-measurable
target c'(t), with t>s, before applying Fubini. This is an extension of
MFC's past-known absolutely continuous frame, not conditioning on future
accepted noise. It does not cover a frame chosen progressively from the
same future path: c=X is an immediate obstruction to such a claim.

## MNC5. Exact implication for the focus route

NFG2 shows that partial smooth velocity focus and stopped martingality
can have positive occupation. MNC3 shows that such focusing still cannot
place that positive occupation on a fixed null carrier transported by a
smooth nondegenerate spatial coordinate. MNC4 additionally rules out
singular BV resets of a deterministic translating null carrier, without
requiring the projected process to be driftless.

The unresolved alternatives remain genuine: a Borel spatial label need
not have null tagged support, and a singular carrier may vary in time
without any countable smooth-null-layer or differentiable-translation
description. Neither MNC2 nor MNC3 supplies such a geometric cover.
These are auxiliary exclusions, not a proof of the all-time label
rigidity theorem or of the authoritative Holder estimate.

Dependencies inspected: FCR2 in counter_bv_focal_rigidity.md (full actual
escape construction); MFC in source_moving_frame_coarea.md for the prior
AC-frame result; MGE source b8b87770c5d1ccde1ad1ff92bb16cfe136e196d6
at commit 334618b78943dc99502a3a640645c4ce9b95ac32, for comparison with
one-sided full velocity graphs. The new elementary proofs are above.
