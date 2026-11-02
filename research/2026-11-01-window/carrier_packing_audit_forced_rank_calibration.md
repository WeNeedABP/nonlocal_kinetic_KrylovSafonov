# Independent audit of the forced formal rank calibration

Date: 2026-11-02. Auditor: `/root/carrier_packing`.
Source: `lower_activity_forced_monokinetic_rank_calibration.md`, blob
`804224d5c5c09f9428dbd864f43f13afaac18645`.
Result: **NO_GAP_FOUND** at the explicitly SYNTHETIC rank-equation scope.

For sigma<1 the jump-tail A is integrable. J=sgn(v-u)A(|v-u|)
has the correct sign for the upper-tail indicator and satisfies
F_t=-integral J. The two definitions of C are nonnegative on their
respective mass sides. Their jump at m=F is exactly F_t, canceling
the time derivative of the binary kinetic indicator. Differentiating
in velocity gives the stated formal rank kinetic equation with the
genuine lower stable source.

For fixed (t,m), C increases below u and decreases above u; its
one-sided peak bounds follow from the bounded Gaussian-convolved
density and integral A. Its support has width at most two. This
pays a finite BV velocity derivative and zero base projection.
The B-tail formula for its velocity integral and dominated
convergence at mass endpoints give Pi=-partial_t integral_0^m u.

The actual-path exclusion is decisive and correctly stated: a
continuous rank composed with this interior-smooth quantile would
make the cadlag velocity continuous once ordinary-time equality
holds. The nontrivial jump law contradicts that. The separate
formal Q has Q_m>=1 and would force dR=0 by the classical chain
rule. Therefore this is not an actual kinetic counterexample; it
shows that the formal positive rank equation alone cannot replace
the missing chronological compatibility.
