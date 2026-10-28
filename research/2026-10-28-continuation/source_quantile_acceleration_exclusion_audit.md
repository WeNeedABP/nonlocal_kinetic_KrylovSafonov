# Independent audit of finite-quantile-acceleration exclusion

Date: 2026-10-28. Auditor: /root/audit_new.
Verdict: **NO_GAP_FOUND** in QAE at Git blob
`7556d9a14261b2ecc3f8af1914345d7280c7b22e`.

The complete source was read. Its frozen PLD input
`4117388d323db5f3274ecb4916f9ffb25daebeec` was already independently
audited in `source_partial_legendre_pressure_defect_audit.md`,
blob `2d7f43a3e4eb57de6e4df27d89b6b498bea619df`.

Under the whole-graph premise on J, PLD makes nu singular on that
strip. PLD5 applies locally because D_p nu=-D_t u is a Radon measure.
A countable rectangle exhaustion produces one null time set N carrying
the derivative. The additional TOTAL variation assumption in QAE1.1
is then exactly sufficient for the next global mass-coordinate step.

Directional BV slicing in the mass variable gives scalar BV time
functions u(.,p) almost everywhere. The 1-Lipschitz composition bound
for eta(v)=sqrt(1+v^2) yields |D_t eta(u)|<=|D_t u| on the entire
strip, retaining the same N x (0,1) carrier. Both u and eta(u) are
integrable because u is L2 on a finite strip. To integrate over all p,
use compact mass cutoffs tending to one. Only a time derivative is
taken, so no derivative of these mass cutoffs occurs; the total
variation bound gives convergence of the derivative measures and
preserves their common null-time carrier. This explicitly justifies
the step that local-only mass bounds would not pay.

Quantile push-forward and the whole-graph identity identify the
integrated entropy with E eta(V_t) at almost every t, sufficient for
their distributional derivatives to agree. The actual bounded-jump
Ito formula gives a finite absolutely continuous derivative: eta'' is
bounded and the original truncated stable second moment is finite.
The compensated integral is legitimate under the assumed L2 martingale
law. Strict convexity gives a strictly positive centered difference
at every finite velocity and every nonzero annular mark. The original
lower kernel bound therefore gives a nonzero positive derivative on
every nonempty time interval, without requiring a uniform lower bound
over all velocities. It cannot be the singular derivative obtained
above.

The conclusion is conditional on total variation of the POSITION-
quantile velocity. Original pathwise BV, ordinary finite entropy
production, and local compact-mass variation have not been shown to
imply it. The proof preserves that distinction, the whole-graph versus
binary-tag distinction, and the explicit spatial-AC and finite-moment
hypotheses. It does not resolve the unrestricted target.
