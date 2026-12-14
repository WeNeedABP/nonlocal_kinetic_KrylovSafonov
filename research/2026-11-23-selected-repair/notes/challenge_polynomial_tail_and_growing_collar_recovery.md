# Polynomial tails do not inherit Gaussian growth of powered-cap birth

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **PLR37**.
Status: fresh, self-contained recovery of the mathematical limitation
recorded in PLB37. It is an auxiliary scalar/profile result, not a
native-history counterexample.

## 1. Recovery and scope

The unavailable original file was
`challenge_polynomial_tail_and_growing_collar_chain_birth.md`,
hash `c0011e9eee9d65901eccef2bf78492d4349c04e0`.
Its exact bytes were compacted out before the executor failed.
This new proof does not claim that hash, and no audit of the original
is transferred. The statements below are rederived here.

The positive Gaussian calibration GCB37 had effective profile
v(z)=exp(-b|z|^2/2) fixed while alpha increased. Its chain-birth
integral can grow with alpha. That growth is not a generic
consequence of taking a high power of an original cap: the tail
of the effective logarithmic profile matters. No assertion about
the complete selected current is made below.

## 2. Exact chain-birth normalization

Let alpha>=1, u=v^(1/alpha), and 0<v<=1 at the source. For a true
receiver with ratio r=v'/v, the convex chain birth is

    B_alpha(u',u)=v'-v-alpha u^(alpha-1)(u'-u)
                 =v D_alpha(r),
    D_alpha(r)=r-1-alpha(r^(1/alpha)-1)>=0.             (P1)

For every r>0, convexity of the exponential gives

    D_alpha(r)<=r-1-log r.                            (P2)

Thus an alpha-uniform bound follows whenever the full stable
integral of the logarithmic Bregman expression on the right is
uniformly controlled. The zero-receiver case is handled directly
when it occurs, not by inserting log zero into P2.

For the original r=0 power Euler construction, write m=2/p,
A=K(v^m mu), P=K mu, R=A/P, B=K(R^(p-1)), and C=v^mB.
The material price is pi=2C/v. Conditional Holder gives

    int C/v dmu
      =int R^(p-1)K(v^(m-1)mu)
      <=int P R^(p/2)<=mu(1)=M.                      (P3)

The receiver-weighted chain source is therefore exactly
`pi B_alpha=2C D_alpha`. Equation P3 is an actual Euler
interpolation identity. It does not replace a posterior by an
unweighted source measure.

## 3. Fixed polynomial effective profiles

For clarity take physical shifts in R^d and

    v(z)=(1+|z|^2)^(-a/2), a>0,
    nu_sigma(dw)=c_(d,sigma)|w|^(-d-sigma)dw,
    0<sigma<2.

The same proof applies to a fixed linear physical embedding with
its constants included. For |w|<=1, the first and second
derivatives of log v are bounded uniformly in z. The ratio
v(z+w)/v(z) stays in an a-dependent compact positive interval.
Taylor's formula for `r-1-log r`, whose value and first
derivative vanish at one, gives

    v(z)[r-1-log r]<=C_a |w|^2.                     (P4)

For |w|>1, the elementary two-sided comparison

    (1+|z+w|^2)/(1+|z|^2)
       in [1/(2(1+|w|^2)), 2(1+|w|^2)]

implies `|log r|<=C_a log(2+|w|)`. Since v and v' are at most
one,

    v(z)[r-1-log r]<=1+C_a log(2+|w|).               (P5)

Both bounds are integrable against the FULL stable measure.
Equations P2, P4 and P5 prove

    int D_alpha(v(z+w)/v(z))nu_sigma(dw)
                  <=C_(a,d,sigma)/v(z),             (P6)

uniformly in alpha>=1 and z. Inserting P3 gives the genuine
source-price-weighted estimate

    int mu(dz) int pi(z)B_alpha(z,w)nu_sigma(dw)
                   <=C_(a,d,sigma) M.               (P7)

It is uniform in alpha, p, the Gaussian covariance and the original
prior for which these Euler quantities are defined. It does not
assert that this globally positive polynomial profile is one of
the repository's disjoint native caps. It isolates the tail
mechanism without an unweighted Euler substitution.

## 4. A zero-own-height sender with a growing exterior collar

A second scalar test keeps a true capped original feature. At the
sender w=0 set u_alpha(0)=1 and, for alpha>=2, define

    x(w)=(a/2)log(1+|w|^2),
    u_alpha(w)=[1-x(w)/alpha]_+,
    v_alpha(w)=u_alpha(w)^alpha.                    (P8)

At this own-zero sender, the exact receiving chain birth is

    B_alpha(w)=v_alpha(w)-1+min(x(w),alpha).         (P9)

If x<=alpha, `(1-x/alpha)^alpha<=exp(-x)`; if x>=alpha,
P9 equals alpha-1. Both cases give

    0<=B_alpha(w)<=exp(-x(w))-1+x(w)
                    <=min(x(w),x(w)^2/2).           (P10)

Consequently

    int B_alpha(w)nu_sigma(dw)<=C_(d,sigma)a^2,      (P11)

uniformly in alpha: near zero log(1+|w|^2)^2 is O(|w|^4),
and at infinity its square is stable-integrable.

The active radius of the original cap is exactly

    R_alpha=sqrt(exp(2alpha/a)-1).                   (P12)

It grows exponentially in alpha. Thus a claim that a fixed exterior
collar supplies an alpha-uniform additional birth cannot be imported
into this family. This is a scalar receiving calculation; no
classical whole-window native field, common actual law, source
optimizer, or coarse entrance is constructed. In particular it is
not a counterexample to the target theorem.

## 5. Consequence for parameter reasoning

If alpha grows while the effective profile has polynomial tails,
the weighted chain-birth gain need not grow. If the original cap
changes with alpha, its exterior collar can also change. The
Gaussian calibration remains a valid positive calibration in its
own fixed-profile scope, but it cannot alone justify a universal
large-alpha domination argument for the native logarithmic-barrier
family. Any such argument must keep the actual source profile,
full stable tails, source price, and collar dependence.
