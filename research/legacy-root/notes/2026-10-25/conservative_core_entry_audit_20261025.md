# Whole audit of conservative core damping and entry flux

Date: 2026-10-25. Reviewer: `/root/signed_flux`.
Candidate: `conservative_core_entry_flux_20261025.md`, CEF1–CEF5.
Frozen source hash: `566b2c58decb6ed11a54b7565b21ce2545917aaa`.
Verdict: **NO_GAP_FOUND in the stated high-core branch, finite-moment
actual-law and classical/AC-chain-rule scope.** The core-entry charge is
explicitly unresolved and is not part of the verdict.

## Canonical branch and conservative damping

The nonnegative compact profile tends to zero under velocity translation
against a finite posterior measure, so its maximum is attained. Since the
profile is strictly below one outside every fixed neighborhood of zero, a
fraction at least 1-epsilon forces posterior mass at least
1-epsilon/c_gamma in the indicated gamma-r ball. Two such near-total cores
intersect, hence their centers are within 2 gamma r. On the joining segment
the common core lies inside the quadratic part of the profile; its fixed
negative curvature dominates the bounded curvature of the small complement.
Strict concavity on this segment excludes two distinct global maximizers.
The score used in the source is exactly the normalized derivative of this
same profile. Local nondegeneracy and the stated ordinary or common-time-set
AC regularity therefore produce compatible implicit branches. No global
smooth selection through multimodal points is used.

At a branch, the score derivative estimate bounds |b_x| by
C(gamma+epsilon_0)r/delta. Adding b_x Z to KCD's material damping and taking
delta>=L r^(1+sigma), with L large, preserves a strictly negative conservative
source. The positive-part formula has the exact remainder -M b_x because
Z=M at its threshold. As M<=Z on its active set, the same derivative estimate
absorbs that remainder after increasing L. Integration over a smooth branch
subdomain retains its full incoming and outgoing advective boundary flux.
It does not prove a global core occupation bound without controlling entry.

## Localization identity and signs

Put S_m=m_t+(bm)_x=-J_x-a_0. From Z=mq one obtains
m(\partial_t+b\partial_x)q=S_Z-qS_m. Consequently

    partial_t[m eta(q)]+partial_x[bm eta(q)]
        =eta'(q)S_Z-A(q)S_m,
    A(q)=q eta'(q)-eta(q).

Substitution of S_m and moving partial_x[A(q)J] to the left gives the source
eta'S_Z-q eta'' J q_x+A a_0, precisely CEF3.1. In particular the displayed
core-entry sign is negative. The formal positive-part choice gives A=a on
the active side and A'=a delta(q-a), which reproduces CEF3.2. The source
properly restricts this notation to smooth approximation or a justified
regular-threshold limit. No trace assertion for arbitrary Borel branches is
silently added. A cutoff supported strictly inside the unique-branch region
avoids a root-selection issue at its outer boundary.

The bounded killing source has the positive sign A a_0 in this relative
fraction identity, even though killing was favorable for the unnormalized
compact mass Z. For the indicated threshold choice its size is at most Qm.
On q>=a>0 the negative damping has size at least c r^(-sigma)m, so this
specific killing cost is absorbable for sufficiently small r. This does not
absorb J q_x.

## Tail and covariance bounds

Score stationarity gives E chi_r(V-b)=0 exactly. The difference
(V-b)-chi_r(V-b) vanishes on a fixed inner core and is bounded by C|V-b|
elsewhere. The outside mass is at most C(1-q). Cauchy--Schwarz then gives
|J/m|^2<=C(1-q)[S+|J/m|^2]. For the fixed sufficiently high core threshold,
the last term is absorbed. This proves |J|<=C m sqrt((1-q)S) with no sign
information about J.

Because Z_b=0, differentiation of Z/m produces only the spatial convolution
covariance q_x=E[(psi_r-q)phi'/phi]. For any W in [0,1] with mean q,
(W-q)_+<=(1-q)W and (q-W)_+<=q(1-W). Thus
E|W-q|<=2q(1-q), proving CEF4.3, including its vanishing factor 1-q.
Multiplication gives the displayed (1-q)^(3/2) sqrt(S)/delta bound.
The inverse spatial smoothing length remains and the estimate is unsigned.

## Provenance and exact scope

The reviewer separately reconstructed the complete RKC source and had just
independently derived the compact-potential damping mechanism before being
pointed to KCD. The KCD source was read completely for this review. This is a
separate written reconstruction, not context-isolated review or formal
verification. The finite-moment and actual bounded-killing setting is kept
where the full mean flux J and conditional variance are used; the earlier
moment-free compact test alone would not justify those quantities.

No scale-summable entry estimate, projected uniform integrability, or Holder
estimate follows from this audit. The exact remaining term is the signed
relative flux through the high-core boundary, as identified in CEF5.
