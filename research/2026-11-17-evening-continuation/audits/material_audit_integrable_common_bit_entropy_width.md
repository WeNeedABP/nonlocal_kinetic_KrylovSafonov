# Independent audit of IWI28 v1

Date: 2026-11-18 UTC. Auditor: /root/material_time.
Outcome: **NO_GAP_FOUND** in the stated original-law, finite-strip scope.

Source reviewed in full:
`notes/root_integrable_common_bit_entropy_width_and_relative_sources.md`,
blob `a85ee7c7903344e3f16ec68e38a42dee0b4c24f0`.

This audit checks the new entropy-width deduction, relative-source
integration and dictionary/parameter algebra. It does not certify the
still-missing signed binary coefficient current.

## 1. Correct fixed common-bit experiment and width integration

I rechecked the precise KPF input and time scope. The k complete copies
are independent conditional on ONE unchanged original I, with the original
positive masses. Their physical jumps lie on k separate d-dimensional
blocks. The observation kernel is the same product two-oblique stable
kernel with its uniform second-leg bound. The pointwise Brier estimate
has exponent q=(k+1)/2 and applies for alpha z<=c_f after the declared
fixed-alpha classical/box limit on the complete finite floor interval.
The finite deterministic time-weight restriction is retained.

For e=min(u,1-u), e<=2u(1-u), and binary entropy is h_binary(e).
Jensen against the original total probability mass gives
S<=h_binary(int P e). On the small-overlap range this is at most
C B log(e/B); on its complement the bound S<=log2 supplies the stated
harmless adjustment. Thus KPF10 implies

    S<=C_k z^(-q)log(e+z)+C_k exp(-c'_k z).

The substitution dh/h=-sigma dz is exact. For q>=2 this function
is integrable at infinity, while the remaining fixed coarse interval
has bounded entropy. This proves IWI3. It is stronger than the crude
bound by log2 times the logwidth, and does not require a new density
or stopping theorem.

## 2. CSP-to-Shannon comparison and the extra width factor

For a=-log u>=0, the Taylor remainder in
1-exp(-delta a) lies between zero and delta^2 a^2/2 after subtracting
its linear term. Multiplication by u, division by delta and summation
of the two colors give IWI4, because u(log u)^2 is uniformly bounded
on [0,1], with its zero endpoint convention.

Writing the polarized term as P^(1+delta) f_delta(u), the difference
from P h_binary(u) is bounded by
C|P^(1+delta)-P|+C delta P^(1+delta). The signed CSP density correction
and its ONE fixed monotone linear repair add exactly the terms displayed
in IWI5. KPF's finite-strip positive phase moment gives the negative
entropy bound in CSP6; the stable smoothing preserves that moment
uniformly in its small first leg. The global density ceiling is valid
for the full product mixture and satisfies log M_den<=C_k(1+Z).
CSP7 and CSP17 therefore give IWI5 with no lower density floor.

Integrating this uniform face error over dh/h adds sigma Z. Thus the
integrated repair is O_k(delta Z(1+Z) exp(C_k delta Z)), and when
delta Z is bounded this is precisely IWI6. In particular a single
face needs delta Z->0, while the integrated repair needs delta Z^2->0.
The source retains this distinction correctly. Nonnegativity follows
from the declared-floor monotone CSP repair, not from its signed
unrepaired axis value.

## 3. Relative SKR error and full-tail conventions

I read SKR28 v2 in full at its exact use point. Its monotone CSP
consequence has W_beta=sum int beta_i P_i between zero and E_delta,
by the exact positive Euler defect. The active-cell, core and outer
terms are respectively

    epsilon B^(2d+sigma+1),  tau,  B^(-sigma).

The exponent follows from M=2(d+sigma) and M+1-sigma.
The outer estimate uses nonnegative actual incoming gains and retains
the lambda/2 baseline. It is a one-sided full-current lower bound;
it is not absolute integration of the polynomial translation bound
over the infinite tail. IWI preserves this convention.

In a fixed product, one-block kernel derivatives are bounded by the
same relative factor times the full product kernel. The SAME positive
Euler test is used before summing the k blocks, so this adds only a
fixed C_k and no exponentially growing mark-space dimension. Since
kappa_h^sigma=1/h, integrating the error against dh gives exactly
A times the entropy-width integral. This proves IWI8 with no extra
unpaid Z. Finite deterministic physical-time weights can then be
integrated by nonnegativity and their stated finite mass. An arbitrary
birth mixture or adaptive graph is not supplied by this argument.

## 4. Fixed dictionary count and safe exponents

A relative radial mesh has O(epsilon^(-1)) cells per unit logarithmic
radius. An angular mesh of diameter epsilon has O(epsilon^(-(d-1)))
cells; for d=1 this factor is constant. The total logarithmic radius
span is O(1+Z+log B+|log tau|). Pairing opposite cells therefore gives
IWI9. The whole-cell masks act only on mark features, while every
sender coefficient remains in the one fixed dictionary.

The baseline plus one active cell gives feature norm at most sqrt(2),
and the bounded sender coefficients have squared norm O(1+N_cell).
The fixed-k direct sum gives IWI10. With B=L^b, epsilon=L^(-a),
tau=L^(-c), L=log(e+Z), all three residual terms tend to zero whenever
a>b(2d+sigma+1). No stronger exponent inequality is needed.

For delta=Z^(-ell), ell>max(2,1+1/sigma), the polynomial gap beats all
fixed logarithmic factors in
(R_H^2)^(-(1+1/sigma)). It also gives delta Z^2->0 and

    delta Z tau^(-sigma/(2-sigma))
      =Z^(1-ell)L^(c sigma/(2-sigma))->0.

The fixed density exponent cap holds eventually. The note correctly
requires that any polynomial potential-face cost be specified before
choosing the sufficiently large FIXED k. It does not infer a missing
signed current or its boundary behavior from this count.

## 5. Exact audited scope

The result supplies a uniform logarithmic-width entropy integral,
vanishing original-law relative approximation error, and a nearly
linear-in-Z factor-radius cost up to logarithms. It applies to the
original KPF laws and their declared time weights, with classical
errors removed in the stated order. It does not transfer native
fidelity to a different law, remove coefficient-bit covariance current,
or turn a merely finite adverse integral into a small propagation loss.

Sources checked: KPF28 v1
`ce168742b3c4957b4f800b1abd6619c019708412`; CSP28 v2
`63c7990674ab58bf8a66cecf64aeb09c3c618a56`; SKR28 v2
`d6d1362764f835a282ded962c6af64925e17fe31`; CAC28 v1
`9a0eec6bfb74193c7f775e928a6df3f89bf89950`.
SKR's cited autonomous primary kernel theorem is used only in that
source's declared checked auxiliary-kernel scope, not asserted here
for the original measurable phase-dependent row.

Fixed deadline: 2026-11-18 04:39:15 UTC.
