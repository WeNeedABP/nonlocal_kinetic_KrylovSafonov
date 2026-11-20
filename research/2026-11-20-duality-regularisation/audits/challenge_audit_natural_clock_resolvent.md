# Independent audit of the natural stable-clock resolvent

Date: 20 November 2026. Reviewer: `/root/native_challenge`.
Candidate: `notes/root_natural_clock_resolvent_and_fractional_weight.md`,
exact **21e0484631d5216766e826dd559df0c9dcd269f3** (NWR34), read in full.
Result: **NO_GAP_FOUND in the exact native scale operator, positive
resolvent, and frozen-row weighted coherence statements.** Moving
operational posteriors and source weights are not transferred here.

The complete GTC source **86fa7af3b306a4043b5df81885b1d35ffba045de**
was recovered/read before my FRC34 derivation, exact
**68700b114eb28019397005f0ab07a44b64f1de3d**. The present audit
independently reconstructs NWR's stronger natural-measure argument;
it does not rely on the crude symmetric logarithmic kernel in FRC.

## 1. Exact measure and divergence form

For u=log theta, B'=a(B-m), r=m/B and A=2/(ar). Thus

    (A m e^(-au))'=(2B e^(-au)/a)'=-2m e^(-au),

which proves NWR4--5 with no coefficient derivative error. Since
Q^(-a)=theta^(-a)B and dz/du=r for z=log Q,

    m e^(-au)du=e^(-az)dz=nu_a(dQ)/c_a.

The quadratic form transforms with diffusion coefficient
D=A r^2=2r/a, proving NWR6. The measure is the original stable
mark measure, not ordinary logarithmic Lebesgue measure.

All logarithmic derivatives of m needed here are uniformly bounded
by Gaussian moment differentiation of bounded k. In particular D
and D' are bounded and D is uniformly positive. The whole-line
diffusion with generator D partial_zz+(D'-aD)partial_z is therefore
nonexplosive; the displayed divergence form identifies its symmetric
Dirichlet form on the sigma-finite measure e^(-az)dz. Finite-interval
Dirichlet exhaustion gives positivity and L1/Linfinity contraction,
and nonexplosion supplies conservativity. The resolvent properties
stated in NWR8 follow, including R_mu 1=1/mu.

The native g is bounded, so the Dynkin comparison for
(L0+mu)g<=j_+ does not assume g belongs to L1 of this infinite
measure. The exponentially discounted terminal term vanishes.
Cauchy--Schwarz for the positive resolvent kernel, whose mass is
1/mu, then gives NWR10 with a structural factor. The fixed full
row remains the parameter of this resolvent throughout.

## 2. Fractional mirror-weight barrier

The harmonic scale has h'=e^(az)/D, hence
h''=(a-D'/D)h' and G h=0 exactly. Its two-sided bounds in NWR13
follow directly from the ellipticity interval. Consequently

    D(h'/h)^2<=a^2 D_max^3/D_min^2.

For phi=(h/h(z0))^(1+delta), the chain rule gives
G phi=delta(1+delta)D(h'/h)^2 phi. The chosen delta can be positive
while keeping both a(1+delta)<1 and this coefficient at most mu/2.
The concave increasing cap eta=phi/(1+phi) has

    G eta<=mu phi/[2(1+phi)^2]<=mu eta/2.

Its comparison to [Q/(Q+c0)]^gamma and domination of psi are
uniform in the frozen row and c0. Applying the positive resolvent
to the bounded supersolution yields R_mu eta<=2eta/mu, proving
NWR12. This retains the operator's true asymmetric logarithmic
scale and does not require the crude symmetric decay exponent to
exceed a.

Symmetry and nonnegative Fubini then prove NWR17 and NWR19.
The exact integral is

    c_a c0^(-a) int_0^infinity
                 x^(gamma-a-1)/(1+x)^gamma dx
      =c_a c0^(-a)Beta(gamma-a,a),

which is finite precisely in the stated gamma>a regime. All
powers and the original mark rate match; no first large-clock
moment is introduced.

## 3. What remains outside the theorem

The result can be integrated against incoming-history factors
independent of Q, with their frozen full row retained. For a
Q-dependent actual output posterior W, the correct object is
R_mu W in NWR19. NWR12 does not estimate that general profile.
Likewise the initial covariance J_(R,0) is not yet an actual
moving-test weighted interior source. Those are exactly the two
interfaces the candidate leaves open.

The observation that the fractional weight can be inserted into
the endpoint-balanced potential concerns its scalar integrability
and bounded rescaled-action multiplicity only. It neither freezes
an operational test nor supplies the missing initial-to-interior
source transfer. The candidate's scope statement is accurate.
