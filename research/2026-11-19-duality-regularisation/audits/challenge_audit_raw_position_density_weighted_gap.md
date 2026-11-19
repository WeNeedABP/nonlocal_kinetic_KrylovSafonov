# Independent audit of the raw-position density-weighted gap

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate read fully:
`../notes/duality_raw_position_density_weighted_gap.md`, frozen blob
`1cc36f4d05e436ae240cd07092f0a5e73a20cf4c`.
Its weighted deficit input `57e9e47ff52ad02ae0ad31d81cbf8d525e0978fd`
was independently audited in `challenge_audit_density_weighted_adaptive_deficit.md`,
blob `effe4c64a1e547537b6a49a33dab396a96b3efe3`.
For this audit I also read and reconstructed the complete denominator
source `../notes/root_moving_forecast_density_power_bound.md`, blob
`cc6ab22c6c96a8f65c7b07a3d7188a8a9ca15f06`.

Verdict: **NO_GAP_FOUND** in P1--P7 for the specified conservative
original laws and their declared past cohorts. The posterior conditions
on an ordinary Gaussian observation of current X, at a strictly
positive blur. No exact-X conclusion is included.

## 1. The single moving focus

Take c(s)=t-s on [t-h,t]. The product rule gives
`d(X_s+c(s)V_s)=c(s)dV_s` on the same actual histories. In the free
frame the corresponding observation parameter is the one constant t.
Thus the finite-min endpoint segment argument from the weighted theorem
has no explicit transport derivative and needs no averaging in c.
The instantaneous weighted collision estimate is uniform on the
smaller parameter range 0<=c<=h, so it gives P3 directly.

This remains valid with arbitrary output-dependent Borel normals:
the source-variable Gaussian smoothing, finite minimization, and
countable field approximation occur exactly as in the audited weighted
proof. The simplification removes a parameter; it introduces no
derivative of a normal or any velocity moment.

## 2. The denominator estimate reconstructed

The root denominator's R3 uses the absolute Gaussian second difference
before multiplying by the variable original row. On the small core,
the Hessian is bounded by a widened Gaussian; after integrating original
sources that is a Gaussian widening and translation of rho. Holder
and Lp contraction bound its rho^(p-1)-weighted integral by R_p.
The full exterior uses the two translated densities plus twice rho.
The resulting bound is exactly
`C min(|cw|^2/delta^2,1)R_p`. Integrating the full stable measure
gives `( |c|/delta )^sigma` times the stated finite radial constant.

The same-original-history finite-jump approximation changes only the
omitted small martingale. Its L2 path-difference estimate requires
no incoming velocity moment. Gaussian convolution and bounded power
derivatives justify the finite-stage chain rule and the full-mark
limit, with an integrable paired majorant. This proves the individual
focus bound P4. At p=1 it simply reads R_1=M and R_1'=0, so the
candidate's inclusion of that endpoint is valid as well.

## 3. Exact ratio and terminal identification

At the fixed scale, R_p is positive and absolutely continuous and
D_p is absolutely continuous. Quotient differentiation retains the
reference derivative with the sign
`-z R_p'/R_p`; its adverse part is at most A_p z/h. The positive
collision term contains C0/F_delta>=1. This proves P5, and integrating
over a full interval of length h from z>=0 gives P6.

At its terminal time c=0 exactly, the original observation is X_t plus
the spatial Gaussian, with the velocity observation acting only inside
the conditional scalar perspective. Hence the terminal functional is
literally P1, not a nearby forecast law requiring a TV comparison.
Initial weighting at t-h preserves the subsequent predictable original
characteristics. The same proof therefore applies to every finite
nonnegative integrable past cohort, using its own density and posterior.

The scalar point-deficit inequality is fiberwise and may be multiplied
by rho^p before integrating. Together with
F_delta/C0>=1/sqrt(2), it gives P7. The good-fraction assertion follows
from the risk lying in [0,1]. Conditional covariance follows only when
the second velocity moment exists; the bounded truncated-risk statement
itself is moment free.

The scale remains delta=L epsilon^(1+sigma), and the guaranteed normal
spread remains epsilon. The conservative hypothesis cannot be replaced
by a killed or future-selected law without the exact source terms of
the two inputs. These limitations are correctly retained.
