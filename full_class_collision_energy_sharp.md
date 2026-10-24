# A uniform collision budget with retained velocity dissipation

Version FCES1, 2026-10-24. **Written auxiliary candidate; self-checked,
independent review pending.** This strengthens the right side of FCE2.1
from `C M[1+log(1+||p||_infinity)]` to `C M`, for every `0<sigma<2`.
It concerns the full measurable radial kernel class in spatial dimension
one. It does not estimate the spatial mixed flux or resolve the target.
The earlier `full_class_collision_energy.md` is unchanged.

## FCES1 — Statement and precise collision convention

Write `z=(x,v)`, `e_v w=(0,w)`, and
`nu(dw)=|w|^(-1-sigma)dw`. Let mu be any positive finite phase-space
measure, with mass M, and let k(z,w) be a Borel coefficient satisfying

    lambda <= k(z,w) <= Lambda,       k(z,-w)=k(z,w).

These conditions may equivalently hold for nu-almost every w at every
base point. In applications the coefficient is the specified admissible
representative of an actual process; no absolute continuity of mu is
assumed. Let S be any of the positive Gaussian phase-space convolutions
used in GP1 or AGF1, at a fixed positive auxiliary scale. Set

    p=S J_4 mu,       n_w=S J_4(k_w mu),       a_w=n_w/p,
    ell=log(1+p),     q=1+p,                  F=p-ell.

The case M=0 is trivial. Otherwise p is strictly positive and bounded,
and has mass M. The frozen FCE1 calculation, repeated here to specify
the needed estimates, gives

    lambda <= a_w <= Lambda,       a_-w=a_w,
    |p_v|, |p_vv| <= p,
    |(a_w)_v| <= 2Lambda,          |(a_w)_vv| <= 6Lambda.   (FCES1.1)

Indeed `|j_4'|,|j_4''|<=j_4`, so the same bounds hold for p and for
n_w. The identities

    (a_w)_v=(n_w)_v/p-a_w p_v/p,
    (a_w)_vv=(n_w)_vv/p-a_w p_vv/p-2(a_w)_v p_v/p

prove the quotient bounds without differentiating the original kernel.
In particular `|ell_vv|<=2`. All these estimates are uniform in the
prior, the auxiliary scale, and the increment index w.

Define the backward operator by its symmetric increment convention,

    L_a f(z)=(1/2) integral a_w(z)
                 [f(z+e_v w)+f(z-e_v w)-2f(z)] nu(dw).

The collision entropy pairing is

    C=<ell,S J_4 L_k^*mu>=integral p L_a ell dz.             (FCES1.2)

At fixed positive auxiliary scale this pairing is finite. For small
increments use the uniform bound on ell_vv, and for large increments
use the finite bound `||ell||_infinity`. The convolution identity in
FCES1.2 holds first on every symmetric increment annulus by Fubini;
the same small- and large-increment estimates pass to the full operator.
In particular this is the original collision term, not a separately
chosen posterior process.

For `q'=q(z+e_v w)`, set

    D_a(q;z)=integral a_w(z)
                   [q'-q-q log(q'/q)] nu(dw),

    E_sigma(sqrt(1+p))
       =integral dz integral nu(dw) [sqrt(q')-sqrt(q)]^2.

Then both the integrated nonnegative defect and this energy are finite,
and the exact identity and its consequence are

    C + integral D_a(q;z) dz = integral F(z)c(z) dz,         (FCES1.3)

    C + lambda E_sigma(sqrt(1+p)) <= C_(sigma,Lambda) M,    (FCES1.4)

where the bounded function on the right is

    c(z)=(1/2) integral
          [a_w(z+e_v w)+a_w(z-e_v w)-2a_w(z)] nu(dw).
                                                               (FCES1.5)

The integral in FCES1.5 is absolutely convergent, uniformly in z.
For example one may take

    ||c||_infinity <= 6Lambda/(2-sigma)+2Lambda/sigma.       (FCES1.6)

No logarithm of the auxiliary scale occurs in FCES1.4.

## FCES2 — Exact identity on an annulus, without integrating a constant

Fix `0<epsilon<R<infinity` and put
`A={w:epsilon<|w|<R}`. Subscripts A mean that only this symmetric annulus
is integrated. It has finite nu-measure. At each point z, the scalar
identity

    q L_(a,A) log q = L_(a,A)q-D_(a,A)(q)

implies

    p L_(a,A)ell = L_(a,A)F-D_(a,A)(q).                    (FCES2.1)

Here `L_(a,A)q=L_(a,A)p` pointwise. We never integrate q or the constant
one separately over the infinite phase space. The function
`F=p-log(1+p)` satisfies `0<=F<=p`, and hence belongs to L1.

Every term in FCES2.1 is integrable on this annulus. For L_(a,A)F this
follows from

    ||L_(a,A)F||_1 <= 2Lambda nu(A)||F||_1.

For the first term use boundedness of ell and integrability of p.
Alternatively, integrability of the nonnegative defect follows directly
from the scalar inequality

    0 <= b-a-a log(b/a) <= C_B(b-a)^2,
                     1<=a,b<=B=1+||p||_infinity,

and `(p'-p)^2<=2||p||_infinity(p+p')`.

Changing variables in the L1 expression gives

    integral L_(a,A)F dz = integral F(z)c_A(z) dz,

    c_A(z)=integral_A [a_w(z-e_v w)-a_w(z)] nu(dw)
          =(1/2) integral_A
             [a_w(z+e_v w)+a_w(z-e_v w)-2a_w(z)] nu(dw).
                                                               (FCES2.2)

The last equality uses only evenness in the increment index:
`a_-w(z)=a_w(z)`. It does not use symmetry between the two base points.
In particular both shifted coefficients have the SAME w index.

For completeness, compact spatial and velocity cutoffs give the same
identity without any implicit boundary cancellation. Let chi_N be
smooth compact phase-space cutoffs, `0<=chi_N<=1`, with chi_N tending
pointwise to one. For fixed A, Fubini gives

    integral chi_N L_(a,A)F
       =integral F integral_A
          [a_w(z-e_v w)chi_N(z-e_v w)-a_w(z)chi_N(z)] nu(dw).

The left side converges by `L_(a,A)F in L1`. On the right the inner
absolute value is bounded by `2Lambda nu(A)`, so domination by F gives
the limit in FCES2.2. No derivatives of a in x and no velocity moments
of mu are required. Thus all spatial cutoff limits are taken at a fixed
finite annulus, before the annulus is enlarged.

Integrating FCES2.1 now proves the exact finite-annulus identity

    C_A+integral D_(a,A)(q) dz=integral F c_A dz.             (FCES2.3)

## FCES3 — Removing the increment cutoffs and retaining coercivity

By FCES1.1 and the centered second-difference formula,

    |a_w(z+e_v w)+a_w(z-e_v w)-2a_w(z)|
       <=6Lambda |w|^2                  for |w|<=1.

For every w the same absolute value is at most `2Lambda`, since all
three coefficient values belong to `[lambda,Lambda]`. These bounds
prove FCES1.6. They also show that c_A converges uniformly in z to c
as epsilon decreases to zero and R increases to infinity, with omitted
tails bounded by

    C_(sigma,Lambda)[epsilon^(2-sigma)+R^(-sigma)].

Consequently `integral F c_A -> integral F c`, since F is in L1.

Also C_A converges to C. Indeed, evenness gives its small-increment
remainder as an integral of p times a centered second difference of
ell, bounded after phase integration by

    Lambda M integral_(|w|<epsilon)|w|^2 nu(dw).

The large-increment remainder is bounded by
`2Lambda M ||ell||_infinity nu(|w|>R)`, which tends to zero for this
fixed p. Uniformity in the auxiliary scale is not needed for this
limit; the final estimate will supply the uniform bound.

The defect integrand is nonnegative. Choose any nested symmetric
annuli exhausting `R\{0}`. Monotone convergence in FCES2.3 therefore
proves FCES1.3, and also proves that the integrated full defect is
finite, because the other two terms have finite limits. This avoids
assuming finiteness of the dissipation before deriving it.

Finally, for r>0,

    r-1-log r >= (sqrt(r)-1)^2,

because the difference is `2[sqrt(r)-1-log(sqrt(r))]>=0`.
Apply this with `r=q'/q`, multiply by q and by `a_w>=lambda`, and
integrate. The result is

    integral D_a(q;z) dz >= lambda E_sigma(sqrt(1+p)).

Since `0<=F<=p`, FCES1.3 and FCES1.6 imply FCES1.4. The argument
works for every `0<sigma<2`; neither a first velocity moment nor the
restriction sigma>1 has entered.

## FCES4 — Exact scope of the improvement

The estimate is uniform in h, in the original measurable dependence
on `(t,x,v,w)`, in the radial complexity, in the microscopic process
cutoff, and in the singular initial measure, at each frozen physical
time. It therefore replaces the collision upper bound in FCE2 by a
mass bound while retaining the displayed full fractional velocity
energy. It is valid for both the original and adapted auxiliary
Gaussians, and any other bounded positive convolution for which the
same J_4 logarithmic derivative bounds hold.

This is still a velocity statement after fixed smoothing. As FCE4
already records, `integral |p_v|^2/p<=M` makes these velocity energies
bounded for arbitrary priors, independently of spatial concentration.
The signed spatial mixed flux in the full-class entropy rectangle
remains unestimated. No projected occupation or Holder conclusion is
drawn here.
