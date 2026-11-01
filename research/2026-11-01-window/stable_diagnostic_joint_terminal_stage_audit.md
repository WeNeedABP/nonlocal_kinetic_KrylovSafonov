# Independent audit of the joint focal stage law and terminal path limit

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Primary source: `root_common_field_terminal_velocity_graph.md`.
Audited git-blob SHA: `6c8bbaf18a621a38187ca2b426df55a379f8bd91`.
Requested scope: JFG5 finite-stage marginal identification and JFG6
actual process through T, including the exact coefficient regularity
needed from JFG4.
Verdict: NO_GAP_FOUND in this scope after the explicit C1-time wording
repair. Schedule and Riesz decoding are audited separately by another
reviewer; this receipt does not substitute for that review.

## JFA1. Coefficient regularity and the actual stage SDE

On a finite stage, the finitely many old Fourier multipliers are

    exp[-integral_(tau_n)^t |g(s)m+l|^sigma ds].

They are C1 in t, even when an old frequency crosses a directional
zero. Higher time smoothness can fail for noninteger sigma; the
revised source explicitly does not claim it. They are finite Fourier
polynomials in space. The inverse correction is supported where
the selected shifted modes remain uniformly away from zero, and
H_n' vanishes near the edges of its writing ramp. Thus q, rho and
a=q/rho are C1 in time and smooth periodic functions of (y,v) on
the one finite stage, with finite derivative bounds. The positive
denominator and 1/2<=a<=2 give a globally Lipschitz spatial multiplier
a^(1/sigma) there. These are precisely the hypotheses needed below;
no uniform derivative bound as n increases is required.

The real two-dimensional SDE has bounded spatially Lipschitz
coefficient a^(1/sigma)(g,1), driven by one real stable process.
Small driving jumps have finite squared Levy integral, so the
ordinary compensated Picard construction applies. Large driving
jumps are finitely many and can be interlaced. This gives the
actual strong stage solution and measurable stage solution maps,
despite the rank-one noise. On periodic smooth tests its generator
is exactly -a L_g. The change of scalar jump size contributes no
canonical drift because the intervening truncation annulus is
symmetric.

## JFA2. Weighted directional Sobolev estimate

After reversing the terminal problem, the equation is
u_t=-a L_g u. Add viscosity epsilon Delta, 0<epsilon<=1.
For each spatial derivative D^alpha u, pair with D^alpha u/a.
The leading dissipation is exactly
||L_g^(1/2)D^alpha u||_2^2, and the derivative of the weight costs
a bounded multiple of its weighted L2 energy.

For a lower differentiated term, write c=(D^beta a)/a and
|beta|>=1. Self-adjointness splits

    <c D^alpha u, L_g D^(alpha-beta)u>
      =<L_g^(1/2)(c D^alpha u),
                         L_g^(1/2)D^(alpha-beta)u>.

The commutator of L_g^(1/2) with c is L2 bounded. Indeed its
translation kernel has absolute operator bound controlled by

    integral min(|w|,1)|w|^(-1-sigma/2)dw,

finite because 0<sigma/2<1. The direction (g,1) is bounded on the
stage, and c has bounded value and first spatial derivatives.
Translations on the torus are L2 isometries, including irrational
directions. This proves the bound without transverse ellipticity.

Also L_g^(1/2) has order sigma/2<1, so

    ||L_g^(1/2)D^(alpha-beta)u||_2<=C||u||_(H^m),
                         |alpha|<=m.

Cauchy--Schwarz and Young therefore absorb any chosen small part of
the leading directional dissipation and leave C_m||u||_(H^m)^2.
The viscosity term is exactly of the form

    -2epsilon integral |grad D^alpha u|^2/a
      +2epsilon integral D^alpha u grad D^alpha u.grad a/a^2,

and is bounded by a negative gradient term plus
C epsilon||D^alpha u||_2^2. Its constants are uniform as viscosity
decreases. No derivative of g or L_g is taken in this energy.

As an independent alternative, the Fourier inequality in
stable_diagnostic_rank_one_smooth_duality.md gives
||L_gD^(m-j)u||_2<=eta||L_g^(1/2)u||_(H^m)+C_eta||u||_(H^m)
for j>=1. Its high-frequency ratio is
|gk+l|^(sigma/2)<(k,l)>^(-j), which tends uniformly to zero because
sigma/2<1. It gives the same energy bound even at a resonance.
I checked that companion's hypotheses match the actual JFG
coefficients just reconstructed.

## JFA3. Construction of the backward test and measure duality

For fixed positive viscosity, the heat-semigroup integral equation
is a direct construction. The order-sigma term loses sigma Sobolev
derivatives, recovered by the full heat kernel at cost
C_epsilon(t-s)^(-sigma/2). That singularity is time-integrable
because sigma<2, so Picard iteration works on successive short
intervals. Smooth coefficients and a smooth terminal test give
solutions in every fixed Sobolev space.

The preceding energies are uniform in viscosity at every integer
spatial order. The equation also bounds time derivatives two
Sobolev orders lower. Compact Sobolev embeddings and
Arzela--Ascoli therefore produce a limit continuous in time in
arbitrarily high lower Sobolev norms. Two additional uniform
orders make epsilon Delta u tend to zero. Continuity of a and
g makes the limiting right side continuous, yielding a C1-time,
spatially smooth solution of the exact backward equation. The
positive-jump maximum principle gives its boundedness. Full
ellipticity is nowhere required for this propagation of already
smooth tests.

Testing a narrowly continuous finite-measure forward solution
against that backward solution is legitimate by time-step
approximation, bounded total variation on the finite stage, and
uniform spatial derivative bounds. The two terms cancel by
self-adjointness of L_g. Thus the forward measure solution is
unique for its initial law. The actual SDE law and the explicit
positive rho satisfy precisely the same forward equation and
initial value; they have the SAME torus marginal at every
finite stage endpoint. This is not an inference from mere
strong uniqueness of the SDE, nor an appeal to an unproved
phase-density theorem.

## JFA4. Concatenation through T and the common physical field

All stages are driven by the same stable process. The resulting
predictable multiplier is bounded uniformly above and below, even
though its spatial derivative bounds may diverge with n.
Its compensated small-jump stochastic integral has a finite L2
bracket through T; its large-jump integral has finitely many jumps.
Extending the integrand at T gives a cadlag integral and no jump
at that deterministic time. The same holds after multiplying the
integrand by the bounded deterministic g for Y.

Therefore the actual stage endpoint laws converge to the law of
the actual terminal pair (Y_T,V_T). No weak-limit selection of a
different martingale law is involved. The time-T coefficient
assignment is irrelevant to the dt compensator.

For X=Y-gV, finite-variation integration by parts gives dX=Vdt.
The jumps cancel identically. Boundedness of each cadlag V path
on the finite interval gives gV->0, so X_T=Y_T. Substitution
Y_(t-)=X_t+g(t)V_(t-) yields the stated deterministic current-state
field a_n(t,x+g(t)v,v). Scalar stable scaling gives its exact
increment-even velocity row with the same fixed lower and upper
bounds; the symmetric truncation correction is zero.

This validates the actual-law interface used by the joint Riesz
decoding. It does not certify a positive-time occupation graph,
a retained-clock TGI information claim, or the original Holder target.

