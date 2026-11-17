# Root audit of the high-velocity generator asymptotic

Date: 2026-11-17 UTC. Auditor: /root.
Verdict: **NO_GAP_FOUND for OEX2--3 only.**
Target: OEX26 v1,
`notes/challenge_ordinary_high_velocity_excursion_next_test.md`,
blob `be5996751ee88707cf1c429bb34c746be1411a80`.

I read the complete note and reconstructed its full-tail estimates.
The generator statement is for the fixed original row q=1 and
g=c_g<V>^(-d-sigma). The conservative path interpretation and
ordinary affine-pressure extension are explicitly unproved in
this version and are not included in this verdict.

## Potential limit

For a fixed compact scaled sender set K away from zero, and
eta<dist(K,0)/4, the core receiving factor
|Dv-u|^(-d-sigma)/g(Dv) tends to 1/c_g for each fixed u,
uniformly in v in K. It has a uniform bound on |u|<=eta D.
The integrable dominating function is therefore a constant times g(u).
First approximate g by a fixed compact receiving region and then
use its tail integrability; this makes the stated uniform convergence
precise. The outgoing subtraction over this receiving core is
O(D^(-sigma)).

For the rest, choose the local symmetric mark ball sufficiently
small that its entire receiving segment remains outside |u|<=eta D.
The Hessian bound divided by g(Dv) is O(D^(-2)); integrating
|w|^2 against the stable measure up to order D gives O(D^(-sigma)).
On remaining marks, |w| is bounded below by c_K D and the receiving
ground ratio is bounded by a K,eta-dependent constant. The full
stable tail then gives the same error. This accounts for every
receiving region and both PV subtraction terms.

Thus L_1g(Dv)/g(Dv) tends uniformly to
kappa_infty=(int g)/c_g, with the note's exact stable normalization.

## Tests supported away from zero

For f in C_c^2 away from zero, G_D(z)=D^(d+sigma)g(Dz)f(z)
has a common compact annular support and uniformly bounded C^2 norm.
The full stable generator of G_D is uniformly bounded: the local
part uses its Hessian and the far part its supremum.
Exact stable scaling therefore gives
L_1(g f_D)(Dv)/g(Dv)=O_K(D^(-sigma)).
Subtracting f(v)L_1g(Dv)/g(Dv) proves OEX3.

No conclusion for tests with f(0) nonzero, conservative path
tightness, or a fixed-gap harmonic limit follows merely from
this away-from-zero test class. The note explicitly retains all
those further obligations.

## Continuation scope

The formal large-receiver density scaling is consistent with the
displayed kernel powers: 2(d+sigma)-d=d+2sigma. It remains only
a pointwise receiving-kernel calculation in this note, without
an asserted integrated entrance law.

A proof of a conservative high-velocity excursion limit would be
a useful next step. An ordinary pressure/risk/damping comparison
would STILL require the actual entrance submeasure, nonaffine
future reward and conditional coefficient analysis. The source
independence used by AFP cannot be transferred to the ordinary law.
No target counterexample or native communication result is implied.
