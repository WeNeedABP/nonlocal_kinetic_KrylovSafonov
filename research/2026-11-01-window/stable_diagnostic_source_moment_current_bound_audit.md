# Independent audit of the bounded-birth moment current estimate

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Primary source: `stable_diagnostic_source_moment_current_bound.md`,
git blob `92db798a9be1c6d6759841f3b41a9b361c512a62`.
Verdict: NO_GAP_FOUND for SMC1--5 under the stated actual upper-q,
bounded-source and independent-future-observation hypotheses.
This is a positive-lag estimate and does not pay the zero-lag gate.

## Algebra and common-observation interface

Write a=2/(d+3), p=1-a. The rational pointwise inequality follows by
multiplying p_R^(1-1/(d+3)) by p_R^(1/(d+3))|u| and using
|u|/(R^2+|u|^2)^(1/2)<=1. Conditional old-mass Holder gives precisely
|Z_m/m|^2<=C R^(3a)(M_x/m)^a. There is no missing old moment.

After n<=Km, the velocity integral is controlled by

    integral n_x^p <= E_x^p
          [integral(R^2+|v|^2)^(-(d+1)/2)dv]^a
        =C R^(-a)E_x^p.

The last radial integral scales as R^(-1) in every dimension, and is finite
at infinity because its radial tail is r^(-2). Spatial Holder then gives
M^a E^p. The final coefficient is R^(2a), exactly as SMC1 states.

An arbitrary independent extra Gaussian can be applied first. Conditional
on observed x after that Gaussian, the subsequent rational velocity noise
still has its original distribution and is independent of the latent pair.
Thus both the old-mass disintegration and the true-new second moment
remain valid. Gaussian cross covariance does not invalidate this ordering.

GRF's score estimate for the same pair, together with
N(1+D)<=F+2N+M/e, gives SMC4 by one Cauchy--Schwarz and Young inequality.
No term involving N log(1/N) has been silently dropped.

## Actual recent moment

Enumerate the finite A-channel atoms. At each atom, its accepted weight is
measurable after the mark and its future is the original actual future.
For the drift-free finite-upper-q velocity martingale, conditional isometry
and localization imply E[|V_t|^2|F_s]<=|V_s|^2+C_2(t-s) at that stopping
time. Bounded incoming source velocity and the uniform A-mark second moment
pay the receiving second moment even when acceptance depends on that mark.

Taking this conditional expectation BEFORE marked compensation produces
exactly the receiving source integral in SMC3. Its exponential age weights
integrate to at most one, and their age moment is at most h. This yields
SMC5 without a source-independent translated future, a Markov assumption,
or a moment of the original initial distribution. A conditional history
estimate is not manufactured from the averaged source bound.

## Future-clock averaging

The full directional clock is required for DGI's positive-definite covariance
and inverse moment. At fixed physical current prior, independent centered
Gaussian and rational observations give the observed recent velocity moment
exactly E_0+N tr(Sigma_vv). The cross terms vanish by centering.

For p<1, (E_0+N trSigma_vv)^p<=E_0^p+C N^p tau^p Q^p. Bounded upper q gives
all positive moments of Q by the Poisson exponential formula, while DGI
gives the needed second inverse moment of A. Cauchy--Schwarz therefore pays
the correlation of A and Q; SMC6 correctly does not factor them as independent.
The use tau<=1 justifies the displayed uniform tau^(-1) upper bound.

After past-label averaging, M^a E_0^p<=aM+pE_0 and M^a N^p<=aM+pN pay the
remaining products by masses and the already established recent moment.
With K=1/h, the debt is h^(1-a)ell^(-b), b=2+2/sigma. The condition
ell>=c h^((2-a)/b) is exactly equivalent to that term being O(1/h).
Since (2-a)/b<1, the admitted lag is asymptotically larger than h.

## Scope qualifications retained

The statement is useful without old velocity moments. In the specific DBP
law, old exponential moments are separately available (DBP3--4) and inherited
LTC gives a stronger logarithmic covariance bound for the FULL physical
relative flux under any common observation. That fact does not invalidate
SMC, whose current is the rational residual after PWT's Gaussian cancellation.
One must account for the Gaussian velocity flux to compare those two currents.

The separately audited GHC identity now says this Gaussian correction is
exactly L_tilt-L_v in expectation. Thus SMC's final transfer obligation may
equivalently be stated as transferring the positively observed physical
current to zero lag. Neither the present cap improvement nor GHC supplies
that transfer, a small-blur limit, or a strict coefficient at the physical
diagonal.
