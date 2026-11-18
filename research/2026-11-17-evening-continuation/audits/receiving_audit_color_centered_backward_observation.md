# Independent audit of CCK28: color-centered backward observation

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Source audited: notes/product_color_centered_backward_observation_current.md,
CCK28 v1, blob 57b08a599941f275c40fa397a2c1170a2a7acaaa.
Verdict: **NO_GAP_FOUND in the stated observation-flow, positivity-gate,
and initial coarse-variance scope.** No binary signed current is supplied.

## 1. Original-law normalization and weak evolution

The conditional means use the fixed original masses pi_i, not observed
posterior masses or a surviving normalization. For a history-dependent
row, the expression q mu_i must mean the corresponding phase marginal
of the enlarged latent measure. With that convention,

    int(q-a_i) dmu_i=0

holds for almost every time and mark. Evenness and the original upper
and lower row bounds pass to a_i. The deterministic Levy kernel is
positive because a_i-c is positive; its exponent uses the actual full
stable measure. No replacement of the physical row is made.

The backward derivative of K_i(t,T) is minus the current deterministic
generator with row a_i(t,w)-c. Convolving the true forward weak equation
therefore leaves c P_i and the centered N_i^w exactly. There is no
derivative of a_i. I checked the factor 1/2 against the paired-increment
generator in CCK3. Finite-annulus derivation followed by paired second
differences on smooth tests gives the full weak identity. The zero
spatial integral of N_i^w follows from kernel mass one, even when the
two colors have different kernels.

The common terminal observation floor does not change this cancellation,
since it commutes with all these deterministic convolution generators.

## 2. Effective-row sign and partial cancellation

The effective coefficient is c+A_i-a_i, not c+A_i. Its guaranteed lower
bound is c+lambda-Lambda. A small low-row cohort and a large well-separated
high-row cohort make the unconditional and output-conditional means
approach opposite endpoints. This is compatible with one smooth common
row at the separated source locations.

For the alternative backward generator zeta a_i, the exact remaining
coefficient A_i-zeta a_i is at least lambda-zeta Lambda, hence at least
lambda/2 for the specified zeta. Its mass average is (1-zeta)a_i. Thus
the distinction between positivity and complete color-mean cancellation
is exact. No sign repair is hidden in a change of conditional prior.

## 3. Initial compact-source translation modulus

I reconstructed the use of the fixed lower kinetic stable family. On
[0,T], the constant-row family with injection (-s w,w), after the
dilation diag(T^(1+1/sigma),T^(1/sigma)), has one fixed probability
density up to the fixed chart shear. Its first derivatives are in L1:
the Gaussian-mixture inverse-clock argument in MOM28 v1, blob
ce55e32a8b50e593893916261fbb5f8dfbb0be6f, section 2, gives this directly
at fixed derivative order. The remaining deterministic positive Levy
law and any terminal floor are probability convolutions and cannot
increase an L1 translation modulus.

For T>=1 and two points in the declared compact source set,

    ||K_i(. -z)-K_i(. -z_*)||_1
          <=C min(1, R T^(-1/sigma)).

Integrating the centered difference against |b_i| mu_i proves CCK6 with
the factor pi_i. Since |N_i|<=B P_i pointwise, the exact inequality

    int N_i^2/P_i <= B ||N_i||_1

proves CCK7, including its B^2 pi_i normalization. The result remains
true for centered bounded labels on an enlarged latent space whose phase
projection has the stated compact support. The conclusion does not
extend the compact support assumption to later source populations.

The scale choice T=Z^r, r>sigma, pays Z times this initial posterior
variance. It does not pay native budgets on the resulting growing
physical interval or prove a favorable variance current. CCK explicitly
retains both restrictions.

## 4. Candidate auxiliary curvature

At fixed positive P,u, differentiating

    P F(u) log(P/M) (N/P)^2

twice in N gives 2 F(u) log(P/M)/P. It is negative on P<M. The replacement
by M_*^2-(N/P)^2 reverses this direction but retains the nonzero reference
background. Thus the written candidate test is valid and narrowly
scoped. It does not exclude an integrated signed identity.

## 5. Exact remaining obligations

The flow uses two original-color-dependent observation kernels. An
identity requiring a single color-independent convolution needs a new
proof. Even after centering, the effective row can be negative at
arbitrary contrast. No positive Bregman or PEA estimate can therefore
be inserted on the strength of the original row bounds alone. A signed
spatially integrated current, with both kernel flows and all native
finite-time terms retained, is still needed.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
