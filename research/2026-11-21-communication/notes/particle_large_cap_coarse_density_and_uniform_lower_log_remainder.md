# LCD36 — A large-cap polynomial coarse density and a uniform lower log remainder

21 November 2026 UTC. Author: `/root/height_particles`.
Root assigned this enlarged positive-observer probe after NAI's precise
coarse price. **Auxiliary kernel theorem; independent audit requested.**

The positive causal hard-cap observer may have a large cap while its
original copy amplitude stays fixed. Its lower logarithmic remainder is
uniform in that cap by positive convolution. At a short-time spatial
anchor gap, two allowed macroscopic reference jumps give a polynomial
coarse density instead of the fixed-cap exponential lower bound.

The complete copy clock is NOT proved uniformly bounded. The smoothed
one-jump age-endpoint ridge is explicitly a remaining concern. This note
does not assert that the coarse gain closes the native current.

## 1. Fixed amplitude, variable positive cap

Fix a positive copy amplitude a_ref that is allowed by the original
lower physical row. Choose a fixed c_0>0 with a_ref c_0^(-sigma) in the
proved positive HHD/HLS regime. For every C>=c_0 define the genuine
positive causal observer by its Levy measure

    M_h^C=a_ref int_0^h int_(|w|<=C s^(1/sigma))
              delta_((s-h)w,w) |w|^(-d-sigma)dw ds.   (C1)

Its density is K_h^C. With

    Q=d+2d/sigma,
    Z_h=(x/h^(1+1/sigma),v/h^(1/sigma)),

kinetic scaling gives

    K_h^C(x,v)=h^(-Q)p_C(Z_h),   p_C=K_1^C.          (C2)

The cap C is fixed before h tends to zero. It is allowed to be chosen
after a particular coarse horizon T. The amplitude a_ref does not grow
with C, and the exact current copy row remains

    b_h^C(w)=a_ref 1_(|w|<=C h^(1/sigma)).            (C3)

No assertion about the signed NQF convolution factor at small normalized
intensity is needed: every observer in this note is positive infinitely
divisible. In the unit-cap parametrization the intensity is a_ref C^(-sigma),
which can be arbitrarily small.

## 2. The uniform lower logarithmic remainder

The difference M_1^C-M_1^(c_0) is a nonnegative Levy measure. Therefore

    p_C=p_(c_0)*nu_C                                (C4)

for a probability nu_C. Its total jump activity need not be finite;
ordinary infinitely divisible convolution is the intended statement.
In particular p_C is smooth and strictly positive, and

    sup p_C<=sup p_(c_0)=:C_*<infinity               (C5)

uniformly over C>=c_0. Derivatives may be passed through the convolution
using the bounded derivatives of the fixed positive density.

For every fixed 1<r<2, HHD supplies the two lower bounds

    log p_(c_0)(z+e)-log p_(c_0)(z)
        -grad log p_(c_0)(z).e
                     >=-C_r min(|e|^2,|e|^r).       (C6)

The quadratic bound uses its globally bounded logarithmic Hessian;
the r bound uses its global Holder score. Their constants depend on the
fixed base observer, not the later cap C.

At a fixed z use the probability proportional to
p_(c_0)(z-y)nu_C(dy). C6 and Jensen give

    log[p_C(z+e)/p_C(z)]
       >=E_posterior[grad log p_(c_0)(z-Y)].e
                                      -C_r min(|e|^2,|e|^r).

The posterior mean is grad log p_C(z). It is integrable because the
fixed density and its logarithmic-score-weighted density have bounded
derivatives/tails; one can also differentiate C4 directly. Thus

    log p_C(z+e)-log p_C(z)-grad log p_C(z).e
                     >=-C_r min(|e|^2,|e|^r)         (C7)

with the SAME constant, uniformly in every positive cap C>=c_0.
This is a LOWER remainder only; no uniform upper logarithmic Hessian
or bounded pointwise score is asserted for the convolution.

## 3. A cap-independent physical log-row lower bound when sigma>1

Assume 1<sigma<2 and choose 1<r<sigma. At fixed h, pair the two
vertical physical increments of log K_h^C using C7. The linear scores
cancel by the original row's increment evenness. For every original
row bounded by 2Lambda,

    L_k log K_h^C(x,v)
       >=-C int min((|w|/h^(1/sigma))^2,
                     (|w|/h^(1/sigma))^r)nu(dw)
       >=-C/h.                                      (C8)

The integral is finite at zero because sigma<2 and at infinity because
r<sigma. The constant is independent of C, the sending phase, and any
exponential height weight. A positive infinite side passes by Fatou.

For a fixed exponential g(H)=exp(-theta H), its exact actual receiving
conjugate is at least log(K_post/K_pre). Consequently C8 gives the
corresponding complete original-row lower bound -C gK/h, independent of
theta and C, with the true receiving excess still nonnegative.
All actual height drift and copy terms remain separately in the current.

## 4. Two macroscopic reference jumps reach a short-time spatial anchor

Fix 0<d_*<D_*<infinity and M_*<infinity. There exist structural
L_*,T_*,c_*>0, depending on this compact target range and on the fixed
copy amplitude, such that whenever

    0<T<=T_*,      C>=L_* T^(-1-1/sigma),            (C9)

the density satisfies

    K_T^C(x,v)>=c_* a_ref^2 T^(d+2sigma+2),
    d_*<=|x|<=D_*,    |v|<=M_*.                     (C10)

Here C may be any larger cap as well. We prove C10 on the actual
positive infinitely divisible law, without a saddlepoint estimate.

Choose two remaining-age intervals I_1,I_2 inside [T/4,3T/4], each of
length comparable to T and with separation comparable to T. For fixed
s_j in I_j, the two phase marks satisfy

    x=(s_1-T)w_1+(s_2-T)w_2,
    v=w_1+w_2.                                      (C11)

The inverse is

    w_1=[x-(s_2-T)v]/(s_1-s_2),   w_2=v-w_1.

For sufficiently small T and for every target in the stated compact
range, both |w_j| lie between b/T and B/T, with fixed 0<b<B. The same
bounds, enlarged once, hold if the target is shifted by a phase error
with |error_x|<=d_*/4 and |error_v|<=1.

Select from C1 the symmetric velocity shell

    b/(2T)<=|w|<=2B/T

on each of I_1 and I_2. C9 makes the entire shell lie inside the literal
cap C s^(1/sigma). This is a finite independent Poisson component with
total intensity at most C a_ref T^(1+sigma). The remaining Levy measure
is positive and increment-even, since the removed shell is symmetric.

The remainder is an actual upper-stable additive velocity law on this
interval. The small-martingale/large-jump estimate bounds the probability
that its velocity supremum exceeds 1 by C a_ref T. Its position phase
is minus the integrated velocity, so with probability at least 1/2 for
small T its final phase error has |error_v|<=1 and |error_x|<=d_*/4.
The bound is uniform in C; no second moment of untruncated stable jumps
or total finite activity of the remainder is required.

On the selected component, retain exactly one jump from each age band
and no other selected jump. The joint density is

    exp(-mass_selected) a_ref^2
        |w_1|^(-d-sigma)|w_2|^(-d-sigma)
                               ds_1 ds_2 dw_1 dw_2.

The Jacobian of (w_1,w_2)->(x,v) in C11 is |s_1-s_2|^d. Thus at every
allowed shifted target its phase density is bounded below by

    c a_ref^2 T^(2d+2sigma) T^(-d) |I_1||I_2|
       >=c a_ref^2 T^(d+2sigma+2).                  (C12)

The no-other-selected-jump factor is bounded below uniformly. Convolve
this density with the actual independent remainder on its probability
at least one-half event. This proves C10, first almost everywhere and
then everywhere by continuity of the positive density.

## 5. A polynomial normalized coarse value on the native anchor law

Use NAI36's own-anchor actual pair and its uncompleted receiving-power
potential, with exponent 0<a<1 and gain eta. Its exact entrance bound is

    E U_delta<=2Abar delta+C_a eta c_ch^(1-a)T^gamma,
    gamma=1+sigma-a sigma,                          (C13)

where c_ch is the physical midpoint-channel amplitude, distinct from
the observer cap C. Choose the common good delta small after all finite
parameters, and choose C as in C9, enlarged by a fixed factor so the
same condition holds at h0=T-delta. NAI's one-time entrance estimates
place the relative phase in a fixed compact spatial annulus and velocity
ball with probability at least 7/8. Markov's height cut gives another
probability at least 7/8. On their intersection apply C10.

With the UNIFORM normalizer C_* in C5, for every fixed theta>0,

    D_theta^C(delta)
      =E[exp(-theta U_delta)p_C(Z_(h0))/C_*]
      >=c T^m exp[-C theta Abar delta
                     -C_a theta eta c_ch^(1-a)T^gamma],
    m=Q+d+2sigma+2
      =2d+2d/sigma+2sigma+2.                       (C14)

The fixed a_ref^2 factor is included in c. In contrast to NAI A25,
the kernel part of minus log of this coarse value is only m log(1/T).
All gain/weight entrance prices remain unchanged and explicit. The cap
C is now fixed for the rest of this one terminal experiment.

For this fixed finite C, the bounded-jump observer still has light
tails and all polynomial moments. EGB and a fixed theta therefore imply
the usual fine upper bound D_theta^C(h)<=C_(C,theta)h^(theta/sigma).
Its prefactor may grow with C and theta; this note does not suppress it.

## 6. The complete copy term is the remaining kernel obligation

The exact positive observer identity is still

    partial_h K_h^C=B_h^C K_h^C+v.grad_x K_h^C,

with the FULL enlarged physical copy row C3. Its scaling identity is

    h B_h^C K_h^C/K_h^C
       =-Q-[(1+1/sigma)X+V].grad_X log p_C
                                   -(1/sigma)V.grad_V log p_C. (C15)

C7/C8 control a lower physical logarithmic remainder. They do not
bound the last displayed signed dilation/copy expression from above.
In particular a convolution can create covariance in the upper log
Hessian, which was never controlled in Section 2.

The natural coarse two-jump configurations in C10 are away from the
one-jump cone. A regionwise O(1/h) copy bound there would be useful.
By contrast, a smoothed one-jump age-endpoint ridge can have a bounded
transverse score multiplied by a velocity of size R, and hence a copy
rate of order R/h. This remains a risk to audit, not a theorem supplied
by C10. The complete global copy tail and the finite log-time transition
must be paid before comparing C14 with the native fine face.

## Exact sources and provenance

* NAI36 v2, `particle_zero_anchor_initialization_and_full_phase_receiver_price.md`,
  `8b278d134f60fb82c01b09d56282491317c723ed`; independent direct audit
  `8e170a4c2d2753a376cf88ec509d348a3b120582`.
* HHD36, `particle_hardcap_hessian_decay_and_holder_score.md`,
  `6c2c71442085f65e08840812a61c60ee935cc464`; independent audit
  `3f0015fa819dc5cfb58f058dd3e896d74970be8d`.
* HLS32, `../../2026-11-19-morning-continuation/notes/alternative_hardcap_logarithmic_relative_derivatives.md`,
  `45888cc3a772c172f21c440acb256128158c01d1`.
* HCC36, `direct_hardcap_copy_clock_and_native_noise_ceiling.md`,
  `4e832df0e8d5ec180915bb537d52f5bf02af307f`, supplies the exact copy
  identity; its sections on this identity were re-read.
* NFL36, `particle_native_future_potential_lower_bound.md`,
  `4675c2eaa2226f979b21ffa0deab90dc7c6553e7`, proves the elementary
  upper-stable maximal estimate used for the independent remainder.

Root identified the need for a sharper regionwise clock after assigning
the enlarged-cap probe. Contact independently flagged the same age-endpoint
ridge concern. No signed-factor positivity outside its proved range,
uniform copy-clock estimate, or target closure is asserted here.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
