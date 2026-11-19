# Audit of the direct-law posterior covariance and moving-test bounds

Date: 18 November 2026 UTC. Reviewer: `/root`.
Source: NPT31 v1, `notes/native_posterior_covariance_and_material_test_control.md`,
blob `63dad1856cec0e5bc8ef8281d73c9754c26355cf`.
Verdict: **NO_GAP_FOUND at the stated auxiliary scope.** The signed
comparison DQC16 and the unrestricted target remain open.

I read the complete source and checked its dependencies on the already
reviewed DQC/NDT identities. I also reread TKH29 v2 in full, blob
`5ed5d24c8d0f77d25510feb963c16cd8cf63296e`; its packet argument explicitly
proves every fixed relative derivative bound, not only the log gradient.
Thus the second posterior derivative invoked in NPT10 is supported.

The raw stop uses two separate inputs. NDT controls the clipped label
maximal error, whereas CPB7 controls the supremum of the raw overshoot
in second moment. Their sum, followed by bounded-likelihood transfer,
proves NPT1. A raw stopping assertion based only on clipped fidelity
would not be valid. Initial-time failure and the literal overshooting
receiver are included in NPT3, whose Brier cost is probability mass.

The posterior covariance identity NPT4 follows from conditioning the
same reference row against the two actual Q populations. On a symmetric
finite mark annulus, translating the output gives
`integral delta W delta u = -integral W delta^2 u`. Evenness in the
reference mark gives NPT6. This is output translation, not exchange of
physical sender and receiver. Replacing the bit by the field then costs
the actual same-source absolute error times the paired second difference
of the posterior. The integral of
`min(1, |w|^2 r^(-2/sigma)) nu(dw)` is a structural constant times `1/r`.
Both the deterministic band bound and the cited ordinary-time fidelity
therefore give the stated logarithmic integrated error.

For NPT15, test the population equation against an arbitrary bounded
space-time dual function. Its jump-test increment is at most two and
its square is bounded by a constant times
`min(1, |w|^2 r^(-2/sigma))`. Forward entropy duality with parameter at
least two gives `eta K_Q + C log(T_*/r_f)/eta`. The even reference part
costs the same logarithm without entropy. Taking the supremum over
dual tests proves the full vector L1 variation bound, including the
actual receiving measure. No derivative of q or uniform derivative of
the classical field is used.

At a receiving jump, either identity displayed under NPT16 bounds
`P_+ |Delta u|` or `P_- |Delta u|`; taking their maximum is legitimate.
If one population sum vanishes, define its posterior arbitrarily in
`[0,1]`; the same bound holds by direct inspection. This also supplies
the harmless zero-mass convention in the regularized quotient rule.
The band bound pays the moving-posterior error by `g` times that
variation, which vanishes on a polynomial fine floor.

Finally, NPT20 is the product rule for the actual changed generator,
with its asymmetric drift retained. Its main posterior time derivative
is not a small error. The note correctly records that integrating it
reconstructs the Brier energy. The auxiliary estimates do not furnish a
noncircular sign for the remaining field covariance.
