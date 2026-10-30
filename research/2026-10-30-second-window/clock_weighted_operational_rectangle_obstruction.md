# Weighted operational rectangles still require the evolving prior

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete frozen-prior counterdiagnostic, subject to independent
check. It is not an actual evolving-law example and does not refute the
target. The input rows and individual bridges are genuine admissible
stable rows. The conclusion concerns a proposed geometry-only estimate
for the full phase coefficient potential, including a terminal operational
bridge. It strengthens the projected obstruction PHR.

Use one velocity dimension, `alpha=sigma/2 in (0,1)` and
`nu(dq)=c q^(-1-alpha)dq`. Spatial position is on the circle of length
`2pi`, with normalized Haar measure. All Gaussian covariance parameters
below are actual covariances (there is no factor two).

## WOR1. Two inserted clock atoms and the full covariance

Set the current physical time to zero and insert a current atom of size q.
Use exactly the PHR row

    a_q(x)=1+epsilon cos(n_j x), q in I_j=[q_j,(1+eta)q_j],
    a_q(x)=1 otherwise,
    q_j=n_j^(-1/(alpha+1/2)), h_j=q_j^alpha,
    n_j h_j sqrt(q_j)=1.

Choose disjoint lacunary bands, a fixed small eta, and fixed small epsilon.
PHR2 proves that `K_x(w)=integral g_(a_q(x)q)(w)nu(dq)` is even and
stable-comparable with one fixed ellipticity tuple. Its bridge covariance
is `a_q(x)`; the coefficient label is fixed when terminal time is varied.

At every hypothetical current atom use the frozen pre-jump prior
`X=Haar, V=0`. Look at bridge fraction `r in [1/4,1/2]`, so the actual
current velocity is `sqrt(a_q(X)qr)G`. This replacement of the actual
pre-jump law is the only deliberately artificial input.

At physical lag h insert a terminal atom with operational elapsed length
`b in [1/4,1]`. It can be obtained by taking its size in `[1,2]` and
its fraction in `[1/4,1/2]`. Put `a=q(1-r)` and write

    S_h=sum_(0<t<h) q_t,
    T_h=sum_(0<t<h) q_t(1-t/h),
    R_h=sum_(0<t<h) q_t(1-t/h)^2.

In the Galilean coordinates `(Y,V)` measured from current time zero, the
future Gaussian covariance is

    C=a L_0 L_0^T+sum_(0<t<h)q_t L_t L_t^T+b L_h L_h^T,
    L_t=(-t,1)^T.                                         (WOR1)

This is the entire clock Gram matrix from the current interior point to
the terminal interior point. In the determinant-one terminal coordinates
`(U,V)=(Y+hV,V)`, it is

    C=[[h^2(a+R_h), h(a+T_h)],
       [h(a+T_h), a+S_h+b]].                              (WOR2)

In particular the large terminal bridge has no U component. This fact
prevents a spurious claim that its order-one velocity variance gives
order-h^2 smoothing of U.

On the event

    q in I_j, h in [h_j,(1+eta)h_j],
    R_h/q_j in [1,2], S_h/q_j<=C_0,                       (WOR3)

the scalar leverage is bounded on both sides by constants times `1/q_j`:

    c/q_j<=L_0^T C^(-1)L_0<=C/q_j.                        (WOR4)

Indeed in terminal coordinates L_0=(h,1). The inverse quadratic form has
numerator

    h^2[b+sum_(0<t<h)q_t(t/h)^2],

and denominator `det C`, which lies between positive constants times
`h^2 q_j b`. For the latter bound, the contribution of the current and
terminal atoms alone gives `h^2 a b`; WOR3 supplies the upper bound.
The event WOR3 has probability bounded below uniformly in j and h in
its band. Stable scaling reduces it to a fixed compact lag interval;
one moderate atom away from both endpoints, no other atoms above a
small cutoff, and a Markov bound on the remaining small total clock
mass prove the positive probability. Choose C_0 sufficiently large.

## WOR2. The posterior coefficient loss survives full phase observation

Add to the actual current phase an independent Gaussian of covariance
`theta C`, where fixed `0<theta_0<theta_1<infinity`. Let m_theta be the
resulting density on the phase cylinder, and let Q_theta be the density
weighted by the CENTERED coefficient `a_q(X)-1`. Set

    W_p(theta)=integral Q_theta^2/m_theta^(2-p), 1<=p<2.    (WOR5)

Centering removes the unrelated constant-coefficient density dissipation.
The perspective in WOR5 is convex, so it is a legitimate monotone heat
potential, exactly as in HPR3. In particular its amplitude loss is
nonnegative for every prior.

At epsilon zero the total covariance in terminal coordinates is

    D_theta=qr (h,1)(h,1)^T+theta C.

Write `d_theta=(D_theta)22` and
`k_theta=(D_theta)11-(D_theta)12^2/d_theta`. Haar convolution gives
`m_theta^0(u,v)=g_(d_theta)(v)`. The first variation of Q is exactly

    Q_theta/epsilon
      =g_(d_theta)(v) exp(-n_j^2 k_theta/2)
         cos[n_j(u-(D_theta)12 v/d_theta)]+O(epsilon).
                                                               (WOR6)

Here and below the Haar coordinate is integrated over one period. To
verify WOR6, condition a bivariate centered Gaussian on its second
coordinate, then integrate `cos(n_j X)` against the first-coordinate
translation. Variations of the heteroscedastic current Gaussian do not
enter this first variation because its coefficient weight is already
zero at epsilon zero.

Consequently

    W_p(theta)
       =(epsilon^2/2) p^(-1/2)(2pi d_theta)^(-(p-1)/2)
                       exp(-n_j^2 k_theta)+O(epsilon^3).  (WOR7)

The error is uniform for WOR3, terminal b in its fixed compact interval,
r in its fixed compact interval, theta between theta_0 and theta_1,
and p in a fixed compact subinterval of `[1,2)`. One justification is
to differentiate the conditional Gaussian kernel three times in the
bounded relative rank-one covariance perturbation `epsilon qr(h,1)
(h,1)^T`. After whitening by D_theta, all derivative scores have bounded
Gaussian moments of every fixed order. The coefficient perturbation is
bounded; Gaussian comparison controls the denominators in WOR5. The
phase cylinder integral in u is a probability integral, and the v
Gaussian scale d_theta stays between two positive constants. These
bounds are uniform as q_j tends to zero. Alternatively the same bounds
follow by termwise differentiation of the periodized Gaussian formula.

On WOR3, `d_theta=theta b+O(q_j)`, while

    k_theta=h^2[qr+theta(a+R_h)]+O(h^2 q_j^2).             (WOR8)

The error and its theta derivative are uniform. Since
`n_j^2 h^2 q_j` stays between two positive constants, (WOR8) implies

    n_j^2[k_theta1-k_theta0]>=c>0

for all sufficiently large j. Also d_theta is increasing in theta.
Thus the leading coefficient in WOR7 decreases by a fixed positive
amount between the two amplitudes, uniformly for p in a fixed compact
interval `[1,1+delta]`. Choose one sufficiently small fixed epsilon.
The conclusion is

    W_p(theta_0)-W_p(theta_1)>=c epsilon^2.                (WOR9)

The finitely many excluded small j play no role in divergence. Full
phase observation does not destroy the label in the matched frequency
band: its additional velocity coordinate has order-one Gaussian noise,
whereas the current velocity contribution is only order sqrt(q_j).

## WOR3. A finite weighted fine edge and an infinite full rectangle

For example choose the positive operational weight `w(q)=(1+q)^(-1)`.
The frozen current bridge phase density at fraction r in `[1/4,1/2]`
has the bound

    integral m_(q,r)^p<=C q^(-(p-1)/2).                   (WOR10)

Indeed its conditional velocity Gaussian is uniformly comparable in
variance with qr, and X is Haar. Hence the weighted operational fine
edge is finite whenever `0<p-1<2(1-alpha)`:

    integral_0^infinity q w(q)nu(dq)
       integral_(1/4)^(1/2) integral m_(q,r)^p dr <infinity.
                                                               (WOR11)

The analogous d-dimensional integrability condition is
`d(p-1)/2<1-alpha`, but one dimension suffices for the diagnostic.
Restricting the terminal atom to sizes `[1,2]` and fractions `[1/4,1/2]`
retains a fixed positive weight in WOR11.

Consider now the double-Palm current/terminal rectangle with its full
Gram leverage. Its nonnegative integrand contains

    [W_p(theta_0)-W_p(theta_1)] L_0^T C^(-1)L_0.

For each j, integrate h over its matched band, q over I_j, current
operational fraction over `[1/4,1/2]`, and the terminal atom over the
fixed size/fraction ranges just given. Restrict the intervening clock
to WOR3. Equations WOR4 and WOR9 show that this contribution is at
least `c epsilon^2`, because

    |h-band| ~ q_j^alpha,
    nu(I_j) ~ q_j^(-alpha),
    (current operational length q)/q_j ~1.

The terminal operational/Palm integral is a fixed positive constant.
Summing disjoint j proves divergence of the full auxiliary rectangle.
One can also integrate current physical time over any fixed interval
and terminal time up to a fixed horizon; all sufficiently small h_j
fit inside, so this adds only a finite positive factor.

Thus neither the full clock Gram matrix nor a finite weighted
operational fine edge supplies the missing telescope for arbitrary
families of frozen pre-jump priors. The failure persists with genuine
Gaussian bridges of a single stable-comparable row and with coefficient
labels independent of the terminal parameter.

## WOR4. Exact scope and the next obligation

The same frozen prior is inserted at every current time. These priors do
not solve the kinetic evolution, and the collection is not one process.
The diagnostic therefore does not contradict an estimate using that
evolution, an actual signed physical-current identity, or a theorem for
actual operational interiors. GPR proves a paid projected rectangle for
the actual constant-row reference law and illustrates precisely such
an evolving-prior gain.

What fails here is only a proof that attempts to transfer the HPR local
rectangle by replacing its covariance with the clock Gram matrix and
its terminal measure with an operational weight, while otherwise using
only bounded coefficients and a power fine edge. A successful nonlinear
argument must use more of the actual prior evolution or more of the
within-bridge coefficient structure before discarding signs.
