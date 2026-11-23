# Independent audit of AFV35 — coloured annular flux variance

20 November 2026. Reviewer: `/root`.

Candidate: `notes/alternative_annular_flux_variance_and_normalization_debit.md`,
exact Git blob `98b0ad988d3067d5c6462ea705ff83bdb84d5929`.
Input matrix construction: SFM35,
`cf32df9ddcd9239de485f8940848088c959eabf6`.

**Verdict: NO_GAP_FOUND in the stated velocity-only, original-source
coloured variance/Fisher theorem.** The uncoloured coefficient logarithm
retains its scale divergence. The joint kinetic spatial-observation
variance and the physical two-solution current are not proved by this note.
This is a written mathematical review, not formal verification.

## 1. Reconstructed positive observation and annular derivative

For a unit direction xi, the scalar segment weight is nonnegative:
`k_z(w) (xi.w)^2 (1-theta)`. Its total mass is finite and comparable to
`e^(2-sigma)` times the original source mass. The same record carries
the three labels `1,g,g^2`; no receiving label is substituted. The
observed velocity is `v+theta*w` plus a Gaussian of covariance `e^2 I`.

Polar integration of the ORIGINAL cutoff `|w|<=e` gives its annular
derivative `e^(1-sigma) k_z(e omega)(xi.omega)^2`. This holds for almost
every e by absolute continuity of the radial integral, without a radial
derivative of k. Separately, differentiation of the Gaussian gives
`partial_e rho_e=e Delta rho_e`. Thus each of Q, q, r satisfies exactly
the heat equation plus its own positive annular moment source.

The formula is local in the unblurred original base `(t,x)`, including
any retained history. All three source terms use the same original row.

## 2. Reconstructed variance equation and its sign

For `b=q/Q` and `V=r-q^2/Q`, direct quotient differentiation gives

    (partial_e-e Delta)V
       =2e Q|grad b|^2 + S_2-2b S_1+b^2 S_0.

The last expression is the integral of `(g-b)^2` against the newly
injected annular record measure, hence is nonnegative. Its centre is
the OLD full posterior b; changing that centre without its additional
term would not be the same identity.

Writing beta=2-sigma and multiplying by `e^(-beta)` adds exactly
`-(beta/e)Vbar`. The candidate keeps this negative normalization term
and does not claim that the positive annular source cancels it pointwise.

## 3. Original receiving energy really pays the endpoint variance

Conditional expectation minimizes the error in the fixed positive
observation. The competitor `g(t,x,y)` is legitimate because the
original x is retained. The elementary Gaussian shift bound

    rho_e(u-a)<=C rho_(sqrt(2)e)(u),       |a|<=e,

follows by completing the square; its constant is uniform on that range.
The integral of `|w|^2 nu(dw)` over the original small-mark ball is
`C e^beta`. The remaining Gaussian is bounded by
`C e^sigma |u|^(-d-sigma)` on the whole velocity space, including the
tail. The ORIGINAL lower row bound therefore yields

    integral Vbar_e <= C e^sigma E_g.

No density assumption on the original source and no spatial modulus of
g has entered. This is the decisive distinction from an unproved joint
spatial-observation fidelity estimate.

The same competitor, before minimizing, also bounds the squared error
of the flux posterior b against the actual receiver g(y). Pairing the
Gaussian shifts at w and -w gives the lower bound `Qbar_e>=c P_e`:
the paired exponential contains a cosh at least one, while
`exp(-theta^2 |w|^2/(2e^2))>=exp(-1/2)`. Integrating the angular square
then gives the stated lower constant in every unit projection.

## 4. Integrated scale estimate and endpoints

On a compact positive e interval, finite segment mass, bounded labels,
and Gaussian score moments justify the integrated identity by spatial
cutoffs and approximation. In particular the required score integrals
are finite even if the original velocity law has no first moment: the
score here is the independent Gaussian observation noise, with the
bounded segment shift included. The heat divergence has zero full-space
integral in this limiting calculation.

Integrating the variance equation gives the candidate's exact identity
(10). Its lower endpoint is nonnegative and is bounded above by
`C e0^sigma E_g`, so tends to zero. The normalization debit is bounded by

    beta integral_0^e1 e^(-1) integral Vbar_e de
       <= C (beta/sigma)e1^sigma E_g.

All dissipations are nonnegative. Monotone passage in the lower endpoint
therefore proves (11), including the annular prediction variance and
the flux-posterior Fisher term. There is no logarithmic loss for this
common original field label. Summing finitely many scalar projections
is allowed; assigning one posterior to every matrix entry is not.

## 5. Uncoloured logarithm: independent check of the obstruction

For `B=Qbar/P`, with P satisfying the heat equation without annular
injection, differentiating `integral P log B` and integrating by parts
gives

    F'=e integral P|grad log B|^2
          +integral Sbar_0/B -(beta/e)M0.

The signs agree with the candidate. Jensen and the lower matrix bound
bound F uniformly, but leave the explicit logarithmic scale debit.
For a constant original row and a point input, changing variables
`w=e zeta`, `y=e u` gives `B_e(y)=B_1(y/e)`. The positive mixture of
shifted Gaussian likelihoods is nonconstant. Its logarithmic derivative
is bounded by one because it is an average of `theta*zeta` with
`|theta*zeta|<=1`. Thus the weighted Fisher is a strictly positive
constant divided by e, exactly as (17) claims.

This is a valid diagnostic of the manufactured coefficient. It does
not refute a regularity theorem, and it cannot be removed by importing
the coloured endpoint estimate for a different latent quantity.

## 6. Scope that must remain attached to the result

The theorem is on one unchanged original spatial fibre, with all
original velocity receivers in E_g. It does not pay the variance after
a spatial blur, prove a kinetic continuity law for a new carrier,
control an uncoloured coefficient-score entropy uniformly down to
zero, or remove physical birth/exit terms. The candidate explicitly
retains those obligations. Within that scope, the all-scale coloured
estimate is a supported new result and can be used in the next
regularisation calculation.
