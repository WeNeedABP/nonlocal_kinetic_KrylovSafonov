# Stable amplitude entropy comparison with a vanishing exponent

Date: 2026-11-14 UTC. Author: /root.
Abbreviation: **SAE**, version 1.
Status: proved auxiliary estimate; independent audit requested. This is
an amplitude comparison at a fixed projected center. It does not compare
different ballistic ages or prove a projected Krylov estimate.

## 1. Statement

Let p_a be SVS's isotropic stable density on R^d of order sigma in
(0,2), with generator L_0 and Levy measure nu(dw)=|w|^(-d-sigma)dw.
Let mu be any nonzero finite nonnegative measure, without a density or
moment assumption, and put

    f_a=p_a*mu,       H_gamma(a)=int f_a(x)^gamma dx.

For 1<gamma<=2, H_gamma is finite, positive, and locally absolutely
continuous for a>0. There is C=C(d,sigma), independent of mu, gamma,
and a, such that

    0 <= -H_gamma'(a)
       <= C gamma(gamma-1) H_gamma(a)/a.              (SAE1)

Consequently, whenever 0<a<=b,

    H_gamma(b)<=H_gamma(a)
       <=(b/a)^[C gamma(gamma-1)] H_gamma(b).          (SAE2)

For each fixed amplitude ratio b/a, the comparison factor is
1+O(gamma-1) as gamma decreases to one. There is no assertion here
that C is the sharp constant d/sigma. A single point mass does show
that the order gamma-1 cannot be improved in general:

    H_gamma(a)=C_mu,gamma a^[-d(gamma-1)/sigma].        (SAE3)

## 2. Relative kernel bounds survive an arbitrary prior

Write l=a^(1/sigma). The exact stable kernel estimates proved in SVS
give

    p_a(x) comparable to l^sigma/(l+|x|)^(d+sigma),
    |grad p_a(x)|<=C l^(-1) p_a(x).

Positivity and convolution preserve the gradient bound and the
translation comparison. In particular, for every x,w,

    |log f_a(x+w)-log f_a(x)|<=C |w|/l,   |w|<=l,

    |log f_a(x+w)-log f_a(x)|
           <=C+(d+sigma)log(1+|w|/l),     |w|>l.       (SAE4)

The first bound follows by integrating the logarithmic gradient
along the segment. The second follows from the two stable tail
bounds, applied to p_a(x+w-y)/p_a(x-y), and then integrated against
the same positive mu. Both directions of the ratio are used.

For positive u,v and eta=gamma-1 in (0,1],

    |u^eta-v^eta|<=eta |log(u/v)| max(u,v)^eta.

When u=f_a(x+w), v=f_a(x), the small-shift logarithmic bound also
gives |u-v|<=C min(|w|/l,1) max(u,v) for |w|<=l.
For large shifts use |u-v|<=max(u,v). Therefore

    0 <=(u-v)(u^(gamma-1)-v^(gamma-1))
       <=C(gamma-1) [u^gamma+v^gamma] Theta(|w|/l),   (SAE5)

where

    Theta(r)=r^2 for r<=1,
             1+log r for r>1.

The constant is uniform for 1<gamma<=2. In particular no positive
power of the large translation ratio is needed.

## 3. Full-mark entropy identity and integration

The symmetric stable generator gives the complete identity

    -H_gamma'(a)
       =(gamma/2)int nu(dw)int dx
          [f_a(x+w)-f_a(x)]
          [f_a(x+w)^(gamma-1)-f_a(x)^(gamma-1)].       (SAE6)

One may first use finite mark annuli, a finite spatial cutoff, and
a positive regularization in the power derivative. The bounds in
SAE5 are integrable over the full measure because

    int Theta(|w|/l)nu(dw)=C l^(-sigma)=C/a,

using sigma<2 at zero and sigma>0 at infinity. Translation invariance
gives int [f_a(x+w)^gamma+f_a(x)^gamma]dx=2H_gamma(a).
Thus the cutoff identity passes by dominated convergence and proves
SAE1. Alternatively one may first apply the chain rule to the stable
semigroup at a fixed positive age and use the same bound to justify
all passages. Stable derivative bounds give the required local
absolute continuity in L1 and L-infinity, and hence for H_gamma.

Integrating the logarithmic derivative between a and b proves SAE2.
All physical or reference marks are retained; there is no finite
second-moment replacement of L_0.

## 4. Exact projected use and the remaining distinction

At one fixed physical time s and ballistic age h, PSK uses the prior

    mu_(s,h)=Law(X_s+h V_s),
    a=kappa h^(sigma+1)/(sigma+1).

SAE2 applies uniformly to this prior when only kappa changes.
It supplies a small-exponent loss in an amplitude rectangle, even
when the actual phase law is singular and the row depends on x.

It does NOT permit changing h while holding kappa fixed. Such a
change replaces mu_(s,h) itself. PSK9's compact focal prior still
gives an unbounded age-comparison ratio for every fixed gamma>1.
Nor does SAE bound the coefficient-current mark/output diagonal:
that requires a separate Bregman or multiscale estimate for the
same mark-dependent numerator Q_w. These two gates remain open.

Exact dependencies:

- SVS, `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`, for the exact
  stable kernel and derivative bounds, audited at
  `0478ad626db295076017c92cd858bc13bb349dac`.
- PSK, `8bf29928c3b0fff0af6131d50a08a73629856437`, for the precise
  projected experiment and its separate amplitude/age obligations.

