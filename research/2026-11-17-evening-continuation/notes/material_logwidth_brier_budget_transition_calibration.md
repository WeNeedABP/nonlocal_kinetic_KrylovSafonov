# A sharp log-width Brier budget does not by itself pay a transition current

Date: 2026-11-17 UTC. Author: `/root/material_time`.
Identifier: **LBC28**, version 1.
Status: proved static Gaussian diagnostic. This is not an actual full-row
kinetic time-strip example and is not a target counterexample.

SFF27 supplies, on its actual native law, a bounded integral of Brier
risk over logarithmic Gaussian widths. The following exact Gaussian
calibration shows that this integral bound, even together with its
pointwise 1/z consequence and the proposed bounded-slope size, cannot
alone make the entire transition current small. The native material
derivative is an additional, substantive input.

## 1. Exact Gaussian priors and their full risk profile

Fix 0<t<1/4 and a positive number c. Put h=exp(-c/t), and take

    mu_0=delta_0,       mu_1=t delta_h

on the real line. Observe through a centered Gaussian of standard
deviation R_z=exp(-c z). Write its density as g_R, so

    P_0(y)=g_R(y),       P_1(y)=t g_R(y-h),
    B_z=integral P_0 P_1/(P_0+P_1).

These are finite measures of masses 1 and t. All risks are homogeneous,
without a normalization by the rare color's mass. Uniform constants
depending only on c give

    c_1 t<=B_z<=t,                    0<=z<=1/t,           (LBC1)
    B_z<=min(t,sqrt(t) exp[-exp(2c(z-1/t))/8]),
                                           z>=1/t.       (LBC2)

For the lower bound in LBC1, h/R<=1. On the set |y/R|<=1 the
likelihood ratio `g_R(y-h)/g_R(y)` lies between exp(-3/2) and exp(1).
Its Gaussian mass is a fixed positive number, so the displayed Brier
integral is at least a fixed multiple of t. The upper bound t follows
pointwise. For LBC2 use

    P_0 P_1/(P_0+P_1)<=sqrt(P_0 P_1),
    integral sqrt(g_R(y)g_R(y-h))=exp(-h^2/(8R^2)).

Consequently

    c_2<=integral_0^infinity B_z dz<=C_c,                 (LBC3)
    B_z<=C_c/(1+z).                                     (LBC4)

For a direct tail calculation, split z-1/t at
`(2c)^(-1) log(8 log(1/t))`. The first piece costs at most
`C t log log(1/t)`, and on the second substitute
`r=exp(2c(z-1/t))/8`; its integral is bounded by
`C sqrt(t) integral_(log(1/t))^infinity exp(-r) dr/r`.
This proves LBC3. For LBC4, on the first part t<=1/z.
On the second, `(1+z) min(t,sqrt(t) exp[-exp(2c(z-1/t))/8])`
is uniformly bounded, by the same split and elementary exponential
decay. Thus this is a genuine Gaussian family with the precise
types of risk bounds appearing in SFF3--4.

## 2. A bounded-slope entropy loses order-one mass anyway

Use the symmetric concave capped entropy

    phi_t(u)=min(u/t,1,(1-u)/t),
    E_t(z)=integral (P_0+P_1) phi_t(P_1/(P_0+P_1)).       (LBC5)

It vanishes at both axes, is equal to one on [t,1-t], and has
one-sided slopes bounded by S_t=1/t. It is piecewise linear; its
copy derivative can be read as a measure or it can be approximated
by smooth concave entropies with the same conclusions below.

If both atoms were at zero, E_t would be exactly one: the posterior
is t/(1+t), and the factor 1+t cancels its entropy value 1/(1+t).
The two density first variations of this capped entropy lie in
[0,1/t]. Since

    ||t g_R(.-h)-t g_R||_1<=C t min(h/R,1),

we have `E_t(z)>=1-C h/R` when h/R is small. Also E_t<=1 everywhere,
by phi_t(u)<=u/t. At

    z_a=1/(2t),       z_b=1/t+(1/c)log(1/t),

these facts and LBC2 imply

    E_t(z_a)>=1-C exp[-c/(2t)] ->1,
    E_t(z_b)<=2 B_(z_b)/t
       <=2 t^(-1/2)exp[-1/(8t^2)] ->0.                  (LBC6)

The Gaussian observation at a larger R is a further independent
Gaussian garbling of an observation at a smaller R. Concavity and
homogeneity of the entropy therefore make E_t nonincreasing in z.
For each fixed t it is locally absolutely continuous on finite
positive-width intervals, using its bounded first variations and
the L1 derivative of the Gaussian. Thus

    integral_(z_a)^(z_b) -dE_t(z)=1-o(1),               (LBC7)

despite the uniform log-width budget LBC3. Smooth concave
approximations of phi_t preserve, for example, a fixed positive
lower bound in LBC7, retain zero endpoint values, and have slopes
at most C/t. No singular entropy formula is necessary for the
obstruction.

This is a statement about the negative COPY current. It does not
say that the full physical current of an actual kinetic law would
fail to compensate it. Its purpose is to prevent paying that
transition solely from an unweighted bound on integral B_z dz.

## 3. Compatibility with the proposed logarithmic slope sizes

Let alpha tend to zero, L=log(1/alpha), and choose

    t=(log L)^(-a),       0<a<1.

Then S_t=(log L)^a=o(log L), and alpha S_t times any fixed power
of L tends to zero. Nevertheless LBC7 persists. The resolving
width z about 1/t remains well inside SFF's admitted range
`z<=c_f/alpha` for every fixed positive c_f.

For a kinetic position observation of scale R^(1+sigma), take
c=1+sigma in Sections 1--2 and put both velocities equal to zero.
The common velocity Gaussian factor cancels from all posterior and
risk formulas. This realizes the same calibration within a full
phase Gaussian observation family.

Even the static sharp-field and one-time fidelity inputs can be
matched. Let delta=alpha/t<1 and define a velocity-independent
field on one spatial coordinate by

    F_alpha(x)=(1-delta)
       min(1,[(x/h)_+]^(alpha/(1+sigma))),
    h=exp[-(1+sigma)/t].                                (LBC8)

Its kinetic same-time alpha-Holder seminorm is at most

    (1-delta) h^(-alpha/(1+sigma))
       =(1-delta)exp(delta)<=1.                         (LBC9)

At the original atoms, F_alpha is zero and 1-delta, respectively.
The original-bit error is exactly t delta=alpha, while every
velocity second difference of F_alpha vanishes. Smooth spatial
approximations preserve the Holder bound and converge at the two
atoms, giving arbitrarily small fixed-alpha prelimit errors.

The crucial qualification is that these priors and fields have
NOT been realized over a fixed positive time interval under a
full lower-bounded stable kinetic row. In such an evolution,
`T F_alpha=v partial_x F_alpha` is the missing quantity. Setting
the static velocities equal to zero does not construct that law
or pay its actual time-integrated material derivative. Thus LBC8
does not contradict CPB and does not evade the native temporal
constraint emphasized by the current research.

## 4. Exact conclusion and next use-point

SFF27's bounded log-width risk integral is useful when an independently
derived current has the correct risk weight and a small prefactor.
It cannot by itself replace a proof that a bounded-slope transition
has such a prefactor. The loss in LBC7 is order one even under the
proposed slope-growth schedule and the one-time sharp-field data.

A successful transition estimate must use the SAME full kinetic law
and its paid CPB material transport/collision clocks, or another
additional structure not present in this static calibration. In
particular neither LBC3 nor the mere pointwise inequality
`phi_t(u)<=2 S_t u(1-u)` yields that estimate.

Sources inspected: SFF27 v1, `320742338a112dfbad318460c9729acc6d46aacc`;
BGR27 v2, `bd492bf2be595774ac9e6634a668012f8a67462c`;
CPB v2, `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
All three were read completely for this test. The Gaussian calculation
above is new and self-contained; it asserts no new external theorem.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
