# For sigma>=1, pure phase singularity needs no focal time dependence

Date: 2026-10-28. Authors: `/root/audit_new`, with `/root` supplying
the critical-order full-phase extension in TIP4.
Status: complete auxiliary extension; independent audit requested.
Dependencies: HPS shell-resonance proof and SSP smooth-shell refinement.
This is an adjoint-occupation statement, not a classical Holder
counterexample or a spatial-tag construction.

## TIP1. First-order finite fluxes are lower order in the resonance test

Let `1<sigma<2`, and let L_psi be the one-dimensional smooth-shell
generator from SSP. Suppose finite measures mu>=0, F, J on an interior
time strip times the circle satisfy

    partial_t mu=kappa L_psi^* mu-partial_y J+F,     (TIP1.1)

where kappa>0 is constant and F,J may be signed. Then mu is purely
singular with respect to spacetime Lebesgue measure.

Indeed repeat HPS with the test
`phi(t,y) exp(i n_j y)/(kappa n_j^sigma)`. The new flux term has
absolute value at most

    C_phi (n_j^(-sigma)+n_j^(1-sigma)) |J|(strip),

which tends to zero precisely because sigma>1. All other terms are
exactly those in HPS: a nonzero constant resonance, uniformly bounded
high-frequency coefficients, an o(1) product commutator, and the
legitimate L1(mu) extension of smooth tests. The proof that the AC
part vanishes therefore applies unchanged. Local finite fluxes suffice
after an interior time cutoff. No differentiability of J is required.

## TIP2. One time-independent, smooth off-diagonal kinetic coefficient

For this section allow `1<=sigma<2`. Fix a constant c>0 and define

    k_kin(x,v,w)=a+e sum_(j>=1)
              cos(n_j(x+c v)) psi(n_j c w),         (TIP2.1)

with the SSP choices `a=(lambda+Lambda)/2`,
`e=(Lambda-lambda)/2>0`, `n_j=M^j`, `M>=3`, and even nonzero
`0<=psi<=1` compactly supported in `1<|w|<2`.

This coefficient is time-independent, Borel, increment-even, and lies
between lambda and Lambda. It is C-infinity in `(x,v,w)` wherever
`w!=0`, because the shell sum is locally finite there. Derivatives
uniform as w approaches zero are not asserted.

Actual conservative kinetic laws exist from any prescribed smooth
compact phase initial density. To see this directly, retain the first
N shells, use the additive velocity Levy baseline with multiplier

    a-e sum_(j<=N)psi(n_j c w),

and add the nonnegative finite-rate corrections

    e sum_(j<=N)[1+cos(n_j(x+c v))]psi(n_j c w).

Marked Poisson interlacing with additive kinetic motion constructs the
finite actual law. Stable characteristic bounds give tightness of V
and of `X=X_0+integral V dt`. For every compact smooth phase test,

    ||(L_infinity-L_N)phi||_infinity
       <=C ||D_v^2 phi||_infinity
                      sum_(j>N)(c n_j)^(sigma-2) ->0.

Finite generator images are continuous; the uniform tail convergence
passes their martingale identities to a path-law limit, exactly as in
HLP/HLS. The same stable truncation estimates exclude an additional
continuous martingale part and retain the zero symmetric drift.
Thus the limit has the actual characteristics of TIP2.1.

When sigma>1 and the initial velocity is bounded, these actual laws
have finite first velocity moment on each finite time interval. One
may split at jump size one: the small-jump compensated martingale has
bounded second moment, while the expected sum of absolute large jumps
is finite because `integral_(|w|>1)|w|nu(dw)<infinity`.

## TIP3. Project to Y=X+cV and apply the finite-flux theorem

Here again assume sigma>1. For ANY actual law of TIP2.1 with locally integrable first velocity
moment, set `Y=X+cV` and project it modulo `2pi`. Its finite projected
occupation and momentum measures are

    mu(dt,dy)=dt Law(Y_t mod 2pi)(dy),
    J(dt,dy)=dt E[V_t delta_(Y_t mod 2pi)(dy)].

Its velocity jumps induce jumps `u=cw` in Y. Stable change of variables
gives the generator `c^sigma L_psi` in that coordinate, while its
continuous transport is `V_t dt`. Thus the exact projected equation is

    partial_t mu=c^sigma L_psi^*mu-partial_y J.      (TIP3.1)

The weak tests depending on Y have bounded value and bounded first
two phase derivatives. Their transport derivatives grow at most
linearly in |V|, so the just-established first-moment bound justifies
them by phase cutoffs and dominated convergence. This avoids assuming
compact phase support after positive time.

TIP1 applies with `kappa=c^sigma`, proving pure spacetime singularity
of mu. Let N be a null Borel carrier for it. Then the entire kinetic
occupation is supported on

    {(t,x,v): (t,(x+c v) mod 2pi) in N}.

This set is Lebesgue-null in `(t,x,v)` by Fubini and the derivative one
of `x+c v` in x. Hence the FULL phase occupation is purely singular on
every positive interior time strip.

The construction starts from a smooth compact phase density and uses a
single time-independent coefficient with arbitrarily small strict
contrast. It requires neither a focal clock nor a singularity in time
of the coefficient. In this variant no independent V_0 convolution
formula is available, so no spatial-density assertion is made.

## TIP4. Full phase singularity at the critical order, without a first moment

The full phase conclusion has a stronger local proof valid for EVERY
`1<=sigma<2`, with no global velocity moment. Let eta be a nonnegative
kinetic forward measure for TIP2.1 with finite total mass on each
bounded interior time strip, allowing a locally finite signed zero-order
source. This includes every probability occupation measure; it avoids
an unstated tail condition for an arbitrary infinite-mass Radon measure.
For a smooth compactly supported
phase-time test phi, test the equation with

    phi(t,x,v) exp(i n_j(x+c v))/(c n_j)^sigma.

The velocity product commutator is lower order exactly as in HPS3,
with the phase derivatives of phi in v; its normalized sup norm tends
to zero. Time and transport derivatives falling on phi also vanish
after normalization. The derivative falling on the oscillatory factor
is retained. The resulting identity is

    integral phi B_j d eta ->0,
    B_j(t,x,v)=d_psi+R_j(x+c v)
                 -i c^(-sigma)n_j^(1-sigma)
                                   v exp(i n_j(x+c v)).       (TIP4.1)

Here `d_psi>0` and R_j have SSP/HPS's uniformly bounded l1 high-frequency
expansion. On every compact velocity region the B_j are uniformly
bounded for sigma>=1. Therefore, using smooth approximation supported
in one slightly larger compact set, TIP4.1 extends to bounded Borel
tests supported on any fixed compact interior phase-time set.

Decompose eta into its AC and singular parts with respect to full
`dt dx dv`, and choose a Borel set A carrying the AC part but of zero
singular-part mass. Use the test `1_A theta(t,x,v)` for a nonnegative
compact smooth theta. The R_j term on the AC part tends to zero by
Riemann--Lebesgue after changing variables to `Y=x+c v`: integrating
theta times the density in t,v gives an L1 function of Y. The final
oscillatory term has the same property, with an additional bounded v
factor on the support of theta. Its prefactor is bounded for sigma>=1
(and tends to zero when sigma>1). Thus

    d_psi integral theta d eta_ac=0.

Exhausting compact sets proves `eta_ac=0`. In particular, the actual
law constructed in TIP2 has purely singular phase occupation also at
the critical order sigma=1. No projected momentum flux, first moment,
or fixed-time singularity assertion was inserted into this argument.

At sigma=1 this does not show that the Y marginal is itself singular:
the conditional velocity factor in the projected transport term need
not have the Riemann--Lebesgue property relative to that marginal's AC
part. The argument deliberately decomposes the FULL phase measure,
where ordinary full-dimensional AC makes the Fourier step legitimate.

## TIP5. Scope

The projected finite-flux argument TIP1 fails at sigma<=1, but TIP4
retains the critical transport oscillation and proves full phase
singularity at sigma=1. For sigma<1 that coefficient is unbounded, so
the local dominated-oscillation proof does not apply. The earlier focal
construction covers those orders by exactly cancelling transport.
Setting c=0 would remove the jump operator in the projected
coordinate, so the result cannot be converted into a purely spatial
singularity assertion. The missing all-time spatial-label rigidity
and the authoritative classical regularity target remain open.
