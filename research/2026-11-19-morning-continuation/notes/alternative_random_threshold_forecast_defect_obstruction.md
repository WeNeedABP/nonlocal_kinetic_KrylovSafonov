# A threshold band and spatial smoothing do not pointwise pay the forecast defect

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **RTO32**, version 1.
Status: proved frozen conditional-source obstruction. It does not
construct a native sharp profile or an actual source history, and
does not refute the integrated defect hypothesis FCF18.

The question is whether randomizing the bounded-hinge threshold over
a fixed comparable band makes the original hinge reserve dominate
FCF23's conditional sign cancellation. The following example shows
that neither this randomization nor a fixed joint Fourier smoothing
bound suffices for a POINTWISE inference. The one common forecast
row is allowed every mark, so finite-annulus restrictions cannot
repair the example.

Source: FCF32, `native_forecast_source_feedback_and_communication.md`,
frozen `84cefccbfd835d4aa7301ec3c83b4af1eb631d1d`, with its four
source tests and exact dual. Its actual-law and conditional closure
arguments are not challenged here. The joint smoothing comparison
uses the scope of NDF1.2, blob `0f184cb691962419934f90accfa723bed27e1a36`.

## 1. One field, one original row, and one smooth conditional population

Work in d=1, 0<sigma<2, and assume strict row contrast Lambda>lambda.
Write

    m=(lambda+Lambda)/2, r=(Lambda-lambda)/2>0,
    ell=lambda/2, U=Lambda+lambda/2,
    c_sigma=int (1-cos w)|w|^(-1-sigma)dw>0.

Fix a positive forecast age tau. Let A and Y be independent standard
Gaussian variables and set

    X=tau A,       V=Y/tau-A.                              (RTO1)

Then Y=X+tau V is exactly the forecast coordinate and A=X/tau.
The resulting phase population is a smooth probability density.
Given Y=y, V is Gaussian with mean y/tau and variance one. In
particular, for theta=nV,

    M1(y)=E[cos(theta)|Y=y]=exp(-n^2/2) cos(ny/tau),
    M2(y)=E[cos(theta)^2|Y=y]
             =(1+exp(-2n^2)cos(2ny/tau))/2.                (RTO2)

At the tested time use the ONE globally smooth bounded field

    W(v)=h+epsilon cos(nv),
    k_*(v,w)=m+r cos(nv).                                 (RTO3)

Choose 0<epsilon<h/2 and h small. Thus 0<W<1 everywhere and the
original row lies in [lambda,Lambda], is smooth in v and even in w.
All velocity receivers stay within the same range of W.

Specify a single smooth original material jet by

    T W=a+epsilon c_sigma n^sigma k_*(v)cos(nv), a>=0.      (RTO4)

The full stable identity L_(k_*)W=-epsilon c_sigma n^sigma
k_*(v)cos(nv) then gives b_*W=a at the tested time. For F0=W and
F1=1-W, both original upper source inequalities b_*F_i<=a hold.
This is one common W material derivative, not separately chosen
hinge derivatives. A smooth bounded time extension realizing this
jet exists on a sufficiently small interval. No original PDE/source
identity on a uniform time strip is asserted.

## 2. Every threshold in the band is exactly linear at every receiver

Choose a band d in [d0,2d0]. Use FCF's smooth convex minorant whose
transition has width d/4, and denote D_d=psi_d(d). Thus
3d/4<=D_d<=d. Assume

    h+epsilon<d0/2,       2d0<1-h-epsilon.

Then at every source and EVERY original physical velocity receiver,

    H_d=psi_d(d-W)/D_d=1-W/D_d,
    H_(1,d)=psi_d(d-(1-W))/D_d=0.                          (RTO5)

The convex kink remainder is exactly zero for all marks and all d
in this band. Moreover

    b_* H_d=-a/D_d=-s_d,
    b_* H_d+s_d=0.                                       (RTO6)

Thus the favorable original hinge reserve in FCF13 is zero, despite
the fact that all original source inequalities hold at this instant.
Use the actual four FCF weights on this conditional population with
I=0 and alive=1. Only the first and third can be nonzero; the latter
is the actual H_d, not an independent weight.

## 3. Every common forecast row has a definite source violation

Let q(y,w) be ANY even row in [ell,U], with the full small and outer
marks present. Since q is common over the hidden velocities at a
fixed y, its conditional source satisfies the exact formula

    E[b_q H_d+s_d|Y=y]
      = (epsilon/D_d) {M1(y) int q(y,w)(1-cos(nw))nu(dw)
              -c_sigma n^sigma E[k_*(V)cos(nV)|Y=y]}.     (RTO7)

Here

    E[k_* cos(nV)|Y=y]=m M1(y)+r M2(y).

The first integral in braces is between ell c_sigma n^sigma and
U c_sigma n^sigma. By (RTO2), uniformly in y, the braces are at most

    c_sigma n^sigma
       [-r/2+(m+U)exp(-n^2/2)+(r/2)exp(-2n^2)].

For all sufficiently large n, therefore,

    E[b_q H_d+s_d|Y=y]
                   <=-(r c_sigma/4) epsilon n^sigma/D_d.  (RTO8)

This is the first required FCF source constraint itself. Hence the
exact conditional total violation D of FCF11 is at least the
positive quantity on the right of (RTO8), regardless of the other
three constraints. A row fixed to ell outside an annulus is a
smaller control class, so its defect obeys the same lower bound.

For clarity, the conditional curvature of this first test is

    A_1(y,w)=(2epsilon/D_d)M1(y)(1-cos(nw)).

It is exponentially small in n. The original action rectifies that
oscillation through k_*, leaving the nonvanishing term r M2. This
is exactly conditional sign cancellation, with the original source
reserve retained rather than discarded.

## 4. Small heights, reservoir, and squared jump work do not repair it

Let alpha decrease to zero and choose

    h=alpha, epsilon=alpha^2, d0=sqrt(alpha),
    n^sigma=d0/epsilon=alpha^(-3/2), a=A0 alpha.           (RTO9)

All the linear-region conditions hold for small alpha. Uniformly in
the threshold band and in the population,

    F0=O(alpha),
    1-H_d=O(sqrt(alpha)),
    J_d=1-H_d^2=O(sqrt(alpha)).                           (RTO10)

For every row q<=U the full jump bracket obeys

    Gamma_q(H_d)
       <=C U (epsilon/D_d)^2 n^sigma
       <=C alpha^(3/2).                                 (RTO11)

This follows by the full stable change of scale in the squared
cosine increment, or its bound by C min(n^2 w^2,1). Every mark is
included. In contrast (RTO8) has a strictly positive order-one lower
bound on the allowed-source violation. The original s_d is only
O(sqrt(alpha)). Thus a pointwise bound of this violation by a small
reservoir, a small bracket, or the original kink reserve is false.

Let pi_alpha be ANY probability measure on [d0,2d0], fixed before
selecting the common row. Integrating (RTO8) over d preserves an
order-one negative source bound. All original kink reserves remain
zero. Averaging the hinge first gives the same conclusion, because
the average hinge is exactly 1-W int D_d^(-1)pi_alpha(dd).
Even allowing the row to read d cannot fix (RTO8); requiring one
common row for the threshold family only restricts it further.

## 5. The strong static joint smoothing bound is also present

The population in (RTO1) is independent of alpha and n. Its complex
Fourier measure in the transformed position A, while retaining the
final forecast state Y, is exactly

    E[exp(i xi A) 1_(Y in B)]
                       =exp(-xi^2/2) P(Y in B).           (RTO12)

Its total variation is exp(-xi^2/2), and all corresponding spatial
derivative bounds are fixed. In particular it obeys a stronger
static decay bound than the NDF exponent sigma/(1+sigma), with
constants independent of alpha. Therefore that smoothing estimate
ALONE cannot make the FCF source defect small. The rough original
row multiplies the oscillatory curvature before the conditional
projection, producing the positive rectified contribution in RTO7.

This is a statement about a smooth frozen population satisfying the
same kind of static Fourier estimate. It is not a claim that this
population is the output of an actual FCF process with the stated
fields and initial native anchors.

## 6. The history premise remains genuinely different

The example has only one own-color population on the tested forecast
fiber. It supplies no native unit-sharp pair, no zero own birth at
that time, and no actual common forecast history generating the
population. Its material derivative can be large relative to its
small positive height. In (RTO9), the displayed derivative is of
order sqrt(alpha), whereas the height is of order alpha. A bounded
nonnegative extension preserving the exact original source over a
long time is a separate obligation; no such extension is claimed.

Consequently this does not refute FCF18 on the genuine native
counterfamily. It shows that random threshold averaging, finite
height rarity, bracket smallness, and the static NDF Fourier bound
cannot replace the missing time-integrated argument. Such an argument
must charge creation or persistence of these rectified curvature
oscillations on the SAME actual common forecast law, or use further
native sharp geometry. It cannot be merely a frozen reserve inequality.
