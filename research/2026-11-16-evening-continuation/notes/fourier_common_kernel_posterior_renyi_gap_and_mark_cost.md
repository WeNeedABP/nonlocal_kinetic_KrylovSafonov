# Common-kernel posterior coefficients and the exact Renyi-gap cost

Date: 2026-11-17 UTC. Author: `/root/fourier_contrast`.
Identifier: **RGC26**, version 1.
Status: exact posterior inequality and finite-channel current identity;
independent audit required. The unrestricted X-time occupation and
native source interfaces remain open.

This investigates signed aggregation for two populations carried by
the SAME physical coefficient. Unlike a Hilbert factorization, the
estimate below uses only the coefficient range. It pays the difference
between the two observed coefficient posteriors by the information
lost through the common observation. The sharp constant costs one
inverse power of gamma-1. A separate exact calculation displays the
remaining physical mark-intensity cost; neither is a free bounded
potential for the full stable activity.

## 1. A sharp scalar conditional inequality

Let P be a probability, let r>=0 have finite gamma moment, and put
m=E_P r, with 1<gamma<=2. Let q be any scalar variable in
[lambda,Lambda], and set R=Lambda-lambda. Then

    |Cov_P(r,q)|^2
      <= R^2/[2 gamma(gamma-1)]
          m^(2-gamma) [E_P r^gamma-m^gamma].             (RGC1)

At m=0, r=0 almost surely and both sides are read as zero.
No boundedness or deterministic cap on r is assumed.

Here is a direct proof with the constant retained. For m>0 set
s=r/m, so E s=1, and s_t=1+t(s-1). For 0<=t<1,

    d^2/dt^2 E s_t^gamma
      =gamma(gamma-1) E[(s-1)^2 s_t^(gamma-2)].

Cauchy--Schwarz and concavity of z^(2-gamma) give

    (E|s-1|)^2
      <=E[(s-1)^2 s_t^(gamma-2)] E s_t^(2-gamma)
      <=E[(s-1)^2 s_t^(gamma-2)].

The first derivative at zero is zero. Integrating the second
derivative against 1-t, with the endpoint obtained by the finite
gamma moment, proves

    E s^gamma-1
      >=gamma(gamma-1)/2 (E|s-1|)^2.                   (RGC2)

Also, after subtracting the coefficient midpoint,

    |Cov(r,q)|
      <=(R/2) E|r-m|.

Together these give RGC1. The proof also covers gamma=2; its
concavity factor is then exactly one.

The constant is sharp. On two equally weighted atoms take

    r=m(1+epsilon), m(1-epsilon),
    q=Lambda, lambda,

with 0<epsilon<1. The covariance is m R epsilon/2, while

    E r^gamma-m^gamma
      =m^gamma gamma(gamma-1)epsilon^2/2+O(epsilon^4).

The ratio tends to the constant in RGC1. This is a statement
about the algebraic comparison, not an actual kinetic realization
or a native failure sequence.

## 2. Two actual-prior coefficient posteriors

Let mu be a probability on a latent measurable space, let
nu=r mu be a finite positive measure with finite gamma moment,
and pass both through the SAME probability kernel K(z,dy).
Write m=mu K, n=nu K and rbar=dn/dm. For a bounded coefficient
label q(z), define, on rbar>0,

    A_mu(y)=E_mu[q|Y=y],
    A_nu(y)=E_mu[r q|Y=y]/rbar(y).

Thus

    A_nu-A_mu=Cov_mu(r,q|Y)/rbar.                       (RGC3)

Apply RGC1 to each conditional probability and integrate. The
result is

    int rbar^gamma |A_nu-A_mu|^2 dm
      <= R^2/[2 gamma(gamma-1)]
           [int r^gamma dmu-int rbar^gamma dm].         (RGC4)

The right side is the exact Renyi-power data-processing deficit.
The integrand on rbar=0 is zero. No phase density, conditional
velocity density, finite-dimensional factorization, or common
coefficient posterior for the two observed populations is required.
What is required is a COMMON latent coefficient q and the same
observation kernel. It is invalid to apply this formula to two
unrelated controlled rows by naming both labels q.

The result applies separately to q(z,w) for every fixed physical
mark w whenever the original common row has the stated bounds.
The same right side then works for each w. That observation by
itself does not permit integration against an infinite Levy measure.

For normalized r, the Shannon limit is also exact. Assuming the
relative entropy is finite, RGC2's entropy version or its limit gives

    int rbar |A_nu-A_mu|^2 dm
      <= R^2/2 [int r log r dmu-int rbar log rbar dm].    (RGC5)

The same formula holds for equal finite mass after normalization.
It can also be read conditionally without equal total mass, using
E[r log r]-m log m at each conditional fiber. The two-atom small
perturbation makes the R^2/2 constant sharp.

## 3. Exact common-row relative-square current on finite channels

The next calculation is an isolated collision identity. Let the
physical mark measure Pi(dw) be finite, of mass J, and let K be a
fixed translation convolution so that it commutes with each jump.
Suppose the two latent populations evolve through the SAME row
q(z,w) in [lambda,Lambda]. Their observed forward collision
equations have the two posterior rows A_mu(y,w), A_nu(y,w).
For clarity assume smooth positive observed densities and integrable
terms; positive regularization gives the corresponding integrated
formula when its displayed quantities are finite.

Write rbar=n/m and

    c_w(y)=Cov_mu(r,q_w|Y=y),
    Delta_w rbar=rbar(y+w)-rbar(y).

For H_obs=int n^2/m, direct forward-generator duality gives

    (d/dt H_obs)_collision
      =-int m(y) A_mu(y,w)|Delta_w rbar|^2 dy Pi(dw)
        +2 int m(y)c_w(y) Delta_w rbar dy Pi(dw).        (RGC6)

Indeed Q_n=m(A_mu rbar+c_w), Q_mu=m A_mu, and

    2rbar L^*Q_n-rbar^2 L^*Q_mu

integrates to 2Q_n Delta_w rbar-Q_mu Delta_w(rbar^2).
The common-row part is exactly negative, without differentiating
the old posterior coefficient. The sole remaining term is the
posterior covariance in RGC6.

If the same constant reverse row theta<lambda is subtracted from
both observed equations, replace A_mu by A_mu-theta and put
beta=lambda-theta>0. The covariance c_w is unchanged. Young and
RGC1 at gamma=2 then give

    (d/dt H_obs)_collision
      <=-beta/2 int m|Delta_w rbar|^2 dy Pi(dw)
        +R^2 J/(2 beta) [H_full-H_obs],                 (RGC7)

where H_full=int r^2 dmu. This is a finite-channel consequence,
not an estimate for an infinite unweighted stable channel.

For a stable cutoff Pi=1_{|w|>epsilon}nu(dw), the same argument
has J=C epsilon^(-sigma). Its error is not uniform as epsilon
decreases. Original increment evenness allows the covariance term
to be written with a paired second difference before estimation,
but that fact does not remove the cutoff loss from RGC7 by itself.
Paying that paired expression would need an additional spatial or
auxiliary regularization argument with its true scores and faces.

## 4. The small-power and native-reference ledger

In RGC4 the constant is exactly of order 1/(gamma-1). Thus a
prospective physical Young payment that supplies one factor
gamma(gamma-1) leaves an order-one multiple of the information
deficit. It does not leave a second small factor. After Shannon
normalization the paid object is the actual conditional relative
entropy deficit in RGC5. There is no reason for that object to be
small merely because gamma is near one.

The same warning about normalizing powers is already inherited
KSE, `krylov_jump_small_power_entropy_factor_ledger.md`, blob
`833166041517a299f3d810c43cb90c184d5ee06b`. The new calculation
here is the sharp common-prior posterior comparison RGC1--5 and
its explicit finite-channel use, not a new small-power closure.

For actual reset cohorts, the old reference must also be exact.
QPS and QPE, blobs
`cce1a32869d96a2932e4f4aefadfd079130d4699` and
`5e3e8f3ed6232f26a3d231b4d4f3708badeaa260`, distinguish the
conservative old law from stopped or count-weighted populations.
The all-birth Poisson source score is unbounded. QPE1 gives its
relative second moment C/h; it does NOT give a deterministic
1/h density cap on the conservative old law. Any use of a cap
must define and verify a different dominating population first.
No such cap is needed for RGC1--7.

QPE's genuine uniform relative powers on h=r^B retain their
constant-core and order-of-limits restrictions. QOC, blob
`617affca3c5a2a761eb3aa143c6b5f3201bb4f9b`, separately pays the
cohort's own native observable but retains inverse-age curvature
and the affine-carrier distinction. NFI, blob
`929e24ea5cae006c57b09ac67152d2c556bfd95d`, keeps the difference
between projected information and a fine phase-density bound.
RGC does not change any of these source or reference interfaces.

The remaining positive objective is an actual X-time occupation
or native communication estimate. Full-phase occupation is not
substituted for it. RGC supplies a single lost-information quantity
for the two observed coefficient posteriors; its complete infinite-
activity, kinetic transport, source and fine-face payments remain
unproved.

