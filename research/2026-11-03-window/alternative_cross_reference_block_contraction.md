# A common-mass contraction for different additive reference rows

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete auxiliary candidate; independent audit requested.
The unrestricted target remains unresolved. The near-additive Holder
theorem discussed below was ALREADY proved in the repository; it is
not a new theorem of this window.

## CRB1. Exact inherited recovery

The initial-main sources were recovered through the GitHub connector
at commit `6e3e7c5e021a93a2baaf7405b1abcfa1e67b5325` and read in full:

- `../../small_contrast_holder.md`, current blob
  `7aef75dccbcd68275be69ba320bcf6bf25f04c4b`, and its independent audits
  `140846a8facdb28d190459830405740007db4e03` and
  `4176efe66d8c2d2ed047a287c9c049930e76fc2f`.
- `../../additive_reference_holder.md`, current blob
  `110105d0ffbbf3fdd4413367b80cbfa56182cef0`, and audit
  `../../additive_reference_audit.md`,
  `2039e6e51b45aaf73f46b0abe215456f083636d8`.
- `../../time_dependent_reference_holder.md`, current blob
  `637abb483ddb16c1a524b6b7055de737e41ed35e`, and audit
  `../../time_reference_audit.md`,
  `6f247f8b957a43fa22f8c14b8829443b492f9c09`.

TR1--4 already prove the target-shaped estimate, for every stable order
and dimension, under the additional hypothesis

    |k(t,x,v,w)-k0(t,w)| <= epsilon lambda0,
    lambda0 <= k0(t,w) <= Lambda0,
    epsilon <= epsilon_*(d,sigma,Lambda0/lambda0).       (CRB1)

The reference is deterministic and independent of x,v, with arbitrary
measurable time, radius and angular variation. The perturbation has
arbitrary measurable dependence on all base variables and increments,
subject to evenness. Its explicit exponent is
gamma/(1+sigma), gamma=min(1,sigma)/2. The essential norms and classical
domain are retained. TR3 proves qualitative full-phase absolute
continuity for each finite-cutoff law by conditioning on the last
PROPOSED residual jump; no cutoff-uniform density estimate is used.

The proof versions named by the old audits precede status-only edits;
the current versions explicitly identify those frozen proof hashes.
This note does not reclassify those audits as new independent reviews.

The new calculation below permits TWO DIFFERENT additive reference
rows in a single block and uses duration r^sigma, instead of the
same-reference translation estimate at A r^sigma. By itself it does
not remove the state-perturbation hypothesis in (CRB1).

## CRB2. Uniform compact density minorant for additive endpoints

Put nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2. Fix 0<a<=b<infinity.
Let a_i(u,w), i=1,2, be any deterministic Borel even rows on 0<=u<=1,
with a<=a_i<=b. Each defines an additive independent-increment
velocity process L_i, and its integrated unit-time endpoint noise

    Z_i = (integral_0^1 L_i(u)du, L_i(1)).

All statements also hold with the sign of the position integral
reversed. Fix a structural bound C0 for deterministic phase centers
c_i. There are c_*>0 and a bounded phase ball B, depending only on
d,sigma,a,b,C0, such that the law of c_i+Z_i has density p_i and

    p_i(y) >= c_* 1_B(y),       i=1,2.                (CRB2)

Here is a proof retaining the independence that is unavailable for an
arbitrary state-dependent row. Split a_i=a/2+(a_i-a/2). This is a sum
of INDEPENDENT additive noises. The first summand is the same constant
stable kinetic endpoint law for both i; call its density p_*.

Its characteristic function is integrable, since its exponent is

    (a/2)c_(d,sigma) integral_0^1 |eta+u xi|^sigma du
       >= c |(xi,eta)|^sigma.

Thus p_* is continuous. It is strictly positive everywhere. For
completeness, its endpoint law has full support: prescribed marks at
two distinct interior times span phase space; if one prescribed mark
would be zero, add a third nonzero mark and solve for the first two.
Take small disjoint time/mark neighborhoods around these nonzero
marks. The event of exactly those marks and no other marks above a
small cutoff has positive probability. The remaining symmetric
small-mark martingale stays in an arbitrarily small tube with positive
probability, by its second-moment maximal bound after taking the cutoff
small enough. This proves full support for every positive-duration
integrated constant-row law. Split the unit interval into two halves.
Both transported half-endpoint laws have continuous full-support
densities by the same Fourier argument. Their positivity sets are open
and dense. For any y the positivity set of the first density intersects
y minus the positivity set of the second in a nonempty open set.
The convolution at y is consequently positive. This proves the claim.

Let R_i be the remaining endpoint noise. Choose

    0<p0<min(1,sigma),
    d_*(z,z')=|v-v'|+|x-x'|^(1/(1+sigma)).

The even stable upper bound, the split into marks larger and smaller
than a threshold, and the square-integrable small-jump maximal
inequality imply

    P(sup_(u<=1)|L_res,i(u)|>r) <= min(1,C b r^(-sigma)).

In particular E|R_i|^p0 and E d_*(R_i,0)^p0 are bounded by a structural
constant. The position component is bounded by the velocity supremum
on this unit interval. Choose L so P(|R_i|<=L)>=1/2 for both rows.
On any one fixed bounded phase ball B, convolution gives

    p_i(y) >= (1/2) inf_(|z|<=L+C0+sup_B|y|) p_*(z)>0.

This proves (CRB2), uniformly over time/radius/angular irregularity of
the two different rows. It also applies to mixtures of such additive
laws selected at the block start independently of future noises.

## CRB3. Contrast-dependent small powers give contraction

Reduce c_* if necessary so

    nu0(dy)=c_* 1_B(y)dy,   m=nu0(R^(2d)) in (0,1/2].

Couple the shared subprobability nu0 identically. On its complement,
couple the residual laws independently. The normalized endpoint
centers and noises have a common p0-moment bound, so

    E[1_residual d_*(Z_1',Z_2')^p0] <= C_M.          (CRB3)

This estimate is unconditional: each residual subprobability is
dominated by its full endpoint law. In particular no inverse small
residual mass has been lost. For 0<gamma<=p0 and r>=0,

    r^gamma <= 1+(gamma/p0)r^p0.

For r<=1 this is immediate; for r>=1 it follows from concavity of
x^(gamma/p0). Therefore this explicit coupling satisfies

    E d_*(Z_1',Z_2')^gamma
       <= 1-m+(gamma/p0)C_M.                         (CRB4)

Choose one structural positive gamma<=p0 such that
gamma C_M/p0<=m/4. Then the right side is at most 1-3m/4.

Now let two additive processes start at arbitrary phases z_1,z_2 at
the same physical time, with possibly DIFFERENT deterministic rows
between a and b. Set r=d_*(z_1,z_2)>0 and tau=r^sigma. Scale velocity
by r, position by r^(1+sigma), and elapsed time by tau. After subtracting
the transported center of the first initial point, the second center
has bounded normalized coordinates, because

    |v_1-v_2|/r<=1,
    |x_1-x_2 +/- tau(v_1-v_2)|/r^(1+sigma)<=2.

The rescaled coefficients a_i(t+tau u,rw) still lie between a and b.
Applying (CRB4) and scaling the metric back yields

    W_(d_*^gamma)(P_1^tau(z_1),P_2^tau(z_2))
       <= (1-3m/4) r^gamma.                          (CRB5)

The constants gamma,m depend on the fixed ellipticity bounds; there
is no assertion uniform as b/a tends to infinity. In particular this
does not contradict the fixed-exponent contrast test in
`../../contrast_continuation_probe.md`, blob
`393a2de6914f87830610b21b7fc65e60430d9547`.

The coupling is explicitly Borel in every Borel family of rows and
centers: the additive density is Borel by Fourier inversion with the
uniform integrable Fourier bound, and the common subdensity is fixed.
Coupling full marginal block paths by endpoint disintegration is
legitimate on standard Borel path space, as in SH2 and TR2. This is
NOT a coadapted coupling inside the block. Thus the homogeneous
coadapted-cost obstruction NHC, blob
`9a50b9d1c152b983cfec5f07ab24e2c48188fe0d`, does not apply to (CRB5).

## CRB4. Actual/free comparison by averaged row discrepancy

The following is a precise stronger input interface, rather than an
assertion that arbitrary original rows satisfy it. Fix a finite cutoff
delta>0. Construct an actual row k_delta by setting it equal to the
constant a below delta and retaining an arbitrary Borel even row
k in [a,b] above delta. From the same known block start choose any
deterministic additive profile a0(u,w) in [a,b], and likewise set it
equal to a below delta. The profile may depend measurably on this
block-start state. It must not depend on future noise.

Use the same constant-a full stable baseline and the same finite
proposal process of rate (b-a)1_(|w|>=delta)nu(dw)du. At a mark w with
uniform mark q, accept in the actual path if
q<=(k(current actual state,w)-a)/(b-a), and accept in the reference
if q<=(a0(u,w)-a)/(b-a). The b=a case is immediate.

The reference acceptance is deterministic in u,w, so its full marginal
law is exactly the chosen additive law. The actual/reference velocity
difference R has symmetric predictable jump intensity given by the
mismatched marks; its total mark density is

    |k(current actual state,w)-a0(u,w)|
                    1_(|w|>=delta)nu(dw).            (CRB6)

For negative mismatches the difference jump is -w; evenness makes its
reflected density the same. There is no changed-reference-history
term. Suppose a predictable scalar bound A_u controls the absolute
coefficient difference in (CRB6) and

    E integral_0^tau A_u du <= epsilon tau.           (CRB7)

The large-/small-mismatch split and the small-jump maximal inequality
give, for 0<p<sigma,

    P(sup_(u<=tau)|R_u|>s)
       <= min(1,C epsilon tau s^(-sigma)),
    E sup_(u<=tau)|R_u|^p <= C_p(epsilon tau)^(p/sigma).

The position difference is the integral of R. For the gamma selected
in CRB3, q=gamma/[sigma(1+sigma)], and 0<epsilon<=1,

    W_(d_*^gamma)(P_actual^tau,P_reference^tau)
       <= C epsilon^q tau^(gamma/sigma).             (CRB8)

This argument uses only the expected occupation bound (CRB7), not a
pointwise small perturbation. All constants are independent of delta.

For two block starts choose two possibly different deterministic
profiles, each satisfying (CRB7) for its own actual law. Glue their
actual/free couplings to (CRB5). At tau=r^sigma the resulting full-path
coupling has

    E d_*(Z_1',Z_2')^gamma
       <= [1-3m/4+2C epsilon^q]r^gamma.              (CRB9)

For epsilon small enough this is a uniform contraction. If (CRB7) is
verified at every launched block with jointly measurable choices,
and the classical comparison/own-exit hypotheses of SH3--SH6 are
verified, their complete shrinking-block argument applies verbatim.
For the present finite-cutoff construction, qualitative occupation
absolute continuity also follows from TR3's last-PROPOSED-jump proof,
since the baseline is constant additive and there are only finitely
many proposals. Hence essential-norm source bounds cause no new gate.

For the ordinary hypothesis (CRB1), (CRB7) holds with a common profile
and the already inherited theorem results. No genuinely larger
coefficient subclass has been established here without an additional
verification of (CRB7).

## CRB5. What is not paid for affine or rough reference centers

A reference kappa(a t+b dot x,v,w) is not additive on a deterministic
block merely because the affine coefficient class has an existing
Holder theorem (ASC, blob
`057585e7da4b220762ed0883627d86c75bc4adcd`). A perturbation changes
velocity and then the active affine coordinate. Comparing its future
row with a reference evaluated along a DIFFERENT history introduces

    |kappa(a t+b dot X_t,V_t,w)
      -kappa(a t+b dot X'_t,V'_t,w)|,

which need not be small under an arbitrarily small path discrepancy.
Neither CRB6 nor a conditional independent convolution is available
for that reference without a new stability input. Likewise, conditioning
on the whole realized predictable row of a general process does not
turn its noise into independent additive noise. CRB2 uses deterministic
row independence in an essential way.

The next concrete mathematical obligation for this route is a verified
averaged discrepancy estimate (CRB7), or a replacement block coupling,
for a class not already covered by TR/XIH/ASC. The unrestricted target
does not supply (CRB7).
