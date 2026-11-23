# A logarithmic obstruction to an arbitrary-row power-current clock

Date: 23 November 2026 UTC. Author: `/root`.
Identifier: **URC37**.
Status: proved static auxiliary obstruction. It does not refute an
actual-optimizer estimate, a native history, DGI's selected criterion,
or the original regularity problem.

## 1. Precisely which proposed estimate fails

Use the unweighted power objective `P=K mu`,
`a_i=K(u_i^k mu)`, `N=sum int P^(1-p)a_i^p`, with fixed `c>=2`
and `k=c/p`. Its old tests are

    T_*=(1-p)sum_i(a_i/P)^p,
    T_i=p(a_i/P)^(p-1), phi_j=K^*T_j.

The source-completed physical expression, before subtracting any
covariance copy, is the full raw receiving current plus the original
height tangent and its positive `delta J` allowance. PHR37,
`c3e6befa130e3be442f415fcbaa1b2b8af151597`, and its audit
`b945ff9e446801fdfb5e8201d00b2f02d374c004`, distinguish this
expression from the actual optimized current and its material slack.
DGI37, `332f359e6954bc7e5f8a635f168da36dcbecfbbf`, requires a
selected estimate, not the arbitrary-row assertion tested here.

At stable order `sigma=1`, a bound of the form

    physical completed current + delta-curvature allowance
                             >= -C p kappa N              (U1)

cannot hold uniformly over all even rows in a fixed interval `[1,b]`
if `b>1+2 delta`. A fixed smooth bounded cap configuration, depending
on p only through its central receiving profile, gives instead

    current = -[rho u^c(b-1-2delta)/pi] p log(1/p)+O(p).    (U2)

Here `rho in (0,1)`, `u in (0,1)`, `c`, `b`, and `delta` are fixed,
`kappa=1`, and `N -> 2u^c`. The constant in `O(p)` may depend on
those fixed parameters but not on p. This is a static same-prior
calculation with every physical mark included.

## 2. An exact finite Gaussian prior

Work in one kinetic spatial and velocity dimension. Use a Gaussian
phase covariance whose inverse, in `(x,v)` coordinates, is

    Gamma^(-1)=[[1,rho],[rho,1]], 0<rho<1.

The physical velocity direction has squared inverse-covariance norm
one. Put original source atoms at `(-1,0),(0,0),(1,0)` with masses
`1/4,1/2,1/4`. The outer atoms have active color 0 and the center
atom active color 1. Every active sending feature equals u.

The scalar sufficient Gaussian coordinate has means `-1,0,1` and
variance one. With `a=exp(-1/2)`, its actual color posteriors are

    pi_1(y)=1/[1+a cosh y], pi_0(y)=a cosh y/[1+a cosh y]. (U3)

Thus `a_i/P=u^k pi_i` exactly. A physical velocity mark w shifts
the mean of this scalar Gaussian by `rho w`. The orthogonal Gaussian
coordinate integrates out and is not resampled.

The elementary bounds needed below are

    a/(1+a)<=pi_0(y)<=1,
    C^(-1)exp(-|y|)<=pi_1(y)<=C exp(-|y|).                (U4)

At p=0 the colored backprojection identities give

    E_(Y~N(0,1)) pi_1(Y)^(-1)=2,
    E_(Y~N(1,1)) pi_0(Y)^(-1)
      =E_(Y~N(-1,1)) pi_0(Y)^(-1)=2.                    (U5)

The first also follows directly from U3. For the second, multiply by
the two outer source densities and use their sum `P pi_0`; symmetry
then gives the two equal contributions. These are the actual same-prior
identities, not freely assigned Euler coefficients.

## 3. True receiving caps and the declared row

Let `chi(w)=sqrt(1+w^2)-1`. On each outer spatial sheet keep its
active receiving feature equal to u at every velocity. On the central
sheet set

    u_1(w)=u exp[-p rho chi(w)/c], u_0(w)=0.              (U6)

The inactive color is zero on each sheet. These profiles are smooth,
belong to `[0,1]`, and have complementary colors. They can be extended
to globally smooth complementary cap fields using disjoint spatial
neighborhoods of the three sheets. Put `f_i=H(1-u_i)` for any fixed
H>0. The original receiving-height convention is therefore respected.

Choose the even physical row q=b on each outer occupied sheet and q=1
on the central sheet. It can be smoothly extended between the sheets,
independently of velocity and of the increment. This is an allowed
row in `[1,b]`, but it is deliberately not claimed to be the actual
raw optimizer of the power objective.

On the outer sheets `delta_w^2 f_i=0`. On the central sheet

    delta_w^2 f_1=2Hu[1-exp(-p rho chi(w)/c)]>=0.          (U7)

Thus all curvature allowances in the calculation below have their
literal favorable sign. No negative curvature is being discarded.

## 4. Uniform Gaussian estimates

Let `A_p(m)=E[T_*(m+Y)]`, where Y is standard Gaussian. From U4,

    A_p(m)=u^c[1+exp(-p|m|)]+O(p),                       (U8)

uniformly over every real m and `0<p<=p_0`. Indeed `pi_0` is bounded
away from zero, so `E pi_0^p=1+O(p)`. Also
`log pi_1(y)=-|y|+O(1)`, and
`||m+Y|-|m||<=|Y|`. The Gaussian exponential moment then gives
`E pi_1(m+Y)^p=exp(-p|m|)(1+O(p))`, uniformly in m.

At sending means `j=-1,0,1`, U8 is `2u^c+O(p)`. After source
weighting and the declared rows, the complete paired passive-base
contribution is therefore

    -(b+1)u^c[1-exp(-p rho w)]+O(p), w>=1,               (U9)

uniformly in w. Replacing `|j+/-rho w|` by `rho w` costs at most
Cp, since their difference is bounded by one.

The outer colored raw contribution is O(p) uniformly in w, by the
first bound of U4 and its constant receiving height. On the central
sheet the sending colored value, INCLUDING its source mass 1/2, is

    B_0=p u^c[1+O(p)], k B_0=c u^c+O(p).                (U10)

Dominated differentiation in p justifies the error using U4--U5.
The central receiving colored terms are also O(p), uniformly over
all w: their live factor `u_1(w)^k=u^k exp(-rho chi(w))`
cancels the exponential growth of the backprojection, since

    E pi_1(rho w+Y)^(p-1)<=C exp((1-p)rho w),
    exp(-rho chi(w))<=C exp(-rho w), w>=0.               (U11)

Hence those receiving terms are at most `Cp exp(-p rho w)`.
This is where keeping the actual receiving height is essential;
the frozen-height positive Euler tail would not be integrable.

The central material tangent and its full delta-curvature allowance
are, by U7--U10, exactly

    2c(1+delta)u^c[1-exp(-p rho w/c)]+O(p), w>=1.        (U12)

The bounded difference between chi(w) and w changes this by O(p).
Combining U9--U12 yields the uniform paired-current expansion

    C_p(w)=u^c{-(b+1)[1-exp(-p rho w)]
                 +2c(1+delta)[1-exp(-p rho w/c)]}+O(p),
    w>=1.                                               (U13)

For `0<=w<=1`, the ACTUAL paired current is `O(p w^2)` uniformly
in p. To check it, both logarithmic posterior derivatives through
order two are bounded by fixed constants; differentiating their
p-powers gives an O(p) passive-base second derivative. The live
central colored product equals p times a uniformly C2 function on
this compact mark interval, and `chi(w)=O(w^2)` gives the same
bound for U7's tangent and curvature term. The outer colored terms
are likewise uniformly C2 with prefactor p.

## 5. Full stable integration and the exact leading coefficient

For `sigma=1`, the normalized one-dimensional stable measure is
`nu(dw)=dw/(pi |w|^2)`. The paired current consequently has weight
`dw/(pi w^2)` on `(0,infinity)`.

The small-mark contribution is O(p) by the bound just proved. The
uniform O(p) error in U13 integrates to O(p) on `[1,infinity)`.
For every fixed A>0,

    int_1^infinity [1-exp(-Apw)]dw/w^2
                              =Ap log(1/p)+O(p).         (U14)

Integration by parts proves this: the expression is
`1-exp(-Ap)+Ap int_(Ap)^infinity exp(-t)dt/t`, and the last
integral equals `log(1/p)+O(1)`.

Applying U14 to U13 proves U2. Gaussian dominated convergence in
the original observed value gives `N -> 2u^c`. Thus U1 fails for
any p-independent C whenever `b>1+2delta`.

## 6. Why this does not invalidate the selected route

On the outer sheets the curvature is zero. Their adverse raw
coefficient becomes negative at intermediate/large marks. An actual
raw optimizer cannot allocate positive excess rate there when a
zero-curvature mark has negative raw value. This is exactly the
selected sign mechanism in SPS37,
`c6d482634d11c24cb5a14405c3d8d46a8c757583`.

The example therefore rules out proving the selected theorem by an
arbitrary-row Cp estimate that discards the selection information.
It supplies no adverse actual selected history and no counterexample
to the target PDE. Moreover, a `p log(1/p)` physical error would
still vanish after the `p^(-1/2)` observer clock at sigma=1. The
logarithm by itself is not a failure of every possible defective
closing estimate. The precise remaining task is to allocate the
actual raw gain/material slack together with the Gaussian physical
reserve and the literal copy on one common law.
