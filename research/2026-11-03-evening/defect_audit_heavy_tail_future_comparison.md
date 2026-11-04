# Independent audit of heavy-tail comparisons of actual short futures

Date: 2026-11-04. Auditor: `/root/defect`.
Verdict: **NO_GAP_FOUND at the exact auxiliary scope below.**

Full sources read and reconstructed:

- `root_heavy_tail_conditional_density_comparison.md` (HOC), Git blob
  `f48f8b8558ed459614e476a29af5af268e0f3ce5`.
- `root_polynomial_terminal_risk_transfer.md` (PTR), Git blob
  `a7ddfe3c11b2b6219752a3977c873904e1a04984`.

HOC is the stronger transfer statement. PTR's truncated-moment
argument is independently valid, but HOC replaces its fractional-power
loss in the original terminal risk by a fixed linear factor. Neither
note obtains an unobserved density comparison, transfers a rough sharp
profile, changes the incoming tagged population, or proves the target.

## A1. The full-tail relative-generator estimate

Write `R=(1+|z|^2)^(1/2)` and
`p_beta(z)=c_(d,beta) R^(-d-beta)`, with `0<beta<=sigma<2`.
The map `z -> (1+|z|^2)^(1/2)` is one-Lipschitz. Consequently, on
the whole segment `z+theta w`, `|w|<=R/2`, its value belongs to
`[R/2,3R/2]`. Direct differentiation gives

\[
 \sup_{|y-z|\le R/2}\|D^2p_\beta(y)\|
                         \le C p_\beta(z)R^{-2}.
\]

The integral remainder for the centered increment then bounds its
small-mark part by

\[
 C p_\beta(z)R^{-2}\int_{|w|\le R/2}|w|^2\nu(dw)
                         \le C p_\beta(z)R^{-\sigma}.
\]

On `|w|>R/2`, the `2p_beta(z)` term has the same bound. Each translated
density contributes at most

\[
 \sup_{|w|>R/2}|w|^{-d-\sigma}
                     \int p_\beta(z\pm w)dw
                  \le C R^{-d-\sigma}\le C p_\beta(z).
\]

The last inequality is exactly where `beta<=sigma` is used. It
includes receiving points near the origin when z is far away; no
tail of the translated density has been incorrectly discarded. The
scaling factor for width ell is `ell^(-sigma)`. Taking absolute
centered differences before applying any even row `0<=k<=Lambda`
therefore proves HOC2--6 for every such row, including history-dependent
rows at an actual pre-jump history. No lower row and no observation
moment are needed.

## A2. The focal coordinate and a stopping birth

For deterministic tau and an actual kinetic continuation from a stopping
birth rho, the semimartingale integration-by-parts identity is

\[
 Z_t=X_t+(\tau-t)V_t,\qquad dZ_t=(\tau-t)dV_t.
\]

There is no residual transport term. Under the stated absence of a
continuous velocity martingale and zero symmetric-truncation drift,
the jump generator of `p_(beta,ell)(y-Z_t)` is the centered generator
with marks `(tau-t)w`. The full reference measure scales by
`(tau-t)^sigma`; evenness cancels every finite annular truncation
correction. Thus its predictable drift b_t satisfies

\[
 -a(t)g_{t-}\le b_t\le a(t)g_{t-},\qquad
 a(t)=C\Lambda\ell^{-\sigma}(\tau-t)^\sigma.
\]

The bounded smooth kernel has bounded integrable full generator on
this finite strip. Localized Dynkin martingales consequently pass to
the conditional formula without a velocity first-moment assumption.
Equivalently, `exp(-integral_0^t a)g_t` is a supermartingale and
`exp(+integral_0^t a)g_t` is a submartingale. Boundedness of g and of
the finite deterministic integrating factors pays optional sampling at
rho and tau. Conditional on the birth sigma field, rho and its remaining
integral of a are known. This proves both sides of HOC9 with

\[
 \int_\rho^\tau a(t)dt
       =\frac{C\Lambda(\tau-\rho)^{1+\sigma}}
                         {(1+\sigma)\ell^\sigma}.
\]

A countable dense set of y followed by the uniform kernel derivative
bound gives a simultaneous continuous version in y. There is no
conditioning of a compensator on future small-displacement events.

## A3. The same tagged birth is essential and is retained

At `ell^sigma=h_0^(1+sigma)` and `tau-h_0<=rho<=tau`, HOC9 compares
each honestly constructed future's conditional observed density to
the same kernel centered at
`Y=X_rho+(tau-rho)V_rho`, with a structural exponential constant.
Multiplication by the birth-measurable indicator `1_(I=i)` and averaging
the unchanged incoming law gives HOC11 separately for both i.

The future coefficients may depend on I and on arbitrary retained or
newly generated past. Neither equality of state feedbacks nor a
Markov property is used. Existence and admissible characteristics of
each future remain explicit premises. An externally reweighted birth
population would require its own domination factor and is not covered
without it.

If `q_i^j` are the two observed tagged densities, their two-sided
domination transfers every nonnegative measurable loss `L(i,y)`.
Using the optimal squared-loss posterior of one law as a competitor
for the other proves HOC13. For the original posterior b and the
common test `F=p_(beta,ell)*b`, evenness of p and binary linearity give

\[
 E|F(X_\tau^0)-I|
   =\sum_i\int |b(y)-i|q_i^0(y)dy
   =2\int\frac{q_0^0q_1^0}{q_0^0+q_1^0}dy=2r.
\]

The corresponding loss for the replacement future is at most `2Cr`.
This proves HOC15 on the new actual law, while using the same
deterministic posterior. It does not identify its own posterior with
the old one.

## A4. Posterior-risk comparison and the exact limit order

On `|z|<=K ell`, the width-`K ell` Gaussian is bounded below by
`c(K ell)^(-d)`, whereas `p_(beta,ell)<=C ell^(-d)`. Outside that ball
the polynomial observation has probability at most `C K^(-beta)`.
Testing its Bayes squared loss with the width-`K ell` Gaussian
posterior therefore gives HOC16. One can use squared loss directly;
the displayed source proof's binary absolute-loss identity gives the
same bound with a harmless factor two. The latent observation scale
is never revealed to the decoder.

For `Omega=omega(S/2)` and `K=Omega^(-1/(d+beta))`, both terms in
that bound have order `Omega^(beta/(d+beta))`. At large S the explicit
GRB/UCT choices of omega imply `log K<=S/2`. Gaussian risk is
nondecreasing with width, so the OWN time-integrated Gaussian risk
at `exp(-S/2)` bounds the required risk at `K exp(-S)`. This verifies
HOC17--19 and the existence of one deterministic terminal tau chosen
before any future or reference.

All derivatives of p_beta are integrable, which gives the displayed
global derivative bounds for F. Interpolating its oscillation and
Lipschitz bounds gives its `alpha/(1+sigma)` spatial seminorm under
`alpha S<=1+sigma`. The beta=sigma exponent in HOC20 is therefore
correct. Original MRP and controlled TSC populations are not exchanged
when their distinct omega functions are inserted.

At fixed h_0 this is a fixed risk bound. The correct order is desired
error, delta, h_0, then alpha small enough for the logarithmic range.
It does not become zero merely by sending alpha to zero at a fixed
observation width.

## A5. Reference purity and the signed terminal ledger

For a deterministic additive continuation, binary linearity conditional
on the original stopping birth gives

\[
 E|u^a(\rho,Z_\rho)-I|
       =E|F(X_\tau^a)-I|\le 2Cr.
\]

The uniformity includes references chosen after the original terminal
test, and separate references for the two labels. This is a bound on
each expectation, not on an expected pathwise supremum.

For the logarithmic entropy used in CTE,

\[
 0\le\phi_i^\delta(z)
    \le\delta+|z-i|\log((1+\delta)/\delta),\quad0\le z\le1.
\]

The material backward equation of the additive u and actual Dynkin
give exactly

\[
 \int_a^b E[\phi_I'(u)L_a u-L_k\phi_I(u)]dt
           =E\phi_I(u(a,Z_a))-E\phi_I(u(b,Z_b)).
\]

Both terminal-strip endpoint expectations belong to
`[0,delta+C r log((1+delta)/delta)]`. Their difference is bounded by
that interval's length, verifying HOC22 without discarding any positive
heat separately. Smoothness of F pays the full receiving integrals.

## A6. PTR's independent truncated-moment calculation

PTR uses the different kernel with tail exponent d and translation
exponent 2d. Its two-sided translation bound follows from
`1+|z+a|^2<=2(1+|z|^2)(1+|a|^2)` and its reverse. The Gaussian risk
comparison is A4 with beta=d, independent of whether d<=sigma;
PTR never applies HOC's relative-generator claim to this kernel.

For a stopping birth, the focal displacement B has conditional tail
`P(|B|>K ell|F_rho)<=C K^(-sigma)`. To reconstruct it, partition its
IMAGE marks `(tau-t)w` at radius K ell, bound the large count by the
compensator, and bound the small compensated martingale's conditional
quadratic variation. Pairwise evenness cancels all truncation drift.
The martingale estimate is unconditional with respect to the future
large-jump event. This proves PTR16--17 at all orders `0<sigma<2`
without a full-tail first moment.

If W=|B|/ell and m=2d>sigma, layer integration gives

\[
 E[(1+W)^m1_{W\le K}\mid\mathcal F_\rho]
 \le C+C\int_1^K u^{m-1}u^{-\sigma}du
 \le C K^{m-\sigma}.
\]

This is precisely PTR19; a supremum bound would have lost sigma in
the exponent. The original good-event lower comparison averages the
good event out. The new good-submeasure upper comparison combines
the actual truncated moment with that original lower bound. Tagging
and integrating the common posterior's loss then gives
`C r K^(2d-sigma)+C K^(-sigma)`. Its minimizer at the displayed scale
`K=r^(-1/(2d))` yields `C r^(sigma/(2d))`. The zero-risk case follows
by K tending to infinity. Thus PTR20--27 are also valid in their exact
chronological scope, although HOC supplies the stronger result.

## Remaining obligation

At a macroscopic horizon H, HOC's comparison constant includes
`exp(C H^(1+sigma)/ell^sigma)`. There is no uniform fine-resolution
comparison over that horizon. The estimates therefore do not supply
the missing incoming-color overlap or a bound for FBC's positive
buffered signed excess. These limitations are correctly stated in the
audited notes.
