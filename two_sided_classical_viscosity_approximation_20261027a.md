# Two-sided classical approximation by a value-dependent stable equation

Date: 2026-10-27. Author: `/root/viscosity_approximation`.
Status: CHECKED written proof, with independent reconstruction by
/root/near_local_audit and separate parent interface reconstruction.
The exact-source substantive version was frozen at Git blob
b142d2a4df250ef186d695f634bfac7e065d3664 and passed the focused delta audit
in two_sided_approximation_independent_audit_20261027a.md. The present
header records that completed review; it changes no mathematical argument.
This is written mathematical scrutiny, not formal verification.
The construction is at each fixed order0<sigma<2. It closes the
classical-to-viscosity interface in FVO, but supplies no quantitative
continuation through a possible lower-order endpoint.

Dependencies inspected: `nonlocal_jensen_uniform_residual_20261026b.md`
(JSR; remote Git blob `9c63ba6f8b53bc2c04584a7c1f2e65d29cfbdc38`), its
whole-velocity envelope source
`semiconcave_nonlocal_positive_residual_20261026b.md` (SNR; remote Git blob
`594a4db14327feba93ed9ff74de82388c22f8c84`), and
`fixed_order_viscosity_liouville_openness_20261027.md` (FVO; remote Git blob
`3d79af22f49d055ee66e6a83bee95404edfe07cb`). The obsolete nonuniform-residual
sentence in SNR6 is replaced by JSR, exactly as the latter specifies.

## TVA1. Precise approximation statement

Write

\[
 T=\partial_t+v\cdot\nabla_x,\qquad
 \delta_j u(t,x,v)=u(t,x,v+j)+u(t,x,v-j)-2u(t,x,v),
 \quad\nu(dj)=|j|^{-d-\sigma}\,dj,
\]

and

\[
 M^+u={2-\sigma\over2}\int(\Lambda(\delta_j u)^+
                  -\lambda(\delta_j u)^-)\,\nu(dj),
\quad
 M^-u={2-\sigma\over2}\int(\lambda(\delta_j u)^+
                  -\Lambda(\delta_j u)^-)\,\nu(dj).
\]

Suppose (u) is bounded and continuous on an open time/spatial strip with
the whole velocity space. On an open phase region in that strip assume,
in the patched-test viscosity sense,

\[
                 M^-u-H\le Tu\le M^+u+H,
                 \qquad H\ge0.                 \tag{TVA1.1}
\]

Let \(I\) be a compact time interval, and let

\[
 \mathcal C=I\times X_0\times V_0
\]

be a compact phase cylinder contained in the equation region, with a
slightly larger product neighborhood also contained there. The time
interval is strictly inside the original open strip and equation region.
There exist bounded functions (w_n), classical and smooth in the phase
variables on (I\times\mathbb R^{2d}), such that

\[
 w_n\longrightarrow u\quad\hbox{uniformly on }\mathcal C,
 \qquad \|w_n\|_\infty\le\|u\|_\infty+o(1),       \tag{TVA1.2}
\]

and on a fixed neighborhood of (\mathcal C)

\[
 Tw_n={2-\sigma\over2}\int\delta_jw_n\,k_n(t,x,v,j)\,\nu(dj)+h_n,
 \quad \lambda\le k_n\le\Lambda,\quad k_n(z,j)=k_n(z,-j),
 \quad \|h_n\|_\infty\le H.                  \tag{TVA1.3}
\]

Here smoothness means all spatial/velocity derivatives and a continuous
classical transport derivative; the argument also gives ordinary (C^1)
time regularity on every bounded phase set. The approximants are not
claimed to be convolutions of (u). The realizing kernels are allowed to
depend on the approximant, as the original problem permits.

The continuity assumption on all receiving velocities is sufficient for
the FVO Liouville application. No extension to merely Borel exterior data
is asserted in this statement.

## TVA2. Separate smooth inequalities and ordered barriers

First choose a slightly larger compact time interval \(J=[t_0,t_1]\)
with \(I\) contained in its interior and with the enlarged phase
neighborhood still inside the equation region. This is possible by the
hypotheses. All constructions below run on \(J\); the resulting functions
are restricted to the original interval \(I\) at the end. Thus the
classical equation really holds on a time neighborhood of the original
closed cylinder, including both of its time endpoints.


For every tolerance (\tau>0), JSR and its reflected upper-sign version
give smooth bounded functions (a_0,b_0) such that, on a fixed larger
phase neighborhood of (\mathcal C),

\[
 Ta_0-M^+a_0\le H+\tau,
 \qquad Tb_0-M^-b_0\ge-H-\tau.                   \tag{TVA2.1}
\]

They can be chosen to converge locally uniformly to (u) and to have
absolute values at most (M=\|u\|_\infty), up to arbitrarily small harmless
errors. Indeed, use the invariant whole-velocity sup convolution for the
first inequality and the inf convolution for the second, then smooth at
fixed envelope parameter. Equivalently, JSR applies after the involution

\[
  (\mathscr Ru)(t,x,v)=u(-t,x,-v),\qquad
  T\mathscr Ru=-\mathscr R Tu,
  M^\pm\mathscr Ru=\mathscr R M^\pm u.
\]

For the second inequality apply JSR to (\mathscr Ru); for the first
apply it to (-\mathscr Ru), then undo reflection and sign. JSR's exact
Jensen estimate gives uniform one-sided errors on compact phase sets.
The invariant envelopes and subsequent mollification are defined on a
smaller time/spatial strip with the whole velocity space. Their smooth
jets are bounded uniformly over velocities for each fixed envelope and
mollifier parameter, as proved in JSR4/SNR5.

Choose a large velocity radius (R), larger than the receiving-velocity
region by a fixed margin, so that

\[
                     C M R^{-\sigma}\le\tau.    \tag{TVA2.2}
\]

Next choose the envelope and mollifier parameters so that

\[
 |a_0-u|+|b_0-u|\le\tau
\]

on the compact time/spatial patch used below and on (|v|\le2R). Local
uniform convergence is enough; no global modulus at velocity infinity
is being assumed. Subtract (2\tau) from (a_0) and add (2\tau) to
(b_0). Using one common smooth spatial/velocity cutoff, equal to one
on the larger desired phase neighborhood and with velocity support in
(|v|\le2R), patch these functions to the constants (-M-2\tau) and
(M+2\tau), respectively. Call the results (a,b). The spatial cutoff
is supported strictly inside the original spatial strip.

These are globally smooth bounded functions on \(J\times\mathbb R^{2d}\),
constant outside a compact phase set, and satisfy

\[
 a\le b-2\tau,\qquad |a|,|b|\le M+2\tau,
 \qquad |a-u|,|b-u|\le3\tau\quad\hbox{on }\mathcal C.    \tag{TVA2.3}
\]

On the good neighborhood, the spatial cutoff is one. Its velocity
patch changes only receivers whose increment has size at least (R/2),
and the extremals are Lipschitz in second differences. Hence its operator
error is at most (CMR^{-\sigma}\). The constant shifts do not change
either operator or transport derivative. Thus

\[
 Ta-M^+a\le H+2\tau,\qquad Tb-M^-b\ge-H-2\tau
                                                       \tag{TVA2.4}
\]

on that neighborhood. All derivative bounds of (a,b) may depend on
(\tau,R), the envelope and the mollifier. They do not enter the claimed
uniform source bound. In particular (Ta,Tb) and all their phase
derivatives are bounded because nonconstant phase dependence has compact
support.

## TVA3. Smooth finite-jump extremals with the exact allowed kernel range

Choose a smooth nondecreasing function (\beta:\mathbb R\to[0,1]), equal
to zero on (( -\infty,0]) and one on ([1,\infty)). For (\eta>0) set

\[
 p_\eta(r)=r\beta(r/\eta).
\]

Then (p_\eta\) is smooth and nondecreasing, is zero for (r\le0), and

\[
 0\le p_\eta(r)\le r^+,
 \qquad 0\le r^+-p_\eta(r)\le\eta.              \tag{TVA3.1}
\]

Let

\[
 L_\lambda w={2-\sigma\over2}\lambda\int\delta_jw\,\nu(dj),
 \qquad c_\sigma={2-\sigma\over2}(\Lambda-\lambda),
\]

and define

\[
 P^+w=L_\lambda w+c_\sigma\int_{|j|>\epsilon}p_\eta(\delta_jw)\,\nu(dj),
\quad
 P^-w=L_\lambda w-c_\sigma\int_{|j|>\epsilon}p_\eta(-\delta_jw)\,\nu(dj).
                                                       \tag{TVA3.2}
\]

The full stable baseline is retained down to zero jump size. Only the
nonlinear remainder has a finite jump intensity. For either fixed
smooth bounded barrier (g=a,b),

\[
 |M^+g-P^+g|+|M^-g-P^-g|
 \le C\|D_v^2g\|_\infty\epsilon^{2-\sigma}
          +C\eta\epsilon^{-\sigma}.             \tag{TVA3.3}
\]

Choose first (\epsilon>0) and then (\eta>0) so that this bound is at
most (\tau) for both barriers. Both choices may depend on their jets.
Now replace the lower barrier by \(a-4\tau(t-t_0)\), and the upper
barrier by \(b+4\tau(t-t_0)\), and denote the corrected barriers again by
\(a,b\). This correction leaves every velocity second difference unchanged,
improves the two transport residuals by \(4\tau\), and preserves their
ordering since \(t\ge t_0\). If \(\ell=t_1-t_0\), define
\(E_\tau=(2+4\ell)\tau\). The corrected global bound is \(M+E_\tau\), and
their distance from \(u\) on the desired cylinder is at most
\((3+4\ell)\tau\). They are constant in the phase variables outside a
fixed compact set; those constants now depend affinely on time.

By (TVA2.4) and the cutoff-error bound,

\[
 Ta-P^+a-H\le0,\qquad P^-b-Tb-H\le0
                                                       \tag{TVA3.4}
\]

throughout the good neighborhood.

For every (0\le\theta\le1), the operator

\[
 F_\theta[w]=\theta P^+w+(1-\theta)P^-w
\]

is EXACTLY an allowed linear integral at its current argument:

\[
 F_\theta[w](z)={2-\sigma\over2}
             \int\delta_jw(z)\,k_{z,w,\theta}(j)\,\nu(dj),
\]

where

\[
 k_{z,w,\theta}(j)=\lambda+(\Lambda-\lambda)\mathbf1_{|j|>\epsilon}
 \{\theta\beta(\delta_jw/\eta)
             +(1-\theta)\beta(-\delta_jw/\eta)\}.       \tag{TVA3.5}
\]

At most one of the two beta terms is nonzero. Consequently
(\lambda\le k\le\Lambda), and (k(j)=k(-j)). There is no additional
source error from smoothing the extremal. The derivative of the smooth
nonlinearity may have a larger ellipticity upper bound, which is harmless
for the approximation's existence; the realizing kernel itself obeys
the EXACT original bounds (TVA3.5).

## TVA4. The single equation between the barriers

Choose a smooth nonincreasing (\Theta:\mathbb R\to[0,1]), with
(\Theta=1) on (( -\infty,0]) and (\Theta=0) on ([1,\infty)), and set

\[
 \theta(z,r)=\Theta\!\left({r-a(z)\over b(z)-a(z)}\right).
                                                       \tag{TVA4.1}
\]

The denominator is at least (2\tau). Thus (\theta) has bounded smooth
jets for each fixed approximation and takes value one on the lower
barrier and zero on the upper barrier.

Write (D_a=Ta-P^+a-H) and (D_b=P^-b-Tb-H). Let a smooth
cutoff (\zeta(x,v)) vanish on a neighborhood of (X_0\times V_0) and
equal one outside the good neighborhood. Its transition is contained
where both residuals are nonpositive. Choose any smooth nonnegative
(\psi\) satisfying (\psi(r)\ge r^+), for example
(\psi(r)=(r+\sqrt{1+r^2})/2), and set

\[
 A=\zeta\psi(D_a),\qquad B=\zeta\psi(D_b).
\]

Then (A\ge D_a), (B\ge D_b) everywhere, while (A=B=0) on the
desired cylinder. Both are bounded smooth functions, with bounds allowed
to depend on the approximation. Define the source function

\[
 q(z,r)=(2\theta(z,r)-1)H+
                   \theta(z,r)A(z)-(1-\theta(z,r))B(z). \tag{TVA4.2}
\]

Solve on \(J\times\mathbb R^{2d}\)

\[
 Tw=\theta(z,w)P^+w+(1-\theta(z,w))P^-w+q(z,w),
 \qquad w(t_0,\cdot)={a(t_0,\cdot)+b(t_0,\cdot)\over2}. \tag{TVA4.3}
\]

At (w=a), its right side equals (P^+a+H+A\ge Ta). At (w=b),
it equals (P^-b-H-B\le Tb). Thus (a,b) are ordered classical
sub- and supersolutions of ONE equation, even though the original
separate approximations satisfied opposite extremal inequalities.

At a fixed base point the nonbaseline finite-jump integrand is increasing
in each second difference: (p_\eta) is increasing and
(-p_\eta(-r)) is increasing. Also

\[
 P^+w-P^-w=c_\sigma\int_{|j|>\epsilon}
              (p_\eta(\delta_jw)+p_\eta(-\delta_jw))\,\nu(dj)\ge0.
\]

Since (\theta) is nonincreasing in its value argument, changing that
argument upward makes the mixed operator and source smaller. Hence the
equation has the needed order comparison; a full existence/comparison
construction is supplied next, so no kinetic Dirichlet regularity theorem
is hidden in (TVA4.3).

## TVA5. Whole-space classical existence and comparison

Remove free transport by (y=x-tv) and
(W(t,y,v)=w(t,y+tv,v)). The stable baseline is now the translation-
invariant, time-dependent generator

\[
 \mathcal A_tW={2-\sigma\over2}\lambda
    \int\{W(y-tj,v+j)+W(y+tj,v-j)-2W(y,v)\}\,\nu(dj). \tag{TVA5.1}
\]

Its positive contraction evolution (S(t,s)) is convolution with the
law of (( -\int_s^t r\,dZ_r,Z_t-Z_s)), where (Z) is the symmetric
isotropic stable Levy process with generator (L_\lambda). Equivalently,
its Fourier multiplier is

\[
 \exp\!\left[-c_{d,\sigma,\lambda}\int_s^t
                    |\eta-r\xi|^\sigma\,dr\right].     \tag{TVA5.2}
\]

This explicit evolution commutes with EVERY (y,v) derivative, is a
contraction on each derivative norm, and is strongly continuous on
bounded uniformly continuous functions. This use of moving coordinates
avoids the false assertion that free transport is strongly continuous
on all of ordinary (BUC(\mathbb R^{2d})) in original coordinates.

The coefficient functions also depend continuously on time in these
moving coordinates in every bounded-uniform derivative norm. One detail
needs proof: \(A,B\) have velocity tails, even though the original barriers
are constant off compact phase support. Write \(a=c_a(t)+a_c\) and
\(b=c_b(t)+b_c\), where the second terms have one fixed compact phase
support. For sufficiently large \(|v|\), every receiver contributing to
\(L_\lambda a_c\), \(L_\lambda b_c\), or a finite-jump remainder must have
\(|j|\asymp|v|\), and lies in a velocity set of bounded volume. For every
fixed phase derivative their absolute values are therefore at most
\(C_k(1+|v|)^{-d-\sigma}\), uniformly in time and position. The same is
true after any fixed number of spatial/velocity derivatives, by
differentiating the compactly supported receiver functions. Consequently
\(A,B\) tend to smooth time-dependent constants with that rate; their
nonzero phase derivatives have the same decay. The \(a,b,\theta\)
coefficients themselves are constant in the phase variables outside
compact support. To check time continuity after \(x=y+tv\), first discard
large velocities using this uniform tail, then use bounded velocity and
the original smooth jets on the remainder. This proves continuity in
every \(BUC^k\) norm without requiring a first absolute jump moment.
The finite-jump shift \((-tj,j)\) is also time-continuous in operator
application to each \(BUC^k\) function: truncate large \(|j|\) in its finite
measure, then use uniform continuity for the bounded increments.

The remaining operator (N_t(W)) uses only finite-intensity increments
(|j|>\epsilon), a smooth nonlinearity (p_\eta), and bounded smooth
coefficient functions. It is Lipschitz in the sup norm on each bounded
ball. To obtain an immediate global construction, first replace each
occurrence of (W) in (N_t) by a smooth bounded nondecreasing scalar
cap equal to the identity on ([-M-E_\tau-1,M+E_\tau+1]). This capped
(N_t) is globally bounded and globally Lipschitz on (BUC). The mild
integral equation

\[
 W(t)=S(t,t_0)W(t_0)+\int_{t_0}^t S(t,s)N_s(W(s))\,ds       \tag{TVA5.3}
\]

therefore has a unique solution by Banach iteration on short intervals,
followed by continuation over \(J\). This assertion follows directly
from the sup-norm contraction and the finite Lipschitz constant; no
regularity estimate for the target class is used.

For completeness, comparison follows from the same integral equation.
If (U\le V), monotonicity of the scalar cap and of (p_\eta) shows

\[
 N_t(V)(z)-N_t(U)(z)\ge-C\,(V(z)-U(z))
                                                       \tag{TVA5.4}
\]

for one finite constant (C), uniform on \(J\). Indeed, all receiving
values contribute with the favorable sign; the two central values in
each second difference cost at most twice their difference times the
finite jump intensity and a Lipschitz constant. Changes in (\theta)
and (q) cost another finite constant times the central difference.
Thus (N_t+C\,\mathrm{Id}) is order preserving. Rewriting (TVA5.3) with
(e^{-C(t-s)}S(t,s)) and this order-preserving nonlinearity gives
comparison by monotone Picard iteration, also for smooth sub- and
supersolutions. Apply this to the transformed barriers (a,b). It gives

\[
                         a\le w\le b.              \tag{TVA5.5}
\]

The scalar cap is consequently inactive, so the solution solves the
uncapped equation (TVA4.3).

Finally all phase derivatives exist and remain bounded on \(J\). The
initial data and coefficients have bounded smooth derivatives. Differentiate
the Picard equation using the derivative-commuting evolution. At derivative
order (k), the highest derivative occurs linearly with bounded
coefficients, while the remaining terms involve only lower derivatives
already bounded at earlier induction stages. A Gronwall estimate at each
(k) gives convergence in (C_b^k), first locally in time and then on
\(J\). Increments ((-tj,j)) commute with spatial differentiation, so no
unbounded jump moment is needed for this induction. With two bounded
phase derivatives, the near-zero part of (TVA5.1) is absolutely integrable;
boundedness handles its tail. The generator and finite-jump right side
are continuous in (t,y,v), by dominated convergence. Differentiating
(TVA5.3) now gives its classical time equation. Transforming back yields
the asserted (C^1_t,C^\infty_{x,v}) regularity on compact phase sets.

## TVA6. Exact classical realization and limiting conclusion

Use (TVA3.5) with (w) from (TVA4.3) and (\theta=\theta(z,w(z))) to
define (k_\tau). This is Borel, increment even, and belongs pointwise
to ([\lambda,\Lambda]). Let (h_\tau=q(z,w(z))). On the desired
cylinder (A=B=0), hence

\[
 |h_\tau|\le H.
\]

The sandwich (TVA5.5) and (TVA2.3) give

\[
 \|w\|_\infty\le M+E_\tau,
 \qquad \sup_\mathcal C|w-u|\le(3+4\ell)\tau.
\]

Restrict the constructed functions from \(J\) to the original interval
\(I\). Choose any sequence \(\tau\downarrow0\), with the nested order of
choices described above. This proves TVA1. No common convolution was
claimed to preserve both inequalities. Instead a new single classical
equation was solved between the two separate approximations.

## TVA7. Consequences and limits of the result

Any local bounded-source Holder estimate uniform over classical kernels
at this FIXED order transfers to bounded continuous viscosity functions
in (TVA1.1), on strictly interior cylinders, with the same exponent and
the corresponding scaled constants. Apply that estimate to (w_n) on
a fixed slightly larger cylinder, use the uniform whole-velocity bound,
then pass to the uniform limit. Since the construction is local in the
time/spatial strip, all needed exterior velocities are retained.

Consequently the classical fixed-order estimate with kinetic exponent
(\beta>0) implies the ancient CONTINUOUS-VISCOSITY Liouville statement
VNL in FVO for (0<\alpha<\min(\beta,\sigma)). Here are the tail details:
on a radius-(R) backward time/spatial box, smoothly clip (u)'s values
at height (C'R^\alpha), chosen so that clipping is the identity throughout
(|v|\le2R). In the receiving region (|v|\le R) the function and all
local viscosity tests are unchanged; altered receivers satisfy
(|j|\gtrsim R). The growth bound yields an extremal error at most
(CR^{\alpha-\sigma}). The clipped function is bounded and continuous
on the whole velocity strip. TVA1 and the classical estimate thus give
the same fixed-order estimate for it. After kinetic dilation by (R),
both the solution norm and the scaled source norm are (O(R^\alpha)).
The oscillation on each fixed inner compact cylinder is therefore at
most (CR^{\alpha-\beta}\), tending to zero. Constancy for (t<0), and
then continuity of the terminal trace, prove VNL. Cylinders with top time
strictly below zero suffice; no forward extension across the terminal
cap is used.

Combined with FVO, this makes the set of orders with a classical
coefficient-uniform Holder estimate open, allowing a smaller exponent
at the central order before continuation. It does NOT prove that the
set is closed, that its exponents stay positive at a lower endpoint,
or that its constants stay bounded there. Those are separate obligations.
Thus the all-order exact target remains unresolved even if TVA is
accepted after audit.

## Focused audit checklist

The material interfaces are: (i) signs and whole-velocity scope of JSR;
(ii) the ordered barrier patch and its (R^{-\sigma}) tail payment;
(iii) the exact kernel formula (TVA3.5), not merely derivative ellipticity;
(iv) global comparison and (C_b^k) construction of the finite-remainder
equation in moving coordinates; (v) the polynomial-tail clipping used
for VNL. No additional symmetry or regularity is imposed on the target
kernels; the approximation's smooth data are an auxiliary construction.
