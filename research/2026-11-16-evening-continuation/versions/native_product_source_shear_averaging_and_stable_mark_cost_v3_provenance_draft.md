# Product-source shear averaging and its exact stable-mark cost

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **PRA26**, version 3.
Status: complete snapshot/projection estimate and calibration; audit requested.
Dimension: d=1. This is a genuine product-prior statement, including
arbitrary bounded latent coefficient labels that are independent of the
external shear parameter. It is not a propagated native source theorem,
a full physical-time current payment, or a target resolution.

The parent asked whether an independent random terminal time can pay
coefficient complexity. At one physical source time, its focal parameter
is an independent shear r=T-s. The same physical coefficient label must
be used at every r. This does produce a fractional averaged projection
gain. The complete stable-mark coefficient energy is nevertheless
unbounded from these snapshot inputs when the available spatial
Frostman exponent is below the stable order.

## 1. Product source and one shared label

Let mu be a probability on R satisfying, for some 0<beta<=1 and
C_F>=1 (replace any smaller admissible constant by max{1,C_F}),

    mu([x-h,x+h])<=C_F h^beta,     0<h<=1, x in R.       (PRA1)

Let eta be a bounded probability density on R and put
nu_0(dx,dv)=mu(dx)eta(v)dv. Fix 0<r0<r1<infinity. For one complex
measurable label b(x,v) with |b|<=B, define its signed projected
density by

    f_r(y)=(1/r)int b(x,(y-x)/r)eta((y-x)/r)mu(dx),
    rho_r(y)=(1/r)int eta((y-x)/r)mu(dx),
    A_r(y)=f_r(y)/rho_r(y) where rho_r>0.               (PRA2)

These are actual pushforwards under y=x+r v, for the product prior
only. In particular |f_r|<=B rho_r and ||rho_r||_infinity<=||eta||_infinity/r0.

The label b must be independent of r. It may depend on a physical
mark w, giving a different b_w for each w, provided each b_w remains
the SAME function over the shear integration. It may also be a bounded
label b(H,v) on an additional source-history variable H, with X=X(H)
and V independently sampled from eta: conditioning b on X=x,V=v
gives a bounded b(x,v) with the same projections. Thus history dependence
at the genuine product birth does not invalidate the statement.

The estimate is

    int_(r0)^(r1) ||f_r||_(H^(beta/2)(R))^2 dr
       <=C C_F (1+||eta||_infinity)
                           int |b|^2 dnu_0.             (PRA3)

The endpoint beta/2 is included. Constants may depend on beta,r0,r1
and the fixed Fourier normalization. There is no derivative or Fourier
measure norm of b. The same bound holds after any fixed independent
spatial convolution, because it contracts every Fourier multiplier
appearing on the left.

## 2. Direct finite-frequency proof, retaining the endpoint

We first reconstruct the one-dimensional Frostman--Schur bound already
used in PFC2. For any c in L2(mu) and R>0,

    int_(|k|<=R)|int e^(-ikx)c(x)mu(dx)|^2 dk
       <=C C_F R^(1-beta) int |c|^2 dmu.             (PRA4)

For R>=1, dominate the frequency interval by a fixed multiple of
the Gaussian multiplier exp(-k^2/R^2). Its kernel is a constant
times R exp(-R^2|x-x'|^2/4). The central interval |x-x'|<=1/R
costs C_F R^(1-beta), and successive dyadic intervals have a
summable Gaussian factor against their Frostman mass. For distances
above one use total probability mass; the Gaussian tail is smaller
than the same bound. The Schur test then proves PRA4. For R<1,
Cauchy--Schwarz and the probability mass give 2R||c||_2^2, which
is bounded by C R^(1-beta)||c||_2^2. Complex c is permitted.

Set g(x,v)=b(x,v)eta(v), and let ghat(x,zeta) denote its Fourier
transform only in v. Since eta is bounded,

    int int |g(x,v)|^2 dv mu(dx)
                <=||eta||_infinity int |b|^2 dnu_0.     (PRA5)

The Fourier slice identity is

    fhat_r(k)=int e^(-ikx) ghat(x,rk)mu(dx).             (PRA6)

For general measurable b, first use an L2 approximation in the product
measure and its v-Fourier transform. The identity is immediate for
bounded integrable approximations; the estimate below makes the
projection limit and the identity legitimate in their L2 classes.
Alternatively the explicit density PRA2 and Fubini give the same
Fourier identity wherever the v integrals are defined.

In the high-frequency part of the left side of PRA3 change zeta=rk.
Since dr=d zeta/|k|, this gives

    int d zeta int_(|k|>=1, r0<=zeta/k<=r1)
       |k|^(beta-1)
       |int e^(-ikx)ghat(x,zeta)mu(dx)|^2 dk.          (PRA7)

On this domain k and zeta have the same sign and
|zeta|/r1<=|k|<=|zeta|/r0. Since beta<=1,
|k|^(beta-1)<=C|zeta|^(beta-1). Enlarge the k-domain to
|k|<=|zeta|/r0, apply PRA4 at each zeta, and cancel the powers
|zeta|^(beta-1)|zeta|^(1-beta). The result is bounded by

    C C_F int int |ghat(x,zeta)|^2 mu(dx)d zeta,

which equals the right side of PRA3 up to a fixed Fourier constant
by Plancherel in v and PRA5. No sum over dyadic bands is estimated
by a constant per band; their v-Fourier L2 masses are integrated
once. This is why the endpoint beta/2 is retained.

For the low frequencies, |fhat_r(k)|<=int|b|dnu_0 and Cauchy--Schwarz
against the probability nu_0 suffice. This completes PRA3. Its
ingredient PRA4 is inherited; the transposed product-source shear
application and its precise mark-cost interpretation are the current
calculation.

## 3. Local posterior coefficients and the mark-diagonal threshold

Suppose additionally eta is C1, positive on compact intervals, and
has bounded first derivative, as does the native Student receiver.
If mu([-R,R])>=m>0, then rho_r has a positive uniform lower bound
on every fixed compact y interval, uniformly for r0<=r<=r1. Indeed
restrict the integral in PRA2 to |x|<=R. Its argument (y-x)/r
stays in a fixed compact, and r<=r1. Also
|partial_y rho_r|<=r0^(-2)||eta'||_infinity.

For a fixed compactly supported smooth cutoff chi(y), multiplication
by chi/rho_r is therefore uniformly bounded on H^u for 0<=u<=1.
For the range u=beta/2<=1/2 this follows directly from the fractional
difference formula: use the bounded multiplier for the difference
of f and its Lipschitz difference for the remaining product term.
Consequently

    int_(r0)^(r1)||chi A_r||_(H^(beta/2))^2 dr<=C B^2. (PRA8)

This is a LOCAL posterior estimate. It is not a full-tail posterior
energy claim; a coefficient-current application must retain its
separate outside-cutoff term or prove an additional weighted bound.

For a family b_w of uniformly bounded labels, PRA3 and PRA8 hold
uniformly for each fixed w. The elementary translation estimate
||u(.+a)-u||_2^2<=C|a|^beta||u||_(H^(beta/2))^2 gives

    int_(r0)^(r1)int
      |chi A_(r,w)(y+r w)-chi A_(r,w)(y)|^2 dy dr
                                               <=C|w|^beta, |w|<=1.
                                                               (PRA9)

Here the cutoff is applied to the function before translation.
Integrating the original one-dimensional stable mark density yields

    int_(epsilon<|w|<1) [PRA9 integrand] |w|^(-1-sigma)dw
       <= C int_epsilon^1 t^(beta-sigma-1)dt.          (PRA10)

This is bounded as epsilon decreases to zero if beta>sigma,
logarithmic when beta=sigma, and O(epsilon^(beta-sigma)) when
beta<sigma. In particular, per-mark uniformity is not the same
as a paid full-mark diagonal. If one single label is independent
of w as well, the entire fractional energy can instead be taken
inside PRA8; at beta=sigma the endpoint Sobolev norm then does
pay that fixed-label local energy. For arbitrary mark-dependent
labels, that exchange is not available.

## 4. A smooth product-prior calibration when beta<sigma

The absence of a uniform full-mark bound for beta<sigma is real,
even with ONE mark-independent scalar coefficient and a fixed
positive velocity density. Fix 0<beta<=1 with beta<sigma<2.
Take a smooth even probability eta with nonnegative Fourier
transform and etahat(0)=1. The natural Student profile
eta(v)=C(1+v^2)^(-m), m>1/2, has these properties: write it as
a positive mixture of exp(-t v^2) using the gamma integral,
then take the Gaussian Fourier transform. It also has finite
fractional L2 energy of every order below two used here.

Let N increase to infinity and put M=max(1,floor(N^beta/100)).
Choose one smooth nonnegative probability bump psi supported in a
sufficiently small fixed interval around zero so that
|psihat(xi)|>=3/4 for |xi|<=2. Define

    mu_N(dx)=(1/M)sum_(j=0)^(M-1)
                    N psi(N(x-j/M))dx.                (PRA11)

These are smooth probabilities supported in one fixed compact set.
They satisfy PRA1 with one C_F independent of N. For h<=1/N,
the density bound C N/M gives mass at most C N^(1-beta)h<=C h^beta.
For 1/N<=h<=1/M, a ball meets only a bounded number of bumps and
its mass is at most C/M<=C N^(-beta)<=C h^beta. For h>=1/M,
the number of intersected centers is O(Mh+1), giving mass at most
C h<=C h^beta for h<=1. Enlarging the constant covers bounded N.

Take r in [1,2] and use the coefficient

    q_N(v,w)=m_q+a_q cos(Nv),
    m_q=(lambda+Lambda)/2,
    a_q=(Lambda-lambda)/2>0.                           (PRA12)

It is smooth, independent of x and of the physical mark w, and
original-even. The fixed positive contrast is unchanged with N.
It is also independent of the external terminal/shear r.

Let f_(N,r) be PRA2's numerator for b(v)=cos(Nv), and let rho_(N,r)
be its product-prior density. Then

    fhat_(N,r)(k)
      =(1/2)muhat_N(k)
          [etahat(rk-N)+etahat(rk+N)].                 (PRA13)

For k in [3N/5,9N/10], the slope N/k lies strictly inside [1,2].
There is a fixed c1>0 such that the set of r with |rk-N|<=c1
has length at least c/N and etahat(rk-N)>=1/2. The second term
in PRA13 is nonnegative, so no cancellation occurs. Hence

    int_1^2 |fhat_(N,r)(k)|^2 dr
                         >=(c/N)|muhat_N(k)|^2.        (PRA14)

The grid characteristic function in PRA11 has peaks near
k=2 pi ell M. If |k-2 pi ell M|<=c2 for one fixed sufficiently
small c2, its normalized finite exponential sum has absolute value
at least 3/4. The bump factor psihat(k/N) has absolute value at
least 3/4 on the indicated band. That band contains at least
c N/M such disjoint peak intervals, including when beta=1,
because of the fixed divisor 100 in M. Thus

    int_(3N/5)^(9N/10)|muhat_N(k)|^2 dk>=c N/M.

Combining with PRA14 gives

    int_1^2 int |k|^sigma |fhat_(N,r)(k)|^2 dk dr
                         >=c N^sigma/M>=c N^(sigma-beta). (PRA15)

The original stable mark energy equals a positive constant times
the |k|^sigma Fourier energy. This follows directly by Plancherel
and int |exp(iku)-1|^2 |u|^(-1-sigma)du=c_sigma|k|^sigma;
the scalar identity follows by scaling and its finite positive
integral at k=1. All small and large marks are included.

## 5. The divergence survives the actual posterior weight

Put B_(N,r)=f_(N,r)/rho_(N,r), so |B_(N,r)|<=1. The actual observed
coefficient of PRA12 is m_q+a_q B_(N,r). The product density has
a uniform upper bound, and its full fractional L2 energy is uniformly
bounded:

    sup_(N,r in [1,2])||rho_(N,r)||_infinity<=C,
    int int |rho_(N,r)(y+u)-rho_(N,r)(y)|^2
                                |u|^(-1-sigma)du dy<=C. (PRA16)

For the second claim, rho is a mixture of translates of eta_r;
Jensen bounds its squared differences by the corresponding average
for eta_r, whose energy is uniformly finite for r in [1,2].

The exact product difference f=rho B gives

    |f(y+u)-f(y)|^2
       <=2 rho(y)^2 |B(y+u)-B(y)|^2
           +2 |rho(y+u)-rho(y)|^2.                    (PRA17)

Use rho^2<=||rho||_infinity rho, integrate all y,u and then r,
and combine PRA15--17. Scaling u=r w supplies the harmless factor
r^sigma, bounded above and below on [1,2]. The full outgoing
coefficient energy consequently satisfies

    int_1^2 dr int rho_(N,r)(y)dy int |w|^(-1-sigma)
      |A_(N,r)(y+r w)-A_(N,r)(y)|^2 dw
                 >=c a_q^2 N^(sigma-beta)-C a_q^2 ->infinity,

    A_(N,r)=m_q+a_q B_(N,r).                          (PRA18)

This is a full-tail, same-prior posterior statement; the divergence
was not created by a forbidden numerator-to-posterior replacement or
an omitted receiving weight. The prior is a genuine smooth product,
its spatial Frostman constant and support are uniform, the Student
velocity receiver is fixed, and q is shared across all r and w.

PRA18 is a snapshot obstruction only. It does not hold the comb
spatial prior fixed under actual kinetic evolution, construct repeated
native sources having that prior for a positive time interval, or
show divergence of an integrated physical entropy current. Even a
large instantaneous coefficient energy may be canceled or paid by
its actual subsequent dynamics. No such payment is proved here.

It also does not obstruct the SIGNED binary current at a fresh product
prior. FBC already proves that a fresh product COLOR posterior has
uniform output-velocity curvature from the fixed Student receiver,
and that the product-tested piece of the original Brier current is
bounded by a constant times its risk, with no copy-age factor. The
label b=cos(Nv) in PRA13 is a coefficient label, not the immutable
spatial color posterior used in that cancellation. FBC's unpaid term
is the old-prior difference current after the refresh; PRA18 does
not estimate it or invalidate the already paid product-tested part.

## 6. Exact relation to the native random-terminal question

CPC supplies a uniform positive scalar spatial Frostman exponent on
each positive elapsed-time strip of the original even law, but its
written exponent is explicitly chosen below sigma. NLA7's bounded
whole-prefix density transfers this upper concentration bound to
its particular complete natural-law product-born populations.
For sources in a strip strictly after all initial births, condition
on a last deterministic interval of length bounded away from zero
before the source, apply CPC, and then integrate its retained history.
NLA7 pays the natural weight by one fixed constant. Thus these source
spatial marginals have a legitimate positive beta of the range used
above; they are not arbitrary atoms.

The subsequent true product resets have exactly the independent
receiver eta from NLA and GSL. PRA3 therefore applies to their literal
birth prior at each such source time, after normalization of its fixed
finite color mass. It does NOT identify the later actual phase law
with a product prior. Its coefficient labels at a later physical time
are no longer labels on an independent initial receiver unless that
dependence is retained explicitly and newly estimated.

The inherited beta<sigma gives positive fractional projection gain
but does not reach the full-mark threshold in PRA10. PRA18 shows that
the threshold issue cannot be bypassed by asserting that arbitrary
bounded labels shared across random terminal times must have a
uniform full outgoing energy already at a product birth.

This leaves a concrete dynamic obligation: use the ACTUAL repeated
birth chronology and the native common-field work to restrict or
cancel the hostile numerator correlation. The calibration does not
include those premises. Averaging a future auxiliary T alone does
not authorize an independent-future law or a product factorization
after the source.

## 7. Source and novelty reconciliation

- PFC v2, research/2026-11-14-continuation/notes/projected_frostman_carrier_sobolev_gain.md,
  blob 39a3baa2c6322da24ab522acdcb4b3312ed6f5dc, read completely.
  Its scalar Frostman--Schur inequality is PRA4's inherited input.
  PFC's Duhamel estimate has a different mixed carrier: dx times
  a possibly singular velocity measure. PRA3 instead uses a
  possibly singular spatial mu times the literal density eta(v),
  and averages one shared focal shear at a fixed source time.
- FBC, research/2026-11-09-signed-current/notes/fresh_product_comparisons_and_exact_terminal_residual.md,
  blob f365163bbcd0e11eee275c8eab692cdbf229a6d2, read completely.
  Its product-color posterior cancellation, receiving-prior square
  and remaining old-prior cross term are distinguished explicitly
  from the coefficient energy in Section 5.
- CPC, research/2026-11-01-window/lower_activity_clock_conditional_power_concentration.md,
  blob 02a568f49db741bb2f562391accbba6432551f05, read completely;
  its exact exponent is beta<sigma and its retained-law scope is
  preserved in Section 6.
- NLA v2, research/2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md,
  blob a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, source/transform
  Sections 1--3 checked for the genuine receiver and bounded prefix.
  GSL's literal later sources use those same inputs.
- MFC, research/2026-10-28-continuation/source_moving_frame_coarea.md,
  blob 676e0d3f6f971f02a76327051459da65298e5784, read completely.
  Its time-erased/coarea projections do not identify the joint
  physical-time trace; no such identification is used here.
- FAC, research/2026-11-02-window/current_focal_age_source_concentration.md,
  blob ff1c6f1c0b2183a4f37258ae77214510db2e70c7, read completely.
  Its source-conditioned focal concentration remains distinct from
  a conditional coefficient-energy payment.
- BPO, research/2026-11-15-continuation/notes/spatial_product_source_time_overlap_and_forced_native_position_debit.md,
  blob 384988fe8e6ae5c421d1a614f4f1ebe8cb73b982, read completely.
  It already gives a ballistic product-source-time common phase
  minorant and leaves the actual spatial increment. PRA does not
  transfer that minorant to the actual future.
- ASC v1, research/2026-11-16-continuation/notes/fourier_averaged_affine_shear_columns_and_bootstrap_scope.md,
  blob 69e6c650373a7f96b9e9c9099ba725d76e452b5a, read completely,
  and MSA v1, blob e442217c304bb2af3097538b0cd4e8fa0742ab6c, read
  completely. Those are actual positive-time averaged projections
  under their extra Fourier representation and small-contrast
  hypotheses; PRA3 is a product snapshot estimate without those
  hypotheses, not a new propagation theorem for their full class.

The new written pieces are the endpoint transposed product-shear
estimate, its mark-diagonal price, and the explicit smooth-comb
outgoing-posterior calibration. They await a separate review.

Version 1, blob 2c03d3eb05def107765b3e4e00e99bf0ff0be097, is preserved
at ../versions/native_product_source_shear_averaging_and_stable_mark_cost_v1.md.
Version 2 explicitly normalizes C_F>=1, as required for PRA4 at R<1
and for the low-frequency term in PRA3. The high-frequency application
already has R>=1; all formulas and other arguments are unchanged.
Version 2, blob c39f0b41e5cdef92b58a28e7cc2cdd0c39217514, is preserved
at ../versions/native_product_source_shear_averaging_and_stable_mark_cost_v2.md.
Version 3 adds the FBC scope reconciliation; it changes no estimate.
