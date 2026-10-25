# A uniform endpoint for the critical secant-density interaction

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: auxiliary geometric bound and exact smooth transport identity,
author checked; separate review requested. This repairs the q=1 endpoint
loss in SBN's crude estimate. It does not pay the remaining signed fluxes.

## QSE1. Quantile geometry at the previously singular exponent

Let X:(0,M)->R be nondecreasing, with 0<M<infinity. For h>0 set

    I_h(X)=integral_(0<a<c<M)
          1_{0<X(c)-X(a)<h} [X(c)-X(a)]/(c-a) da dc.

Then, without a density, moment, support-diameter or derivative assumption,

    I_h(X)<=2 h M log 2.                           (QSE1.1)

Proof. Write X(c)-X(a)=integral 1_{X(a)<y<X(c)}dy and use Tonelli.
If this interval has length less than h and contains y, its left endpoint
lies in (y-h,y) and its right endpoint in (y,y+h). Let A_y,B_y be the
Lebesgue masses of their respective quantile preimages. Monotonicity makes
these two preimages ordered intervals, possibly separated by a gap. Removing
that gap only increases 1/(c-a). Their contribution is consequently at most

    integral_0^(A_y) integral_0^(B_y) (p+q)^(-1)dpdq
       =(A_y+B_y)log(A_y+B_y)-A_y log A_y-B_y log B_y
       <=(A_y+B_y)log2.

Use 0log0=0. Finally, each quantile value X(a) belongs to (y-h,y+h) for a
set of y of length 2h. Therefore integral(A_y+B_y)dy=2hM. This proves
QSE1.1, including atoms and quantile gaps. Pairs with equal X values give
zero contribution and need no division convention beyond the displayed
indicator.

For 0<=gamma<=1, Holder's inequality gives the interpolation

    integral_(a<c)1_{0<ell<h}(ell/(c-a))^gamma da dc
       <=(2hMlog2)^gamma (M^2/2)^(1-gamma)
       <=C h^gamma M^(2-gamma),                    (QSE1.2)

where ell=X(c)-X(a), and C can be chosen uniformly for gamma in [0,1].
At gamma=0 the evident half-square mass bound is used. In particular the
constant does not diverge as gamma increases to one.

## QSE2. Improved SBN endpoint, including q=1

Use SBN's quantile conditional velocity laws pi_a and any bounded odd
function g_r with ||g_r||_infinity<=C/r. Let 0<=kappa<=1 be supported on
[0,1), and put gamma=2-q for 1<=q<=2. Then

    B_(h,r,q)=integral_(a<c) kappa(ell/h)(ell/(c-a))^gamma
                               E_(pi_a tensor pi_c)g_r(V-W) da dc

satisfies

    |B_(h,r,q)|<=C h^(2-q)M^q/r.                   (QSE2.1)

For q=1 and M<=1, this is C h/r. At the intrinsic choice
h=L r^(1+sigma), the endpoint is C L r^sigma and is summable over dyadic r.

This removes the factor 1/(q-1) in SBN1.3's crude mass-interval estimate.
That earlier estimate was valid for q>1 but did not exploit ell<h jointly
with the quantile geometry. The new bound does not require posterior
regularity or same-base cancellation of the odd velocity test.

## QSE3. The exact q=1 transport identity

For the differential identity assume first a smooth mass-conserving phase
probability density, strictly positive spatial mass m, finite first velocity
moment and justified spatial boundary-flux removal, exactly as in SBN.
Write X_a=1/m_a, X_t=b_a, b_a=E_pi_a V, and

    c_a(v)=m_a(v-b_a),
    partial_t pi_a+partial_a(c_a pi_a)=L_a^*pi_a.

Take a smooth nonincreasing kappa equal to one near zero and zero above one,
and g_r(A)=chi(A/r)/A, with chi even, smooth, zero near zero and one outside
a fixed core. Put omega=ell/(c-a), A=V-W. Then q=1 is admissible and

    d B_(h,r,1)/dt=-D_r+O_(h,r)+R_(h,r)+C_(h,r),   (QSE3.1)
    D_r=integral m(x) E_pi_x^2 chi((V-W)/r) dx,
    O_(h,r)=integral_(a<c) [-kappa'(ell/h)/h]omega
                                      E chi((V-W)/r) da dc>=0,
    R_(h,r)=integral_(a<c) kappa(ell/h)omega
           E[g_r(V-W){-(V-W)/ell+(c_a(V)-c_c(W))/(c-a)}] da dc.

C_(h,r) is the same weighted integral of the actual two-copy collision
generator acting on g_r. It acts on neither ell nor c-a because collisions
preserve spatial mass. These are exactly SBN2's terms at gamma=1; none has
been discarded.

For completeness, with the material pair derivative
D_(v,w)=partial_t+c_a(v)partial_a+c_c(w)partial_c,

    D_(v,w)ell=-(v-w),
    D_(v,w)omega/omega=-(v-w)/ell+(c_a(v)-c_c(w))/(c-a).

Integration by parts over a<c supplies the diagonal flux
-integral m A g_r(A) da=-D_r. The cutoff derivative supplies O with its
positive sign. The apparently singular two terms in braces must remain
combined. Their equivalent expression is

    (b_c-b_a)/ell
      +[(m_a-mbar)(V-b_a)-(m_c-mbar)(W-b_c)]/(c-a),
    mbar=(c-a)/ell.                                (QSE3.2)

For smooth positive data it has a finite diagonal limit. Derive first on
c-a>epsilon, retain its diagonal boundary, then let epsilon decrease.
QSE1 justifies the critical endpoint uniformly; it does not independently
justify every global time derivative through vacuum, killing, or weak laws.
Those extensions are not asserted by this smooth identity.

If -kappa' is supported in [1/2,1] and bounded, QSE1 also gives the
all-density bound

    0<=O_(h,r)<=C M.                              (QSE3.3)

At q=1 the coarse outer cost is thus uniformly finite. It cannot be omitted:
for locally constant m and posterior it cancels the diagonal source in the
interior. Since D_r<=M already, this single-scale estimate by itself gives
no density improvement.

## QSE4. What the source-level odd cancellation actually pays

Suppose, as in NDP/SBN, spatial convolution at scale delta_s satisfies
|partial_x f_x|<=C delta_s^(-1)f_x and the identical relative derivative
bound for the positive source-intensity measure. At equal spatial bases,
the two-copy averaged collision of odd g_r is zero by exchange symmetry.
At 0<ell<=c delta_s the relative source-measure comparison therefore gives

    |E_(pi_x tensor pi_y)L_pair g_r(V-W)|
                        <=C (ell/delta_s) r^(-1-sigma). (QSE4.1)

The unconditional bound |L_pair g_r|<=C r^(-1-sigma) follows from the
scaled bounded C2 test. The additional factor uses comparison of the
positive convolved source measures, not differentiation of a raw measurable
coefficient. Normalization by m preserves that comparison at such nearby
bases. Consequently, when h<=c delta_s, QSE1 yields

    |C_(h,r)|<=C h^2/[delta_s r^(1+sigma)].         (QSE4.2)

At h=L r^(1+sigma) and delta_s comparable to h, this bound is only a
constant per dyadic velocity scale. Summing it over all small scales is
not justified. Taking h much smaller than delta_s improves this bound,
but then the fine/outer cancellation in QSE3 changes as well; no density
source can be retained independently of that change.

## QSE5. The first obligations remaining after the endpoint repair

The q=1 endpoint and outer flux are now uniformly controlled. What remains
in QSE3.1 is the signed interior secant term R_(h,r) and the collision
term C_(h,r), together with the necessary fine/coarse difference D_r-O_(h,r).
The critical logarithmic density route in CPL requires a signed multiscale
combination of these terms. Replacing C by QSE4.2 produces a nonsummable
constant per intrinsic scale. Replacing R by an absolute derivative bound
discards precisely the posterior circulation left open by SBN.

The new endpoint is a genuine improvement and a reason to reopen q=1
interactions. It does not, on its own, prove CPL4.2 or AT_theta. A successful
next step must construct the signed combination and show its collision and
secant contributions telescope or are paid by an actual-law budget.
