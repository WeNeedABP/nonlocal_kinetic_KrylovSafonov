# Independent audit of product forcing and its weighted reference map

Date: 2026-11-16 UTC. Reviewer: `/root`.

Frozen sources read completely:

- DPF26 v1, `native_product_forcing_kinetic_duhamel_projection_gain.md`,
  `1edf8332b697796585f76f4aadda2016e786e186`.
- WPG26 v1, `native_weighted_product_duhamel_and_exact_ground_interface.md`,
  `5c5a8185c805bdb999c3d2bec025b4dd2cc00d3e`.

Verdict: **NO_GAP_FOUND at the stated conditional linear-map and exact
ground-interface scope.** These estimates do not supply the full native
propagator, source-trace payment, or target regularity theorem.

## Product Fourier map and its exponents

For the constant kinetic reference, a spatial terminal mode becomes
exp[-ikx-ihkv] times exp[-a0|k|^sigma h^(1+sigma)/(1+sigma)]. Applying
the even original collision at the source multiplies it by
cos(hkw)-1. Thus DPF4 has the correct physical age, sign, damping,
and order of source/mark integration. The full mark bound
integral min((hk w)^2,1)nu(dw)=C|hk|^sigma makes this formula absolutely
defined with the stated finite time-integrated source mass.

On N<=|k|<2N and b<=h<=2b, zeta=hk contributes 1/|k|<=1/N.
At each zeta the finite-measure Frostman--Schur bound contributes
C_F(s)N^(1-beta). Velocity Plancherel leaves at most
M^2||eta||_infinity mu_s(1). Integration in source time therefore
gives exactly C M^2||eta||_infinity E_beta N^(-beta), with no extra
power of b. This uses the same label as h varies and permits a new
label for every physical mark.

Cauchy--Schwarz in the physical age has factor b^(1/2). Minkowski
over the entire mark measure costs (Nb)^sigma. At the kinetic age
b_N=N^(-sigma/(1+sigma)), their product with N^(-beta/2) is
N^[sigma/(2(1+sigma))-beta/2]. The two dyadic tails are respectively
geometric and exponentially small. The low frequency bound uses M_1.
The asserted strict Sobolev range follows by a dyadic square sum;
no unproved endpoint summation is made.

For finite mu_s the constants are retained correctly: C_F(s)>=mu_s(1)
pays the distant part of the Gaussian Schur kernel, and the extra
mu_s(1) is the L2 mass of the bounded velocity label. A normalized
Frostman constant cannot be inserted after discarding a small source
mass. The source-age integrability warning in DPF5 is also correct:
unbuffered a^[-beta(1+1/sigma)] has precisely the opposite integrability
threshold to a strictly positive block gain.

## Terminal weight and bounded product potential

A terminal velocity frequency xi changes the free phase to xi+hk
and the damping to integral_0^h |xi+uk|^sigma du. The exact minimum
over xi is 2^(-sigma)|k|^sigma h^(1+sigma)/(1+sigma). Its proof uses
the convex power 1+sigma, so it is valid also for sigma<1.

Changing zeta=xi+hk in the source estimate gives the same Schur and
Plancherel bounds uniformly in xi. The complete mark cost is at most
C[(Nb)^sigma+|xi|^sigma]. Minkowski with the absolute Fourier weight
therefore gives the two terms in WPG3. Their age powers are sigma+1/2
and 1/2, yielding exactly the displayed N exponents. Removing the
collision multiplier gives WPG11 and its stronger product-potential
decay. Low frequencies and physical-cutoff limits are explicitly paid.

The Student ground has the two required Fourier integrals: it and
its derivatives are integrable, and sufficiently many integrations
by parts give decay faster than |xi|^(-sigma-1). No unweighted first
velocity moment is used by either reference-map proof.

## Ground conjugation and the remaining terms

For L^g F=g^(-1)L_q(gF)-V_g F, testing against a measure gives
L^(g,*)mu=g L_q^*(mu/g)-V_g mu. For the genuine product receiver
eta_g=rg/a_*, division by g therefore gives (m/a_*) tensor r.
This verifies WPG14 including its normalization and potential.

Root reopened HVR's exact reset-commutator/recent-defect sections and
NLA's source/ground interface. The retained transport terms are
eta_g div j-v eta_g partial_x m; dividing by g gives exactly WPG16.
Expanding the degrounded actual equation around the constant reference
adds L_(q-a0)^*F_h-V_gF_h. These are actual nonproduct terms and have
not disappeared. The bounded killing factor does not pay them.

In particular WPG's fixed terminal g projection cannot be replaced by
HVR's velocity-dependent variance-loss test. Nor does a bounded
whole-prefix change of measure transfer a Sobolev seminorm. Both
limitations remain explicit in the source and in this verdict.

The separate root PTS26 calculation tests sharpness of DPF at beta=1.
It is not used in this audit or in the proof of either upper bound.
