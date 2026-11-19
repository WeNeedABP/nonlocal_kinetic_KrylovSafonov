# A global coefficient Jensen gap and a half-amplitude score estimate

Date: 2026-11-19 UTC. Author: `/root`.
Identifier: **RPI32**, version 1.
Status: written auxiliary analytic lemma; independent audit requested.
The physical mark-entry and actual-history currents are not closed here.

## 1. Exact statement and allowed coefficients

Let H be a real Hilbert space. Fix `0<lambda<=Lambda` and a unit vector e
in H. All latent coefficient values b satisfy

    <b,e>>=lambda,       ||b||<=Lambda.                          (RPI1)

Their positive averages satisfy the same inequalities. A scalar coefficient
in `[lambda,Lambda]` is included. So is an entire positive kernel row
`b(w) in [lambda,Lambda]` in `H=L2(pi)`, for any FIXED probability mark
measure pi, with `e(w)=1`. No finite coefficient dictionary is required.

For `1<p<=3/2` set

    Phi_p(f,q)=||q||^2 f^(p-2), f>0,
    Phi_p(0,0)=0 on the coefficient cone.                       (RPI2)

Write D_Phi(z;z0) for its one-sided tangent Bregman remainder. There is

    c_*=(1/3)(lambda/Lambda)^(2/3)>0

such that, whenever `f,F>0`, `q=f b`, `Q=F B`, and b,B obey (RPI1),

    D_Phi((f,q);(F,Q))
           >=c_* F^(p-1) f ||b-B||^2.                          (RPI3)

The constant is UNIFORM as p decreases to one. In particular this is not
the usual density-power coercivity with a lost factor p-1, and it requires
no upper or lower comparison of the two densities f and F.

## 2. Proof of the global Bregman inequality

By homogeneity set `a=f/F`. Direct differentiation gives

    D_Phi/F^p
      =a^p ||b||^2-2a<B,b>+[(2-p)a+p-1]||B||^2.                 (RPI4)

Divide by a. Minimizing the sum
`a^(p-1)||b||^2+(p-1)||B||^2/a` over a>0 gives

    a=(||B||/||b||)^(2/p),
    min =p ||b||^(2/p)||B||^(2-2/p).                            (RPI5)

Both norms are nonzero by (RPI1). Consequently the quotient of (RPI4) by a
is at least

    ||B||^(2-2/p) [p||b||^(2/p)-p||B||^(2/p)
                    -2||B||^(2/p-2)<B,b-B>].                  (RPI6)

The bracket is the tangent remainder of `Psi(z)=p||z||^(2/p)`.
For `r=2/p in [4/3,2)`, its Hessian, wherever z!=0, obeys

    D2 Psi(z)[u,u] >=2(r-1)||z||^(r-2)||u||^2
                    >=2(r-1)Lambda^(r-2)||u||^2               (RPI7)

on the segment between b and B. The segment remains in the ball of radius
Lambda and in the half-space `<z,e>>=lambda`, so it avoids zero. Integrating
the Hessian with weight 1-t gives a lower bound
`(r-1)Lambda^(r-2)||b-B||^2` for (RPI6)'s bracket. Multiplication by
`||B||^(2-r)` gives

    (r-1)(lambda/Lambda)^(2-r)||b-B||^2
                      >=c_*||b-B||^2.

This proves (RPI3). The same proof is valid in an infinite-dimensional
Hilbert space, using directional derivatives of the squared norm. It
depends only on the indicated scalar norm bounds, not the dimension.

For scalar positive b,B, the calculation can also be read directly as

    min_a D_Phi/(a B^2)
       =p(b/B)^(2/p)-2(b/B)+2-p,

whose second derivative has a positive lower bound on the fixed coefficient
interval. This independently checks the sign and the absence of a p-1 loss.

## 3. A global conditional-variance consequence

Let k be a probability density, f a nonnegative integrable input density,
q=f b with b obeying (RPI1), and

    F(y)=int f(x)k(y-x)dx,
    Q(y)=int f(x)b(x)k(y-x)dx,
    B(y)=Q(y)/F(y).

At F(y)>0 use the genuine posterior
`pi_y(dx)=f(x)k(y-x)dx/F(y)`. Averaging the tangent remainder cancels its
linear part exactly. Thus (RPI3) implies

    int Phi_p(f(x),q(x))k(y-x)dx-Phi_p(F(y),Q(y))
             >=c_* F(y)^p Var_(pi_y)(b).                       (RPI8)

After integration in y,

    int F^p Var_(pi_y)(b)dy
       <=c_*^(-1) [int Phi_p(f,q)-int Phi_p(F,Q)].                (RPI9)

If the right side is infinite the inequality is read in the extended
nonnegative sense; the applications below have finite values. Zero sets
use (RPI2) and contribute zero. No regularity, moment, or density ratio of
the underlying source measure is assumed.

## 4. A rigorous half-amplitude reverse score estimate

Let `(k_a)_(a>0)` be a convolution semigroup of positive C1 densities in
R^n. Fix a>0 and write b=a/2. Assume its half-amplitude noise has the
bounded score property in a specified spatial direction or linear frame D:

    sup_y ||D log k_b(y)|| <= L_b.                             (RPI10)

Here D can be a scalar directional derivative or a matrix of derivatives;
the norm is Euclidean in its derivative coordinates. Let mu be any finite
positive measure and let a bounded H-valued coefficient c satisfy (RPI1)
mu-almost everywhere. Define

    f_a=mu*k_a,        q_a=(c mu)*k_a,
    B_a=q_a/f_a,       V(a)=int Phi_p(f_a,q_a).

Assume V(b)<infinity. The semigroup gives `f_a=f_b*k_b`, `q_a=q_b*k_b`.
For the posterior proportional to `f_b(x)k_b(y-x)dx`, differentiating the
quotient is justified by (RPI10) and gives exactly

    D B_a(y)=E[(B_b(X)-B_a(y)) D log k_b(y-X)|y].                 (RPI11)

Hilbert-space Cauchy--Schwarz and (RPI9) now prove

    int f_a(y)^p ||D B_a(y)||_HS^2 dy
       <=c_*^(-1) L_b^2 [V(b)-V(a)].                           (RPI12)

The derivative is of the observed conditional coefficient, not of the
original measurable row. There is no derivative of c in this proof. The
coefficient feature and its underlying mark measure are the SAME at b and a.

The estimate also gives a local finite-displacement version. If
`F(y+t z)/F(y)` lies between R^(-1) and R for `0<=t<=1`, the fundamental
theorem of calculus, Jensen and a translation in y give

    int f_a(y)^p ||B_a(y+z)-B_a(y)||^2dy
       <=R^p |z|^2 c_*^(-1) L_b^2 [V(b)-V(a)]                 (RPI13)

when (RPI10) controls every derivative in the unit direction of z.
No global bound for arbitrarily long translations is asserted.

## 5. Stable examples and the exact scope of the kernel input

For isotropic sigma-stable noise the needed input is the bounded relative
score `|grad log k_b|<=C b^(-1/sigma)`. A precise primary-source locator is
Chen--Zhang, *Heat kernels for time-dependent non-symmetric stable-like
operators*, arXiv:1709.04614v1, Theorem 1.1(v), equation (1.10), for the
constant isotropic coefficient case. Its alternative derivation is Lemma
2.4 (2.17) divided by the lower density estimate (2.7). The native-law
worker and root independently inspected the displayed theorem at
`https://sites.math.washington.edu/~zchen/nonsymmetricHK-arXiv.pdf`, printed
page 3, on 19 November 2026. For `kappa=1`, take beta=1 and beta'=0 in
(1.3); the coefficient difference vanishes, and (1.4) holds by evenness.
Thus `sigma+beta>1` covers every sigma>0. This is a checked application only
to the independent isotropic observer. It imports no theorem for the
original rough kinetic row. Stable scaling gives the displayed score bound
at every amplitude.

The case sigma=1 can be verified without any external estimate: in R^n,

    k_b(y)=c_n b/(b^2+|y|^2)^((n+1)/2),
    grad log k_b(y)=-(n+1)y/(b^2+|y|^2),
    sup|grad log k_b|<=(n+1)/(2b).

An invertible linear transformation of this example gives the corresponding
ellipsoidal derivative frame. Applying (RPI12) in any such frame retains
its explicit score constant.

## 6. What this proves, and the remaining physical interface

The lemma supplies a single finite Hilbert-valued coefficient potential.
For example `pi(dw)=Z^(-1)min(1,|w|^2)|w|^(-d-sigma)dw` is a probability
measure after normalization for every 0<sigma<2. The whole bounded positive
physical row is then one feature, with lambda and Lambda independent of
the number of mark channels. This avoids a finite-dictionary dimension
factor and does not differentiate an arbitrary coefficient in physical time.

It does NOT identify the physical diagonal `q(z,w) Delta_w` with an arbitrary
independently averaged mark. At a moving observer scale, the natural feature
weight becomes `min(1,|w|^2/r^(2/sigma))`; changing or normalizing that weight
must be paid. A fixed-mark logarithmic telescope starts at the real mark-entry
age `r=|w|^sigma`. Its entry faces carry the critical radial mass
`|w|^sigma nu(dw)`, which is logarithmically divergent at zero. These are
actual remaining obligations, not terms suppressed by (RPI12).

The next action is to combine (RPI12) with the native source or a paid
mark-entry identity, rather than assume that a generic coefficient-potential
drop already has the physical current's full marked chronology.
