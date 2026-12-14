# Independent audit of actual amplified contact localization

Date: 23 November 2026 UTC. Auditor: `/root/proof_frontier`.
Identifier: **audit WCL37**.

Audited source: `../notes/potential_actual_euler_weighted_contact_localization.md`,
exact Git blob **7fb887873f73648b7a30b2a1c636c608c44a1c39**.
The full source was read. I also read the complete NPR37 source,
`f4f9911ab892b00430116eb2e4d469c0ef4f462a`, and the separate NPP37 source,
`2bc596e5b06553e3ab1baf0f64a43b0b44d136dd`, to distinguish their conclusions.
The inherited PBO and stable-moment statements are used with the scopes
and exact source/audit references recorded in WCL; this audit does not
claim to reprove PBO. I previously independently audited the exact BRH
disintegration. No source bytes were edited for this audit.

## Verdict

**NO GAP FOUND** in the stated fixed-stage, positive-time, actual-law
weighted contact localization. This is an audit of C1--C13 and their
declared quantitative scope, not of a complete current estimate.

## Checks reconstructed independently

1. For `psi=b+Q_Sigma`, completing the quadratic gives
   `I(y)=Q_Sigma(y)-psi*(Sigma^(-1)y)`. Its dual supremum is exactly
   `V=psi**-Q_Sigma`. At an active source, `0<=I(z)<=V(z)<=b(z)<infinity`.
   Consequently `G(y,z)>=b(z)-V(z)>=0`. All extended-valued expressions
   used for the active source are therefore well-defined.

2. The actual joint measure is exactly
   `Pi=P R^p dy Q_y`; multiplying out its colored conditional law gives
   `Pi(dy,dz)=K(y-z)g(z)R(y)^(p-1)dy mu(dz)`. Its source marginal is
   precisely `gB mu`, including the original amplification. Its output
   marginal is bounded above by `P dy`, and its total mass is at most one.

3. The global lower bound C4 does not require a compact maximizing
   output. A minimizer is in the fixed compact feature support and has
   `u(z_y)>=exp[-C(1+|y|^2)]`, by comparison with one fixed positive
   feature point. On the radius `a p u(z_y)/(1+Lip(u)+|y|)`, the relative
   feature decrement is `O(p)` and the Gaussian quadratic increment is
   `O(p)`. The polynomial actual ball mass then loses at most
   `exp[-C(1+|y|^2)]`, proving C4 uniformly over all outputs. No second
   spatial derivative or Gaussian moment of the actual source law enters.

4. The conditional gap numerator is at most
   `C p^(-n/2) exp[-(I(y)+delta)/p]`. Division by C4 gives C8 with the
   correct sign of both the gap and the distant-output penalty. On
   `|y|<=R`, choosing `R^2=delta/(4C_1 p)` and increasing the fixed
   threshold `delta/p` absorbs the constant in `C_1(1+R^2)`. Outside this
   ball the literal output marginal is bounded by the actual base, so
   its stable `s`-moment supplies `C(p/delta)^(s/2)`. This proves C10.

5. The first inequality in C10 has the correct orientation:
   `C{Delta>=delta}<=Pi{G>=delta}`. For C12, below
   `delta_0=2(Q+2)p log(1/p)` the distribution integral costs `delta_0`;
   above it, the exponential term integrates to `O(p^3)`, while
   `p^(s/2) int_(delta_0)^1 delta^(-s/2)d delta<=C_s p^(s/2)`.
   Since `s/2<1`, the lower interval is also bounded by the claimed rate.

6. At a true contact, `b(z)=V(z)` and `b(z+h)>=V(z+h)` give C13 in the
   displayed direction. At an active differentiability point, the convex
   minorant touching `psi` has its supporting gradient, so the finite
   exposing output is `z+Sigma grad b(z)`. This is a local contact fact;
   no uniform gradient bound near the zero-feature boundary follows.

## Limits that remain material

The rate controls the exact old Euler measure, but is not by itself a
full-stable current defect. In particular, it gives no uniform pointwise
asymptotic for the negative-power backprojection `B` or its two receivers.
It gives no sign for the posterior base-row versus colored-source row
covariance in RCD/SMR. The separate NPP finite-p price ratio is stronger
for one-sided true-receiver comparison and is not an implicit step in
this audit. Neither result transfers an original unweighted own-height
budget to an amplified Euler measure. The critical selected mean,
initial positive-time boundary, and complete history estimate remain
open after this audit.
