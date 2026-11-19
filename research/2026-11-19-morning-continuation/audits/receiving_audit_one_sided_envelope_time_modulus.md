# Independent audit of the one-sided envelope time modulus

Date: 2026-11-19 UTC. Auditor: /root/receiving.
Candidate: **OTM32**, version 1,
../notes/root_constant_row_one_sided_time_modulus.md,
exact Git blob **d344d0ff20abe2b745d6ee49c3345c8176064325**.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope.**

The complete candidate was read. The reviewer reconstructed the
actual-law source, conditioning, exponent, and recovery-time alignment
from the complete LRS32 source
83d0d9c242c1f88cb2d42d2ff8632b2f689086c8 and the exact compatible
square-root metric inequality. This is a mathematical review, not
formal verification or an original-solution time-regularity theorem.

## 1. The linear bound has the correct entrance coefficient

The rough LRS15 estimate first supplies a finite uniform bound
\(B_*\) on the stopped height-plus-residue quantity throughout one
fixed short interval, for entrances \(u_0\le H\). Substituting that
bound into the ORIGINAL sublinear integral inequality gives
\[
 \mathcal S(s)\le u_0+
   [A+\overline K B_*^{1-\sigma/2}]s.
\]
The coefficient of the actual entrance is one, as required for a
vanishing increment estimate. Using LRS15's rough factor two as
the final step would have left an unwanted \(u_0\) term; OTM
explicitly avoids that mistake.

The stopped endpoint includes the literal exit receiver and is
nonnegative. No second moment of the full stable noise is used.
The constants depend on the fixed compatible metric and source-safe
compact geometry, as the candidate states.

## 2. The small-noise event does not change the source law

The full additive stable process has the stated maximal estimate
\(P(E_{h,r}^c)\le C_0hr^{-\sigma}\). The interior compact buffer,
bounded initial velocities, and the position error at most \(hr\)
make \(E_{h,r}\) a subset of survival to \(h\), when \(h,r\) are
small enough using fixed compact data.

At its endpoint,
\[
 \sqrt{Q_{t+h}\!\left(\int_0^h L_sds,L_h\right)}
 \le
 \left[\frac{(h+|t+h-T_*|)^2}{2\delta}+b\right]^{1/2}r.
\]
This is uniformly \(C_Qr\) on the bounded time strip. The exact
square-root Lipschitz bound therefore gives the pointwise
comparison with the deterministic ballistic endpoint.

Taking its conditional \(L^2\) norm yields
\[
 \sqrt{U(t+h,\bar z)}
 \le
 \left[\frac{E(1_EU(t+h,Z_h))}{P(E)}\right]^{1/2}+C_Qr.
\]
Only after proving the full stopped source inequality is its
nonnegative endpoint restricted to \(E\). Thus the source numerator
is at most \(u_0+C_*h\). The conditioned process is not assigned
the additive generator or the unconditioned source estimate.
The division by \(P(E)\) is displayed and paid.

## 3. Squaring and the all-order exponent

When \(C_0hr^{-\sigma}\le1/2\),
\[
 \frac{u_0+C_*h}{P(E)}
       \le u_0+C_H(h+hr^{-\sigma}).
\]
The square-root cross term is at most \(C_Hr\), because the
bounded-entrance source bound controls the conditional second
moment uniformly. The \(r^2\) term is absorbed by \(r\) for
\(r\le1\). This proves the complete error
\[
                 C_H(h+hr^{-\sigma}+r).
\]
The choice \(r=h^{1/(1+\sigma)}\) makes the last two terms of
the same order and also pays \(h\). All event and compact
conditions then hold after a fixed decrease of \(h_H\).
This works for every \(0<\sigma<2\); no hidden first moment
or order restriction was found.

To return from \((x+hc,c)\) to \((x,c)\), the same-time metric
cost is exactly \(h|c|/\sqrt{2\delta}\). The already established
future-height bound makes squaring cost only \(O_H(h)\).
This proves the claimed same-point upper modulus.

## 4. Asynchronous recoveries can be aligned in the stated order

For an original bounded-height recovery point, the zero-penalty
competitor bounds its envelope by the same original height.
The source modulus moves each of two such envelope points to
the later of their two actual times. The elapsed differences
tend to zero. The same-time square-root metric estimate then
aligns their two nearby phase centers, with an additional
vanishing error.

The metric must be fixed BEFORE these limits. It may be chosen
using the two finite recovery-height bounds, since the time
modulus need only be finite for that fixed metric. Choosing
its focus at the common limiting time is legitimate: the
remaining \(t_n-T_*\) contact displacement tends to zero.
The two true contacts at the common aligned center therefore
have the asserted bounded heights and the desired small
kinetic distance after the metric is fixed sharply enough.

Combining this with the original native sharp-barrier inequality
is valid in its stated common-subsequence and classical-then-native
order. It is not legitimate to take two unrelated liminf
subsequences and assume they admit simultaneous recoveries;
OTM expressly retains that requirement.

## 5. Scope retained

The result is a one-sided upper time modulus of the compatible
envelope, at bounded entrance height and fixed metric. It does
not give a lower time modulus, regularity of the contact map,
absolute continuity of its image, or a modulus for the original
solution.

It also does not establish epi convergence or propagation of
the finite domain. Its last section correctly leaves those
off-contact PDE obligations open. No source revision is needed
for the claimed auxiliary conclusion.
