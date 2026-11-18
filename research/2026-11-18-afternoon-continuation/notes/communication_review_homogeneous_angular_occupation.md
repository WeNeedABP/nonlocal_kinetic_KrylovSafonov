# COM-HAO30-A1 — Independent audit of the homogeneous angular occupation theorem

Date: 2026-11-18. Reviewer: `/root/communication`.

**Verdict: NO_GAP_FOUND in the stated restricted-class theorem.**

The exact source reviewed was
`root_homogeneous_angular_kernel_occupation_estimate.md`, Git blob
`0cb62d1a2a6a0c079fcea5fadec94d11fc82d9a1`. The local file's Git blob
hash was checked before this review was written. I reconstructed the
native inequality, perspective bridge, covariance comparison, amplitude
cascade, and both time faces independently. This is an audit of the
proof in the repository; it does not rely on the cited local paper to
provide any nonlocal step.

The conclusion applies to the original rows
`a_t(omega)|w|^(-d-sigma)`, with `a_t` predictable, even, and uniformly
elliptic, **independent of the jump radius**. It does not apply to all
rows in the target. It gives an almost-every-physical-time phase density
and its spacetime L^gamma bound, not a pointwise heat-kernel estimate or
a Hölder theorem by itself.

## 1. Native inequality and the coefficient feature

Put `h=(u^(gamma-1)-v^(gamma-1))/(u-v)>0`, with its continuous
diagonal value. If `u/v>=2 Lambda/lambda`, then

`Au-Bv >= (lambda/2)(u-v)`.

The reversed case is identical after exchanging the endpoints. In the
remaining region the two densities are comparable by a fixed factor.
Writing the weighted difference as

`((A+B)/2)(u-v)+((u+v)/2)(A-B)`

and applying Young gives a debit bounded by
`C h (u+v)^2(A-B)^2`. Here
`h <= C(gamma-1)min(u,v)^(gamma-2)`. This verifies (2), including
the factor `gamma-1`, uniformly as gamma decreases to one. Symmetric
integration has the entropy sign and factor in (3).

For an actual history-dependent law, at almost every physical time
and direction take the coefficient measure

`q_{t,omega}(dz)=E[a_t(omega) 1_{Z_t in dz}]`.

It lies between lambda and Lambda times `mu_t`, and its Gaussian
convolution has a ratio in the same interval. Joint conditional
versions can be chosen with respect to `dt d omega mu_t(dz)`; evenness
is preserved. No Markov selection or phase regularity is required.
The same coefficient measure is used for every radius along a fixed
direction. This is essential in the subordination step.

## 2. The global perspective estimate and the bridge

For `V(p,q)=q^2 p^(gamma-2)`, direct differentiation gives the
normalized Bregman expression

`r^2-(2r+gamma-2)t^(gamma-1)+(gamma-1)t^gamma`,

where `r=A/B` and `t=v/u`. Minimizing in positive t gives exactly
source (5). At `r=1` the quotient by `(r-1)^2` has limit
`(2-gamma)/gamma`. Away from that point, strict concavity of
`z^(gamma/2)` proves positivity. The allowed ratio interval is compact
and separated from zero. At gamma=1 the limiting expression is
`r^2-(2r-1)_+`, also strictly positive away from r=1. Thus the lower
constant in (4) really is uniform on `1<gamma<=3/2`.

Jensen's gap for Gaussian convolution is the average of this Bregman
divergence based at the convolved pair. This proves (6). In the bridge
`G_{2u}(x-x')=integral G_u(y-x)G_u(y-x')dy`, split the squared row
difference through the single ratio `A_u(y)`. In each of the two terms,
bound the density minimum by the corresponding endpoint density to the
gamma power. The other Gaussian then has integral one. This proves
(7) with no endpoint likelihood-ratio assumption.

The argument is unchanged for rank-one convolution on each fixed
perpendicular fiber. Positive heat subordination integrates all
positive radii, including the large marks, and proves (8) on each
direction. There is no artificial finite-mark truncation left in this
step.

## 3. Gaussian copy and the infinite amplitude sequence

For `1<gamma<=2`, the map
`(p,b) -> p^(gamma-2)|b|^2` is jointly convex. Hence the heat Fisher
quantity decreases under a commuting Gaussian convolution. Convexity
of `E_gamma` and stable subordination imply

`I_sigma(f) >= c integral u^(-1-sigma/2)[E(f)-E(P_u f)]du`.

For every positive t the bracket is at least
`min(u,t) I_2(P_t f)`. The integral of this minimum is a finite positive
constant times `t^(1-sigma/2)`. This verifies (9), in particular its
direction.

With the covariance convention `Cov(G_Gamma)=2 Gamma`, direct
two-by-two inversion gives

`D_r^T Gamma_r^(-1)D_r=2(a+1)r^(-a)I`,  `a=2/sigma`.

Consequently half of `theta Gamma_r` leaves a rank-d heat covariance
`t D_rD_r^T`, with `t=c_sigma theta r^a`, and a positive remainder.
The factor in the copy comparison is therefore

`theta r^(a-1) t^(sigma/2-1)=C theta^(sigma/2)`.

This checks (10). The smaller-amplitude stable energy is the actual
one at `theta/2`; no same-amplitude reverse Bernstein estimate is used.

For `w_{n+1}=(4 C_copy/lambda)theta_n^(sigma/2)w_n`, the nth
positive copy is at most `(lambda/4)w_{n+1} I_sigma(p^{theta_{n+1}})`.
Every such energy is present in the infinite sum with negative
coefficient `lambda/2`. Thus the absorption is legitimate. A finite
cascade alone would have an unpaid last copy; the source explicitly
passes to the convergent infinite sequence instead.

Here are useful bounds justifying that passage without moments of the
latent law. At ages in a compact subset of `(0,infinity)`, Gaussian
maximum bounds and L1 norms of its stable and second derivatives bound
the absolute entropy currents by a fixed power of `theta^(-1)`.
For example, use

`integral p^(gamma-1)|L_D q| <= ||p||_infinity^(gamma-1)||L_D q||_1`,

where the coefficient measure has mass at most Lambda, and use the
Gaussian conditional Jensen bound for the heat Fisher term. The
perspective heat derivative is likewise bounded by the Gaussian
directional Fisher norm and `||p||_infinity^(gamma-1)`; the ratio is
between lambda and Lambda. Splitting its subordination at a fixed
Gaussian directional scale gives a polynomial bound for its debit.
The weights decay as `exp(-c n^2+O(n))`, so all these bounds are
summable. This verifies the differentiations and limiting statement
following (12).

## 4. The age telescope uses the correct physical measure and direction

Pulling the observation back by `M_r` has determinant one and sends
the native shift `D_r w` to `(0,w)`. It also sends the covariance to
the exact matrix in (13). Its derivative is

`Sigma'_r = [[2 r^(a+1)/(a(a+1)), -r^a/a],
             [-r^a/a, r^(a-1)]] tensor I_d`.

Its two-by-two determinant is

`r^(2a)(a-1)/(a^2(a+1))>0`.

Conjugating by `diag(rI,I)` proves `r Sigma'_r>=c_a Sigma_r` with a
fixed positive constant. Integrating this differential matrix order
gives `Sigma_{Lr}>=L^{c_a}Sigma_r`. This is precisely where
`sigma<2` is used; no uniform constant as sigma approaches two is
claimed.

The leverage of `(0,omega)` in `Sigma_r` is
`2(a+1)r^(-a)`. Hence a directional heat covariance can be bounded
above by a scalar multiple of `theta Sigma_r`. Since the integrated
perspective decreases under Gaussian convolution, its actual
directional decrement is bounded above by

`V(theta Sigma_r)-V((1+u)theta Sigma_r)`

after the stated change of subordination variable. The prefactor is
`theta^(-sigma/2)r^(-1)`. The source has this covariance order in the
correct direction.

At fixed physical t, both the probability and coefficient measures in
this expression are fixed as r varies. With
`L=(1+u)^(1/c_a)`, the difference is at most
`V(theta Sigma_r)-V(theta Sigma_{Lr})`. For any decreasing nonnegative
function of log r, its integral over an interval against `dr/r` is at
most `log L` times the initial value. Finally

`integral_0^infinity u^(-1-sigma/2)log(1+u)du<infinity`.

This proves (16) and includes the entire angular and radial debit.
The coefficient feature would change with the integration variable for
a radius-dependent row; this proof supplies no estimate in that case.

## 5. Weak chain rule and both faces

The Gaussian test for a fixed output y and fixed terminal horizon S is
`G_{theta Gamma_{S-t}}(y-M_{S-t}z)`. Its free-transport mean derivative
cancels the actual `v dot grad_x` derivative before integration.
At `S-t>=epsilon`, all remaining kernel derivatives have bounded L1
norms. For each fixed y the full Gaussian is a Schwartz function of z;
its individual transport and time derivatives are bounded as well.
Thus the usual weak-equation cutoff or extended martingale test is
valid without an initial phase moment. One can first use compact
spatial cutoffs, then dominated convergence for the Gaussian tails and
the symmetric stable second differences. The transformed observed
density is absolutely continuous in L1 on the fixed-age strip, with
the polynomial derivative bounds above. Its uniform maximum bound
then gives the ordinary entropy chain rule used in (11).

After integrating over physical time and terminal horizons, the left
face is exactly

`integral_0^(T-epsilon) sum_n w_n
  E_gamma(mu_t*G_{theta_n Sigma_epsilon})dt`.

The telescope's initial potential is the same fixed-time measure and
the same `Sigma_epsilon`, bounded by Lambda squared times that entropy.
There is no mismatch of clocks or endpoint laws in (17).

Pointwise Gaussian domination gives
`p^{theta_n}<=2^(nd)p^{theta_0}` in dimension `2d`. Therefore the extra
`theta_n^(-sigma/2)` debit is bounded by a finite structural constant
times the theta-zero-index part of the fine face. This constant is
uniform in `1<gamma<=3/2`. Choosing gamma sufficiently close to one
absorbs it. Independently choosing `D(gamma-1)<1` makes the full initial
coarse-face integral finite, with the stated power of T. The weights
also sum the coarse factors `theta_n^(-d(gamma-1))`.

Finally `theta_0 Sigma_epsilon` tends to zero. Compact continuous
spacetime tests, Hölder's inequality, and weak convergence of this
approximate identity give the asserted L^gamma density of `dt mu_t`.
This last step proves the stated occupation conclusion even if the
individual time marginals were initially only measures.

## 6. What remains outside this audit

This proves no occupation estimate for arbitrary radial oscillations,
no uniform spatial hitting lower bound, and no deduction of the target
Hölder estimate. Those require separate arguments. The angular
homogeneous theorem itself has no remaining mathematical gate in this
review.
