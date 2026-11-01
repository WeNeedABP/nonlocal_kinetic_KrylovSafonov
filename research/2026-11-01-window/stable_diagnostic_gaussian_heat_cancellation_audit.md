# Independent audit of the Gaussian flux / moving-clock heat cancellation

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Primary source: `stable_diagnostic_gaussian_heat_cancellation.md`,
git blob `b17e9b30cd627b1114dcd0794d80488636431143`.
Verdict: NO_GAP_FOUND for GHC1--4 with its fixed physical prior, independent
deterministic-intensity future clock, finite ratio cap and positive base
spatial Gaussian. The bounded-upper-q infinite-activity extension is paid
at that positive base width. No zero-width or Doob-prior extension follows.

## Reconstruction of the sign and Fisher normalization

For a=1+r, the augmented logarithmic perspective is F_psi plus the affine
recent mass. Its relative Fisher tensor is

    I_ij=integral (m+n) partial_i log(a) partial_j log(a)
        =integral m partial_i r partial_j r/(1+r).

Thus the covariance derivative is exactly -(1/2) C':I; there is no extra
factor of a, r or two. Gaussian first-moment convolution gives
Z_G=-Sigma grad m for either population, so its relative velocity-noise
flux is -m(Sigma_vx grad_x r+Sigma_vv grad_v r). The base spatial Gaussian
has zero velocity component and contributes nothing to this flux.

The physical relative velocity flux is minus the sum of rational and future
Gaussian relative noise fluxes. Consequently P_R-P_phys equals the Gaussian
relative noise flux paired with grad_x log(a). Each future atom contributes

    tau q [a I_(x theta,x theta)-I_(x theta,v theta)].

The a here is the atom's physical time lag, not the augmented ratio. The
positive spatial term comes from Sigma_vx=-tau sum q a theta tensor theta.
It has the sign stated in GHC2.

For one rank-one covariance C(a)=tau q L_a L_a^T, L_a=(-a theta,theta),
C'=tau q(L'_a L_a^T+L_a L'_a^T), with L'_a=(-theta,0). Therefore
L'_a^T I L_a=a I_xx-I_xv, and the derivative of the entropy LOSS is the
same tau q bracket. This independently checks GHC3 and both endpoint signs.

## Mecke and the held-prior issue

After removing the summed future Poisson atom, the rest clock again has its
original law. The physical old/recent pair is independent of this clock, so
it remains exactly the same pair after the atom is reinserted. The Fisher
bracket in the original current is thus the derivative of H_a evaluated at
the rest pair plus the inserted covariance, not at an unrelated frozen
Gaussian law.

Integration in a from zero to ell gives H_ell-H_0. The a=0 endpoint is a
nonzero vertical heat loss in general. The two endpoint integrals are
precisely PWT's L_tilt and L_v with the same rest-clock law. Hence

    E(P_R-P_phys)=L_tilt-L_v.

This argument would fail for a terminal Doob prior whose weights respond to
inserting a future atom. The source expressly excludes that replacement;
its final qualification is necessary and correct.

## Infinite activity and absolute integrability

At fixed positive base spatial covariance B, the Gaussian-score posterior
lift bounds trace I_xx by C N ||B^(-1)||[1+log(KM/N)], independently of the
rest future covariance. One may use the direct score lift for the base
Gaussian rather than assuming a nondegenerate full phase covariance.
Rational velocity score moderation gives trace I_vv<=C_R N. Therefore
|I_xv| is uniformly bounded by Cauchy--Schwarz.

For 0<=a<=ell, the absolute derivative of H_a is consequently bounded by
C q(1+a), with constants allowed to depend on this fixed base width, cap,
masses, R and ell. Its intensity integral is finite when integral q nu is
finite. The same uniform bounds, integrated along the covariance ray from
zero to tau q L_aL_a^T, show 0<=H_a<=C q(1+a^2); thus both endpoint heat
integrals are separately finite as claimed.

The total future covariance is finite almost surely because its expected
trace is bounded by C(1+ell^2)ell integral q nu. The signed Mecke integral
and the fundamental theorem in a are justified by the preceding absolute
majorant directly for the infinite clock. No subtraction of divergent heat
losses or formal signed small-q telescope is needed. Rational and Gaussian
relative-noise currents at this positive base width are integrable by the
finite cap and their finite observation second moments.

## Consequence for PWT

Substitution into PWT6 cancels the entire L_tilt-L_v term on both sides.
What remains is the ordinary entropy balance for the full physical current
under a common observation with fixed distribution along the constant-lag
diagonal. The death coefficient remains exactly one. The identity supplies
no additional favorable heat term and no comparison to zero lag. This
matches the source's stated scope and blocks double counting of this
Gaussian correction as an independent ellipticity gain.
