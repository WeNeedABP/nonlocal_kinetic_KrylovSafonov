# Independent audit of the free-fan mixed-energy endpoint test

Date: 2026-11-18 UTC. Auditor: `/root/communication`.
Source: FME31 v1, `../notes/alternative_free_fan_mixed_energy_endpoint_test.md`,
frozen blob `a66ec39fdd00a5f29787c77a9bf0fa2d916d2a0b`.
Verdict: **NO GAP FOUND in the stated diagnostic scope.**

I read the complete source and reconstructed its additional estimates.
The exact FVK shell-operator counterexample is the separately audited
input `9682b58c2b28279eb5a478b70cda357ca2b556e7`; my complete audit of
that input is `communication_audit_velocity_marginal_endpoint.md`,
blob `9b749163a3aef1a3e70261395fedb03a51c86adc`. No new genuine-law
realization is supplied or required by FME.

At fixed `x`, substitution `z=(1+t)v-x` gives the displayed pushed
fiber measure with Jacobian `(1+t)^(-1)` and
`rho((x-tz)/(1+t))`. The positive compact support ensures the derivative
of `x/(1+t)` is bounded away from zero. For `|t-s|>=C delta`, the
perturbations by `z,z'` cannot cancel its velocity gap. For smaller
lags the difference of the two rescaled smooth `g_delta` variables
has density at most `C/delta`; translating its compact support does
not increase the integral of `|y|^(-b)` beyond `C delta^(1-b)`.
Thus FME4 and the uniform integral of
`h^(-a)(h+delta)^(-b)` follow exactly for `a+b<1`. On a positive
plateau at zero thickness, the same derivative bounds give the
matching divergence when `a+b>=1`.

The erased-time density is bounded by `||rho||_infinity/v`, hence a
Borel graph tube has mass at most `Cr`; its mass also is at most the
time interval length. For `sigma<=1`, if `r>=h`, then
`r^kappa h^(1-kappa/sigma)>=h^(1+kappa-kappa/sigma)>=h`.
If `r<h`, dividing the right side by `r` and using `r^(kappa-1)
decreasing gives the same lower bound `h^(kappa-kappa/sigma)>=1`.
This proves FME6. The source has bounded ordinary `(t,x)` density,
so its unnormalized time fibers satisfy every weaker Frostman
exponent at most one. For `sigma<=1`, each OTF exponent pair indeed
has `a+b<=a+b/sigma<1`. For `sigma>1`, a window of width proportional
to `h` about the middle-time graph contains the source on that short
interval, contradicting the smaller `h^(1+kappa(1-1/sigma))`
SCV right side. This conclusion is expressly restricted to that fan.

Finally, setting `N^sigma h^(1+sigma)=1` gives
`h=N^(-sigma/(1+sigma))` and `(Nh)^(-1)=h^(1/sigma)`.
The direct SCV tube factor is therefore one at the critical lag.
At shorter lags it saturates at one, and at longer lags the existing
kinetic exponential damping already applies. This confirms the
stated lack of gain for that particular multiplication of estimates;
it does not assert an obstruction to signed cancellation or a new
source-equation argument.

The bounded-weight assertions use total-variation domination of
positive energies. The result excludes a generic vector endpoint
deduced only from these norms, while explicitly leaving actual
kinetic/native structure untested. It is consistent with both the
OTF and SCV genuine-law theorems.
