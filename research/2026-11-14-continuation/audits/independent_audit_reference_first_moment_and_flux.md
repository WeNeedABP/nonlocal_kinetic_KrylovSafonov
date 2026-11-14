# Independent audit of reference first moments and spatial flux

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Audited file: `../notes/reference_first_moment_receiving_and_exact_spatial_flux.md`.
Exact blob: `1951095a5668be709884e1e06e2d21cfcbed7d55` (RFM v1).
Verdict: **PASS at the stated receiving and exact-current scope**.

I read the entire note and reconstructed the kernel domination,
finite-channel pairing, field transfer, and integration by parts.

## 1. Full receiving channel

For small y, the first power |y| makes K_a(y)|y| bounded by the
integrable density C|y|^(1-d). The unit ground ratio is bounded.
For large y, the split |v|>=2|v+y|+2 gives the residual sender
power <v>^(1-d), which is bounded in every d>=1. The complementary
region is paid by the subexponential receiver tail. Thus RFM2 is
uniform in reference age and includes all large velocities.

The chosen b_1=min(|y|^(sigma+1),1) is genuinely even and has a
finite natural receiving rate: its small radial integral is int_0^1dr,
and the outer part is the established full Student convolution.
Binary affinity makes |f-i| equal f or 1-f, so the paired RFM4
identity is exact. Bounding the centered absolute curvature gives
RFM5 without an instantaneous curvature estimate at the receiver.

## 2. Same-field use and linear errors

In RFM6 the ratios g/g_l are uniformly bounded above and below at
fixed l, with bounded relative first derivatives. Their translated
ratio difference is at most C_l min(|y|,1). The two resulting full
first-increment terms are exactly those paid by VWT3. This verifies
the original-ground absolute-curvature comparison, not merely a
signed generator comparison.

RFM5 then gives the linear first-moment receiver fidelity. The
pointwise bound |grad_v F_l|<=C_l min(F_l,1-F_l) pays the displayed
velocity derivative with the same immutable bit. At every fixed tau,
the T-to-t change of variables supplies the native time integral;
only afterward is dtau/tau integrated. The logarithmic prefix factor
in RFM10 is therefore correctly displayed. The same bound applies
to changing I to f_W in the signed reaction while keeping its
original posterior u fixed.

## 3. Constant output weight

The terminal factor k alone supplies the reference mass and every
W moment needed by the original displacement classifier. Thus setting
h=1 preserves the stated source and fine faces. Fixed-floor Gaussian
posterior calculations are legal before any output weight is applied.

The PME extension without h is also valid at its expressly fixed
prefix scope: insert |F|^r<=C(|X|^r+tau^r|W|^r+epsilon^r|Z|^r),
use the mass-relative source moment for X, and apply the same full
absolute physical-kernel estimate with the rapidly decaying
<W>^r k(W). This supplies polynomial output tails; it does not make
the constants uniform in a vanishing fine floor.

## 4. Signed identity and normalization

At fixed X,V,Z, differentiation in W acts on the field as grad_v f_W
and on the predictor as tau grad_f b. Applying div_y(yK_a)=sigma p_a
therefore gives exactly the three terms and signs in RFM11. The
outer cutoff error vanishes by the finite K_a*k mass, and all
first-moment derivative terms are integrable by RFM2--3. The inner
kernel is smooth at the fixed positive reference-age floor.

The output density p already contains 1/z. Thus the first spatial
flux in RFM12--14 has no additional 1/z, whereas the unnormalized
lower face does. For the raw immutable bit its velocity derivative
is zero, and the sigma component of the old sigma+1 lower face
cancels exactly. One lower-age face survives. These factors and
the retained same-posterior distinction are correct.

As the note stresses, the raw-bit integration by parts simply
reverses the previous reference calculation. It has not proved a
sign for the surviving flux. The positive new input is the finite
even-channel receiving estimate and its linear native consequences.
No T_W receiver trace, signed transport payment, or resolution of
the exact target follows from this audit.

I developed the preceding RFS square estimate and discussed the
first-moment direction with the author. The finite even-channel
pairing and the complete RFM proof were reconstructed independently
for this audit.
