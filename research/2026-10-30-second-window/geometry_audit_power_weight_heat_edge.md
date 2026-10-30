# Independent audit: terminal power weights and the future Gaussian heat edge

Date: 2026-10-30. Auditor: `/root/matrix_source_trace`.
Outcome: **NO GAP FOUND in the stated auxiliary identities and bounds.**
This audit does not validate a physical rectangle or a complete target
resolution; the audited source explicitly retains the unpaid heat edge.

## Audited sources and scope

Read the full source PWH, `root_power_terminal_weight_and_heat_edge.md`,
blob `fbac7a6c27e3a478f68f6c9c919aef054df0da42`.
Read its full supporting files:

- NAC, `clock_reduced_nonbirth_clock_entropy.md`, blob
  `a276284c7743b09a5f5513ab4143300db90e35be`.
- RAC, `clock_rational_observation_signed_strip.md`, blob
  `cfbbe4cef08b0236dff37c99cf3d53e2e18c8ca3`.
- FPB, `root_future_birth_power_bracket.md`, blob
  `06cfed72d3036acd393c32e8182fd39ae53b57c5`.

PWH uses one fixed full non-A clock as an explicit conditioning label,
then averages AFTER forming the conditional powers. This is essential
for the physical-time telescope and is consistently stated. Its proof
does not replace those averages by powers of unconditional mixtures.

## PWA1. The weight comparison is uniform in the observation

NAC supplies, conditional on each admitted non-A clock, the unchanged
finite A compensator and the deterministic future cap. Thus

    G_s=2-W_s,   G_s^t=2-gamma W_s,
    B_s^t=eta Z_h(s)+R_s^t,
    0<=R_s^t<=a_max(1-eta)

are valid on the SAME conditional histories. The common probability
observation preserves all pointwise weight dominations and masses.
In particular, with mu the conditional unweighted probability measure,

    mu<=m<=2mu,       h n<=mu,
    m<=m_t<=m+(1-gamma)mu<=(2-gamma)m,
    n_t=eta n+b,      b<=a_max(1-eta)mu.

NAC's conditional accepted-birth bound yields mass(n),mass(n_t)<=a_max.
This does not require the terminal recent weight to be independent of
the state or the clock. For a tagged subpopulation the same estimates
only improve because its unweighted mass is at most one.

For fixed m, n/m<=1/h and n_t/m<=eta/h+a_max(1-eta)<=C/h. The scalar
mean-value bound therefore gives

    |F_p(n_t,m)-F_p(n,m)|
      <=p(C/h)^(p-1) integral |n_t-n|
      <=C h^(1-p)(1-eta).

For the denominator, delta=1-gamma>=0 and m<=m_t<=(1+delta)m imply

    0<=F_p(n_t,m)-F_p(n_t,m_t)
      <=[1-(1+delta)^(1-p)]F_p(n_t,m)
      <=C delta h^(1-p).

The sign is correct because 1-p<0. The last estimate uses
F_p(n_t,m)<=sup(n_t/m)^(p-1)mass(n_t), rather than an unjustified
lower bound on the numerator. Finally
1-eta<=min((t-s)/h,1) and 1-gamma<=C(t-s), so for h<=1 the bound is
C(t-s)h^(-p). All constants are independent of observation covariance
and spatial Gaussian width. Zero numerators cause no difficulty.

## PWA2. The observation is a genuine positive additional Gaussian channel

RAC's rational factor p_R remains in CURRENT velocity. Its terminal
Gaussian velocity variance is zero, while the base spatial covariance
is e Id. The Gaussian covariance characteristic consequently gives

    S_s^t=diag(e Id,0)+theta sum_(s<r<=t,non-A)
                              q_r L_(r-s)L_(r-s)^T.

The Gram is positive semidefinite and is fixed after conditioning on
the common non-A clock. Thus the future observation is exactly
K_e convolved with a probability Gaussian of that Gram, where
K_e=gamma_e^x times p_R^v. No rotation or transport of the rational
heavy-tail direction has been substituted.

For the physical old/recent pair, Jensen for the convex perspective
n^p m^(1-p) makes its relative power decrease under this extra common
observation. Hence the defined heat loss L_p^e(s,t) is nonnegative.
The same argument works for singular Gram matrices by approximation,
or directly by their probability convolution measure.

Writing the terminal-weight power at s as the physical-weight future
power plus its weight-change error gives exactly

    E_p(t,t)-E_p(s,t)
       =H_p^e(t)-H_p^e(s)+L_p^e(s,t)+Err_p(s,t).

The heat loss has the PLUS sign. The weight comparison bounds Err;
it does not bound or cancel L_p^e.

## PWA3. The terminal-time telescope cancels only the physical power difference

For fixed h,e and one common clock, H_p^e(s) uses physical weights and
the same K_e at every s, so it is a single time function. The identity

    integral_(a+epsilon)^b [H(t)-H(t-epsilon)]dt
       =integral_(b-epsilon)^b H(t)dt-integral_a^(a+epsilon)H(t)dt

is exact. The cap h n<=m and conditional mass(n)<=a_max imply
0<=H_p^e<=a_max h^(1-p). Dividing the two endpoint intervals by
epsilon costs at most 2a_max h^(1-p), and the integrated weight error
costs at most C_T h^(-p). The latter absorbs the former for h<=1.
Taking the expectation over the SAME fixed clock is valid by these
finite bounds and yields PWH9.

It would be invalid to use terminal-dependent conditioning laws in
this telescope, or to replace the remaining conditional loss by a
different unconditional current without a separate argument. PWH does
neither. It also correctly declines to bound L_p^e/epsilon as the
spatial observation width vanishes.

## PWA4. Relation to the paid power-current term and remaining gate

FPB pays the future-birth remainder's relative-power current by
C[1-exp(-epsilon/h)]^p on a strip. The source's common-background
contraction, joint convexity range 1<p<=2, and perspective current
mixing are consistent with the way PWH cites that result. PWH does
not use FPB to estimate incoming history or the future Gaussian heat
loss.

The audited gain is therefore specific: terminal WEIGHT conversion is
uniform in the spatial width and costs O(epsilon h^(-p)). What remains
is an estimate or signed recursion for the actual positive future
Gaussian observation loss, plus assembly with the full power-current
equation and its normalization. A generic power cap divided by epsilon
does not provide that estimate. The logarithmic rational route also
retains its conditional-strip to physical-diagonal conversion. No
complete-candidate claim is supported beyond these stated auxiliary
results.
