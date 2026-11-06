# Reconstruction of the actual near-constant absolute-current estimate

Date: 2026-10-27. Reviewer: `/root/actual_evolution`.

CANDIDATE_VERSION: `actual_near_constant_absolute_copy_budget_20261027a.md`,
frozen Git blob `9ad3e8ca6406686e03367ddf2c7b5ca5667bca45` (NCA).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate agent reconstruction with inherited
research context. The reviewer had independently derived and written LCB's
live-color mixed-term identity before NCA, and supplied that identity and the
C/h readout bound to NCA's author. The reviewer did not originate OSC's exact
one-sided measure comparison or VPP's improved positive pairing. This is shared
research scrutiny, not a fresh-context expert review or formal verification.

The author subsequently renamed the candidate labels ACB to NCA to avoid an
existing abbreviation collision. This audit records that notation-only version;
the reviewed mathematical statements and arguments did not change.

SCOPE_CHECKED_AND_NOT_CHECKED: NCA1--NCA7 in its existing conservative whole-space
law, bounded classical/Itô color, global equal-time Hölder modulus, and
near-one-endpoint initial-color scope. I read the complete OSC, ISS, VPP and OVP
inputs and reconstructed the mathematical ingredients used here. I additionally
opened Hou--Zhang arXiv:2410.18614v2, assumption (1.4), definitions (1.10)--(1.12),
Theorem 1.1 and Remark 1.3, verifying the additive isotropic source application.
No local killing closure, mixed-population overlap, or exact unrestricted target
regularity is certified by this audit.

VERDICT: **NO_GAP_FOUND within the stated scope.**

## ACA1. Positive budget and the role of the unrevealed interval component

The source gives a lower bound for the additive kinetic stable density by
`N_(d+sigma)` and upper bounds for every required derivative by the same profile.
The logarithmic gradient conclusion is also stated explicitly in Remark 1.3.
The profile's two factors give the shift power `2(d+sigma)` by the Lipschitz
bound for `inf_(s in [0,1])|x-sv|`. ISS's interval component is exactly a stable
amplitude dilation and an invertible phase shear of that additive law. Its
vertical derivative has both a raw vertical contribution and a slope-times-
spatial contribution; both have scale h^(-1/sigma).

The OSC full measure and its dyadic band each dominate a fixed positive slope
interval. Convolution with the positive remainder preserves the derivative
and likelihood inequalities pointwise. Thus the score bound applies to the
ACTUAL band density, not to a Gaussian clock that was silently revealed.
For a general prior the posterior score identity consequently gives

    int p_h |grad_v m_h|^2 <= C h^(-2/sigma) e(h).

I also checked VPP's signed pairing. The exact identity decomposes the passive
current into a Cauchy--Schwarz term and a NONPOSITIVE square. The former is
bounded by the square root of risk times readout energy; there is no extra
positive D term. The large-mark positive current is bounded by the OLD
residual alone. Optimizing the mark threshold gives

    int nu(dq)dtheta T_+(h)
       <=C h^(-1) Risk(h)^(1-gamma) e(h)^gamma,
    gamma=sigma/(2d+3sigma+2).

Every current size is retained in each mark region. The residual physical
kernel has a positive lower bound because A=lambda/2, so its directional
Gaussian representation keeps uniform map constants.

## ACA2. Finite horizons remove the compact-prior requirement

The dyadic telescope needs only bounded monotone information and has total at
most `(log 2)Var(F)`. Its large-h limit need not be identified for NCA. At small
h, the global Hölder comparison estimator gives

    Risk(h)<=min(V,C H_c^2 h^(2eta/sigma)).

The required stable moments are uniformly finite because eta stays in a fixed
range strictly below sigma/2. Integrating this bound against dh/h on (0,H),
then applying Hölder with the dyadic telescope, proves NCA3.4. Thus no compact
support or phase moment has been used for the positive-current payment.

The replacement V<=delta is justified quantitatively: the function
`V[1+((1+log_+(A/sqrt(V)))/eta)^(1-gamma)]` is increasing up to the harmless
fixed constants. On its logarithmic branch its derivative has the positive
factor `L-(1-gamma)/(2eta)`, with L>=1/eta. The zero-variance case is handled
without taking a logarithm of zero.

## ACA3. Original source, energy, and the reflected physical identity

For i=0 use F, and for i=1 use 1-F. The first moment is at most delta for all
physical times. Applying the jump formula to its square and retaining the
nonnegative initial square gives

    E int Gamma_K F <= delta+2G <=3delta.

Localization and boundedness of the color justify this even when only the
stated actual-law L1 source budget is given. This establishes the true original
energy; no coarsened law or independently modified kernel appears.

The reflected-copy distribution has the negative vertical atom -A nu_v and
positive bulk B. On its support, `B/S=1+1/u`, with 1<=u<=2. Therefore

    (1/2)D_S<=D_B-D_S<=D_S.

The constant A part of the passive physical current is exactly -A D_v. It
cancels the +A D_v term in the compatible copied balance. Subtracting the
fixed-prior identity `partial_h E_u=-D_S` consequently gives NCA4.1 with the
stated sign and residual K-A. The cross term still has FULL K because it is
the actual product-rule term for the evolving solution color. Replacing it
by K-A would be an error; the candidate does not do so.

For the cross term, the total-copy score bounds the posterior gradient
pointwise by C h^(-1/sigma), while m remains in [0,1]. Jensen after the hidden
state and copy yields the original readout-energy bound C/h. Cauchy--Schwarz
then gives h^(-1/2) times the square root of the actual color energy density.
This is integrable down to h=0 and pays the full mixed term by C sqrt(H T delta).
The source payment is H G.

## ACA4. The signed integral really controls the channelwise negative part

For a near-endpoint population, the uncentered posterior square differs from
i by at most 2delta for every copy horizon. Both physical-time edges are
therefore paid by 4Hdelta. Moreover

    int_0^H D_ref dh <= E_u(t,0)-E_u(t,H) <=Var(F_t)<=delta.

These bounds, together with the live terms, give the signed integral bound
NCA6.1. Its h=0 passage retains all physical-time edges and uses the positive
reference bound, rather than an incorrect favorable-sign deletion.

At positive h the current channel sum is absolutely integrable by centered
small-q Taylor bounds and the bounded large-q estimate. Hence its signed sum
is T_res on every positive-h rectangle. Applying `|a|=2a_+-a` BEFORE the
channel integrations combines the already uniform positive bound with the
signed bound. Monotone convergence of the absolute integrals as h_0 decreases
then proves absolute convergence of the entire q,theta,h rectangle. This
argument controls the channelwise absolute values, not merely the absolute
value of the channel sum.

The near-extremal specialization delta<=C alpha, eta>=c alpha gives exactly
an `alpha^gamma log(e/alpha)^(1-gamma)+sqrt(alpha)` bound at fixed remaining
parameters. The monotonicity in delta covers delta much smaller than alpha.

## ACA5. Boundary and scope checks

The existing conservative actual law and global color/modulus are genuine
hypotheses. Positive-horizon convolution, the bounded perspective derivatives,
and the integrable source/cross terms justify the chain rule after truncation.
The combined kinetic commutator is used before removing cutoffs. Cutoffs on
|v|<=2N and |x|<=2N^2 have transport derivative O(1/N), so no first velocity
moment is needed for the bounded perspective density.

No finite-domain killing contribution has been included in delta. Likewise,
two opposite-color populations have order-one variance after mixing. Their
initial-label reveal defect remains even if both individual currents vanish.
NCA7 states both limitations explicitly. The new theorem closes an actual
ONE-population microscopic-horizon absolute-current obligation for this new
copy. It does not close the original two-population overlap problem.
