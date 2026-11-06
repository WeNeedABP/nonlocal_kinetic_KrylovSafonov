# Secant weights above the critical exponent: moment-paid endpoints and rows

Date: 2026-10-25. Authors: `/root/rank_spread` (endpoint and moment estimate)
and `/root/signed_transport` (row-power strengthening).
Status: complete geometric auxiliary candidate, author checked; independent
review requested. No signed kinetic-transport bound is claimed.

## SMS1. Setting and endpoint

Let X:(0,M)->R be nondecreasing, 0<M<=1, and let mu be its pushforward of
Lebesgue measure. Assume integral x^2 dmu(x)<=C_0. Fix

    0<kappa<2/3,  gamma=1+kappa,  0<h<=1,
    ell(a,c)=|X(c)-X(a)|,
    W_(gamma,h)(a)=integral_(0<c<M)
       1_(0<ell(a,c)<h) [ell(a,c)/|c-a|]^gamma dc.

The diagonal and pairs with equal X values contribute zero. Atoms of mu and
jumps of X are allowed. All assertions concern Lebesgue-a.e. quantile a.

For any 1<gamma<2, without the moment assumption one has

    integral_(a<c,0<ell<h) (ell/(c-a))^gamma da dc
       <=C_gamma h^(gamma-1)
                     integral_R mu((y-h,y+h))^(2-gamma)dy. (SMS1.1)

Proof. Since ell^gamma<=h^(gamma-1)ell, write ell as its interval-length
integral and use Tonelli. If X(a)<y<X(c) and ell<h, then X(a) is in
(y-h,y) and X(c) in (y,y+h). Let A_y,B_y be the quantile masses of these
two sets. They are ordered intervals, possibly separated by a gap. Removing
the gap increases the integral of (c-a)^(-gamma), so the contribution is
bounded by

    integral_0^A integral_0^B (p+q)^(-gamma)dpdq
      =[A^(2-gamma)+B^(2-gamma)-(A+B)^(2-gamma)]
                                  /[(gamma-1)(2-gamma)]
      <=C_gamma(A+B)^(2-gamma).

The displayed integral is finite because gamma<2. Also A_y+B_y is at most
mu((y-h,y+h)), proving SMS1.1 with nonnegative integrals throughout.

Put m_h(y)=mu((y-h,y+h))/(2h). It has mass M and uniformly bounded second
moment for h<=1. For every r>1/3, r<1, weighted Holder with w=1+y^2 gives

    integral m_h^r dy
       <=(integral wm_h)^r
          [integral w^(-r/(1-r))dy]^(1-r)<=C_(r,C_0). (SMS1.2)

Using r=2-gamma=1-kappa in SMS1.1 consequently proves

    integral_(a<c,0<ell<h)(ell/(c-a))^(1+kappa)da dc
                                                <=C_(kappa,C_0) h. (SMS1.3)

This extends QSE's gamma<=1 endpoint to the exponent naturally associated
with mass degree 1-kappa. The bound now uses a spatial moment; it is not a
moment-free h^gamma estimate.

## SMS2. A row Lp estimate with the same small spatial factor

For every

    1<p<2/(3kappa)

one has

    integral_0^M W_(gamma,h)(a)^p da<=C_(kappa,p,C_0)h^p. (SMS2.1)

To prove it partition physical space into cells J_k=[kh,(k+1)h), and
enlarge to K_k=((k-1)h,(k+2)h). The quantile preimage I_k of K_k is an
interval of length M_k. For a with X(a) in J_k, every c contributing to
W lies in I_k. The oscillation of X on I_k is at most 3h.

On the interior of such an interval I, let nu be the intrinsic
distributional/Stieltjes derivative of the restricted monotone function X.
Do not import ambient boundary atoms of dX across the physical-cell edges.
Then nu has total mass at most 3h and represents X(c)-X(a) for interior
a,c (with the usual irrelevant endpoint conventions). For a in I, layer
cake gives

    integral_I |X(c)-X(a)|^(1+kappa)/|c-a|^(1+kappa) dc
       <=(3h)^kappa integral_I |X(c)-X(a)|/|c-a|^(1+kappa)dc
       <=C_kappa h^kappa integral_I |a-y|^(-kappa)dnu(y). (SMS2.2)

For y>a the inner c integral is bounded by
integral_y^infinity(c-a)^(-1-kappa)dc=(y-a)^(-kappa)/kappa;
the left side is analogous. This proves the second inequality, also for
internal Stieltjes atoms. The omitted quantile-endpoint rows are a null set.

If kappa p<1, Jensen against nu/nu(I), followed by Tonelli, gives

    integral_I [right side of SMS2.2]^p da
       <=C h^(kappa p)nu(I)^(p-1)
                    integral_I integral_I |a-y|^(-kappa p)da dnu(y)
       <=C h^((1+kappa)p)|I|^(1-kappa p).          (SMS2.3)

The zero-variation case is immediate. Thus

    integral W^p da<=C h^((1+kappa)p)sum_k M_k^(1-kappa p). (SMS2.4)

Define the physical step density n_h(y)=M_k/h for y in J_k. Its mass and
second moment are bounded by C(1+C_0), since the enlarged cells have fixed
overlap and their distances from the original mass are at most 3h. If
r=1-kappa p>1/3, the weighted-Holder bound SMS1.2 applies to n_h and gives

    sum_k M_k^r=h^(r-1)integral n_h^r dy<=C h^(r-1).

Substitute this into SMS2.4. The exponent is
(1+kappa)p+r-1=p, proving SMS2.1. This is why the displayed p range is
kappa p<2/3, stronger than the local integrability condition kappa p<1.

## SMS3. Weighted inverse-spread rows and mixed posteriors

Let pi_a be any measurable family of velocity probability measures and let

    I_beta(a)=E_(pi_a^N)(epsilon^2+R_N^2)^(-beta/2),

where beta,epsilon>0. The bound in SMS2 and Holder give

    integral W_(gamma,h)(a)I_beta(a)da
       <=C h [integral I_beta(a)^(p')da]^(1/p')
       <=C h [integral E_(pi_a^N)
                    (epsilon^2+R_N^2)^(-beta p'/2)da]^(1/p'), (SMS3.1)

with p'=p/(p-1). The second inequality is Jensen for the probability
posterior product. This is an algebraic weighted estimate; the right side
is not claimed already bounded for actual spatially selected posteriors.

For a mixed N-sample configuration with k samples from pi_a and N-k from
pi_c, the positive Gaussian product representation and ordinary weighted
Young inequality imply

    E_(pi_a^k pi_c^(N-k))(epsilon^2+R_N^2)^(-beta/2)
       <=(k/N)I_beta(a)+(1-k/N)I_beta(c).           (SMS3.2)

Indeed each Gaussian feature contributes Q_a^k Q_c^(N-k), which is at
most (k/N)Q_a^N+(1-k/N)Q_c^N; integrate its positive representation.
Consequently a double integral of the mixed inverse moment against the
localized symmetric secant weight is bounded by the row expression in
SMS3.1, up to an inessential factor for the triangular versus full domain.
The same proof works after individually centering each posterior: same-base
spreads are translation invariant.

If a future proof retains the higher inverse-spread source on the right
of SMS3.1 with a favorable sign, this small h factor can be used in Young
absorption. CTT supplies a collision-side inequality for such sources at
sufficiently large N, but does not by itself bound their actual integrated
value in the presence of unpaid physical transport. That distinction is
retained here. The signed spatial primitive, fine/coarse terms, and any
rough-law limit still require separate arguments.
