# Every coadapted alignment during a transverse passage pays the kinetic scale

Date: 2026-10-28. Author: /root/coupling.
Status: complete auxiliary argument; independent audit requested.
This strengthens CRP2 from a finite receiver jump to arbitrary sequences of
admissible jumps during the same transverse passage. It does not exclude
renewal after leaving the tube, a noncoadapted endpoint coupling, or a
successful coupling accumulating at the full kinetic diagonal.

## TMA1. Exact actual-law statement in every dimension

Let (X^i,V^i), i=0,1, be adapted to one filtration. Each velocity is cadlag,
has no continuous martingale part, zero symmetric-truncation drift, and
actual predictable even jump density bounded above by

    Lambda |w|^(-d-sigma),       0<sigma<2.

The processes may have arbitrary dependence, simultaneous jumps, history-
dependent coefficients and predictable coupling controls. Both displayed
marginal characteristics must hold in the COMMON filtration. Let X'=V
for each coordinate and put Y=X^0-X^1, W=V^0-V^1.

At a finite stopping time eta suppose |Y_eta|<=r and |W_eta|>=delta>0,
where r,delta are fixed positive numbers. Define the spatial tube exit

    tau_r=inf{t>=eta: |Y_t|>r},

with the infimum of an empty set equal to infinity. For any fixed terminal
time T, the conditional probability of velocity alignment before this exit
satisfies

    P(exists t in [eta,tau_r] intersect [eta,T]
          with |W_t|<=delta/2 | F_eta)
                  <= min(1,C_(d,sigma) Lambda r delta^(-1-sigma)).   (TMA1.1)

The statement concerns velocity alignment, a necessary condition for full
phase meeting. It includes alignment by infinitely many small jumps. It
does not require a finite coupling rate or an independent residual noise.

## TMA2. Conditional maximal estimate from the actual marginals

For either marginal, every a,h>0 and every finite stopping time eta,

    P(sup_(eta<=u<=eta+h) |V^i_u-V^i_eta|>=a | F_eta)
                      <= min(1,C Lambda h a^(-sigma)).               (TMA2.1)

To prove this, split marks at a/2. The conditional expected number of
larger jumps is at most C Lambda h a^(-sigma), by optional compensation.
The remaining compensated martingale has conditional quadratic variation
at most C Lambda h a^(2-sigma). Its conditional L2 maximal inequality
therefore gives the same upper bound for a fluctuation of size a.
Increment evenness removes the finite annular truncation corrections.
Stopping/localization proves the estimate without initial velocity moments.
The full process differs from the small-jump martingale only if a larger
jump occurs; this proves (TMA2.1). The argument is unchanged after a common
stopping time because it uses actual conditional characteristics.

## TMA3. Proof of the transverse estimate

Write e=W_eta/|W_eta|, which is F_eta-measurable. Set h=5r/delta and let

    E={sup_(eta<=u<=eta+h)|V^i_u-V^i_eta|<delta/8 for i=0,1}.

On E, for every u in that interval,

    e.W_u >= |W_eta|-delta/4 >=3delta/4,
    |W_u|>=3delta/4.

Consequently e.Y increases at speed at least 3delta/4 almost everywhere.
Its initial value is at least -r, so by time eta+3r/delta it exceeds r.
Continuity of Y implies tau_r<=eta+3r/delta<eta+h. At every time before
and at that exit the relative velocity remains larger than delta/2.
Thus the alignment event in (TMA1.1) is contained in E^c. A union bound
and (TMA2.1), with a=delta/8 and h=5r/delta, give (TMA1.1).

Using strict inequalities in E avoids endpoint conventions at a jump.
The bound also applies when the tube is closed by a terminal time or a
further stopping time. If the law is only specified through T, extend it
after T by an independent constant-coefficient stable law for this proof;
alternatively use the corresponding capped maximal estimates.

## TMA4. The scale and order cannot be improved for velocity alignment

Already for two identical constant stable kernels, the order in (TMA1.1)
is attained by an admissible coadapted coupling. Fix a unit vector e,
start at Y_0=-r e and W_0=delta e, and use the symmetric two-channel
coupling of the common floor with shift D=delta e. Its two channels send
W to zero and 2delta e at equal rates

    q=c_(d,sigma) lambda delta^(-sigma)>0.

The rest of the common kernel is synchronous. This is the finite reset/
doubling construction of RFC1--3 (or KP6); its exact marginal compensation
cancels between the two channels. Until the first nonsynchronous event,
W=delta e and Y=(-r+delta t)e, so the spatial exit time would be 2r/delta.
The event that the first channel event occurs before r/delta and is the
reset channel has probability

    (1/2)(1-exp(-2q r/delta)).                            (TMA4.1)

It occurs strictly inside the tube and aligns velocities. For
r delta^(-1-sigma)<=1 this is bounded below by
c_(d,sigma,lambda) r delta^(-1-sigma). After that event the two velocities
can remain synchronous because their constant kernels are identical.
Their positions are generally unequal: this is sharpness for velocity
alignment, not full phase coalescence.

## TMA5. Consequence and exact remaining coupling obligation

For any family of coadapted strategies with the stated fixed structural
upper bound, a positive conditional probability of alignment during one
passage requires the kinetic ratio r/delta^(1+sigma) to stay away from
zero. Thus a multistep or infinite-small-jump control does not repair the
fixed-phase-clearance transverse receiver mechanism in CRP2. It must first
bring the pair to the natural kinetic diagonal, permit an exit and a new
approach, or abandon common-filtration marginal characteristics.

This does not settle the renewal question in BC25. A sequence of approaches
with |W| comparable to |Y|^(1/(1+sigma)) is entirely outside the vanishing
regime above. Nor does this estimate control noncoadapted endpoint couplings
from SK1. The unrestricted Holder target remains unresolved.

Sources inspected: rank_core_receiver_closure_probe.md, CRP2;
backward_coupling_20261025.md, blob 840b572929c87ef555f8b95d9aaf27295b726206;
refined_symmetric_floor_coupling_20261026.md, blob
24904d8a6770c9ced41b4425b36d7136c38d8844; coupling_probe.md, KP6/KP15,
blob db4951cee5f2ffa7472a29b1d9e44834702d4ba1. The conditional maximal
and geometric arguments above are reconstructed directly, with no external
theorem beyond the elementary martingale maximal and compensation identities.
