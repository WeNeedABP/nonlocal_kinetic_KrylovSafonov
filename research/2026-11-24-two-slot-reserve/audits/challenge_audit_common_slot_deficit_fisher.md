# Independent audit of the common-slot deficit Fisher estimate

Date: 24 November 2026 UTC. Auditor: /root/challenge.
Candidate: CDF38,
`notes/reserve_common_slot_deficit_controls_gaussian_fisher.md`,
exact blob `56e3e78739f229fd14aea39df712f86eba7ebe15`.

Verdict: **NO_GAP_FOUND in the stated scalar QSE scope**.
This audit does not identify a balanced two-cohort common slot with
a feature close to one on its entire prior. The candidate expressly
retains the far-spectator limitation.

## 1. Source normalization and deficit contraction

I reconstructed the actual-source argument, including the essential
normalization t0=k/(k+1). If a is the essential supremum of s, then
R_o<=a^(2/p) and B_o>=a^(2-2/p). Applying the Euler equation on
sources approaching that supremum gives k(1-a)>=a. No maximizing
source or atomicity is required.

The integrated Euler equation really has s^(m-1), not s^m.
Conditional Holder gives E s^(m-1)<=R_o^(1-p/2), so the remaining
power after multiplication by R_o^(p-1) is R_o^(p/2). Thus

    k int(v-s)dmu <=t0 M,
    int(t0-s)dmu <=int(1-v)dmu.

The cancellation of the pure-slot shrinkage M/(k+1) is exact.
Jensen then gives D_g<=2D_v/t0. In particular no spurious 1/k
error survives in the pure common case.

## 2. The entropy reference and finiteness

The two joint measures nu and pi have equal mass I and the SAME
source marginal A B mu. Pi replaces only the conditional observation
noise by the original Gaussian. Consequently its conditional noise
moment is exactly the standard Gaussian moment; the physical prior
may have infinite moments.

I checked the equal-mass entropy identity

    D(nu||pi)=(1-p)/p int P g(-log g)-int A B log B.

Here B>=1. The first term is finite by -g log g<=1-g, and conditional
convexity bounds the second nonnegative term by the first. The
identity therefore does not subtract uncontrolled infinities.
Applying the probability entropy variational inequality after
normalizing both measures by I, with f=|xi|^2/4, gives exactly

    int |xi|^2dnu <=4D(nu||pi)+2n I log 2.

Bounded truncation and monotone convergence justify this argument
before any noise moment has been established under nu.

## 3. Score means and constants

The Gaussian score identity is Gamma^(1/2)grad log R=b-a, where
a and b are tilted and ordinary conditional means of the SAME
whitened noise. Their squared means are controlled respectively
by the tilted joint moment and the original Gaussian moment nM.
The squared triangle inequality gives

    int P g |Gamma^(1/2)grad log R|^2
       <=8(1-p)D_g/p+n(4log2+2)M.

Finally R_o^p=t0^2 g, c t0^2=t0, and
|L^T grad log R|^2<=kappa^2|Gamma^(1/2)grad log R|^2.
All p, c and t0 factors in the candidate's conclusion are correct:

    V_Q<=kappa^2[16D_v+5npM].

For Gamma=p Sigma, this is the stated bound on pV_Q. The result is
pointwise in the actual prior and actual optimizer, so dependence of
the prior on a selected row or covariance parameter is immaterial.

## 4. Application boundary

The estimate applies to one original scalar QSE slot. A common
feature vanishing on an O(1) far spectator has D_v=O(1), even if it
is nearly one on a separate bad block. Obtaining a small bound for
that balanced full prior requires an additional separation argument
or a same-law covariance-amplitude argument. Neither follows merely
by renaming the slot or discarding the spectator from its prior.

No numerical experiment, finite-mixture approximation, or inference
from a small optimized value to a small pointwise derivative is used
in this verification.
