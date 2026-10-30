# Root reconstruction of the common fields and the finite Bessel flux

Date: 2026-10-30. Reviewer: `/root`, separate from the authors of the
three constructions. This is a written mathematical reconstruction, not
formal verification. The unrestricted target is still unresolved.

Frozen sources inspected in full:

- NCF, `current_common_state_narrow_cap_field.md`,
  `4590b4f1ea7698d90135d2d112aff62c77958577`.
- CWR, `scalar_common_well_row_global_energy.md`,
  `532ee74d4c92576eb4244809c849fc5642f7c823`.
- BPF, `cutoff_bessel_positive_flux_all_orders_one_dimension.md`,
  `6a04cab282c340606aadbfe40dd8c7d935293a06`.
- SSN, `current_saturated_selector_narrow_caps.md`,
  `bf8d3eeedd4af68b9520c275a3cb1a452ccefc33`.

VERDICT: NO_GAP_FOUND in the displayed auxiliary statements, with the
dependency scopes and open interfaces explicitly retained below.

## CFA1. NCF: the sum, not the selected cap, pays both sources

For kappa=1/2-alpha, put c0(u)=min(u,kappa) and
c1(u)=min(1-u,kappa). On [0,1], c0+c1 ranges from kappa at the
endpoints to 2kappa on the middle band. Outside that interval its
deficit below kappa is exactly the range overshoot. Hence the initial
near-bit hypothesis and the AHB new-law overshoot estimate give

    E(A0+A1)_T <= C alpha+2 s_alpha(T)+E O_T.

This argument pays BOTH nonnegative compensators on the full mixed
law. It does not multiply an unbounded curvature by the probability
of a rare wrong-branch event.

At a fixed mark, the concavity identity is

    D C_i=e_i s_i D U-J_i,              J_i>=0.

The active drift pays (lambda/4)s_i|DU|, and the actual lower row
bound pays (lambda/4)J_i through the paired jump compensator.
Their sum dominates (lambda/4)|D C_i|. This proves the FULL capped
curvature inequality, including flat branches and the kink, and then
the corresponding inequality for G=(C0-C1+kappa)/(2kappa).

The L2 source argument can be checked without a hidden endpoint
sign assumption. Write A=A0+A1 and Y=C0+C1-kappa-2s, so
Y=Y0+N-A, Y<=kappa and Y>=-O_T-2s(T) on [0,T]. At bounded
localizations, integration by parts gives

    E A_T^2/2=E integral Y dA-E(A_T Y_T)
       <=kappa E A_T+E[A_T(O_T+2s(T))].

Cauchy--Schwarz, absorption and AHB give the asserted
`E A_T^2<=C(D_alpha(T)+D_alpha(T)^2)`. Fatou removes the
localization. Subtracting cap decompositions cancels s exactly and
makes the total variation of G's source at most A/(2kappa).

For optional near-bit control, use the initial bit retained in the
filtration and the elementary inequality
`|clip G-I|<=(1-2I)(G-I)+dist(G,[0,1])`. Optional sampling of the
corrected martingale gives the stated bound. The square of the clipped
TAG deficit, rather than the square of the unconditioned mixture mean,
pays the clipped jump energy. Continuous field-martingale quadratic
variation is favorable and is not discarded.

The map g has slope at most 1/(1-2alpha), fixes both anchors exactly,
and satisfies `|clip g(u)-clip u|<=alpha`. Thus it retains the
1+O(alpha), rather than a fixed larger, sharp-modulus factor required
by the original spatial classifier.

## CFA2. Exact common-row passage and the saturated selector

For each nonzero mark the displayed q is continuous in the base state.
Its action on a compact smooth test is dominated by C min(1,|w|^2),
and the omitted-annulus generator tends uniformly to zero. These are
the actual reasons the limiting martingale problem identifies the
prescribed row, rather than only a relaxed coefficient. On fixed
annuli the capped curvature integrands are continuous; their
supermartingale inequalities therefore pass through the inherited
TSC/CER compactness interface. The moment and overshoot envelopes
supply uniform integrability. The all-horizon diagonal uses the same
deterministic row on every restriction and does not presume uniqueness.

SSN changes only the active-branch algebra. There S_alpha(U)=e_i
exactly, so oddness of H gives

    e_i(q-k)DU <=-(lambda/2)|DU|+(a/4)alpha eta m0.

The two caps are flat in the remaining central band. The paired
factor one half gives c_*=(a/8) integral m0 nu. Thus threshold alpha
is sufficient and every NCF cap, source and curvature argument
continues to hold. The resulting complementary-row symbol error is
O(D_alpha(T))|eta|^sigma on the SAME law. No comparison with another
law follows just from that expected symbol estimate.

## CFA3. CWR: the old energy term has the correct coefficient

For W=U(1-U), let E_w be the sum of the two squared first increments.
Then DW=(1-2U)DU-E_w. Under a finite-annulus row change q_n,
the well drift is

    (1/2) integral_E (q-k)DW nu-Gamma_k U-d<M^c>.

Indeed substituting the identity in the finite-annulus drift of U
changes the apparent new Gamma_(q_n) term back to Gamma_k. This is
an algebraic identity under the NEW probability law; k is still a
predictable bounded multiplier, not its new compensator. The positive
comparison `Gamma_k>=lambda/(Lambda+lambda/2) Gamma_(q_n)` is valid.

The well is bounded above by 1/4 and below by -O_T-O_T^2. Its
initial mean is at most E|U0-I|. Thus the endpoint budget pays both
the full well curvature and the original U jump energy. Fixed-annulus
passage retains their SUM under a single compensator, not two
unrelated expected estimates.

The optional-bit proof correctly distinguishes entering the middle
interval, jumping over it, and starting on the wrong branch. The first
event is bounded by the well supermartingale, the second by the paid
square-jump energy, and the third by the initial deficit. Lower-level
stopping followed by a threshold limit handles cadlag suprema. This
proves optional control without assuming that U remains a
semimartingale after the full-mark limit. CWR does not claim U's full
unweighted curvature or its full BV source.

## CFA4. BPF: all-order positivity and the finite correction

Taylor's paired formula restricted to |w|<R is absolutely integrable
because integral_(|w|<R) w^2 nu(dw)=2R^(2-sigma)/(2-sigma).
After z=theta w its exact positive kernel is the one in BPF2.2.
The elementary antiderivative yields

    G_sigma(r)=r^(1-sigma)/[sigma(sigma-1)]
                    -1/(sigma-1)+r/sigma

for sigma!=1, and log(1/r)-1+r at sigma=1. The bounded,
logarithmic and power cases at zero match the lower bounds obtained
directly from the positive heat-mixture formula for j_(2-sigma).
This establishes the stated finite C_G in d=1 at EVERY sigma in
(0,2). The rescaling factor is R^(2-sigma) relative to j_(a,R).

For p=sigma/2, the Fourier identity

    x^p-x(1+x)^(p-1)
       =(1+x)^(p-1)-p integral_0^1(x+s)^(p-1)ds

has the stated sign. The inverse transform of the second integrand
is `s^(p-1/2) j_a(s^(1/2)v)` and has mass s^(p-1).
Multiplication by p and integration from zero to one give a positive
probability kernel. Hence the baseline correction really is a
bounded convolution of norm at most 2c c_sigma R^(-sigma), not an
unjustified symbol-only estimate. The residual tail contributes at
most twice its rate, namely 4(Lambda-c)R^(-sigma)/sigma.

Disintegration over (t,x) proves the local-in-spacetime TV bound and
exact equality of spacetime projections. The tag commutation is
literal multiplication by chi(t,x) through velocity-only operators;
the same scalar A works for both colors on their respective supports.

## CFA5. What these checks do not establish

NCF/SSN still pay action on one common field, not the generator on
arbitrary tests under a scalar comparison law. Their state continuity
is not uniform as alpha tends to zero. CWR's well has no unit anchor
gap of its own.

BPF retains `mu=J_(a,R)^(-1)rho_R` in time and transport. The exact
commutator multiplier is `-a R^2 xi eta/(1+R^2 eta^2)`, of principal
kinetic order at high frequency. Replacing mu by rho_R, treating the
source as NCF's O(alpha) source, or replacing the vertical potential
by a commuting tilted potential would each invalidate the application.
No phase-density, spatial-density or unrestricted Holder theorem is
certified by this audit.
