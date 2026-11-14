# Root audit of the projected and reference interfaces

Date: 2026-11-14 UTC. Auditor: /root.
Status: written mathematical audit, not formal verification.

The complete versions below were read and their main calculations
reconstructed. Their restricted scopes are essential.

## PFC version 2

Target `39a3baa2c6322da24ab522acdcb4b3312ed6f5dc`.

The Gaussian-frequency-cutoff Schur bound is valid for a singular
carrier with scalar Frostman exponent beta. Its factor after the
change eta=|xi|h is N^(-beta)b^(1-beta). Spatial Plancherel uses a
single carrier r_s, independent of x and xi; this removes a false
N^d loss. The age Cauchy--Schwarz factor and full stable mark integral
then give N^(sigma-beta/2)b^(sigma+1-beta/2). At the kinetic age
N^[-sigma/(1+sigma)] this is exactly N^[-beta/(2(1+sigma))].

The x-independent nonlinear application uses actual translation
invariance, not a formal row property in a nonunique selection.
The mixed carrier premise already controls the spatial L2 marginal;
PFC does not establish that premise for x-dependent native laws.
Version 2 correctly credits the stronger existing NDF theorem.
No gap found in the stated conditional estimate or its narrower
application. The independent audit and provenance rebind remain
the primary companion audits.

## PSK version 1

Target `8bf29928c3b0fff0af6131d50a08a73629856437`.

The reference age derivative is -kappa h^sigma L_0 p. Scaling the
physical marks gives the exact combined adjoint operator with
b_w=Q_w/p-kappa. In the power entropy identity, the factor gamma/2
and the same mark-dependent increment in b_w are both correct.
The convexity of Q^2 p^(gamma-2) holds for 1<gamma<2, so common
amplitude convolution decreases this potential. Integrating its
crude bound against the infinite mark measure is indeed invalid.

The focal prior X=-c h V has spatial center -(c-1)h V at age h
and center zero at age c h. Its two L^gamma powers have the stated
exponents, so no generic uniform age comparison follows. This is
an auxiliary prior test, not a native process counterexample.
This audit checks the internal reduction, not a new independent
reading of Hao--Zhang's primary proof; PSK records that source read.

Provenance correction: PSK version 2,
`81dfb81581fab99a5bffdf8121c02b7a9dbf5ec9`, corrects the earlier
sentence about KJN. KJN uses the fine full-phase observation without
the coarse velocity mask; KJC repairs that particular family with
a coarse mask, while KCT is a separate nonactual coarse test. The
old sentence should not be relied on. The projected formulas and
the focal-prior calculation audited above are unchanged, and the
same mathematical verdict applies to version 2.

## CFC version 1

Target `4d35286d89997c923180293cd7654864cd50272f`.

The scale hierarchy l=(A tau)^(1/sigma)<<delta^2<<delta=1/z makes
the normalized compact logarithmic kernel recover the stripe bit
in mean per period. The annular reaction then has limit
sigma*g(0)*int(h)/2, while the same-posterior lower-face loss
vanishes. The actual additive source tends to
int(bg)*int(h)/2; no source-specific posterior is substituted.

For the small form, total variation per period and the derivative
bound C/(z l) give the two increment estimates in CFC8. Splitting
at w=z l and w=delta gives the displayed three order regimes.
In particular, for sigma>1 the worst multiplied term is bounded by
C tau^(1/sigma) z^(3-sigma), which tends to zero. Thus the retained
physical forms do not alter the calibration. The finite-prior
passage is made at a positive observation floor, before tau tends
to zero. The lower bound ell_b C_fb>=sigma follows exactly.

This rules out making a GENERIC feedback coefficient arbitrarily
small. It says nothing against a signed native chronological
estimate. The stripe prior is not a continuation of the native
first-source family.

## KAM version 1

Target `79d7cf5dec87690a383f1d46077b9c24eeed5901`.

Joint amplitude scaling is isotropic in the two reference variables
after the kinetic horizon is factored out. Integrating its dilation
identity against db/b gives div_y(yH)+div_z(zH)=sigma p_a.
The z marginal is exactly the one-velocity stable mixture. The
weighted Y moment is finite when p<sigma*d/(d+sigma): the two
Holder requirements p/d<theta<1-p/sigma have a nonempty interval
exactly at that threshold.

In the reverse current, integration by parts in y differentiates
the output and integration by parts in z differentiates the terminal
ground. The latter term remains Z.grad log k(V+Z); it cannot be
discarded. Its absolute integrability follows from the z marginal
and the uniform potential estimate for |z| |grad k(v+z)|.
Deleting the sender ground instead gives a marginal bounded below
by c|v|^(-d), from amplitudes b of order |v|^sigma. This cannot be
dominated by the native |v|^(-d-sigma) ground at a fixed floor.

No gap found in the finite observation, source/fine construction,
or the stated current and sender-ground obligations. KAM is not a
joint version of RKP's kernel theorem and does not close the target.

## AFH version 1

Target `f24368bf15fd78968162cf35c53affddc9630f0d`.

The actual full-row Duhamel formula freezes q_s(w) at the same
physical time while the horizon varies. PTC controls the absolute
Riesz energy of the coefficient-weighted scalar velocity marginal,
despite its complex spatial phase. The one-dimensional Fourier
energy bound therefore gives N^(-beta)b^(1-beta) on an age block.
The full mark integral and age Cauchy--Schwarz give the stated
N^[-beta/(2(1+sigma))] L2-in-time gain per frequency. Early source
times are separated by a positive age and are exponentially damped.
No spatial shell summation has been gained. No gap found at this
scope; the independent audit supplies a second reconstruction.

## LAP/SAP: independent reconstructions of a known obstruction

Targets `f2cd11f637b3e1a9c143808fcaa250ede2de4f13` and
`133132c4adf5511321bd90a7a37951abe9ad6966`.

I reconstructed the angular tail ratio, the positive adjoint branch,
the fractional identity with order tau=sigma+1-m, and the two compact
linear corrections. The near-zero sign is protected by the strict
concavity of psi_2'; full receiving tails pay the matching integrals.
The residual distribution at the origin has no permissible delta
derivative homogeneity. These calculations support the stated
positive adjoint PDE profile and its failure of spatial L2.

The theorem itself was already established by ASN/NSA in the saved
29 October work. The new provenance addendum,
`4e37e0ba06797d753210018be2892c28990e27d6`, records that discovery.
LAP/SAP are retained as independent reconstructions with a useful
explicit matching formula, not counted as a new counterexample
theorem. Actual source-law realization and the near-L1 projected
goal remain unresolved.

