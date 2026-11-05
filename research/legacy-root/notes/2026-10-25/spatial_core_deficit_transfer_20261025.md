# Multiplicative spatial core deficits and actual annular outlier mass

Author: `/root/kinetic_abp`, 2026-10-25.

Status: author-checked fixed-time measure lemma. It applies simultaneously
to all separated local joint-weight roots and does not assume a common
global center. The resulting one-scale emission consequence is explicit;
it does not close a multiscale occupation estimate.

The joint weight and exact stationary score are those of JWP/JOC. This
note uses only their elementary profile formulas, not the kinetic PDE,
for its main fixed-time conclusion.

## SCD1. A stationary root has a multiplicative spatial deficit bound

Let mu be any finite nonzero positive Borel measure on
`R^d_x x R^d_v`. Fix `r,delta>0` and `p>d/2`, and normalize

\[
 W(z,U)=c_p\delta^{-d}
 (1+|z|^2/\delta^2+|U|^2/r^2)^{-p}
\]

so that `integral W(z,0) dz=1`. Let psi be a fixed smooth radial bump
with `0<=psi<=1`, supported in B_2, uniquely maximized at zero, and
`psi(a)=1-c_psi|a|^2` near zero. Assume it decreases radially on the
positive part of its support. Thus, with a fixed c>0,

\[
 1-\psi(a)\ge c\min\{|a|^2,1\}.
 \tag{SCD1.1}
\]

Define `H=psi(U/r)W`, `Xi=-r^2 grad_U H`, and

\[
 M(x,b)=\int W(x-y,v-b)d\mu,\quad
 Z(x,b)=\int H(x-y,v-b)d\mu,\quad F=r^2\nabla_bZ.
\]

The deficit is `D=1-Z/M`, in [0,1]. At a local root `F(x,b(x))=0`,
write cal M,cal Z,cal D for composition with b(x).

There is a fixed threshold tau_0>0 such that at every root with
`D<=tau_0` the root derivative matrix is bounded below by `c M I`.
Indeed, the positive Hessian of Xi in a fixed small velocity ball
dominates the complement, whose W-posterior mass is bounded by
`D/inf_(|a|>=gamma)(1-psi(a))`. This is the local JOC nondegeneracy
argument, now stated directly in terms of D.

The profile formulas additionally give, at all U,

\[
 |\nabla_z\Xi|\le C{r\over\delta}W
       \min\{|U|/r,1\},\qquad
 |\nabla_UW|\le {C\over r}W\min\{|U|/r,1\}.
\]

Using SCD1.1 and Cauchy--Schwarz in the W-posterior, implicit
differentiation therefore yields

\[
 |\nabla_xb|\le C{r\over\delta}\sqrt{\mathcal D},
 \qquad |\nabla_bM|\le {C\over r}M\sqrt D.
 \tag{SCD1.2}
\]

Put `A=M-Z=integral (1-psi)W dmu`. Holding b fixed,
`|grad_x A|<=C A/delta`, because `|grad_z W|<=C W/delta`.
At a stationary root, `grad_b Z=0`. Consequently the *total* spatial
derivative satisfies

\[
 |\nabla_x\mathcal A|
 \le {C\over\delta}\mathcal A
       +|\nabla_bM|\,|\nabla_xb|
 \le {C\over\delta}\mathcal A.
\]

Also `|grad_x cal M|<=C cal M/delta`. Dividing gives the useful
multiplicative bound

\[
 \boxed{\quad |\nabla_x\mathcal D|
             \le {C\over\delta}\mathcal D.\quad}
 \tag{SCD1.3}
\]

In particular, a spatial core collar does not have to shrink in
proportion to its small deficit. The center dependence of W has not
been dropped: it is the product of the two square-root bounds in
SCD1.2 and is of order D.

## SCD2. Fixed-radius continuation and separation of local roots

There exist fixed constants C_0,C_1,rho>0 and tau_*>0 such that every
root at x with `D(x,b)<=tau<=tau_*` continues to all `y in B_delta(x)`
on a unique nearby branch satisfying

\[
 D(y,b_y)\le C_0\tau,\qquad
 |b_y-b|\le C_1r\sqrt\tau.
 \tag{SCD2.1}
\]

Here C_0 tau_* is smaller than the nondegeneracy threshold. To check
continuation, use the implicit function theorem while the deficit is
below that threshold. Along any straight spatial segment of length
at most delta, SCD1.3 gives `D<=exp(C)tau`, SCD1.2 bounds the root
displacement by `C r sqrt(tau)`, and the logarithmic M bound prevents
its positive denominator from degenerating. These strict bounds
exclude a finite continuation endpoint. The nearby branch is unique
by the following uniform local concavity argument, so the continuations
along different spatial curves agree.

At any root with `D<=tau_0`, choose a fixed sufficiently small
velocity radius rho r. Its narrow-core posterior remains concentrated
in the positive-score-Hessian region when the center is moved by at
most rho r: the weights change by at most a fixed factor, since
`|grad_b log W|<=C/r`. The matrix `integral D_U Xi dmu` is therefore
positive definite throughout that entire center ball. F is strictly
decreasing there as a function of b. In particular, two distinct
roots with deficit at most tau_0 cannot be within distance rho r.
Decrease tau_0 once to make all these margins hold. Thus at each y
the family of such roots is rho r-separated and locally finite.

For completeness, the preceding uniqueness can be enforced uniformly
for `y in B_delta(x)` by the same weight comparison in the spatial
variable, followed by a smaller choice of tau_*. The nearby root
stays in the fixed concavity ball around its starting center.

## SCD3. All strong roots together have controlled actual annular mass

Fix `0<a<A<infinity`. There are constants C and tau_*(a)>0 such that
for `0<tau<=tau_*(a)`,

\[
 \begin{split}
 \mu\{(x,v):\ &\text{there exists }b\text{ with }F(x,b)=0,
      \ D(x,b)\le\tau,\\
 &a r\le|v-b|\le A r\}
 \le C\tau\,\|\mu\|.
 \end{split}
 \tag{SCD3.1}
\]

C depends on d,p,psi,a,A, but not on mu,r,delta. This is an actual
measure bound; the measure on the left is mu itself, not a separately
shifted posterior law.

Proof. For a point in the displayed event, continue its root through
`B_delta(x)` using SCD2. Choose tau small so that
`C_1 sqrt(tau)<=a/2`. At each such y the continued root c satisfies

\[
 D(y,c)\le C_0\tau,\qquad
 (a/2)r\le|v-c|\le(A+a/2)r.
\]

The weight `W(y-x,v-c)` is bounded below by `c_(a,A)delta^(-d)`.
Thus the indicator of the original event is bounded by a constant
times the integral in y of the sum, over all roots c at y with
`D(y,c)<=C_0tau`, of

\[
 W(y-x,v-c)\mathbf1_{\{|v-c|\ge(a/2)r\}}.
\]

It is enough for the lower bound that this integral include
`y in B_delta(x)` and the continued root; all added terms are
nonnegative. Integrating with respect to mu and using Tonelli bounds
the event mass by

\[
 C\tau\int_{\mathbb R^d}
       \sum_{c\in\mathcal R(y)}M(y,c)\,dy,
 \tag{SCD3.2}
\]

because `1-psi` has a positive lower bound outside B_(a/2), and
every root in the sum has deficit at most C_0 tau.

The root sum has a uniform bound. First, `M(y,c)<=2Z(y,c)` at every
such root. Second, rho r-separation implies bounded overlap of the
velocity balls `B_(2r)(c)`. Since H is supported in those balls and
`W(z,U)<=W(z,0)`,

\[
 \sum_{c\in\mathcal R(y)}M(y,c)
 \le2\sum_cZ(y,c)
 \le C\int W(y-x,0)d\mu(x,v).
 \tag{SCD3.3}
\]

Integrating in y gives at most `C||mu||`. This proves SCD3.1.
The use of Z in SCD3.3 is essential: directly summing noncompact
velocity tails of M before using core dominance can lose spatial
integrability.

All sets and sums may be taken measurably. The fields are smooth in
their finite-dimensional parameters; near every qualifying root,
nondegeneracy gives a continuous root chart. The locally finite root
family can be covered by countably many such charts and enumerated
without repetition. Alternatively, first restrict all parameters to
compact sets, where the quantified annular event is a projection of
a closed set with a compact center fiber, and then increase the
compact restrictions. Tonelli applies to the resulting nonnegative
root-counting integrals.

## SCD4. The exact one-scale emission consequence and its limit

Apply SCD3 at every time to the actual laws used in SCE. Choose the
weak core threshold theta_2 small enough for SCD3 with
`a=1-3eta` and `A=2+3eta`. Every good receiving point of a selected
strong-core anchor lies in the SCD annular event for its continued
root. At a fixed scale there is at most one contributing anchor at
each observation time, by AEB's no-later-annular-jump condition.
Therefore SCE3.2 and SCD3.1 imply

\[
 c_0\lambda\epsilon_{\rm time}m_r
 \le C\theta_2\int_0^T\|\mu_t\|dt
 \le C\theta_2 T.
 \tag{SCD4.1}
\]

This statement handles all local root labels at that fixed scale.
It still does not give a strict small bound for m_r: the admissible
epsilon_time in SCE is at most a fixed constant times the core
threshold gap. The ratio `theta_2/epsilon_time` need not be small.
Across different scales the annular events also need not be disjoint.
Neither their sum nor a density-weighted branch recursion is bounded
by SCD4.1. Those are separate multiscale obligations.
