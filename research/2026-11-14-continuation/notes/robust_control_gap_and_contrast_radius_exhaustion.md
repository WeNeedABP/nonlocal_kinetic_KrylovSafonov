# Robust control gaps and the exact radius consumed by a row shift

Date: 2026-11-14 UTC. Author: /root/independent_route.
Status: auxiliary algebra and method boundary, self-reconstructed; independent
review requested. This is neither a new Hölder theorem nor a counterexample.

## Question and exact input

Can NGB's robustness under a fixed ball of original-even controls be iterated
to replace an arbitrary row by a low-contrast or constant row? The existing
small-contrast theorem would then become relevant. The calculation below
shows what this proposed continuation actually provides. It does not renew
the control radius after a shift.

Use the finite-control-annulus construction of
`research/2026-11-13-continuation/notes/natural_bellman_envelope_and_linear_recent_fidelity.md`,
version 2, Git blob `2c07b3240b5265ba83bfe59e03f373e114d57ef8`.
The physical natural baseline remains full, with all receiving marks and its
canonical small drift. For the fixed positive ground g put

\[
 D_gF(v,w)=\frac{g(v+w)(F(v+w)-F(v))+
                    g(v-w)(F(v-w)-F(v))}{g(v)}.
\]

Fix an annulus E={delta<=|w|<=R} and define
\[
 A_EF=\frac12\int_E|D_gF(v,w)|\nu(dw).
\]
An original-even row perturbation b supported on E acts as
\[
 L_b^gF=\frac12\int_E b(w)D_gF(v,w)\nu(dw),
 \qquad |L_b^gF|\le\|b\|_\infty A_EF.                 \tag{RCG1}
\]
All functions below are first treated at the fixed smooth classical stage.
The control amplitude r is chosen so that q+b remains positive whenever
|b|<=r. No assertion is made outside that positivity range.

## Two Bellman envelopes for one fixed reward

For a single bounded reward a(t)theta(t,x), take the upper and lower
value functions over exactly the controls |b|<=r on E. Write
\(\mathcal D_q=\partial_t+v\cdot\nabla_x+L_q^g\).
At the level of the exact nonsmoothed Hamiltonian their equations are
\[
 \mathcal D_qV^+=-a\theta-rA_EV^+,
 \qquad
 \mathcal D_qV^-=-a\theta+rA_EV^- ,
 \qquad V^\pm(H)=0.                                   \tag{RCG2}
\]
The identities can instead be read for any classical pair satisfying
RCG2. For the smooth convex Hamiltonians used in NGB, the same estimates
hold with their explicit uniformly O(epsilon) penalty error; no smoothness
of the absolute-value Hamiltonian is being asserted here.

The common reward cancels. Set Psi=V^+-V^->=0 and
\(K=A_EV^++A_EV^-\). Then
\[
 \mathcal D_q\Psi=-rK,
 \qquad A_E\Psi\le K.                                 \tag{RCG3}
\]
Consequently a new original-even perturbation b, supported on E and
bounded in magnitude by B, obeys the pointwise identity and estimate
\[
 \mathcal D_{q+b}\Psi=-rK+L_b^g\Psi
                       \le -(r-B)K.                   \tag{RCG4}
\]
This uses the true ground-centered increment. Replacing it by an ordinary
centered difference would lose the transformed drift and receiving ratios.

If B<r, Dynkin's formula along the actual q+b law, with the same initial
product source and unchanged final time, gives
\[
 (r-B)\,E^{q+b}\int_S^H K(t,Z_t)\,dt
          \le E\Psi(S,Z_S).                            \tag{RCG5}
\]
The terminal gap is zero. Localization or bounded smooth-Hamiltonian
approximations supply the usual nonnegative limiting passage. Thus a
linear native initial gap yields linear work on every strictly interior
row of the ORIGINAL control ball. The factor (r-B)^{-1} is explicit.

## Why a sequence of small row shifts does not enlarge that conclusion

Let b_1,...,b_m be finite-annulus even shifts and
\(b^{(m)}=\sum_{k=1}^m b_k\). Applied to the same gap, RCG4 gives
\[
 \mathcal D_{q+b^{(m)}}\Psi
       \le-[r-\|b^{(m)}\|_\infty]K.                  \tag{RCG6}
\]
The available remaining radius at an intermediate center is at most
r-||b^{(m)}||_infinity. Bounding by the sum of norms is a sufficient
but weaker version. Splitting a large displacement into many small
pieces does not change the final estimate.

This is not an impossibility theorem for coefficient continuation.
It identifies the earliest missing implication in this particular proof:
one would need a NEW robust envelope about the shifted center, with a
fresh structural radius and a linear near-bit initial gap. The old gap
and RCG5 do not supply that premise for controls outside the original
ball. In particular, the original folded selector inequality cannot be
reapplied to the shifted row merely because the previous step had small
work.

Likewise, a short-time Kato bound for K under the original q law alone
does not justify restarting the argument. A Duhamel transfer to another
row differentiates its conditional future-work potential; that new
ground-centered curvature is a separate quantity. No bound for it is
proved here. The global identity for Psi remains exactly RCG3 and has
the same consumed radius.

## Scope and next test

The algebra holds for any fixed future reward, including the actual NLA
fixed-gap spatial reward. It preserves the full physical law, original-even
control convention, and source distribution. It establishes only the
interior-ball comparison RCG5. The sharp target remains unresolved.

A substantive reopening would prove fresh-radius robustness after a
shift, using the fixed future spatial reward and kinetic source structure,
or construct a comparison of the conditional work potentials with constants
that permit a finite chain. Merely renaming successive copies of the same
Bellman envelope, invoking old-law Kato control, or applying finite-rate
absolute continuity with an unrecorded inner-cutoff cost does not do so.
