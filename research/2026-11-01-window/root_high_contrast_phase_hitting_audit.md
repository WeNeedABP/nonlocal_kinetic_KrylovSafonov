# Independent audit of the high-contrast phase-hitting construction

Date: 2026-11-02. Auditor: /root.
Source: carrier_packing_high_contrast_phase_hitting.md,
Git blob 273a097e6e90e58031fc6dd98074753c360393fe.
Addendum checked against 5fea664cee729cfc131301766d3d7c718d3d3969:
HPH1--8 are unchanged; HPH9 is also valid after explicitly requiring
the polarity test's lower bound on ALL stopped landing states,
including outer jump overshoots. A lower bound only inside the
punctured annulus would not suffice. The bounded-generator version
uses the uniform expected exit time; the linear-generator version
uses a deterministic finite horizon and Gronwall.
Verdict: NO GAP FOUND in HPH's stated single-process existence scope.
This is not an independent-pair realization or a Holder counterexample.

## Analytic angular construction

The explicit amplitude-one solution has tail h=1/u-1/u^4+O(u^-7)
at both ends. In the middle rescaling, F'(x)=exp(x^3/3)/x^2>0,
so the switch root tends to a finite positive x_0. The far-left
homogeneous coefficient is asymptotic to -lambda^(-1/3)/x_0.
Its integral diverges negatively, while the middle integral stays
bounded. This proves a negative logarithmic mismatch for some fixed
positive lambda without numerical thresholds.

Smoothing a at fixed lambda preserves the mismatch by integrating-
factor continuity. The correction k is negative, has tails -1/u^2,
and has a finite negative integral I. Thus gamma=-Delta_0/I is
negative, and Delta_0+gamma I=0 matches the two logarithmic constants.
The identity for F_e=exp(e g) is exactly
a F_e''+u(e F_e-uF_e')=e F_e(gamma+e a h^2).
Choosing e small gives a strict uniform weighted negative margin.

For sigma close to2, compact convergence of the normalized symmetric
generator to the second derivative is valid. The absolute fractional
tail bound is uniform because c_sigma/(2-sigma) is bounded, e<sigma,
and the profile is smooth on compact sets. The transport term is
e gamma F_e+O(|u|^(e-2)), with the same sign in BOTH tails.
This verifies the strict nonlocal inequality and fixes sigma_0>1.

## Actual law, singular interface and stopping

With r=[(1+sigma)|D|]^(1/(1+sigma)), differentiation gives precisely
r^(e-sigma)[u(eF_e-uF_e')+a L_sigma F_e]. No transport scale factor
is missing. Equal logarithmic constants make the lift continuous
across D=0; its remaining spatial cusp has derivative order
|D|^(-sigma/(1+sigma)), which is locally integrable.

The actual law is supplied by the separate causal scalar time-change
lemma, which I constructed and which has independent carrier/lower
audits. That lemma alone asserts no singular Ito formula.

For this law, stable-clock velocity zero time has Lebesgue measure0.
Absolute continuity of D and D'=Y therefore imply the same for D=0.
The predictable annular compensator then excludes all nonzero
velocity jumps at D=0. On a phase annulus, D-zeros are finite and
transverse. D-convolution of the lift is C2 in Y even at its origin
because (e-2)/(1+sigma)>-1. The actual coefficient stays fixed.
Transport derivatives converge in time L1 by the local bi-Lipschitz
D parametrizations and uniform integrability of translated cusp
derivatives. Generator/martingale convergence follows from local Y
derivatives and e,2e<sigma tail integrability. Localization of the
absolute transport integral removes any need to assume its expected
integrability before obtaining the negative drift inequality.

Nonnegative U and the strict drift give a uniform mean exit-time
bound from each inner/outer annulus and an upper-exit probability
bounded by U(initial)/(cR^e). Decreasing the inner radius yields a
finite limiting time on an event of probability at least1/2 for a
sufficiently small nonzero initial point. The left phase limit is
zero; absence of a jump at D=0 makes the attained phase zero.
These steps establish actual nonlocal origin hitting in the stated
high-contrast scalar class.

## Limits of the result

HPH10 addendum also checked against 0b77ba65b4aeb390dd3250f7694f301e17d2cce9:
the witness is globally anisotropic Holder. The profile is e-Holder,
and eF-uF' is bounded since e<1. Its spatial derivative is therefore
bounded by C|D|^(e/(1+sigma)-1), which integrates across the matched
trace. The velocity trace |Y|^e fails classical C2 at the origin.
This further confirms that the hitting witness is not a classical
counterexample to the requested Holder estimate.

The state row of this single controlled phase process need not be
the difference row of two independent physical paths. Its phase
hitting neither proves nor refutes the requested uniform Holder
estimate. It rules out extending the near-constant SINGLE-PROCESS
phase-polarity mechanism to every finite contrast without a new
hypothesis or a different conclusion. Numerical shooting values
are diagnostics only and are not used by the proof.

