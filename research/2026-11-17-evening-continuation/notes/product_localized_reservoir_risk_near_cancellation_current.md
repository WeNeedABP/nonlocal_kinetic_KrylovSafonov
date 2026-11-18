# A localized post-averaging reservoir risk near cancellation

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **LPC28**, version 1.
Status: exact one-time, all-mark diagnostic for the POST-AVERAGING
functional [min(Q0,Q1)-K R]_+. The true positive-part gate and its
Gaussian-copy derivative are included. It is not a native
fixed-future-strip counterexample.

## 1. Functional and two actual source phases

Normalize the bounded coordinates by their raw cap, so 0<=f_i<=1
and f0 f1=0. Fix a penalty K>0 and define

    Q_i(Y)=int g_Gamma(Y-z) f_i(z)^2 mu(dz),
    P(Y)=int g_Gamma(Y-z)mu(dz),
    R=P-Q0-Q1,
    F(Y)=[min(Q0,Q1)-K R]_+, E=int F.                 (LPC1)

Use two equal-mass phase atoms z0=-d and z1=d in two-dimensional
phase space, where both the spatial and velocity components of d
are nonzero. They therefore occupy distinct spatial slices. The
Gaussian covariance is initially Id. Put

    a=|d|>0, n=d/a, b=n.L_vel>0,

after choosing the orientation of the velocity injection. Here b is
a fixed positive scalar. At both sources the own coordinate has
height f_H, and the opposite coordinate is zero.

For a small parameter H>0 set

    rho_H=1/(1+exp(2aH)),
    s_H=K/(K+rho_H), f_H=sqrt(s_H),
    f_*=sqrt[K/(K+1/2)],
    theta=sqrt[K/(K+1)]<f_*<1.                       (LPC2)

Then rho_H=K(1-f_H^2)/f_H^2. The positive gate of the actual functional
is exactly the slab

    |n.Y|<H.

Inside its positive half, color zero is the minimizing channel;
inside its negative half, color one is. This describes the actual
outer positive part, not a fixed surrogate decision.

For a receiving Gaussian whose normal mean is t, define

    B_H(t)=int_(-H)^H phi(y-t)dy,
    C_H(t)=int_0^H phi(y-t)dy.                         (LPC3)

For color zero the complete old supporting cost of a receiving own
height v is

    Psi_H(t,v)=[K B_H(t)+C_H(t)]v^2-K B_H(t).          (LPC4)

Color one has the reflected formula. The terms -K B_H are the
genuine negative parent/reservoir terms. They are not discarded.

Both source costs are equal and their mass-weighted sum is

    S_H=E=s_H[C_H(-a)-rho_H B_H(-a)]
          = (s_H a phi(a)/2)H^2+O(H^4).              (LPC5)

In particular c H^2<=S_H<=C H^2. The actual source label derivative is

    T_H=2f_H[K B_H(-a)+C_H(-a)],
    c H<=T_H<=C H.                                  (LPC6)

All constants in this note may depend on fixed K,a,b,sigma, but not H.

## 2. Smooth receiver profiles below every old supporting sublevel

First define the smooth positive inverse-cost profile

    r_H(t)=sqrt[(S_H+K B_H(t))/(K B_H(t)+C_H(t))].      (LPC7)

It has r_H(-a)=f_H. Choose one fixed sufficiently small epsilon>0,
depending only on the gap 1-f_*, and a smooth increasing cap
chi_epsilon with

    chi_epsilon(r)<=min(r,1),
    chi_epsilon(r)=r for r<=1-epsilon,
    chi_epsilon(r)=1 for r>=1+epsilon.

Such a cap is obtained by smoothing the positive part from above
in 1-r. Its transition values can be kept above 1-2epsilon.
Choose epsilon so 1-2epsilon>f_*>theta. Set

    v_H(t)=chi_epsilon(r_H(t)).

For all sufficiently small H it agrees with r_H near the source,
so v_H(-a)=f_H exactly. Since Psi_H is increasing in v>=0,

    Psi_H(t,v_H(t))<=S_H for EVERY t.                 (LPC8)

Every receiver stays above the proposed gray-killing threshold:

    theta<v_H(t)<=1.                                (LPC9)

Before capping this follows from the exact identity

    r_H(t)^2-theta^2
      =[(K+1)S_H+K(B_H(t)-C_H(t))]
                  /[(K+1)(K B_H(t)+C_H(t))]>0.

During the smooth cap transition it follows from
v_H>=1-2epsilon>theta. Thus no removal at
f0^2+f1^2<=K/(K+1) occurs in this construction.

On the blue spatial slice prescribe the actual receiving field
f0(v_source+h)=v_H(-a+bh), f1=0. On the red slice use the reflected
profile. These are one pair of common smooth fields declared for all
marks before the Gaussian output is integrated.

By LPC8, each source has nonpositive complete old-cost curvature:

    A_H(h)=Psi_H(-a+bh,v_H(-a+bh))
           +Psi_H(-a-bh,v_H(-a-bh))-2S_H<=0           (LPC10)

for EVERY stable mark, including the full tails. Any positive even
auxiliary row multiplies a nonpositive quantity.

## 3. The actual raw paired curvature is positive on the full stable scale

Let

    D_H(h)=v_H(-a+bh)+v_H(-a-bh)-2f_H.

There is a radius R_H=C_0 sqrt(log(e/H)) such that v_H(t)=1 for
|t|>=R_H. Indeed B_H(t)<=2H sup_(|y|<=H)phi(y-t), while S_H>=cH^2.
For C_0 sufficiently large, both Gaussian gate probabilities are
so small that r_H(t)>=1+epsilon.

The negative part is much smaller. The conditional positive-half
probability C_H(t)/B_H(t) is an exponential-family probability on
[-H,H]. Its derivative in t is a covariance with a variable in
[-H,H], so

    |C_H(t)/B_H(t)-1/2|<=C H|t|.                     (LPC11)

Therefore, on |t|<=R_H,

    r_H(t)>=f_*-C H R_H.

The smooth cap cannot decrease this lower bound, since its
transition stays above f_*. As f_H=f_*+O(H),

    v_H(t)-f_H>=-C H R_H for every t.                 (LPC12)

On each fixed neighborhood of the source, the Gaussian interval
probabilities have uniform C^2 expansions in H. Equation LPC7 and
the fact that the cap is inactive there give

    |D_H(h)|<=C H h^2, |h|<=h_0                      (LPC13)

for a fixed h_0>0.

On all |h|>=(R_H+a)/b both receivers equal 1, so
D_H=2(1-f_H)>=c_K>0. Use LPC13 on small marks and LPC12 on the
remaining finite-measure intermediate marks. It follows that

    int D_H(h)|h|^(-1-sigma)dh
       >=c R_H^(-sigma)-C H R_H
       >=c' [log(e/H)]^(-sigma/2)                    (LPC14)

for all sufficiently small H. All paired integrals are absolutely
convergent: the profile is smooth at the source and bounded on the
full tails.

## 4. Complete current, including the native square birth

Choose one fixed original coefficient k>0, the same at both sources,
and give the RAW coordinate f its genuine original material jet

    T f=-L_k f=-(k/2)int D_H nu.

No original contrast is required for this diagnostic. The complete
current of LPC1 is

    J=(1/2)sum_sources m int q A_H nu
                         -(k/2) T_H int D_H nu.      (LPC15)

The two source masses sum to one. This is the true derivative in f:
the factor T_H already includes the derivative of f^2. Thus the
full convex square birth is included in the receiving term, and
the original material term has not been replaced by -L_k(f^2).

LPC6, LPC10 and LPC14 imply, for EVERY positive even auxiliary row
with any finite upper bound,

    J<=-c H [log(e/H)]^(-sigma/2), E<=C H^2.           (LPC16)

Consequently

    -J/E >=c/[H log(e/H)^(sigma/2)] ->infinity.        (LPC17)

The actual Gaussian width is fixed in this family. The favorable
gray-deletion rule does not remove the obstruction because every
relevant receiving coordinate satisfies LPC9.

At the occupied sources one may also choose a fixed sufficiently
wide outward row, using the sign of D_H. Since the original k is
fixed, this makes b_q f a positive multiple of the complete absolute
paired curvature. Thus a sourcewise native submartingale/strict
curvature condition is compatible with the snapshot. No such
condition on a later whole strip is asserted.

## 5. The true Gaussian-copy derivative does not repair the loss

Keep the source height f_H and the penalty K FIXED while varying
Gamma near Id. Put

    A_Gamma=sqrt(d^T Gamma^(-1)d),
    ell_H=log((1-rho_H)/rho_H)=2aH.

The exact risk, including its moving positive-part gate, depends
only on A_Gamma and rho_H:

    E(Gamma)=s_H int_0^(ell_H/(2A_Gamma))
       [(1-rho_H)phi(A_Gamma+y)-rho_H phi(A_Gamma-y)]dy.

Uniformly for A_Gamma in a fixed neighborhood of a,

    E(Gamma)=s_H phi(A_Gamma)ell_H^2/(8A_Gamma)
                                      +O(ell_H^4),   (LPC18)

and the same expansion can be differentiated in A_Gamma. In
particular the exact physical covariance derivative obeys

    partial_(Gamma:L_vel L_vel^T)E / E
                       ->(a^2+1)b^2/2>0.            (LPC19)

Thus this derivative is O(E). The full outer-positive-part boundary
is already part of LPC18; it has not been omitted by using an old
gate derivative. A backward physical covariance motion
Gamma'=-v L_vel L_vel^T with v>=0 adds a nonpositive copy current
in this family for small H. Any fixed finite copy clock therefore
cannot pay LPC16; its total sign does not rescue the physical loss
even though one component of its distributional boundary formula
is favorable.

This is a test of the complete actual covariance derivative, not
only one term of an integration-by-parts representation.

## 6. Common-field realization, stopping and limits

The two source spatial slices are distinct. Multiply the normalized
f by a small raw cap delta_raw<1/4 and realize it as the corresponding
shifted hinge of one smooth W on each slice; interpolate through the
central range in the spatial direction. The source and receiving
heights are bounded and disjoint. Their genuine original time jets
are supplied by the same original constant k. This produces a
classical snapshot, not a future solution.

Optional localization can be placed at an arbitrarily large
velocity radius. True deletion has zero receiving cost, which is
at most S_H>0, so LPC10 remains in the favorable direction. The
extra original tangent from altering the far field is bounded by
a constant times the inverse radius to power sigma. Choosing the
radius much larger than R_H makes it smaller than the strict
margin in LPC14. Every such change is made before evaluating the
full stable integral; no true receiving tail is dropped.

For fixed K the source deficit 1-f_H stays near the fixed positive
number 1-f_*. It is not the vanishing original near-bit error of
the actual investigation. The counter can be made arbitrarily
near the cap by choosing K large, but a fixed near-cap fraction is
not a native history. The original initial anchors, actual future
strip and a signed time-integrated reservoir remain additional
possible inputs.

The result is therefore an instantaneous obstruction to a generic
relative current for the localized post-averaging risk, even with
its favorable gray receiving convention and exact covariance
boundary. The authoritative target remains unresolved.

Provenance: root proposed the localized reservoir and its favorable
gray receiving convention. The exact gate, inverse signed-cost
profile, stable current and full-copy expansion are derived here.
FIO28 motivated the sublevel construction, but this two-source
signed-risk calculation is independent of its multilevel optimizer.

Fixed active deadline: 2026-11-18 04:39:15 UTC.
