# Same-prior variance-power fidelity and native faces

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: VFB.
Status: **exact observation-stable fidelity bridge; no derivative bound**.

## 1. Conditional L2 projection, including finite mass

Let mu be a finite measure of mass m, carrying `0<=F<=1`, a binary I,
and one common observation O. Conditional expectations are taken under
the normalized measure if m>0; the final integrals are unnormalized.
Put
\[
V_F=\operatorname{Var}(F\mid O),\qquad
V_I=\operatorname{Var}(I\mid O),\qquad
D_2=\int(F-I)^2d\mu.
\tag{VFB1}
\]
The two ordinary means are separate: `u_F=E[F|O]`, `u_I=E[I|O]`.
In each conditional Hilbert space, orthogonal projection onto constants
is a contraction. The reverse triangle inequality gives
\[
|\sqrt{V_F}-\sqrt{V_I}|
\le\sqrt{\operatorname{Var}(F-I\mid O)}
\le\sqrt{E[(F-I)^2\mid O]}.
\tag{VFB2}
\]
Fix `0<p<=1/2`. The map `x -> x^(2p)` is Holder with exponent 2p and
constant one on nonnegative numbers. Hence
\[
|V_F^p-V_I^p|\le E[(F-I)^2\mid O]^p.
\]
Integrate and apply Jensen under the normalized measure to obtain
\[
\boxed{\quad
\left|\int V_F^p d\mu-\int V_I^p d\mu\right|
\le m^{1-p}D_2^p.
\quad}
\tag{VFB3}
\]
At m=0 both sides are zero. For a first-event cohort m<=1, the bound
is at most D_2^p. It is uniform over the common observation channel,
including correlated kinetic/Student channels. No law, source prior,
posterior representative, or receiving trace is changed.

## 2. An optional native maximal-fidelity input

Here is a sufficient input that applies to a bounded stopped native
label when its actual semimartingale budget is available. Suppose on
the original tagged path law
\[
F_t=F_0+M_t+B_t,\quad 0\le F_t\le1,
\quad M\text{ is a square-integrable martingale},
\]
\[
\delta=E|F_0-I|+E\operatorname{TV}(B;[0,T])<\infty,
\tag{VFB4}
\]
where I is measurable initially. The process
`Y_t=|F_t-I|=I+(1-2I)F_t` is nonnegative and bounded by one.
At the bounded first-passage stopping time for `Y>=a`, optional
sampling and the drift variation bound give
\[
a\,P(\sup_{t\le T}Y_t\ge a)\le\delta,
\qquad 0<a\le1.
\]
A standard increasing finite-time-grid passage gives the same inequality
if a first-passage convention is needed; cadlag paths recover the full
supremum. Integrating the tail yields
\[
\boxed{\quad E\sup_{t\le T}|F_t-I|^2
\le\int_0^1 2a\min(1,\delta/a)da\le2\delta.\quad}
\tag{VFB5}
\]
CPB11 supplies the relevant stopped bounded label, martingale bracket,
and drift-variation inputs in its stated classical-prelimit setting.
No derivative of its ancient limit is needed here.

Select the genuine FIRST source event E, retain its actual birth time S,
and continue the same original path. For every allowed deterministic age c,
\[
E[1_E(F_{S+c}-I)^2]\le2\delta.
\tag{VFB6}
\]
This is the unnormalized cohort fidelity. It has no event-count factor.
A stopped F need not be a function of the un-stopped current phase after
exit: VFB1--3 apply to its actual joint random value nevertheless. A live
classical derivative formula still needs its own pre-exit/true-exit
bookkeeping; VFB6 does not remove that issue.

## 3. Consequence for the already established DCA/NDC faces

Keep the SAME DCA/NDC cohort, observation, observed birth coordinate,
and native age interval `L in [L_0,2L_0]`. Suppose its joint label F has
uniform squared fidelity `D_2<=D_F` along those cohorts, for example
by VFB6 under the stated native input. Define the UNREGULARIZED
variance-power entropy
\[
H_F(c,\tau)=\int \operatorname{Var}(F\mid s,O)^p,
\qquad H_I(c,\tau)=\int[u_I(1-u_I)]^p.
\]
All integrals use the actual finite cohort. VFB3 gives
`|H_F-H_I|<=D_F^p` uniformly in the observation parameters.

Because the cohort mass is at most one,
\[
\operatorname{Risk}(P)\le H_I(P)
\le\operatorname{Risk}(P)^p.
\tag{VFB7}
\]
The first inequality uses `0<=u_I(1-u_I)<=1`; the second is Jensen with
the retained finite-mass factor. DCA/NDC's own binary fine and coarse
faces therefore imply
\[
\limsup_{\tau\downarrow0}H_F(L-\tau,\tau)
\le f_L^p+D_F^p,
\]
\[
\liminf_{\tau\uparrow L}H_F(L-\tau,\tau)
\ge c_0-D_F^p.
\tag{VFB8}
\]
In particular the averaged fine upper bound is
\[
\int_{L_0}^{2L_0}\limsup_{\tau\downarrow0}H_F(L-\tau,\tau)dL
\le L_0^{1-p}(4L_0D+D/f_H)^p+L_0D_F^p.
\tag{VFB9}
\]
This is a face transfer on the same prior and observation, not an identity
of live and immutable posteriors. It uses the actual fixed vertical-noise
face already paid by DCA, rather than assuming that noise vanishes.
The power p is fixed before the native small-error limit. No uniform
claim as p tends to zero is made.

VFB does not bound the derivative of the fidelity difference, nor the
signed live correction in VPC13. The favorable bracket and both mixed
commutators there remain necessary. Native-small amplitude is not a
small positive error measure. This note supplies the faces for that
possible live-label route, with its remaining current obligation intact.

Exact sources: VPC `47870297bb9c6b4cdad701c096a51fc21c54a9dc`;
CPB `9c264371414cff9e6206dfe9c9abb6c36147c00d`;
DCA `e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646`;
NDC `8051538753ced208baf029f70db0987ca50bc181`.
