# Independent audit: spatial mirror tail and conditional fibre classifier

Date: 19 November 2026 UTC. Reviewer: adjoint-duality workstream.
Candidate: notes/mollification_spatial_fibre_gap_mirror_tail.md,
blob 0e8c8374715f94f7442e09ef3f80c9defdb05dac.
Verdict: NO_GAP_FOUND in X1–X15 and their explicitly conditional scope.

## Inputs and reconstructed calculation

I read the complete candidate and the complete specialized predecessor
notes/mollification_velocity_enlarged_barriers_forecast_fibre_gap.md,
blob ee167dae433c3a9e5faa803e038b65f3ae69fb4b. The mirror carrier
31c4716bdcd5fa6fab244a338ba2447c36b1d9fd was previously read in full
and independently audited in this workstream. The present review uses
its actual source-row and current-mark convention unchanged.

After the inverse forecast shear, both the actual current mark and its
remaining current Gaussian copy are vertical. The spatial noise is
therefore exactly the future-clock Gaussian with covariance
2b integral_0^r u^2 dS_(t+u). Integrating the normalized mark and fraction
variables leaves the future weight L^a, with a=sigma/2. This uses the
complete mark range, including arbitrarily large marks.

Split the same future Poisson clock by independent fair auxiliary
colours. For its two independent covariance contributions,
inverse matrix order gives L_total <= L_i. On the event that the
spatial Gaussian contributed by clock 0 exceeds delta/2, use L_1^a,
which is independent of that event. Each L_i has finite positive
moments by the separated-interval stable-clock estimate; its intensity
is fixed at one half, so the ratio E L_i^a / E L_total^a is structural.
The two-component union bound thus reduces the weighted tail to two
unweighted stable tails. Their characteristic exponents are structural
multiples of b^a r^(1+sigma)|xi|^sigma. Large-jump splitting and the
centred small-jump second moment give the tail bound for every
0<sigma<2. This reconstructs X3, including its sharp exponent, without
replacing the actual future clock or conditioning a native source
inequality on that future clock.

Bounded original row reweighting costs only its structural bound;
the relevant event depends on the spatial future noise, not the
current Gaussian mark. No post-observation row choice is made.

## Geometry and source scope

The classifier uses the explicit spatial projection gap X7.
A full-phase gap alone is insufficient. For each own low-height
point, misclassification needs a spatial noise displacement at least
half the gap; outside the own set its feature is bounded by
exp(-tau H). These two contributions prove X8. Substituting X9 gives
the rates in X10 and the lag power in X11. If b or delta_* are varied,
the logarithmic prefactor in the risk-log integral must retain their
logarithms as well as the displayed power; the phrase “corresponding
linear logarithmic factor” is read in this literal sense. The note
does not assert their uniform removal.

For the specialized pure-spatial equal-velocity pair, the predecessor's
V8–V10 at c=0 give X12 uniformly over all original velocities. With
D=2H+2c_delta+2, the displayed choices give
2/L <= exp(-D)/4 and eta^(1/(1+sigma))=exp(-D)/4.
Hence log(1/epsilon) >= D+log 2, strictly exceeding the required
threshold. Finite-alpha convergence is taken only after fixing these
parameters. Solving the sufficient L condition gives X14.

The complete predecessor V2–V7 retains the full stable tail and gives
the genuine normalized source S_L <= C_delta L^sigma. It is not a
classical residual. Consequently exponential enlargement of L in the
scale width must keep the corresponding source certificate. A fixed
height leaves the feature floor repeated across that width. The note
retains both limitations and makes no general bad-pair reduction.

## Result and remaining obligation

The sharp weighted spatial tail is established in the stated auxiliary
scope. Its conditional classifier is valid when the stated spatial
projection separation has actually been proved. The unrestricted
target still requires source-compatible geometry and a strict
comparison with the same coarse common component and every signed
rectangle face. This audit supplies neither missing conclusion.
