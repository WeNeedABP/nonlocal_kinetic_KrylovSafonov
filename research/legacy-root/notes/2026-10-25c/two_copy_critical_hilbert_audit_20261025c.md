# Independent audit of the two-copy critical Hilbert budget and odd endpoint

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas/audit_cantor`.

## 1. Frozen sources and provenance

Both complete candidates were read and reconstructed independently:

```text
two_copy_critical_hilbert_budget_20261025c.md (TCH)
bytes: 9154
SHA-256: 6fa9a1c4e67cef552bc818a4d84dadd797b8f99f3f0f2906490591f9f4d6e594
Git blob SHA-1: a434b06d8196dda10bc35310ea32fae02ee434cd

critical_odd_power_endpoint_20261025c.md (COE)
bytes: 5037
SHA-256: 9e579901d6fcc541d33018446e7aaa80712c1f226b79a264ce39e9a11657d4f1
Git blob SHA-1: f8acdb904bf6568a1262a37dd85d28362ea0f114
```

The complete local definition/interface sources read were:

```text
critical_pair_log_entropy_20261025b.md (CPL)
SHA-256: 828cc925ef6a205e0786eb9b93e0ad821cefe70ed609bcd65795436ff002599b
Git blob SHA-1: 7a9fb30ddb37dbb6801a362aa4eb556e8505826f

odd_power_interaction_20261025.md (OPI)
SHA-256: aac12b48ee633a7a8542533292189ba2b1596c33075d549d1ab85119954d2261
Git blob SHA-1: 97f4aa8f35cfdefe05679692ab2ec09e51225576
```

The HSR constant-mass/mean identity was read in full earlier in this review
session at SHA-256
`660cda019d307c64315e782a2f3ca080e534639225cf3d9184ae759ec6565797`
and is independently reconstructed below with the new exponent.

For COE's exact scope and bookkeeping, the following complete sources were
fetched through the GitHub file connector at the fixed repository commit
`d6bad21a0c0023af9102b8f5b9270936961c94df`:

| File | Returned Git blob SHA |
| --- | --- |
| `adaptive_pair_collision_20261025.md` (APC) | `9472764abb5b3d429b72503a782d74683d20b777` |
| `fractional_dispersion_core_transfer_20261025.md` (FDC) | `4935fbb17dbd82daf7f7bf61d6c0ac31c3d2d4de` |
| `adaptive_exponent_comparison_20261025.md` (AEC) | `ef0f30fca057a4a9a5537b1be5da9262b34065dc` |

Their actual-process and moment conventions were retained. FDC's previously
supplied dispersion budget is used only when identifying redundancy and the
existing admissible pressure exponents; this audit does not recertify its
separate velocity-slab dependency or the above-order-one SVB theorem.
Source status lines and summary labels were not correctness evidence.

No agents were spawned and no candidate, dependency, or checkpoint was
edited. This audit is the only file written for this assignment.

## 2. Verdict and exact scope

**Verdict: NO GAP FOUND in the stated auxiliary estimates, with the scope
restrictions in Section 10 essential. No corrective formula edit is needed.**

TCH proves, in `d=1, 0<sigma<1`, a bounded periodic mass-label primitive
and a collision budget in terms of local-posterior pair logarithmic coherence.
The collision theorem assumes an increment-even upper stable bound and a
uniform finite jump second-moment rate `B2`. Its exact nonlinear shape
comparison is a separate calculation for smooth compact-velocity data at
constant spatial mass and conditional mean. It compares the zero-regularizer
primitive with the regularized CPL entropy.

COE proves a uniform critical odd-test generator bound under an upper bound
alone, and the resulting pair dispersion estimate for the stated actual
bounded-jump, large-jump-killed reference laws. Its adaptive-pressure
substitution is a correct conditional bookkeeping improvement. Neither note
establishes the unpaid signed transport premise, arbitrary-contrast
absorption, the rough-law common regularized balance, or the target estimate.

## 3. TCH endpoint and the zero-regularizer primitive

Write `g_t(v-z)=exp(-t(v-z)^2)`. Gaussian-center integration gives

```text
||Q(t,.)||_(a,z)^2
 =sqrt(pi/(2t)) integral_a E exp[-t(V-W)^2/2] da
 <=C t^(-1/2) M.
```

For high feature scales, the pointwise bound
`|A|<=C t^(-1/2)Q(t/2,z)` therefore yields
`||A||_2<=C t^(-3/4)sqrt(M)`. The product of the two norms is at most
`CM/t`. After multiplication by `t^(-sigma/2)`, it is integrable over
`[1,infinity)` precisely in the needed positive-order range.

For low scales, the periodic skew-adjoint identity `<Q,HQ>=0` removes
the `zQ` term before estimating it. Weighted Cauchy--Schwarz in the velocity
law gives

```text
J^2<=Q E[V^2 exp(-t(V-z)^2)].
```

Using `Q<=1` and integrating the Gaussian center gives
`||J||_2<=C t^(-1/4)sqrt(M2)`. The weighted norm product is then
`C sqrt(M M2)t^(-(1+sigma)/2)`, which is integrable at zero exactly
because `sigma<1`. The periodic Hilbert transform has `L2` operator norm
at most one. These facts prove TCH1.2 uniformly in the regularizer.

More than mere uniform boundedness is available: the two estimates give
an integrable majorant for the entire feature integral, independent of
epsilon. Dominated convergence therefore actually proves existence of
`P_0` as `epsilon` decreases to zero for the stated finite-moment data.
It does not by itself prove convergence of every physical derivative.

For fixed velocities `v,w`, Gaussian-center integration gives

```text
integral (v-z) exp[-t((v-z)^2+(w-z)^2)] dz
 =(v-w)/2 * sqrt(pi/(2t)) exp[-t(v-w)^2/2].
```

The scale integral supplies the positive factor
`sqrt(pi)/(2sqrt(2)) Gamma((1-sigma)/2)` multiplying the stated odd
kernel. At epsilon zero that kernel is
`2^((1-sigma)/2) sgn(v-w)|v-w|^sigma`. Thus the normalization has the
asserted sign. For rough mass-label fields, this pairing is safely defined
by the feature/L2 construction rather than an unjustified pointwise
principal-value double integral.

## 4. Gaussian generator envelope and pair convolution

Fix a source state and use increment evenness to write the generator in
centered-second-difference form. At feature scale one and displacement
`x=v-z`, if `|x|<=2`, the ordinary small-increment second-derivative split
and the finite large-increment rate give a uniform bound.

For `|x|>2`, split at `|w|=|x|/2`. On the smaller increments, every
intermediate argument has magnitude at least `|x|/2`. Thus the centered
increment is bounded by

```text
C w^2 (1+x^2) exp(-c x^2).
```

Its stable integral is at most
`C |x|^(2-sigma)(1+x^2) exp(-c x^2)`, hence bounded by
`C(1+|x|)^(-1-sigma)`. On the larger increments, the jump weight is
at most `C|x|^(-1-sigma)`. Each receiving Gaussian has finite integral,
and the central Gaussian times the remaining jump rate is exponentially
small. This proves the same power bound there. Scaling `w` and `x` by
`sqrt(t)` supplies `Lambda t^(sigma/2)` and proves TCH2.2.

This proof bounds the integral of the absolute centered increment. It is
therefore valid for a symmetric restriction of increments and for arbitrary
measurable source dependence; it does not rely on cancellation between
different increment sizes. Uniform source bounds also survive positive
latent-source averaging.

For `Phi(u)=(1+|u|)^(-1-sigma)`, integrability and the elementary two-region
split give

```text
Phi*Phi(x)<=C_sigma Phi(x).
```

Indeed, for each integration point at least one distance to the two
endpoints is at least `|x|/2`; bound that factor by `C Phi(x)` and
integrate the other. Squaring the posterior-averaged envelope and integrating
in `z` therefore gives exactly

```text
||C||_2^2
 <=C Lambda^2 t^(sigma-1/2)
        integral_a E Phi(sqrt(t)(V-W)) da.
```

There is no density hypothesis on either velocity sample. The two samples
are independent under the same local posterior solely because a squared
posterior average has been expanded.

Similarly, the bound
`|partial_z g_t|<=C sqrt(t)exp(-t(V-z)^2/2)` and Gaussian-center
integration prove TCH2.4 with `c=1/4` up to harmless norm constants.

For the alternative low-scale estimate, Minkowski is applicable despite
state-dependent coefficients: for each fixed source velocity, translation
in `z` leaves the second-difference norm unchanged, and

```text
||delta_w^2 g_t||_(L2_z)<=w^2||g_t''||_2,
||g_t''||_2=C t^(3/4).
```

The assumed bound on `integral w^2 K dw` then gives
`||C||_(a,z)<=C B2 t^(3/4)sqrt(M)`. This proves TCH2.5 without
requiring literal bounded support of the jumps, provided `B2` is finite.

## 5. Exact collision derivative and logarithmic coherence integral

Using `A=Q_z/(2t)`, differentiating its two factors gives, at fixed feature
scale, `(<C_z,HQ>+<Q_z,HC>)/(2t)`. Integration by parts in `z` and
skew-adjointness of `H` turn both terms into `-<C,HQ_z>/(2t)`.
This proves the sign and factor in TCH3.1.

For `t<=1`, multiply the low-scale `C` norm by
`||Q_z||_2<=C t^(1/4)sqrt(M)`. With the derivative weight, the result is
`C B2 M t^(-sigma/2)`, integrable at zero.

For `t>=1`, set
`A_Phi(t)=integral_a E Phi(sqrt(t)|V-W|) da` and define the analogous
Gaussian coherence. The latter is at most `C A_Phi(t)`. The product
of TCH2.3--TCH2.4 is therefore at most
`C Lambda t^(sigma/2) A_Phi(t)`. Multiplying by the derivative weight
gives exactly `C Lambda e^(-epsilon^2 t) A_Phi(t)/t`.
In particular, no extra inverse pair power or factor from a separate
mass inequality has entered this calculation.

The scale integral can be checked more precisely than the requested upper
bound. For `epsilon+r>0`, put `d=epsilon+r` and substitute `u=sqrt(t)`:

```text
I(epsilon,r)
 =2 integral_1^infinity exp(-epsilon^2 u^2)(1+ru)^(-1-sigma) du/u.
```

If `d<1`, split at `u=1/d`. The first interval has main integral
`2 log(1/d)`. Its deficit from that main integral is bounded uniformly:
use `1-exp(-epsilon^2 u^2)<=epsilon^2 u^2` and
`1-(1+ru)^(-1-sigma)<=C_sigma r u`, then integrate up to `1/d`.
On the remaining interval, either `epsilon>=d/2` supplies a Gaussian
tail after the substitution `y=du`, or `r>=d/2` supplies an integrable
power tail. If `d>=1`, the same alternatives bound the whole integral.
Thus

```text
I(epsilon,r)=2 log_+(1/(epsilon+r))+O_sigma(1),
```

uniformly, in addition to the displayed upper bound in TCH3.2. At
`epsilon=r=0` both sides have their extended infinite interpretation.
This identifies the logarithm genuinely and excludes a hidden critical
power divergence.

Tonelli applied to the nonnegative coherence majorant now proves TCH3.3.
For fixed positive epsilon it also gives the integrable feature-scale
bound needed to differentiate by first truncating scale and center and
then removing the truncations. Removing epsilon from the collision
derivative requires the stated logarithmic integrability or an additional
valid combined regularized argument.

## 6. Exact nonlinear two-copy shape sign

At constant `m=m0` and `b=b0`, a Galilean shift makes `b0=0`, and the
instantaneous tangent is `pi_tau=-m0 v partial_a pi`. Set
`alpha=1+sigma`, which lies in `(1,2)`.

The unregularized odd kernel is a positive multiple of
`h(r)=sgn(r)|r|^sigma`, so multiplication by the transport velocity
difference gives the even distance kernel `r h(r)=|r|^alpha`.
For any finite complex velocity measure `mu` with zero mass and the needed
moments, the positive Fourier representation of `|r|^alpha` gives

```text
double integral |v-w|^alpha mu(dv) conjugate(mu)(dw)
 =-c_alpha integral |mu_hat(xi)|^2 |xi|^(-1-alpha) dxi.
```

The minus sign comes from the mass-zero cancellation of the constant
part of `1-cos(xi r)`. This is the conditional negative-definiteness
calculation used by HSR, now with exponent `alpha=1+sigma`.

Take standard normalized spatial Fourier coefficients on the mass circle.
Since `H partial_a` has symbol `|2pi n/M|`, while spatial integration
contributes `M`, the factor of `M` cancels; the remaining fixed `2pi`
is absorbed into the positive normalization. Differentiating the two-copy
pairing and summing modes produces exactly

```text
(P_0)_transport'=-c_sigma m0
  sum_(n!=0)|n| integral |mu_n_hat(xi)|^2 |xi|^(-2-sigma) dxi.
```

No small-oscillation expansion is used. This holds for arbitrary smooth
compact-velocity posterior profiles at the stated instant, with spatially
constant mass and mean. For each nonzero mode, mass zero and a finite
first moment imply `mu_n_hat(xi)=O(|xi|)` near zero. The energy integrand
is then `O(|xi|^(-sigma))`, integrable because `sigma<1`. At high velocity
frequency the displayed weight is integrable. Smooth spatial data justify
the spatial mode summation; extended energy is appropriate in a later
rough formulation, not a substitute for a justified physical derivative.

## 7. CPL transport multiplier and exact matching weight

For the local CPL entropy at constant mass/mean, differentiating its two
posterior factors first gives
`-2m0 integral v H_e(v-w) partial_a pi(dv)pi(dw) da`.
The term with `(v+w)H_e(v-w)` has zero integrated spatial derivative.
Removing it gives exactly the formula in TCH4, with kernel
`T_e(r)=r H_e(r)` and coefficient `-m0`, not an extra factor of two.

For `beta>2`, both `H_e` and `r H_e(r)` are integrable on the velocity
line, uniformly in `0<e<1`; their far tails are bounded respectively by
`C|r|^(-beta)` and `C|r|^(1-beta)`. Thus the ordinary Fourier derivative
is legitimate. Insert the positive Gaussian representation from CPL:

```text
H_e_hat(xi)
 =C_beta integral_e^1 z^(beta+sigma-1)
        integral_0^infinity u^((beta-3)/2)
          exp(-u z^2-xi^2/(4u)) du dz.
```

For `xi!=0`, differentiation has one fixed sign inside the positive
integral. After taking absolute values and extending the `z` interval
to `(0,infinity)`, its integral is
`C u^(-(beta+sigma)/2)`. Consequently

```text
|partial_xi H_e_hat(xi)|
 <=C |xi| integral_0^infinity
             u^(-(sigma+5)/2) exp(-xi^2/(4u)) du
 =C |xi|^(-2-sigma).
```

The last equality follows by `y=xi^2/(4u)`. This proves the claimed
uniform estimate with its exact critical exponent. The linear component
`r H_e(0)` has zero pairing against the nonzero spatial Fourier modes
because each corresponding velocity measure has zero mass.

The Fourier transform of `T_e` is `i partial_xi H_e_hat`. Spatial
differentiation supplies `|n|`, so the absolute modewise pairing is at
most the same velocity-frequency integral defining `E_shape`. Summation
gives TCH4.3, with constants depending only on `beta,sigma` and Fourier
normalization. It compares `E_e` to the zero-regularizer `P_0`; no
uniformly coercive regularized transport balance has been silently proved.

## 8. COE critical odd-tail bound and killed-law estimate

For `h_e(a)=a(e^2+a^2)^((sigma-1)/2)`, put
`R=sqrt(e^2+a^2)`. On `|w|<=R/4`, all intermediate arguments have
`sqrt(e^2+x^2)` comparable to `R`. The exact second derivative is bounded
by `C R^(sigma-2)`. Integrating `C R^(sigma-2)w^2` against the stable
weight on this interval gives a constant independent of `a,e`.

On `R/4<=|w|<=4R`, use `|h_e(y)|<=|y|^sigma` and
`|a+/-w|<=5R`. The absolute centered increment is `O(R^sigma)`,
and the annular stable mass is `O(R^(-sigma))`.

For `|w|>=4R`, oddness combines the two receiving terms before taking
absolute values. The interval between `w-a` and `w+a` stays at distance
comparable to `|w|` from zero, and `|h_e'|<=C|w|^(sigma-1)` there.
The centered increment is therefore at most

```text
C[|a||w|^(sigma-1)+R^sigma].
```

The two tail integrals are respectively `O(|a|/R)` and `O(1)`, both
uniform. This proves COE1.1 for the full stable upper envelope, and hence
for any symmetric retained set. The odd-concavity sign from OPI remains
valid at this critical exponent once this convergence is justified.

For the actual reference law, however, use the cemetery convention of
APC1: large jumps kill the path and the tested observable is zero after
killing, rather than evaluated at the large overshoot. Small jumps have
bounded quadratic-variation rate, and the killing term is nonpositive in
the second-moment equation. The resulting surviving second moments control
the surviving sigma moments.

For two independent copies, apply the pair generator to
`Theta_delta(X-Y)h_e(V-W)`. Its transport is the nonnegative displayed
source. The retained collision charge is bounded in absolute value by
COE1.1 and `|Theta_delta|<=1/2`. Endpoint terms and the bounded killing
charge are controlled by the surviving sigma moments. Velocity
localization can be removed using the bounded-jump second moments; the
killing jump itself contributes the cemetery value, not an unintegrable
critical overshoot. This proves COE2.1 uniformly in the spatial kernel
and regularizer.

Since `(sigma-1)/2<0`, its nonnegative transport integrand increases as
`e` decreases to zero, proving COE2.2 by monotone convergence. For the
even convolution kernel used in APC/NDP, integration of the two spatial
convolutions gives `phi_delta=rho_delta*rho_delta`, proving COE2.3.
For a nonsymmetric convolution one would use `rho_delta*reflected(rho_delta)`
instead; the inherited source convention is even.

The pointwise critical generator bound does hold for full stable tails.
The actual-law critical endpoint estimate has not thereby been proved
for those tails: a full stable law can lack its critical sigma moment,
so its endpoint uniform integrability cannot be inferred from COE1.

## 9. COE redundancy and adaptive-exponent substitution

There is a simpler proof of the critical dispersion estimate within the
existing full two-sided class. Choose any FDC-admissible `beta<sigma`.
For every real `A`,

```text
|A|^(1+sigma)<=|A|^(1+beta)+|A|^2.
```

FDC controls the first spatially weighted pair integral for the surviving
laws, and APC1 controls the second. Thus their existing budgets already
imply COE2's critical pair dispersion bound in that class, including the
large-separation part. COE's separate contribution is its direct critical
odd-test proof using an upper bound alone; it does not improve the
small-separation exponent supplied by FDC under the stronger hypotheses.

The general pressure substitution is correct. If
`integral(m+m^2)D_p<=C`, with `1<p<=2`, then a bounded collar function
vanishing near zero satisfies

```text
E chi((V-W)/r)<=C r^(-p)D_p.
```

The broad collision error is therefore bounded by
`C m(1+m)^(theta(sigma+p))D_p`, which is paid by the pressure budget
when `theta(sigma+p)<=1`. The favorable density source remains
`m(1+m)^(theta sigma)`. At the largest allowed theta the exponent is
`q=1+sigma/(sigma+p)`, and `1-1/q=sigma/(p+2sigma)`, exactly as stated.
The `m D_p` part is paid by the surviving second moment because `p<=2`.

Likewise the AEC exponent derivative costs
`m(1+m)^(p theta)log(1+m)D_p`. It is bounded by
`C_(theta0)(m+m^2)D_p` for `theta<=theta0<1/p`. The strict inequality
is needed for the logarithm. These changes alter neither the exact signed
transport formula nor the unproved `AT_theta` premise. In the full-class
setting the smaller FDC exponent already gives the better admissible
conditional range; COE's critical exponent is not an improvement over it.

## 10. Essential limitations and outstanding obligations

1. TCH3's low-feature-scale estimate uses finite `B2`. Full stable lower
   tails have `integral w^2 K dw=infinity`, so the proved collision theorem
   must not be relabeled as a full-tail stable theorem. Bounded jumps,
   or another uniform finite second-moment-rate hypothesis, suffice.
2. TCH collisions preserve the mass-label domain and local mass. Killing,
   changing total mass, moving label endpoints, and physical boundary
   terms are excluded. CPL's bounded killing estimate alone does not pay
   any uncomputed killing derivative of the nonlocal TCH primitive.
3. TCH4 is a smooth compact-velocity instantaneous calculation at spatially
   constant mass and mean. Its `P_0` comparison does not automatically
   furnish a common regularized rough-law balance with TCH3. Actual
   bounded-jump laws need not retain compact velocity support.
4. To retain CPL's negative logarithmic collision source, a multiple of
   the TCH primitive must be sufficiently small relative to `lambda/Lambda`.
   To dominate the CPL shape transport through TCH4, that multiple must
   instead exceed a fixed positive threshold from the shape comparison.
   No overlap of these coefficient ranges has been established for
   arbitrary contrast. Variable mass and mean add further unpaid terms.
5. COE2 assumes an existing actual law and the stated cemetery convention.
   Its uniform pointwise odd-tail estimate alone does not supply full-tail
   critical endpoint moments or a general process-existence theorem.
6. COE3's density and occupation exponents remain conditional on the exact
   signed transport premise. Continuity of bounded entropy values in the
   exponent does not control their separate transport derivatives.

All of these limits are acknowledged in the candidates or their explicit
source interfaces. Within them, the endpoint, Gaussian tail, pair-L2
coherence, logarithmic scale integral, nonlinear shape sign, Fourier
matching, critical odd-tail cancellation, and conditional bookkeeping
withstand the independent reconstruction above.
