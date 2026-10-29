# Dini label blur pays a growing logarithmic annulus of bounded covariances

Date: 2026-10-28. Author: /root/counterprobe.
Status: elementary consequence of LDB and LDN; independent check requested.
This is an observation-space covariance estimate, not yet an entropy
commutator estimate or a solution to the unrestricted target.

Inputs: rank_log_transport_dini_label_blur.md (LDB), and
rank_log_transport_dini_noise_extension.md (LDN).
Their full same-time logarithmic-subcoupling hypothesis and velocity-weight
restrictions remain in force.

## DLC1. A quantitative improvement for convolution semigroups

Let nu_i(dt,dx)=dt mu_i(t,dx) be LDB's finite tagged measures, with total
mass M. For independent standard isotropic symmetric sigma-stable noise G,
or standard Gaussian noise, write R(r) for the total common mass of the two
spatially smoothed tagged measures at noise scale r. LDB/LDN give
    integral_0^1 R(r) dr/r < infinity.                         (DLC1.1)

R(r) is nondecreasing in r. For stable noise, if r_2>=r_1, the observation
at r_2 has the same joint law with the tag as
    (X+r_1 G_1) + (r_2^sigma-r_1^sigma)^(1/sigma) G_2,
where G_1,G_2 are independent standard stable variables independent of the
original tagged state. For Gaussian noise use the power 2. Applying an
additional independent channel cannot decrease the minimum classification
error. The physical time t is retained exactly in this comparison.

For 0<r<1,
    (1/2)log(1/r) R(r)
      <= integral_r^(sqrt(r)) R(u)du/u ->0.
Consequently
    R(r)=o(1/log(1/r)).                                        (DLC1.2)

This is a full limit, not only a subsequence. It also holds at r=c h^b for
every fixed c,b>0:
    log(1/h) R(c h^b) ->0.                                    (DLC1.3)

## DLC2. The statistic in the triangular kinetic smoother

At a fixed auxiliary smoothing time h, consider the standard constant-
coefficient kinetic stable observation of a prior phase point (X,V):
    Z_h^x = X+hV+integral_0^h(h-r)dL_r,
    Z_h^v = V+L_h,
where L is an isotropic stable Levy process independent of the ENTIRE prior,
including the binary tag I and any extra control variables. Then
    Z_h^x-h Z_h^v = X-integral_0^h r dL_r.                     (DLC2.1)

The right-hand noise is independent of the prior and has stable scale
    c h^(1+1/sigma),
where c>0 is fixed by the extracted constant stable multiplier. This follows
directly from its characteristic exponent
    C |xi|^sigma integral_0^h r^sigma dr
       =C |xi|^sigma h^(1+sigma)/(1+sigma).
For reverse transport -V, use Z_h^x+h Z_h^v instead; the same conclusion
holds with the sign of the stable integral changed.

The same formula holds for Gaussian kinetic noise with sigma=2. No
independence between the two components of the kinetic noise is claimed.

Let f_h(t,z) be the total smoothed phase density of the finite tagged prior,
and P_h(t,z)=P(I=1 | t,Z_h=z) its posterior. Additional observations can only
decrease integrated conditional variance. For a binary posterior p,
p(1-p)<=min(p,1-p). Using (DLC2.1) as a statistic therefore gives
    U(h):=integral f_h P_h(1-P_h) dt dz
       <=R(c h^(1+1/sigma)).
By DLC1,
    log(1/h) U(h) ->0.                                       (DLC2.2)

If the prior is the W(V)-weighted law in LDB4, this argument uses exactly
that finite prior. Weighting by a function of the original state preserves
independence of the newly sampled auxiliary stable noise. This calculation
does not remove the weight and does not shift or smooth physical time.

## DLC3. A logarithmic annulus of arbitrary bounded posterior covariances

Suppose A_(h,w) is any jointly measurable real random variable associated
with the original prior and optional extra controls, with
    |A_(h,w)|<=K
uniformly in h,w. It may depend arbitrarily on w and on h. Let
    C_(h,w)(t,z)=Cov(I,A_(h,w) | t,Z_h=z)
under the SAME finite prior and SAME smoother as DLC2.

Conditional Cauchy--Schwarz gives
    |C_(h,w)|^2 <=K^2 P_h(1-P_h).                             (DLC3.1)
Let 0<ell(h)<R_0(h)<infinity obey
    log(R_0(h)/ell(h))<=C_0 log(1/h)
for all sufficiently small h. Then Tonelli and polar integration imply
    integral f_h(t,z)
       integral_(ell(h)<|w|<R_0(h))
              |C_(h,w)(t,z)|^2 dw/|w|^d dt dz
       <=K^2 |S^(d-1)| C_0 log(1/h) U(h) ->0.                (DLC3.2)

Thus a bounded, arbitrarily row-dependent coefficient can be inserted as
A_(h,w) if an analytic identity truly produces its covariance with the
immutable binary label under this posterior. No finite-rank or regularity
assumption on A is needed for this observation-space estimate.

There is a stronger binary estimate. If A_(h,w) lies in an interval of
length Delta, then, writing a_i=E[A_(h,w)|I=i,t,Z_h=z],
    C_(h,w)=P_h(1-P_h)(a_1-a_0).
Conditional expectations on a zero-probability tag can be defined
arbitrarily in the interval. It follows that
    |C_(h,w)|<=Delta P_h(1-P_h),
    |C_(h,w)|^2/[P_h(1-P_h)]
                     <=Delta^2 P_h(1-P_h),                   (DLC3.3)
where the quotient is zero when P_h is zero or one. Therefore the
conclusion (DLC3.2) remains true with its squared covariance replaced by
    |C_(h,w)|^2/[P_h(1-P_h)].
In particular, it pays ONE inverse label-variance denominator at the
SAME observation. The estimate applies to a coefficient in [lambda,Lambda]
with Delta=Lambda-lambda.

## DLC4. Exact interface still missing

Equation (DLC3.2) does NOT bound the posterior displacement
    E[A_w|Z_h=z+(0,w)]-E[A_w|Z_h=z],
nor any spatial derivative, a second inverse label-variance denominator,
a denominator at a DIFFERENT observation, or a velocity weight inverse.
It controls the squared covariance with I under one observation, including
the single normalized version (DLC3.3). Other replacements require their
own proof.

In particular, Dini decay does not automatically pay factors h^(-a), a>0.
A proposed unrestricted-kernel entropy argument must identify the exact
label covariance, preserve the same prior and smoother, show that its
remaining increment measure has only logarithmic mass, and control the
discarded inner/outer increment ranges. This note records a usable gain
if those identities are available; it does not assert them.

