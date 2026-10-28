# The replacement obstruction persists after genuine large-jump suppression

Date: 2026-10-28. Author: `/root/label_rigidity`.
This is a corollary of the frozen LRO proof
`label_rigidity_actual_l1_replacement_obstruction.md`, blob
`7ff2d4eb1b2a0905716bd54c8a040c8f9ecd7deb`.

Fix any R_0>0. Replace its actual Levy density by

    k(w)1_(|w|<=R_0)|w|^(-1-sigma)dw,

and replace the scalar comparison density by
c_t 1_(|w|<=R_0)|w|^(-1-sigma)dw, where 0<c_-<=c_t<=c_+ may be any
predictable scalar, including a state/history-dependent one. This is
the genuine bounded-jump regime used after large-jump suppression; it
does not assert the full stable lower bound outside the retained ball.

Write psi_R(n) and psi_(0,R)(n) for the actual and unit-scalar truncated
positive symbols. The removed tails have finite total mass, so uniformly
in integer n,

    psi_R(n)=psi(n)+O_(R_0)(1),
    psi_(0,R)(n)=C_sigma |n|^sigma+O_(R_0)(1).

Both truncated symbols are strictly positive for n!=0, because their
integrands 1-cos(nw) are positive on a positive-measure subset of the
retained ball. The large-n asymptotics and finitely many remaining
frequencies give psi_R(n)>=c_(R_0)|n|^sigma. Consequently

    m_R(n):=psi_(0,R)(n)/psi_R(n)
                   =M(log n)+O_(R_0)(n^(-sigma)), n>=1.

The Cesaro average of the error tends to zero. LRO3's nonconstant
periodic Cesaro limit therefore still prevents m_R from being the
Fourier coefficients of any finite circle measure.

Define the smooth trigonometric polynomials by
g_hat_(N,R)(n)=-f_hat_N(n)/psi_R(n) for n!=0, and zero at n=0. Then
L_(k,R)g_(N,R)=f_N exactly. The same n^(-sigma) bound gives uniform
L_infinity and C^beta bounds for beta<sigma-1, while
H_(N,R)=L_(1,R)g_(N,R) has unbounded L1 norm by the Fejer/finite-measure
argument. The adaptive scalar bound is still pointwise:

    |c_t H_(N,R)(V_t)-f_N(V_t)|
                    >=c_-|H_(N,R)(V_t)|-|f_N(V_t)|.

Use ONE additive bounded-jump actual law, with initial V uniform on
[-pi,pi), X_0=0, and X'=V. Velocity modulo 2pi remains Haar. The periodic
energy identity, actual source variation estimate and color scaling
b_(alpha,N)=alpha(C+g_(N,R)) are therefore exactly those in LRO. Choosing
N after alpha makes the weighted scalar-replacement error arbitrarily
large, uniformly over all permitted predictable c_t.

This actual velocity is now an L2 martingale with all finite moments on
finite horizons. Its quadratic variation rate is the positive finite
constant

    a_2=int_(|w|<=R_0) w^2 k(w)|w|^(-1-sigma)dw,

bounded above and below by structural positive multiples of
R_0^(2-sigma). Thus neither infinite velocity variance nor the large
stable tail causes the replacement obstruction.

All original scope limitations remain: these are single-color fields,
not two sharp anchors or a nontrivial immutable tag; the actual source
is controlled in law-weighted L1, not uniformly pointwise. An
increment-dependent reference equal to k on the retained ball still
has zero error.
