# A conditionally centered finite-factor approximation of an actual law

Date: 2026-11-04. Author: `/root`.
Status: complete auxiliary construction, awaiting independent audit.
Abbreviation: BMA. This is a weak, second-order variant of MRA. It
allows a fixed structural enlargement of the stable interval and pays
smooth terminal fidelity at quadratic displacement cost. It does not
supply a uniform finite-factor communication constant or a target proof.

## BMA1. Original actual law and construction conventions

Let `(I,X,V)` be an existing conservative actual law on `[0,T]`, with
`X'=V`, zero symmetric-truncation velocity drift, no continuous velocity
martingale, and actual predictable even compensator

\[
                k_t(\omega,w)\nu(dw)dt,\qquad
 \nu(dw)=|w|^{-d-\sigma}dw,\qquad \lambda\le k_t\le\Lambda,
                   \quad0<\sigma<2.                    \tag{BMA1}
\]

The original history can include hidden randomness and its retained
bit I. Choose an even predictable representative of k. This law and
its full future are not changed. All NEW marking uniforms and Poisson
random measures are independent of the entire original probability
space and of one another. They are revealed to the operational
filtration only as time advances. Intensities using k depend on its
original predictable past, not on the new path.

Set `l=lambda/2`, choose `0<r<1<R`, and divide `r<|w|<=R` into dyadic
radial shells `A_n`, of radii rho_n, with a possibly shortened last
shell. On each shell use a Cartesian grid of spacing m_n, where

\[
                         m_n\le c_d\rho_n              \tag{BMA2}
\]

with c_d sufficiently small. Constants below absorb fixed dimensional
diameter factors. For a grid center `c_{n,j}=m_n j`, use product hat
weights

\[
 H_{n,j}(w)=\prod_{a=1}^d(1-|w_a/m_n-j_a|)_+.
                                                        \tag{BMA3}
\]

At every w these have the exact identities

\[
 \sum_jH_{n,j}(w)=1,\qquad
 \sum_jH_{n,j}(w)c_{n,j}=w,
 \qquad H_{n,-j}(-w)=H_{n,j}(w).                        \tag{BMA4}
\]

Only the finitely many j for which H has positive nu integral on A_n
are needed. Let `b_{n,j}` be the uniform probability density on the
cube centered at c_(n,j) of side m_n/2. Its mean is c_(n,j), its density
is bounded by `C_d m_n^{-d}`, and its support has distance at most
`C_d m_n` from any old mark with positive H_(n,j). These cubes are
disjoint within a shell except on null boundaries. Reflection gives
`b_(n,-j)(-w')=b_(n,j)(w')`.

For an old mark w in A_n, the new-mark probability kernel

\[
                 Q_n(w,dw')=\sum_jH_{n,j}(w)b_{n,j}(w')dw'
                                                        \tag{BMA5}
\]

is supported within `C_d m_n` of w and, crucially, has

\[
                     \int w'Q_n(w,dw')=w.               \tag{BMA6}
\]

This preserves the mean of EACH old mark, not merely the sum over an
even pair. BMA2 ensures every relevant center and output support stays
away from the origin and at a radius comparable to its shell radius.

## BMA2. New marks, including both complementary ranges

At every original annular jump w, use a causal independent uniform to
keep it unchanged with probability `l/k_t(w)`. This thinned common
baseline has actual compensator `l nu(dw)dt` on the annulus. Otherwise
replace it by a fresh mark sampled from Q_n(w,.). The residual old
compensator is `(k_t-l)nu` on that shell. The additional random mark is
revealed only at that actual jump time.

For `|w|<=r`, KEEP every original jump and ADD an independent Poisson
integral with predictable intensity `(Lambda-k_t(w))nu(dw)dt`. The
added small noise is centered in symmetric truncation. For `|w|>R`,
also keep the old jump and add the independent finite-activity noise
with the same missing intensity `Lambda-k_t(w)` on that range.

For example these additions can be constructed by thinning independent
Poisson measures with intensity `dt nu(dw)du`, accepting `u<=Lambda-k_t(w)`.
The small integral is the L2 limit of its centered annular truncations.
All added intensities are nonnegative and even. This produces an actual
new cadlag velocity V^new from the same V_0. Define
`X_t^new=X_0+integral_0^t V_s^new ds` and retain I.

The new SMALL and LARGE rows are constant Lambda before the possible
overlap of the finitely many redistributed annular supports. This is
an addition construction; dropping or independently replacing the old
small jumps would lose the conditional centering used below.

## BMA3. The exact finite-factor compensator and its bounds

Write

\[
 a_{n,j}=\int_{A_n}H_{n,j}(w)\nu(dw)>0,\qquad
 \theta_{n,j}(t)=\int_{A_n}H_{n,j}(w)(k_t(w)-l)\nu(dw),
 \quad\beta_{n,j}(t)=\theta_{n,j}(t)/a_{n,j}.
                                                        \tag{BMA7}
\]

Then `lambda-l<=beta_(n,j)<=Lambda-l`, and reflected indices have
equal a, theta, and beta. Direct integration of the actual joint mark
compensator gives the new multiplier relative to nu:

\[
 k_t^{\rm new}(w')
   =a_{\rm out}(w')+
        \sum_{n,j}\beta_{n,j}(t)c_{n,j}(w'),
 \quad
 c_{n,j}(w')=a_{n,j}b_{n,j}(w')|w'|^{d+\sigma},
                                                        \tag{BMA8}
\]

where

\[
 a_{\rm out}(w')=
   \Lambda 1_{\{|w'|\le r\}\cup\{|w'|>R\}}
                 +l1_{\{r<|w'|\le R\}}.                \tag{BMA9}
\]

Annular output cubes may cross r or R. BMA8 includes those overlaps;
they are not dropped or reassigned to a fictitious disjoint row.

For each relevant center, its shell and support radii are comparable.
Thus

\[
 a_{n,j}\le C_{d,\sigma}m_n^d|c_{n,j}|^{-d-\sigma},
              \qquad0\le c_{n,j}(w')\le C_{d,\sigma}.
                                                        \tag{BMA10}
\]

Within one shell at most one output cube covers a generic w'. Across
dyadic shells, BMA2 permits only a fixed number of possible shells at
any w'. Therefore

\[
 \sum_{n,j}1_{\{c_{n,j}(w')>0\}}\le C_d,
       \qquad \lambda/2\le k_t^{\rm new}(w')\le C_{d,\sigma}\Lambda.
                                                        \tag{BMA11}
\]

The new row is even by reflection. Its constants do not depend on r,
R, the meshes, or the original coefficient's complexity. Zero symmetric
drift follows from evenness; there is no continuous velocity martingale.
The finite annular construction and stable upper characteristics give
conservativity. In particular BMA has changed the admissible interval
only by a FIXED structural enlargement.

If J is the number of retained grid indices (or reflected pairs),
BMA8 is a Hilbert factorization with

\[
 B_t=(1,\beta_{n,j}(t)),\qquad
 C(w')=(a_{\rm out}(w'),c_{n,j}(w')),
\]

\[
 \|B_t\|\le C_{\lambda,\Lambda}\sqrt{1+J},\qquad
 \sup_{w'}\|C(w')\|\le C_{d,\sigma,\Lambda},\qquad
 R_H\le C_{d,\sigma,\lambda,\Lambda}\sqrt{1+J}.
                                                        \tag{BMA12}
\]

These are predictable history factors in the ACTUAL new compensator.
State averaging supplies the corresponding finite-factor weak forward
equation exactly as in MRA6; it does not assert a common state-only path
compensator for both tags.

## BMA4. Conditional centering on the full OLD history

For analysis only, let G_old contain the entire original path, its
original hidden history and coefficient path, and I. It need not belong
to the operational filtration. Conditioning on it does NOT redefine
either path's actual compensator.

Every random annular displacement `w_new-w` has conditional mean zero
given G_old, even after conditioning on the causal baseline/residual
choice, by BMA6. Different rounding variables are independent. The
added small noise, conditional on G_old, is an independent centered
Poisson integral with its now deterministic intensity. The added large
noise is independent of all these additional variables conditional on
G_old. This conditional assertion follows from the explicit independent
random-measure construction; it is not an assumption of independence
between the original state and its own coefficient.

Let M be the sum of the added small noise and the annular differences,
and set

\[
 e^2=r^{2-\sigma}+\sum_n m_n^2\nu(A_n).
                                                        \tag{BMA13}
\]

Conditional on G_old, M is a centered square-integrable martingale in
its added randomness (with fixed old annular jump times). Its conditional
variance can depend on the old annular jump count. Averaging that count
with the OLD actual compensator gives

\[
 E\sup_{t\le T}|M_t|^2\le C\Lambda T e^2,
           \qquad E[M_t\mid G_{\rm old}]=0.             \tag{BMA14}
\]

The small variance is bounded by `C Lambda T r^(2-sigma)`. The
annular conditional variance is at most a constant times the sum of
`m_n^2` over actual old jumps in A_n. Its expected value is at most
`C Lambda T sum m_n^2 nu(A_n)`. Conditional Doob followed by expectation
proves BMA14. No pointwise deterministic bound on the original jump
count is claimed.

Let A be the event that no ADDED large jump occurs before T. Its
conditional probability need not be constant, but

\[
 P(A^c)\le C\Lambda T R^{-\sigma}.                      \tag{BMA15}
\]

Given G_old, A is independent of M. The original large jumps are kept
unchanged in both paths and cancel exactly. On A,

\[
 V_t^{\rm new}-V_t=M_t,\qquad
 X_t^{\rm new}-X_t=\int_0^tM_sds.                       \tag{BMA16}
\]

In particular the event restriction still permits

\[
 E\left[1_A\int_0^tM_sds\mid G_{\rm old}\right]=0.
                                                        \tag{BMA17}
\]

This is the extra property that MRA's simpler signed-cell resampling
did not supply. It is justified by a conditional independence actually
built into this construction, not by conditioning a general martingale
on an arbitrary no-jump event.

## BMA5. Smooth terminal fidelity has a quadratic displacement cost

Let `F:R^d->[0,1]` be C2 with `H=||D²F||_infty`, and let `tau<=T` be
a deterministic terminal time. Then

\[
 \boxed{\quad
 E|F(X_\tau^{\rm new})-I|
 \le E|F(X_\tau)-I|
        +C\Lambda T R^{-\sigma}
        +C\Lambda H T^3 e^2.
 \quad}                                                 \tag{BMA18}
\]

For binary I, the difference of the two absolute errors is exactly
`(1-2I)(F(X_tau^new)-F(X_tau))`. On A, Taylor expansion at the fixed
old terminal point gives a linear term and a remainder at most
`H|integral_0^tau M_sds|²/2`. The conditional expectation of the linear
term, including `1_A(1-2I)`, is zero by BMA17. The expected quadratic
remainder is bounded by
`C H T² E sup|M|²<=C Lambda H T³e²`. On A^c the bounded loss costs at
most its probability. This proves BMA18 without a derivative or source
estimate for the original coefficient or for its future transition law.

The same reasoning bounds the difference of expectations of any
bounded C2 terminal test, with its oscillation multiplying the tail
term. For CTE/PTR's fixed smooth posterior, `H<=C ell^{-2}`. Thus the
change of actual population is paid uniformly in the sharp-family
index once ell is fixed.

The argument does NOT say that the absolute pointwise difference of
the two F values has a quadratic bound. It uses binary linearity and
conditional cancellation before taking the overall upper bound.

## BMA6. Gaussian observed-law and risk estimates

At a fixed terminal time, add independent Gaussian observations of
widths `a_x,a_v>0` to the respective coupled terminal states. The
resulting TAGGED observed laws satisfy

\[
 \operatorname{TV}\big(\operatorname{Law}(I,X_\tau^{\rm new}+a_xG_x,
                                      V_\tau^{\rm new}+a_vG_v),
                         \operatorname{Law}(I,X_\tau+a_xG_x,
                                      V_\tau+a_vG_v)\big)
 \le C\Lambda T R^{-\sigma}
       +C\Lambda T e^2\left(T^2/a_x^2+1/a_v^2\right).
                                                        \tag{BMA19}
\]

To see this, condition on G_old. On A the added phase displacement
`D=(integral M,M)` has conditional mean zero. Taylor-expand the
Gaussian DENSITY in its center and integrate the absolute value of
the remainder over the observed phase. Its rescaled Hessian has
uniform L1 norm, so the bound is
`C E[1_A(|Delta X|²/a_x²+|Delta V|²/a_v²)|G_old]`.
The linear density derivative cancels using BMA17 and its velocity
analogue. The complementary event costs its mass. Average the two
tags to obtain BMA19. This proves a marginal total-variation estimate;
it does not assert small pathwise difference of the two observations.

For a spatial-only observation omit the velocity term. Lipschitz
continuity of the binary perspective `m_0m_1/(m_0+m_1)` in its two
nonnegative density arguments transfers the Bayes risk with the same
right side, up to a convention constant. The same proof applies to a
smooth observation density whose rescaled Hessian has bounded L1
norm, including PTR's polynomial density.

## BMA7. Dyadic allocation and the weak factor-complexity bound

Fix T and the structural parameters. For `0<kappa<kappa_0`, take

\[
 r=\kappa^{1/(2-\sigma)},\qquad R=\kappa^{-1/\sigma},\qquad
 a=\frac{d+\sigma}{d+2},\quad
 \zeta=\frac{d(2-\sigma)}{d+2}>0,
                                                        \tag{BMA20}
\]

\[
                 m(\rho)=c_d\sqrt\kappa\,R^{-\zeta/2}\rho^a.
                                                        \tag{BMA21}
\]

The grid spacing divided by radius is largest at r, where it equals
`c_d kappa^(d/(2(d+2))) R^(-zeta/2)`. Hence BMA2 holds. The identities
`2a-sigma=zeta` and `d(1-a)=zeta` give

\[
 \sum_n m(\rho_n)^2\nu(A_n)
 \le C\kappa R^{-\zeta}\sum_n\rho_n^\zeta\le C\kappa,
 \qquad r^{2-\sigma}=\kappa,\quad R^{-\sigma}=\kappa.
                                                        \tag{BMA22}
\]

On each shell at most `C_d(rho/m(rho))^d` grid centers are relevant.
Therefore

\[
 \begin{aligned}
 J&\le C\kappa^{-d/2}R^{d\zeta/2}\sum_n\rho_n^\zeta\\
  &\le C\kappa^{-d/2}R^{d(2-\sigma)/2}
   \le C\kappa^{-d/\sigma},\qquad
 R_H\le C\kappa^{-d/(2\sigma)}.
 \end{aligned}                                         \tag{BMA23}
\]

Short end shells and null boundary assignments change only constants.
These are explicit constructive upper bounds, not minimal-rank lower
bounds. Constants may deteriorate as sigma approaches two, which is
fixed in this statement.

BMA18 becomes

\[
 E|F(X_\tau^{\rm new})-I|
          \le E|F(X_\tau)-I|+C_T(1+\|D^2F\|_\infty)\kappa,
                                                        \tag{BMA24}
\]

and BMA19 has error at most
`C_T[1+T²/a_x²+1/a_v²]kappa`. Strong path displacement is only of
order sqrt(kappa), apart from the charged large-tail event. The
improvement is specifically in smooth weak tests and observed laws,
not a claim of a better uniform strong approximation than MRA.

## Remaining quantitative obligation

MRA supplied an actual finite-factor approximation within the original
stable interval, with first-order smooth fidelity. BMA gives a different
actual construction with conditional centering, a fixed enlarged
interval, second-order fidelity, and the explicit weak rank bound
BMA23. Neither theorem makes the Hilbert-factor regularity or power-
occupation constants uniform as kappa decreases. A contradiction still
needs a communication or signed-defect estimate whose constants can be
matched to this complexity/error relation, or a different mechanism.

The original rough sharp-field modulus also does not acquire second
derivatives by this construction. Applying only its alpha modulus to
the strong displacement still incurs a fractional-power fidelity loss.
No source bound for that field on the new population is asserted.

Provenance: MRA, `defect_actual_mark_redistribution_finite_factor.md`,
frozen `14319b113e33e0dbd4cd4b70d0e16f0628aa5dec`, and its independent
audit `comm_audit_actual_mark_redistribution.md`, frozen
`b4db778de8afb66f315b00d31729fd6249212604`, supply the earlier actual-law
comparison and factor interface. BMA's conditional mean construction
and weak estimates are derived above. A summary-index search found no
earlier barycentric or mean-preserving mark approximation statement;
this is not a claim to have reread the complete archive.
