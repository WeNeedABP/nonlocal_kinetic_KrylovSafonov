# Actual material tests with uniform noisy and unbounded logarithmic scores

Date: 2026-11-18 UTC. Author: /root/native_current.
Identifier: NUT31, version 2.
Version 1 is preserved at blob
f6dcd08943f238f9951ad36df511a4ef1321eff7.
Version 2 only makes the matching-score scope explicit below.
Status: proposed complete actual-history weak material estimate;
independent audit requested. No sign of the spatial covariance is proved.

The noisy Shannon first variations need not be paid by their global
inverse-noise Lipschitz bound. Their weighted logarithmic variation is
controlled by the true population variation, uniformly in the noise
floor. On a compact output set, the original stable lower bound applies
to EACH tag population. The actual decoder error then gives the same
polynomial smallness as RWT. This also permits the true unbounded
logarithmic scores, and an age-dependent noise floor.

All laws, fields, tags, coefficients, and receiving values below are
the original ones. This result is a paid material test over the actual
histories; it is not a frozen sign assertion.

## 1. Frozen inputs and actual experiment

Use the same original CPB/NFC experiment, fixed genuine velocity stop,
and selected good base as RSD31 v2 and RWT31 v3:

- RSD31 v2, 7b16e55cb77dec90364c72eb79e4cc06d76b359c;
- RWT31 v3, 6e7ac0164355263ec1f7467ffa4e264466315ad6;
- EMB31 v1, fccaa59496b2f27bb6c799f25835a34772820041;
- FSO31 v3, 886f185b8dce8a461e410146edb7e2fae466f03c;
- NFC31, 56d129073524b79e267918b34ce2af341689fe97.

The noisy scores are NSH31 v2's ORIGINAL-population first variations,
source hash 09a66294463a1802aef7e5267ec3742a895b5cf4.

Write mu_i for the live immutable-tag priors after the actual stop at
|V|=M. The live sources lie in a fixed phase compact. The original
even row satisfies q_0<=q<=q_1. Let

    h=exp(-theta F/alpha),          0<h<=1,
    e_i(t,z)=g(t,x)-i,              |e_i|<=1.

The decoder g is independent of velocity. In addition to its weighted
estimate, RSD's raw pointwise estimate gives

    bar e_*(t)=sum_i integral |e_i| dmu_i,
    integral bar e_*(t)dt<=C_M alpha+o_j(1).                 (NUT1)

Indeed RSD7 uses the UNWEIGHTED original curvature budget RSD2,
the original clipped fidelity and the compact raw range. Multiplying
by h was optional. Select the good base t_0 using this stronger
unweighted average, so bar e_*(t_0)<=C_M alpha+o_j(1).
The same nonnegative fold and h source estimates still hold there.

The complete positive h source is denoted dS_*. It includes the
inherited corner source, if present. With

    p_*(t)=sum_i integral h integral q Phi(h'/h)nu(dw)dmu_i,
    Phi(s)=s-1-log s,

the inherited estimate is

    p_*(t)dt<=dS_*(t),       integral dS_*<=C theta+o_j(1). (NUT2)

True stopped h values are retained in deriving this budget.
Both live weighted tag masses stay above a fixed positive constant
when M is sufficiently large and theta sufficiently small, as in RWT.
These lower bounds can be fixed uniformly for subsequently larger M
and smaller theta.

For a fixed compact interval of terminal horizons J, put r=T-t>=r_f,
and use the exact full stable observer in the free chart:

    P_i(t,y)=integral K_r(y-Xi_r z)h(z)dmu_i(t,z),
    P=P_0+P_1,           p_i=P_i/P,
    R_i(t,y)=integral K_r(y-Xi_r z)h|e_i|dmu_i.             (NUT3)

In particular 0<=R_i<=P_i. The notation R_i here denotes the ERROR
population, not the removal measure; true removals below are written
dmathcalR_i.

## 2. Scores, including zero noise and an adaptive floor

For 0<delta<=1/4, let Q_delta be the binary flip channel and define

    P_delta,j=sum_i Q_delta(i,j)P_i,
    R_delta,j=sum_i Q_delta(i,j)R_i,
    beta_i^delta=sum_j Q_delta(i,j)[-log(P_delta,j/P)].

At delta=0 use Q_0=identity and

                       beta_i^0=-log p_i.                (NUT4)

Thus the zero-noise scores are unbounded as functions of an arbitrary
posterior, but finite at every actual positive-age output because
P_i>0. These are not the first variations of a posterior formed from g.

Allow either a fixed delta, zero noise, or a C^1 age schedule
delta=delta(r) in (0,1/4] with

                   |r delta'(r)|<=kappa delta(r).        (NUT5)

For example delta(r)=epsilon(r/H_0)^kappa on 0<r<=H_0,
with epsilon<=1/4, satisfies this. The actual tests are

    phi_i^T(t,z)=integral K_r(y-Xi_rz)
                      beta_i^(delta(r))(t,y)dy.           (NUT6)

They use the original immutable-bit posterior throughout.

## 3. Global logarithmic growth and each-tag compact lower bounds

Let Q=d(1+2/sigma), p=2(d+sigma), and
A=d+2sigma+2, as in RWT. Its full stable lower bound applied to
EACH tag, using that tag's positive mass, gives

    P_i(t,y)>=c (1+M)^(-p) r^A (1+|y|)^(-p),
    P(t,y)<=C r^(-Q),                                    (NUT7)

after changing fixed structural constants and taking r<=H_0.
This follows directly from K_1(Y)>=c(1+|Y|)^(-p), kinetic
scaling, and the fixed live source radius O_H(1+M). It does
not use a physical transition density.

Put L_M=1+log(2+M) and ell(r)=1+log(H_0/r). Then

    0<=beta_i^0(t,y)
       <=C[L_M+ell(r)+log(1+|y|)].                        (NUT8)

The same bound, with another structural constant, holds for every
beta_i^delta, uniformly in delta. Indeed the own noisy probability
is at least (1-delta)p_i, while the cross-channel contribution is
at most delta log(1/delta)<=1/e.

On |y|<=R, the same lower bound and ||K_r||_infinity<=C r^(-Q)
give, for all noisy channels and also delta=0,

    R_delta,j/P_delta,j,  (R_0+R_1)/P
       <=min(1,C_(M,R) r^(-A-Q)e_*(t)),                   (NUT9)

where e_* is the weighted error and e_*<=bar e_*.
The constant is independent of delta. This is the place where
the lower bound for both tag populations improves the generic
C^1-test argument.

## 4. Uniform logarithmic variation on the actual population path

First freeze delta. For every absolutely continuous population
variation,

    d beta_i^delta
       =dP/P-sum_j Q_delta(i,j)dP_delta,j/P_delta,j.

Therefore

    sum_i R_i |d beta_i^delta|
       <=[(R_0+R_1)/P]|dP|
           +sum_j [R_delta,j/P_delta,j]|dP_delta,j|
       <=2 sum_i |dP_i|.                                (NUT10)

On a compact output set the last bound has the additional common
factor from NUT9. These statements are uniform for delta in [0,1/4].

They also give the required finite-secant estimate at actual
positive-source or positive-removal atoms. Interpolate the actual
added or removed tagged population linearly, together with its
corresponding error population. The inequalities 0<=R_i<=P_i
continue to hold along the interpolation, and

    sum_i |dP_i| <=sum_i |Delta P_i| ds.

Integrating NUT10 prices the entire logarithmic test variation by
twice the true added or removed mass. Use the inherited chronology
when source and removal contributions coincide. There is no inverse
noise factor or fictitious density for the removal time.

Now insert RWT's exact population identity

    dP_i=(A_i+C_i)dt+dS_i-dmathcalR_i.

Its full generator and receiving-cross estimates are unchanged.
The compact A part is bounded by
C_(M,R) alpha r_f^(-B_0); the compact C part is bounded by
C_(M,R) sqrt(theta alpha r_f^(-B_0)), where

               B_0=A+Q+1=2d+2d/sigma+2sigma+3.           (NUT11)

The source and removal variation in NUT10 cost their actual masses.
On the output tail use NUT10 without the small factor and apply
RWT9 and RWT13. Consequently the part of the score variation due
to the changing ORIGINAL populations is at most

    C_(M,R)[alpha r_f^(-B_0)
                 +sqrt(theta alpha r_f^(-B_0))]
      +C[theta+delta_M+R^(-sigma)
                     +R^(-sigma/2)sqrt(theta)]+o_j(1),    (NUT12)

uniformly in the noise floor. Here delta_M<=C M^(-sigma) is the
actual fixed-stop probability, and R is above a fixed multiple
of the source radius. This is the analogue of RWT14 for the
logarithmic scores themselves.

For the additional prescribed age dependence in NUT5, differentiate
the two-point channel formula at fixed u. Directly,

    |partial_delta beta_i^delta|
        <=C/delta+2 log(1/delta),
    |partial_t delta * partial_delta beta_i^delta|
        <=C kappa/r.                                    (NUT13)

Here partial_t delta=-delta'(r). This extra part costs at most
C_M kappa alpha/r_f after integration against the actual decoder
error. It is absent for delta=0 or a constant noise floor.

## 5. Frozen kernel action and the full receiving cross

Stable logarithmic moments and NUT8 imply at a live source

    |phi_i(t,z)|<=C L_M ell(r).                           (NUT14)

At a literal receiving velocity v+w the bound is instead
C[L_M+ell(r)+log(1+|w|)]. No receiving feature is replaced by
its sender value.

The FSO relative derivatives, integrated against NUT8, give at
live sources

    |(T+L_q)phi_i|_(posterior and delta frozen)
                         <=C L_M ell(r)/r,
    integral q |delta_w phi_i|^2 nu(dw)
                         <=C L_M^2 ell(r)^2/r.            (NUT15)

For the first bound, the free chart cancels transport and leaves the
physical-versus-copy kernel action. To check both estimates, split
marks at r^(1/sigma) and at one. Below the first scale the relative
first or second kernel derivative gives the appropriate linear or
quadratic increment. The middle marks cost at most ell(r) or its
square times rate C/r. Above one use the literal receiving bound
log(1+|w|); its first and second powers are stable-integrable.
No original mark is discarded.

The product cross can now be paid without a bounded-logit Young
inequality. Since e_i has no velocity jump and h+h'<=2, Cauchy gives

    |sum_i integral q (h'-h)e_i delta_w phi_i dmu_i nu|
      <=C sqrt(p_*(t))
          [sum_i integral q(h+h') e_i^2
                              |delta_w phi_i|^2 dmu_i nu]^(1/2)
      <=C L_M ell(r) sqrt(p_*(t) bar e_*(t)/r).            (NUT16)

The first factor uses
(h'-h)^2/(h+h')<=C h Phi(h'/h).
The unweighted decoder estimate NUT1 pays the second factor.
Its actual time integral is at most

                  C_M sqrt(theta alpha ell(r_f)^2/r_f). (NUT17)

Thus the full receiving cross tends to zero at any sufficiently
small polynomial floor. This argument also covers all far receivers.

## 6. Positive source and literal logarithmic exit payments

The exact product is still

    B(h e_i phi_i)=h phi_i Tg+e_i B(h phi_i).

The complete positive source term e_i phi_i dA^h cannot be priced
by a uniform-in-r sup norm. Average the genuine terminal horizons
first. By NUT14 and the elementary integrability of the logarithm,

    sup_t integral_J 1_(t<=T-r_f) ell(T-t)dT<=C_J,
    integral_J dT integral |e_i phi_i|dA^h
                                  <=C_J L_M theta+o_j(1). (NUT18)

This is a real horizon integral; no singular-age clock is omitted.

The actual fixed-stop receiver can have a velocity overshoot.
The same full stable maximal estimate used for RSD4 gives

    E[1_(tau_M<H)(1+log(1+|V_(tau_M)|))]
                                  <=C L_M M^(-sigma).    (NUT19)

For example, use the maximal tail C s^(-sigma) for s>=M, and
integrate it against 1/(1+s), adding
log(1+M)P(tau_M<H). The initial velocity margin is fixed.
The position at that receiver remains within the live position
compact because X is continuous. Combining NUT8, stable log
moments, NUT18's horizon integration and NUT19 therefore prices
the full true fixed-exit face by C_J L_M M^(-sigma).

The original expanding box has vanishing logarithmically weighted
receiver mass. On the fixed-M stopped experiment, all live positions
and velocities are already compact; any remaining simultaneous
large box overshoot is a true velocity overshoot. NUT19's tail
calculation tends to zero at the expanding threshold. Such a
receiver is removed only once. No value zero is inserted into
the source budget.

At the good base the error is O_M(alpha). At the averaged fine
face its product with the test is O_M(alpha ell(r_f)), by NUT1
and NUT14. Both are among the vanishing terms below.

## 7. Complete weak material estimate

Combine the exact product identity, NUT12--19, and the true
initial/fine/exit faces. A convenient slightly enlarged bound is

    |integral_J dT integral_(t_0)^(T-r_f)
            sum_i integral h phi_i^T Tg dmu_i dt|
       <= C_(M,R)(1+kappa)
            [alpha r_f^(-B_0) ell(r_f)^2
                +sqrt(theta alpha r_f^(-B_0)ell(r_f)^2)]
          +C_J L_M theta+C_J L_M M^(-sigma)
          +C_J[R^(-sigma)+R^(-sigma/2)sqrt(theta)]
          +o_j(1).                                      (NUT20)

The constants are independent of delta, including the case delta=0,
and independent of the amplitude epsilon in the age schedule.
They may depend on the fixed structural tuple, horizon interval,
decoder support, M and R as explicitly indicated. The error o_j
is taken at fixed native and observation parameters, as throughout.

At a classical stage the logarithmic tests may first be capped
smoothly and then uncapped. NUT8 and the stable logarithmic
moments control their values; NUT10 controls their population
variation; NUT15--17 control the receiving terms. These give the
required dominated limits. Equivalently the zero-noise formula
can be proved directly with the strictly positive P_i. No
unjustified exchange with an unbounded native derivative is needed:
the asserted signed native quantity uses the same classical-first
limsup or limit convention as RWT.

Choose r_f=alpha^(sigma K) with sigma K B_0<1. At fixed M,R,
theta and kappa all polynomial-floor terms vanish. One may then
make the actual exit and output tails small and choose theta to
pay L_M theta. Alternatively choose a compatible single diagonal,
with alpha last. Every source, posterior and coefficient stays
on the original weighted law throughout.

## 8. What is and is not gained

The paid tests now include the true logarithmic posterior scores
and every bounded-noise Shannon score uniformly down to zero noise.
This uniformity attaches beta_i to its ORIGINAL matching tag i.
Bounded fixed multiples of each matching score are also allowed.
It does not automatically apply to a common log-odds test
beta_1-beta_0 attached to both tags: the cross ratio R_i/P_(1-i)
need not be bounded. That different test can be treated at positive
age-dependent noise by the separately weighted RWT argument, but
its source constants need not be uniform as the noise amplitude
tends to zero. No such cross-tag claim is part of NUT20.
The moving-posterior source and removal estimates do not need
a factor 1/delta. A schedule delta(r)=epsilon(r/H_0)^kappa
adds only its explicit decoder-error payment.

This is useful for a Shannon current with an age-adaptive noise
floor: it supplies the actual weak material term without a hidden
inverse-noise source loss. It does not alter the physical or copy
entropy production, and it does not establish a lower bound for
the surviving spatial coefficient covariance. No absolute estimate
on integral h|Tg| follows.

