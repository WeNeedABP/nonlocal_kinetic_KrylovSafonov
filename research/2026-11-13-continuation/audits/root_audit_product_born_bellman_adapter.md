# Root audit: genuine product-born adapter for the Bellman reset experiment

Date: 2026-11-13 UTC. Auditor: /root.
Candidate: PBA v1, `notes/product_born_bellman_and_uncapped_reset_adapter.md`,
blob `6ed9e7cb2d2a43adc05cb9915f2e22f5b4267abf`.
Verdict: **NO_GAP_FOUND within the stated native/GSM premises.**
This audit establishes an adapter to auxiliary estimates, not spatial communication.

## Dependencies inspected

Read PBA in full against FRT v1 and its audit, including the literal-birth
addendum, BPF v1 and root audit, GSM v2 and root audit, and FCD with its
root audit. UBR v1 was separately audited in
`audits/root_audit_uncapped_broad_reset_bellman_work.md`,
blob `8077c5b73d46bb2a0d9459d2914cac5e0b10b8d5`.
The same global Bellman values and one fixed full baseline law are retained.

## Predictable gate, actual receiver and birth fibers

The gate restricts the sender at the predictable pre-jump state. For a
stopping time tau, 1_[0,tau] is left-continuous and adapted, hence
predictable. In particular its value at the exit-causing jump is one.
The full product receiver r(y)dy therefore remains independent of
birth time, position and color. Conditioning on a postjump compact
receiver or on future survival would invalidate this argument; neither
operation is used.

Campbell's formula gives exactly zeta_i(ds,dx)r(y)dy. The sender's spatial
support is compact because position is continuous at velocity jumps.
The upper stable row and fixed native initial tightness give uniform
maximal tightness on the short birth interval. With the retained
small true-exit probability, a single event G has small complement.
For each color P(I=i,G)>=p_*/2. This is one event valid for all times,
so it proves the lower bound on both color time densities at the SAME
almost-every birth time, not merely a positive aggregate mass.

Normalizing by total birth mass is legitimate and structural. Keeping
S as an observed coordinate preserves nontrivial colors in its fibers.
The note correctly avoids claiming both colors in every exact (S,x)
fiber. The initial source positions may be mutually singular.

## Actual descendant law and counted work

Strong Markov continuation at each selected product event is the same
baseline from the full receiving state. The pre-jump gate does not
condition the future. Multiple births are counted, and later physical
jumps are all retained.

The even channel acceleration used to pay final N_H is strictly inside
the same IRB control margin. Its omitted small-mark mass is O(delta^d)
because its physical receiving density is locally bounded. FRT's
same-law curvature and reward estimates therefore pay both
E N_H integral J_n and E N_H|Y-I|. Counting product births is bounded
by this full final channel count. All reward follows T0, so the parent
reward and the future reward of every selected birth coincide.
These observations prove PBA11 without a new occupation or trace premise.

## Literal initial fidelity and global moments

The global backward identity V_n(s,z)=E_(s,z)(Y_s+integral J_n)
holds from every receiving state. For color zero its right side is a
sum of nonnegative errors. For color one,
1-V_n=E(1-Y_s)-E integral J_n<=E(1-Y_s), with nonnegativity supplied
by V_n<=1. This proves the asserted initial source fidelity. It
does not require a source-time evaluation of an integrated curvature
estimate.

The conditional future J, curvature and old energy potentials are
properties of the same field and generator from every state, so they
hold uniformly at the random birth. For Y^V=V_n-AI, the square identity
with terminal value zero gives
E integral G_q V_n=-E|Y_S^V|^2-2E integral Y^V[-J_n+a(I-theta)].
Its upper bound is C d_n by the already paid drift terms and |Y^V|<=1.
Together with the initial L2 error, Doob's inequality then yields the
supremum estimate. The ordered-integral and optional-level moment
arguments apply to this whole probability mixture with unchanged
conditional-potential constants. No fiberwise small native-error
bound is assumed.

## Exits and subsequent ground-state/reset construction

A selected birth at the true exit jump remains in the source. Defining
a postbirth exit immediately at that receiving time makes its exit
event agree with the original parent's event, since the gate guarantees
no earlier exit. Counting and the exact channel likelihood prove PBA17
provided the indicated strict-interior changed-law exit bound from GSM
is used. The note explicitly retains that premise and offers no transfer
from the original law without its likelihood cost.

For r0=r the FCD initial normalizer is independent of (S,X_S,I).
Consequently the full birth-time/position/color distribution is unchanged
by the velocity tilt, and its positive color time fibers survive.
Conditional on S=s the designated count is Poisson over [s,H].
The aggregate is a mixed-Poisson count. The uniform horizon H bounds all
moment and entropy estimates, so the UBR optimization works directly on
the mixture.

The seeded weight must start at S; its displayed conditional variance is
then correct. Source selection is fixed before taking the Bellman mark
limit, and each R-law is fixed during that limit.

## Brownian-limit statement and limitation

FCD's generator, bracket and moment bounds are uniform over the short
birth-time interval. Including S in the initial sigma field identifies
the limiting process after S as Brownian with the stipulated covariance.
The elapsed time on [T1,T2] has a positive lower bound. Compact source
positions and positive almost-every color time densities give a common
positive limiting density on a fixed spatial ball. These facts survive
weak limits of varying compact birth measures, including their time
density bounds.

This remains a statement about weak limits. It does not pass the varying
decoder, furnish actual spatial uniform integrability, prove a singular
normal trace, or pay the remaining signed current. PBA closes UBR's
product-start premise with an actual native source and preserves the
same Bellman field; the main mathematical bottleneck is unchanged.
