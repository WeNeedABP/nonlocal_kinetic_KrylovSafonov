# Root audit of the sharp normalized-regression clock and literal source

Date: 2026-11-17 UTC. Auditor: /root.
Verdict: **NO_GAP_FOUND in the scoped results.**
Target: NRC26 v1, `notes/fourier_sharp_normalized_regression_clock_and_literal_source.md`,
blob `985fd15e9f4a02040eba2fe1c1e194ef4d24a899`.
This is an internal written mathematical audit, not formal verification.

## Sources and exact algebra

I read the complete frozen NRC26 note and reread NVR26 v1
`9076534d2c74641282dcd294fae3d4d1a6f0c625` in full.
KCS26 v2 `0122ccf44a308c0f833da3ceb8aa4bbbf0fd6cf9` and MAL26 v2
`339fb2fb8f461747a991a78c011f0af2b1660066` were inspected earlier in this
same window; their full last-mark and small-segment proofs are retained.

Writing A=1+rho and c=(A Sigma+zeta I)b gives exactly

    p-E_y(tilde_e)^2
      =A(A-1)b^T Sigma b+(2A-1)zeta|b|^2>=0.

This holds already at rho=0, with positive zeta. It directly sharpens
NVR's weaker raw-risk comparison; no limiting interchange is needed.
Substitution into the two full-natural Young inequalities gives the
stated clock 4C_L/A and the retained work coefficient 2/A-1.
All physical receiving marks and the actual reset occur once.
For positive rho, scalar-risk coercivity still has factor rho/(1+rho);
the improved collision clock does not alter that separate fact.

NRC7 is identical to NVR's full three-term transport identity.
At zero penalties the conditional normal equations remove the
intercept and velocity-mean terms, leaving the displayed residual
third-pressure current. It is unsigned.

## Fixed-observation endpoint and genuine product-birth edge

For fixed epsilon and a positive physical-age buffer, MAL supplies a
strict every-output covariance floor. The Student score bounds
partial Sigma in the covariance quadratic form, and partial c in
the same dual metric. Thus b and partial b have the stated bounds,
uniformly in the disappearing Euclidean ridge. The actual p_0>3
moment pays transport localization; ordinary work and second moments
pay the full jump products. This passes the ledger at fixed epsilon,
not at zero spatial noise.

I separately checked NRC's short-age extension. Fix r_*=1/8 and
h_*=c epsilon/r_*. For age at least h_*, the single-annular
same-parent argument gives covariance at least c epsilon I.
For age a<h_*, the initial product receiver has weight

    eta(v) k_epsilon(y-x-a v).

A shift |v'-v|<=r_*/4 changes this weight by bounded factors because
eta has bounded logarithmic derivative and a r_*/epsilon<=c.
For any affine square, integration over this whole velocity ball
has a fixed variance c r_*^2|xi|^2. Fubini therefore compares its
integral against the original full weight and yields the same
lower affine bound for every intercept.

The killed small suffix is legitimate here: small-segment martingale
moments and the bounded local killing rate make its good event have
a fixed positive probability, uniformly in the initial velocity.
Its positional change costs only a bounded Student likelihood ratio.
Apply the positive-part affine inequality BEFORE kernel lower bounds,
and choose the structural small c so that the quadratic velocity
error is absorbed. The upper output mass is controlled by the same
baseline weight. The whole last-large components satisfy the existing
KCS receiver-hole argument. Mixture of components with a common
lower bound for every affine center preserves that bound.
Consequently the fixed-epsilon c epsilon floor includes the genuine
birth edge and positive mixtures of genuine product continuations.
It says nothing about uniform inverse control as epsilon vanishes.

The eta moment assumptions are retained. In dimensions where they
fail, an exact fixed-dimensional native rebuild must precede use;
the proof does not project a transformed process from another dimension.

## Literal source

At fixed current optimizer, variation of m Sigma gives the test
(V-vbar_nu) tensor (V-vbar_nu). Thus NRC11--12 are the complete
source envelope. Under incoming B, decompose V-vbar_nu as
(V-vbar_B)+(vbar_B-vbar_nu). The centered cross term vanishes.
The quadratic regression loss at B splits into its own optimized
value plus the nonnegative D_B refit. The remaining rho term is
exactly rho m_B[b dot(vbar_B-vbar_nu)]^2. This reconstructs NRC13--15,
including its sign and the genuine original-parent identity.
The true reset inside Q is distinct from this declared additional
renewal source; no double reset is made.

## Limit of the result

The sharper collision clock removes an unnecessary obstruction in
NVR's estimate. It supplies neither a sign nor a uniform payment
for the third-pressure transport or old-parent source. The fixed
raw observation, actual future harmonic field, birth identity,
moment assumptions and physical endpoints all remain material.
The exact unrestricted Holder target remains unresolved.
