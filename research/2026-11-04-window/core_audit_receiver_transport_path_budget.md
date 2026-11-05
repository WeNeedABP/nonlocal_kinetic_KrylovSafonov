# Independent audit of the selected-path receiver-transport budget

Date: 2026-11-04. Auditor: /root/core_response.
Source: challenge_receiver_transport_path_budget.md, frozen Git blob
4a656ef93b518a429a7f19045ce1d8b5c58e53ec.
Result: **NO_GAP_FOUND in the stated conditional corollary.**

The initial draft used a full positive-curvature integral. During this
audit it was restricted to one fixed finite receiving radius
\(R_*>R_{\max}+r\), chosen before the native classical index. This is
the exact scope supported by NET's selected-mesh passage with actual
Borel far receivers; no unproved full-positive-tail continuity remains.

For the infimum envelope of \(h+b|v-c_0|^2\), each active source has
\(h\le D\). Its paired negative curvature is bounded by
\(C b^{\sigma/2}D^{1-\sigma/2}\), while the original source inequality
gives the favorable finite-radius positive-curvature term. Applying
NET's selected polygonal continuation to \(f=1-\alpha h\) and
\(B=\alpha b\), with constant upper bound \(f\le1\), yields
\[
 D(T)+c\lambda\int_0^T\!\int P_{R_*}\,d\mu_t\,dt
 \le D(0)+C\int_0^T
 [(a_*)_++b^{\sigma/2}D^{1-\sigma/2}]\,dt .
\]
The remaining positive tail is discarded in the favorable direction.
The finite \(R_*\) integrand is continuous on the chosen classical
receiving compact, so the same selected relaxed limit is legitimate.
No inequality is assigned to arbitrary convexified active flows.

At an active input with the stated receiving ball, RTD gives
\(h\ge cMr^\sigma\) on its half ball. The corresponding increments
all have norm at most \(R_{\max}+r<R_*\). Their stable measure is at
least \(c r^d(R_{\max}+r)^{-d-\sigma}\), and the opposite receiver is
nonnegative. Hence
\[
 P_{R_*}\ge
 c r^d(R_{\max}+r)^{-d-\sigma}[c_0Mr^\sigma-2D]_+ .
\]
Solving this inequality gives \(M\le C_{r,R_{\max}}(D+P_{R_*})\).
Integration against the actual selected active occupation, followed
by the preceding ledger and \(D(T)\ge0\), proves RTP3. This argument
does not require total variation of \(D\). On a measurable subset,
setting \(M=0\) off that subset makes the same inequality valid
without imposing a receiving-ball premise there.

The source and receiving regions, measurable ball choices, and
nearby-fiber positivity for an essential-source passage are all
retained explicitly. The result pays a receiving transport gap when
such a gap is present along a nonnegligible part of a selected path.
It does not show that arbitrary Gibbs expansion or missing endpoint
coverage necessarily produces that gap. The final geometric/source
implication remains unproved.
