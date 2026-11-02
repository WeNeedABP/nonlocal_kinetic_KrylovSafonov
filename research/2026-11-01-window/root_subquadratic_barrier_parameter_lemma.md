# Uniform parameter lemma for the subquadratic kinetic crossing barrier

Date: 2026-11-02. Author: `/root`, following carrier_packing's Bellman
barrier proposal. Status: independent reconstruction and all-order
extension candidate; the carrier source supplies the full trace theorem.

## BPL1. Normalized even profile

Let 0<sigma<2, p=1+sigma, and let an even row lie between
lambda |w|^(-1-sigma) and Lambda |w|^(-1-sigma). There is

    0<q<min(1,sigma)

such that the following lower bound is uniform in y,a,c with a,c>=0
and (y^2+a^2)^(p/2)+c=1. For

    f_(a,c)(z)=((z^2+a^2)^(p/2)+c)^(q/p),

the row generator at y satisfies L f_(a,c)(y)>=c0>0.

For sigma>1 choose q<1 sufficiently close to1. At q=1 the profile
is convex in z: it is the increasing convex ell^p norm of
(sqrt(z^2+a^2),c^(1/p)). Its second differences are nonnegative.
Uniformly on the normalized parameter set, the part |w|>=4 supplies
a fixed strictly positive curvature integral, since f(y)=1 and
f(y+w)+f(y-w) grows at least linearly in |w|. As q approaches1 from
below, the negative curvature integral tends uniformly to zero.
To justify uniformity, split at |w|=1/4 and4. Near zero the second
differences are bounded by C |w|^min(p,2); at infinity use
C(1+|w|), integrable because sigma>1. The normalized parameter set
is compact and the intermediate integrals are continuous. Hence the
Pucci lower integral stays positive for q sufficiently close to1.

For 0<sigma<=1, instead choose q<sigma sufficiently close to sigma,
with q>=sigma/2. The NEGATIVE second-difference integral is uniformly
bounded: near zero the same bound C|w|^min(p,2) is integrable because
min(p,2)>sigma; away from zero the negative part is at most2 f(y)=2.
The positive far-tail integral is at least

    c integral_4^infinity w^(q-1-sigma)dw-C
                         >=c'/(sigma-q)-C.

Thus lambda times the positive part dominates Lambda times the
uniformly bounded negative part. This proves positivity for every
stable order, not only sigma>1. Constants and the chosen q depend on
sigma and the ellipticity ratio.

The small-w domination used above follows by separating |y|>=1/4,
where all local derivatives are uniform, from |y|<1/4. In the latter
case either a is bounded below, or c is bounded below; the only
possible limiting cusp is |z|^p under a positive smooth outer factor.
Its symmetric second difference has the stated uniform order.

## BPL2. Odd profile and homogeneity

For the same parameters set

    g_(a,c)(z)=z ((z^2+a^2)^(p/2)+c)^((q-1)/p).

The absolute row integral of its second differences at y is uniformly
bounded. Near zero in w it is O(w^2): at a=c=0 the normalized base
has |y|=1, and near y=0 a positive c removes the singularity, leaving
z times a C^p factor with p>1. At large w use O(1+|w|^q), which is
integrable because q<sigma. Middle w cause no problem.

Undoing normalization with S=((Y^2+a^2)^(p/2)+c)^(1/p) gives

    L_Y S^q >=c0 S^(q-sigma),
    |L_Y[Y S^(q-1)]|<=C0 S^(q-sigma).              (BPL1)

The actual row may depend arbitrarily on the current history and
state; the inequalities hold for EVERY row in the prescribed interval.

## BPL3. Kinetic construction and the safe regularization

Put c=b|D|+a^p, with a>0 and b>0 small, and define

    E_a=S^q,  O_a=sgn(D)Y S^(q-1),  U_a=O_a+C E_a.

Away from D=0, the transport derivatives Y partial_D E_a and
Y partial_D O_a are bounded in absolute value by C_q b S^(q-sigma).
First choose b small enough that the even-profile lower bound survives
transport, then C large enough to dominate the odd-profile generator.
Also take C>=1, so U_a>=0 and U_a<=C' S^q.

The distributional transport across D=0 is the POSITIVE measure

    2 delta_0(D) Y^2 [(Y^2+a^2)^(p/2)+a^p]^((q-1)/p).

Convolve the WHOLE U_a in D with a nonnegative smooth mollifier.
Transport commutes with this convolution. Although the actual row
depends on D, BPL1 holds for every admissible row, so at each observed
D the same fixed row can be applied under the convolution integral.
No convolution of coefficients or replacement of their actual values
is made. The resulting test is smooth in D and C2 in Y because a>0.

As a decreases to zero the displayed crossing weight increases to
2|Y|^(q+1), since q<1. A stopped Dynkin formula and Fatou therefore
yield the proposed trace exponent 1+q, provided the endpoint moment
bound is retained. It is available from q<sigma: stable upper maximal
estimates bound E sup|Y|^q on a finite horizon, and D'=Y bounds
E sup|D|^(q/p). Stop first in Y,D; the nonnegative generator inequality
and the sublinear growth of U supply a uniform endpoint bound even
when E|Y|^(q+1) itself is infinite. This avoids assuming the very
crossing integrability being proved.

Thus the candidate exponent satisfies

    1<1+q<min(2,1+sigma).

This is a strict improvement of the previous quadratic/finite-variation
trace thresholds. It does not by itself prove source domination,
critical-set contact work, a stable-order trace, or the Holder target.
