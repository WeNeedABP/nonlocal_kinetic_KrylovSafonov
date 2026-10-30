# Why slow scalar cutoffs do not yet pass the sharp spatial tag

Date: 2026-10-30. Author: /root/binary_current.
Status: valid finite-cutoff reduction with an explicit unresolved
information limit. This is not a counterexample to the target.

Sources:

- TSC, binary_two_sided_sign_curvature_reduction.md,
  1e1aabb824239c92006303a1ae982093520012d7;
- OLU, binary_original_law_spatial_tag_upgrade.md,
  dff516979027fa63cb85d0d789f7e5fd17514f06;
- SPO, binary_scalar_product_obligation.md,
  83178559345e433260b136e78529a36685882a89.

## SCO1. The finite-cutoff change and its actual source are valid

Start with TSC's auxiliary law Q_alpha, actual row k, exact continuous
field U_alpha, initial bit I and continuous clock A. Keep a scalar
c in the same fixed positive structural interval. For delta>0 change
only the marks |w|>delta from k to c. The ratio is bounded above and
away from zero and the affected intensity is finite, bounded by
C delta^(-sigma). The finite-rate stochastic exponential is true
and strictly positive. It gives an equivalent law P_(alpha,delta)
with the same initial tagged law and multiplier

    k^(delta)=k on |w|<=delta,       c on |w|>delta.

Its likelihood satisfies
E_(Q_alpha) Z_T^2 <= exp(C delta^(-sigma)) on a fixed horizon.
TSC's EA_T^2<=C alpha therefore gives

    E_(P_(alpha,delta)) A_T
           <=C sqrt(alpha) exp(C delta^(-sigma))
           =:epsilon_(alpha,delta).                   (SCO1.1)

Constants can absorb the factor 1/2 from Cauchy--Schwarz.

The exact changed-compensator drift of U is

    (1/2)int_(|w|>delta) [c-k_t(w)]D_w U nu(dw)dt.

TSC's PATHWISE intervalwise curvature domination bounds its total
variation by C A_T. The pre-existing source -e_I dA remains as well.
Thus the new field source has expected total variation at most
C epsilon_(alpha,delta). This is an actual same-path source calculation,
not a transfer of an original occupation estimate without a likelihood.

The new law retains fixed stable bounds. Its own maximal phase moment
and the deterministic sharp range give maximal overshoot O(alpha),
independently of delta. Localizing the exact field decomposition and
using its integrable source gives, for every bounded stopping time tau,

    E_(P_(alpha,delta)) |clip(U_tau)-I|
                     <=C[alpha+epsilon_(alpha,delta)]. (SCO1.2)

The supermartingale direction from TSC need not survive this change;
SCO1.2 uses the TOTAL source variation just calculated.

## SCO2. The weak scalar limit is also valid

One can choose delta=delta_alpha decreasing sufficiently slowly that
epsilon_(alpha,delta_alpha) tends to zero. For each fixed smooth test,

    |(L_(k^(delta))-L_c)phi|
             <=C ||D_v^2 phi||infinity delta^(2-sigma).

Stable tightness and the retained initial tag therefore give weak
subsequential limits with the exact scalar kinetic generator.
This step tests fixed smooth functions, so the disappearing small
mark error is uniform and the usual actual martingale passage applies.

These two correct statements do NOT yet say that the initial bit
is a measurable function of the scalar limiting position.

## SCO3. The missing factor is alpha at a fixed observation scale

Repeating OLU's fixed-cap receiver argument using SCO1.2 replaces
its O(alpha) receiver error by O(alpha+epsilon_(alpha,delta)).
At spatial observation radius exp(-s), the sharp classifier chooses
its level tolerance proportional to alpha s. The resulting bound,
before optimizing the count and velocity cutoffs, is

    Risk_(alpha,delta)(exp(-s))
      <= C (1+R)^(d+sigma)(n+1)
                       [alpha+epsilon_(alpha,delta)]/(alpha s)
         +C R^(-beta)+C exp(-3s/4)+P(N_T>=n).           (SCO3.1)

The count cap is fixed when s is fixed. The proof that a spatial tag
passes to a weak law uses Gaussian convolution at each FIXED radius
first, takes alpha to zero there, and only then sends s to infinity.
It requires a uniform fixed-s risk estimate. The mere fact that
epsilon_(alpha,delta_alpha) tends to zero does not provide one:
its ratio to alpha in SCO3.1 can diverge.

Taking s=s_alpha to infinity before the path limit only gives moving
microscopic classifiers. Weak convergence does not pass their risks.
Even mutually singular tagged measures supported on two fixed dense
Borel sets can have the same weak limit; weak convergence alone does
not retain measurable classifications.

Likewise a weak actual/free coupling at the slowly shrinking cutoff
does not fix this step. The exact sharp exponent is alpha, and at
a polynomial logarithmic cutoff delta_alpha its modulus
delta_alpha^alpha tends to one, not to zero. Replacing alpha by the
larger source error would demand a stronger spatial modulus that
the original sharp field does not have.

## SCO4. The remaining routes are explicit

The finite-cutoff construction may still be useful if supplemented
by a NEW estimate: for example an O(alpha)-scale source transfer,
a delta-uniform fixed-observation classifier bound surviving the law change,
or a uniform total-variation overlap strong enough to compare the
same terminal field directly. None follows from the L2 likelihood
and EA^2 bounds displayed above.

For each FIXED delta, the existing Q classifier can in fact be
transferred directly by the L2 likelihood: its P error is at most
C_delta times the square root of its Q error. Taking alpha to zero
at fixed observation scale and then removing that observation noise
retains a tag for a scalar-above-delta limiting law. This valid
variant is recorded in FAS4,
coupling_finite_annulus_scalarization_rate_gate.md. Its C_delta
diverges as delta decreases, so it does not supply the missing
uniformity for the scalar limit considered here.

This note does not refute the possibility that the actual scalar
replacement has a better source estimate. It shows precisely why
the presently proved o(1) source and weak scalar-law convergence do
not establish that improvement or the final contradiction.
