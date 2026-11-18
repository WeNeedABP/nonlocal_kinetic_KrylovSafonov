# A full-mark zero-receiving-cost test at low amplitudes

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **ZLC28**, version 1.
Status: exact one-time, full-stable current diagnostic. It is not a native future-strip construction or a target counterexample. It strengthens the low-amplitude gate by making the complete current independent of the auxiliary row.

## 1. Actual two-source Gaussian geometry

Use FSC28's two equal-mass sources

    z0=(-eta,-a), z1=(eta,a), d=(eta,a),
    A=|d|/epsilon, b=a/(epsilon|d|), c=Phi(-A),

with Gaussian covariance epsilon^2 Id. At the lower source the exact
backprojections of the two active half-spaces are

    c_plus(h)=Phi(-A+bh), c_minus(h)=Phi(-A-bh).

The upper source has the reflected prescription. Observe the squared
endpoint amplitudes, normalized by delta^2, and take their actual
Bayes minimum. If both sender amplitudes equal u_s, its value is

    E=(u_s/delta)^2 c.                                  (ZLC1)

Let h>0. Maximize x+y on the ellipse

    c_plus x^2+c_minus y^2=2c,
    0<=x,y<=2.                                         (ZLC2)

The unconstrained maximum is attained at

    x0=sqrt[2c c_minus/(c_plus(c_plus+c_minus))],
    y0=sqrt[2c c_plus/(c_minus(c_plus+c_minus))].

Here y0>=x0. If y0<=2 take x=x0,y=y0. If y0>2 take

    y=2, x=sqrt[(2c-4c_minus)/c_plus].                  (ZLC3)

The binding condition implies 2c>4c_minus, so the last radicand is
strictly positive. The formulas agree at their transition.

For every h>0 this construction has

    D(h)=x(h)+y(h)-2>0.                                 (ZLC4)

One direct proof starts with the pair

    xbar=2c_minus/(c_plus+c_minus),
    ybar=2c_plus/(c_plus+c_minus).

Its sum is 2, each coordinate is strictly between 0 and 2, and its
receiving cost is

    4c_plus c_minus/(c_plus+c_minus)
          =2 HarmonicMean(c_plus,c_minus)<2c.

The strict inequality follows from strict log concavity of Phi.
Consequently the cost ellipse has a feasible point in the square
whose coordinate sum exceeds 2. In the binding branch this is also
immediate from y=2 and x>0. The displayed pair is the constrained
maximizer, so ZLC4 follows.

Define the actual lower-slice field by
u0(-a+h)=u_s x(h), u0(-a-h)=u_s y(h), with u1=0, and define the
reflected upper slice analogously. This is one receiver field, not
a choice depending on the Gaussian output.

## 2. Cap and classical smooth realization

The literal formulas ZLC2--3 obey u_receiver<=2u_s. They are smooth
away from the single transition y0=2, continuous there, and smooth
across h=0 after the paired reflection. Near zero the unconstrained
sum is

    x0+y0=sqrt[2c(1/c_plus+1/c_minus)]
          =2+O((A+1)^2 b^2 h^2).                       (ZLC5)

A classical smooth realization is available with u_s<=delta/3.
Keep the formulas outside a small compact neighborhood of the
transition. In that neighborhood parameterize the ellipse as

    x=sqrt(2c/c_plus) cos(theta),
    y=sqrt(2c/c_minus) sin(theta), 0<theta<pi/2.

Smooth the continuous piecewise smooth angle on that compact
neighborhood. It can be chosen arbitrarily close to the original
angle, and equal to it near the neighborhood endpoints. The strict
sum inequality ZLC4 has a positive minimum there, while the original
coordinates are at most 2<3. A sufficiently close smoothing therefore
preserves D>0, x,y<3, and the ellipse identity EXACTLY. It leaves the
near-zero and all sufficiently large marks unchanged.

This gives a globally smooth velocity field on each spatial slice,
with every receiving amplitude below delta. The two slices can be
joined smoothly through a spatial region with both endpoint features
zero, as in FSC/LHM. Take raw W=delta-u0-B on the lower slice and
W=1-delta+u1+B on the upper slice, with a fixed small buffer B and
u_s sufficiently below delta/3 if needed. The raw values can remain
in [0,1]. The construction is classical at the snapshot. A future
barrier drift is a separate genuine source, not part of the zero
time-buffer convention here.

## 3. The complete current is independent of every auxiliary q

For EVERY physical mark, including the full tails, the exact
output-backprojected receiving power curvature is zero:

    c_plus u_plus^2+c_minus u_minus^2-2c u_s^2=0.       (ZLC6)

Choose one original scalar comparison coefficient k in [lambda,Lambda]
and give the raw field its original-PDE time jet
T W=-L_k W at the two source slices. Equivalently, before any separately
retained time-buffer derivative,

    T u=-L_k u=-(k u_s/2) int D(h)nu(dh).

The complete physical-plus-live squared current is consequently

    J=-k E int_R D(h)|h|^(-1-sigma)dh<0.               (ZLC7)

The factor is n/2=1 for the square. Equation ZLC6 removes EVERY term
multiplying the actual auxiliary row q. Thus making its lower bound
arbitrarily small, or choosing q by the full backprojected curvature,
does not eliminate this loss. All convex square births and receiving
gains are already included in ZLC7.

This snapshot also satisfies the sourcewise strict SAC inequality.
For example, choose the common actual source row q=q_high with

    q_high-k>=lambda/2.

The paired curvature is positive for every mark, so

    b_q u=(q_high-k)u_s/2 int D nu,
    A_u=u_s int D nu,
    b_q u>=(lambda/4)A_u.                              (ZLC8)

The original outward value q_high=Lambda+lambda/2 works for every
k<=Lambda. No bit-dependent row is needed.

There is an exact dynamic ratio at these sources:

    -J = [k/(q_high-k)]
          int [2 beta g (u_s/delta^2) b_q u] dmu dY.  (ZLC9)

Here beta is the genuine active decision derivative of the Bayes
minimum. The bracketed integral is the positive power tangent due to
the native amplitude drift. In the present two-source normalization
its value is (q_high-k)E int D nu. Increasing q_high leaves J unchanged
and increases this native drift. Exploiting the resulting excursion
lifetime is a genuine time-dependent question; ZLC9 alone is not an
integrated correction theorem.

## 4. Full stable integrability and score size

The smooth realization has D>=0, D=O((A+1)^2 b^2 h^2) near zero, and
D bounded at infinity. Hence ZLC7 is an absolutely convergent stable
integral for every 0<sigma<2.

For all sufficiently large A, constants depending only on sigma,
the original coefficient bounds, and the chosen uniformly small
smoothing convention give

    c0(bA)^sigma <= -J/E <= C0[b(A+1)]^sigma.           (ZLC10)

For the lower bound use bh=t/A with t in [1/4,1/2]. Uniform Gaussian
tail ratios give c_plus/c->exp(t), c_minus/c->exp(-t). On this interval
the unconstrained y0 is strictly below 2, so no smoothing is needed,
and D converges uniformly to 2sqrt(cosh(t))-2>0.

For the upper bound split at a fixed small multiple of
[b(A+1)]^(-1), below the transition region. Use ZLC5 in the inner
region and the uniform cap in its complement. The smoothing can be
confined around the unique y0=2 transition and retains the same cap;
it does not alter this argument.

Thus a low-amplitude full-mark loss of fractional score size can
persist independently of a vanishing auxiliary lower row. This is
stronger than merely observing LHM's loss proportional to q.

## 5. Scope and the actual remaining dynamic obligation

Only the native inequality at the two occupied source points is
asserted. The future evolution, SAC at subsequent receiving states,
original near-cap initial data, and the finite remaining time strip
are not supplied by the snapshot. Those requirements may constrain
the lifetime of exactly this bad configuration.

A genuine decreasing barrier adds its actual favorable power-tangent
source and must be retained. No claim is made that the original
failure profiles realize the prescribed snapshot on a whole strip.

The next useful question is whether an output-weighted excursion or
reservoir identity can exploit ZLC9 and its large-q_high analogue
without creating an unpaid Gaussian covariance clock on the correcting
reservoir. An unweighted drift budget alone does not establish that.

Sources: FSC28 v1 4b8eaa03182ebb940a753563da674428693d82cf;
LHM28 v1 cf74daa22f8bcb06fd119c48394acf1e1a721c1c;
NFS28 v1 9495f8d5f316ed7a139eb4075090b355b61a8dbe.
Root proposed the full-mark zero-cost and dynamic high-row tests;
the globally capped ellipse construction and its full integral are
derived here.

Fixed authorized deadline: 2026-11-18 04:39:15 UTC.
