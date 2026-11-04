# A heavy-tail observation compares all actual short kinetic futures

Date: 2026-11-04. Author: `/root`.
Status: complete auxiliary estimate, awaiting independent audit.
Abbreviation: HOC. This strengthens PTR by a relative-generator bound.
It gives two-sided comparisons of spatially OBSERVED tagged laws, not
unobserved densities or a target regularity theorem.

## HOC1. A smooth heavy-tail kernel has bounded relative stable generator

Fix d>=1, `0<sigma<2`, and `0<beta<=sigma`. Define

\[
 p_\beta(z)=c_{d,\beta}(1+|z|^2)^{-(d+\beta)/2},\qquad
 p_{\beta,\ell}(z)=\ell^{-d}p_\beta(z/\ell),\quad\int p_\beta=1.
                                                        \tag{HOC1}
\]

There is a finite constant C depending only on d,sigma,beta such that

\[
 \boxed{\quad
 \int_{\mathbb R^d}|p_\beta(z+w)+p_\beta(z-w)-2p_\beta(z)|
                  |w|^{-d-\sigma}dw\le C p_\beta(z).
 \quad}                                                 \tag{HOC2}
\]

Here is a direct proof that includes the full tail. Put
`R=(1+|z|²)^{1/2}>=1`. For `|w|<=R/2`, the function
`(1+|z+theta w|²)^{1/2}` stays between R/2 and 3R/2. Its density and
second derivative bounds therefore give

\[
 |\delta_w^2p_\beta(z)|\le C p_\beta(z)|w|^2/R^2.
                                                        \tag{HOC3}
\]

Integration on this ball is at most `C p_beta(z)R^{-sigma}`. On the
complement, the `2p_beta(z)` contribution has the same bound. For either
translated density, use only its probability mass:

\[
 \int_{|w|>R/2}p_\beta(z\pm w)|w|^{-d-\sigma}dw
                      \le C R^{-d-\sigma}.
                                                        \tag{HOC4}
\]

Since `p_beta(z)=c R^{-d-beta}` and beta<=sigma, HOC4 is at most
`C p_beta(z)`. This proves HOC2. In particular no finite beta moment,
let alone a finite second moment, of the observation is needed.

Scaling gives

\[
 \int|\delta_w^2p_{\beta,\ell}(z)|\nu(dw)
                \le C\ell^{-\sigma}p_{\beta,\ell}(z),
           \qquad\nu(dw)=|w|^{-d-\sigma}dw.             \tag{HOC5}
\]

For any even row `0<=k(w)<=Lambda`, its centered generator hence has

\[
                 |L_kp_{\beta,\ell}(z)|
                    \le C\Lambda\ell^{-\sigma}p_{\beta,\ell}(z).
                                                        \tag{HOC6}
\]

This is a pointwise inequality for EVERY row and center. A lower
ellipticity bound is not required here. The restriction beta<=sigma
is substantive: a lighter polynomial tail does not satisfy this
particular full-tail relative bound in general.

## HOC2. Conditional comparison for an arbitrary actual future

Let tau be deterministic and rho<=tau a stopping time. Consider any
existing conservative kinetic continuation from the tagged birth
`(I,X_rho,V_rho)` whose actual future characteristics satisfy:

- `X'=V`;
- no continuous velocity martingale;
- zero symmetric-truncation drift;
- an even predictable jump compensator bounded above by
  `Lambda nu(dw)dt`.

The row may depend on all retained and newly generated history,
including I. Define the deterministic-in-time focal coordinate along
this future by

\[
 Z_t=X_t+(\tau-t)V_t,\qquad
 Y=Z_\rho=X_\rho+(\tau-\rho)V_\rho.
                                                        \tag{HOC7}
\]

Kinetic integration by parts gives
`dZ_t=(tau-t)dV_t`, with no transport drift. For
`g_t=p_(beta,ell)(y-Z_t)`, HOC5--6 imply the actual drift inequality

\[
 -a(t)g_t\le\operatorname{drift}(g_t)\le a(t)g_t,
 \qquad a(t)=C\Lambda\ell^{-\sigma}(\tau-t)^\sigma.
                                                        \tag{HOC8}
\]

Indeed, scale each physical mark by tau-t. Its stable reference
measure acquires exactly the factor `(tau-t)^sigma`; evenness keeps
the truncation drift zero. At t=tau the increment coefficient is zero.

The bounded smooth test has integrable generator on the finite strip.
Localizing if necessary and then using boundedness pays the conditional
Dynkin formula. Multiplication by
`exp(-integral_rho^t a)` and `exp(+integral_rho^t a)` gives respectively
a supermartingale and a submartingale. Since g_rho=p_(beta,ell)(y-Y),

\[
 \boxed{\quad
 e^{-A_\rho}p_{\beta,\ell}(y-Y)
 \le E[p_{\beta,\ell}(y-X_\tau)\mid\mathcal F_\rho]
 \le e^{A_\rho}p_{\beta,\ell}(y-Y),
 \quad
 A_\rho=\frac{C\Lambda(\tau-\rho)^{1+\sigma}}
                              {(1+\sigma)\ell^\sigma}.
 \quad}                                                 \tag{HOC9}
\]

Versions may be chosen simultaneously for all y: first take a countable
dense set, then use continuity and the bounded derivative of the
convolution kernel. For a random stopping rho, conditional on the
birth history its time is already known, so the displayed integrating
factor is legitimate. It does not reveal future noise.

Thus a genuinely adapted future has a uniform TWO-SIDED density
comparison after this ONE independent spatial observation. This is
not an estimate for its unobserved position law.

## HOC3. Comparisons of two future laws with the same tagged birth

Fix a time length h_0 and put

\[
                  \ell=h_0^{(1+\sigma)/\sigma}.          \tag{HOC10}
\]

Let `tau-h_0<=rho<=tau`. Start two honestly constructed continuations
from the SAME original random tagged birth and retained history, with
upper characteristic bounds Lambda_0 and Lambda_1. Their existence
and actual admissibility are premises. HOC9 gives, for a structural C,

\[
 C^{-1}q_i^0(y)\le q_i^1(y)\le C q_i^0(y),\qquad i=0,1,
                                                        \tag{HOC11}
\]

where

\[
 q_i^j(y)=E[1_{\{I=i\}}p_{\beta,\ell}(y-X_\tau^j)].
                                                        \tag{HOC12}
\]

One may choose C to be `exp(C_*(Lambda_0+Lambda_1))`. To prove HOC11,
compare each conditional density to the SAME kernel centered at Y,
then multiply by `1_{I=i}` and average the unchanged birth population.
The futures need not be coupled to one another, independent of I, or
Markov in the phase variables. They need not use the same multiplier.

Every nonnegative loss of the tag and observed position consequently
transfers with this same factor. In particular their own polynomial-
observation Bayes risks obey

\[
             C^{-1}R^0_{\beta,\ell}\le R^1_{\beta,\ell}
                                      \le C R^0_{\beta,\ell}.
                                                        \tag{HOC13}
\]

For example, apply HOC11 to the squared loss for the optimal posterior
under law zero. Its expectation under law one bounds the latter's
minimal squared loss from above. Reverse the roles for the other
inequality. This does not identify the two posterior functions.

If law zero is the original actual future, define its deterministic
posterior and common smooth terminal test by

\[
 b(y)=\frac{q_1^0(y)}{q_0^0(y)+q_1^0(y)},\qquad
                    F=p_{\beta,\ell}*b.                 \tag{HOC14}
\]

Writing r=R^0_(beta,ell), binary linearity and HOC11 give

\[
                  E|F(X_\tau^0)-I|=2r,\qquad
                  E|F(X_\tau^1)-I|\le 2C r.             \tag{HOC15}
\]

The same original posterior is used on both laws in HOC15. All full
jump tails are included in HOC2 and the exponential comparison; none
is deleted as a good-event restriction.

## HOC4. A Gaussian-to-heavy-tail posterior risk bound

The observation has tail mass at most `C K^{-beta}`. On `|z|<=K ell`,
its density is at most `C K^d g_(K ell)(z)`. Exactly the binary
squared-loss comparison of PTR2 therefore gives, for every prior,

\[
 R^p_{\beta,\ell}\le C K^d R^G_{K\ell}+C K^{-\beta},
                          \quad K\ge1.                  \tag{HOC16}
\]

Now use the OWN GRB/UCT input
`integral R^G_(e^{-s})(t)dt<=C_* omega(s)` for
`s>=s_*`, `alpha s<=1+sigma`. Put

\[
 S=\log(1/\ell),\quad\Omega=\omega(S/2),\quad
                        K=\Omega^{-1/(d+\beta)}.        \tag{HOC17}
\]

For all sufficiently large S, `K ell<=e^{-S/2}`. Gaussian risk is
nondecreasing in width. If `alpha S<=1+sigma`, integration of HOC16
on a fixed positive-length selection interval J gives

\[
        \int_J R^p_{\beta,\ell}(t)dt
                          \le C\omega(S/2)^{\beta/(d+\beta)}.
                                                        \tag{HOC18}
\]

Thus choose ONE deterministic tau in J using the original law, before
any replacement future or reference is chosen, with

\[
                    r\le C\omega(S/2)^{\beta/(d+\beta)}.
                                                        \tag{HOC19}
\]

All derivatives of p_beta are integrable, so F in HOC14 has
`||D^mF||_infty<=C_m ell^{-m}`. It also has a uniformly bounded
`C_x^(alpha/(1+sigma))` seminorm under `alpha S<=1+sigma`, as in
PTR14. These are precisely the smooth/fractional terminal interfaces;
no new equation for F is asserted.

The largest beta permitted by HOC2 is beta=sigma. This gives the
strongest exponent in this particular comparison:

\[
 \boxed{\quad
 E|F(X_\tau^1)-I|\le
       C\omega(S/2)^{\sigma/(d+\sigma)},\qquad
 S=\frac{1+\sigma}{\sigma}\log(1/h_0).
 \quad}                                                 \tag{HOC20}
\]

On the TSC law's own population this is
`C S^(-sigma/(2(d+sigma)))`. On the original MRP population it is
`C (L(S/2)/S)^(sigma/(2(d+sigma))`, with the inherited logarithmic
factor L. The new future need satisfy only its own displayed fixed
upper characteristic bound, not the original sharp-field source or
energy estimates. Those are used only through the original risk
input in HOC18.

## HOC5. Reference purity and the exact signed entropy strip

Any deterministic additive reference in the fixed stable interval is
one admissible replacement future. Its backward expectation u^a of
the COMMON terminal F consequently satisfies

\[
 \sup_{\rho\in[\tau-h_0,\tau]}E|u^a(\rho,X_\rho,V_\rho)-I|
                                    \le C r,            \tag{HOC21}
\]

uniformly over original stopping times in the strip and over references
chosen after tau and F. This is a supremum of expectations. No pathwise
supremum estimate is claimed.

For CTE/PTR's exact signed entropy excess, its actual Dynkin identity
and the elementary endpoint bound for phi_i^delta give

\[
 \left|\int_{\tau-h_0}^\tau e_\delta^a(t)dt\right|
              \le\delta+C r\log\frac{1+\delta}{\delta}.
                                                        \tag{HOC22}
\]

The earlier buffered positive excess in FBC is unaffected. As before,
HOC22 controls the absolute value of the SIGNED integral, not the
integral of absolute drift or the positive heat separately.

One first fixes the desired final error, then delta, then h_0 small
enough using HOC19, and finally alpha with `alpha S<=1+sigma`. At fixed
h_0, HOC19 is not an error tending to zero as alpha tends to zero alone.

## HOC6. Scope, provenance, and the remaining bridge

This companion strengthens PTR's tail-split estimate. PTR remains valid
with its original heavier-exponent observation, but HOC's beta=sigma
kernel has the bounded relative generator needed for linear risk
transfer. Earlier repository Student-five or quadratic-potential
calculations use different tails and are not silently substituted here.

Inputs: the GRB/UCT same-population risk bound, and CTE's already audited
signed Dynkin ledger. The conditional density comparison HOC9 and its
consequences HOC11--22 are derived here without an external heat-kernel
theorem, unobserved density assertion, or future-conditioned compensator.
The summary index was searched for a prior relative-generator/observed-
density comparison; none of the located entries states this result.

The fixed exponential comparison constant is uniform only when
`h_0^(1+sigma)/ell^sigma` is bounded. Applying HOC9 over a macroscopic
time while sending ell to zero incurs the displayed exponential cost.
It cannot be called a uniform comparison at arbitrarily fine resolution.

Neither HOC nor PTR proves overlap of the original incoming tagged
states or pays FBC's earlier buffered signed excess. Even this improved
terminal error is a negative power of `log(1/h_0)`, and by itself need
not be smaller than an independently obtained communication probability
that is a power of h_0. The exact unrestricted target remains open.
