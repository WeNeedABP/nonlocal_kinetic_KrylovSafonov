# Sharp-anchor clipping and a first-jump occupation comparison

Date: 2026-10-27. Author: `/root`.
Status: complete auxiliary derivation, author checked; separate review requested.
The exact all-order target remains unresolved.

The two sharp anchors of ZEP improve the usual polynomial-growth clipping
error by a factor alpha. After TVA this gives genuinely nonnegative bounded
classical test functions with source O(alpha). Stopping at the FIRST jump
of one independent annular channel then gives a linear O(alpha) bound for
receiving-fibre occupation on an actual residual process. No likelihood
moment or posterior square-root estimate is used in that step.

Related saved arguments include PMB in
`all_mark_poisson_birth_color_budget_20261026b.md`, the common-reset
information note, and ESO. Those concern related all-mark or posterior
budgets. The source-index check and the complete common-reset note did
not supply the exact single-event residual-law formula below. No broad
priority claim is intended.

## SAC1. Exact assumptions and the sharper tail

Write sigma=2s, p=1+sigma. Fix
\(0<\alpha\le\alpha_0<\min(1,\sigma)\).
Suppose u is an ancient continuous homogeneous viscosity Pucci sandwich,
with ZEP's sharp global kinetic modulus, and anchors

\[
 u(0,0,0)=0,\qquad u(z_*)=1,\qquad
 \rho(z_*,0)=1,\qquad (z_*)_t\le0.
\]

The symmetric smooth gauge is the one in ZEP/WCE. In particular, at every
receiving point z,

\[
             1-\rho(z,z_*)^\alpha\le u(z)\le\rho(z,0)^\alpha.
 \tag{SAC1.1}
\]

Let \(R\ge4\), and use the time/spatial box
\([-R^\sigma,0]\times B_{R^p}\), with receiving equation velocities
\(|v|\le R\). A structural constant C0 can be chosen so that, throughout
this base box and for every receiving velocity a,

\[
 \max\{\rho((t,x,a),0),\rho((t,x,a),z_*)\}
                         \le C_0(R+|a|).
 \tag{SAC1.2}
\]

For example the mixed gauge term is controlled by
\((R^p+R^\sigma|a|)^{1/p}\le C(R+|a|)\); the other terms are simpler.
The bounded anchor coordinates are absorbed into C0.

Put \(B_R=(4C_0R)^\alpha\), and clip by the common scalar map

\[
 u_R=\max\{1-B_R,\min(B_R,u)\}.
 \tag{SAC1.3}
\]

This is the identity on a neighborhood of the box with \(|v|\le2R\).
For its error e_R=u_R-u, (SAC1.1)--(SAC1.2) give

\[
 |e_R(t,x,a)|
 \le\big[(C_0(R+|a|))^\alpha-(4C_0R)^\alpha\big]_+.
 \tag{SAC1.4}
\]

Thus altered receivers have \(|a|>3R\). At a base \(|v|\le R\),
they require \(|j|>2R\). The elementary logarithmic power bound

\[
 (r^\alpha-1)_+\le
       \alpha r^{\alpha_0}(\log r)_+,\qquad r>0,
\]

and the integrability of
\(s^{\alpha_0-1-\sigma}(1+\log s)\) at infinity imply

\[
 \sup_{(t,x),\ |v|\le R}
 \int |e_R(t,x,v+j)|\,|j|^{-d-\sigma}\,dj
                         \le C\alpha R^{\alpha-\sigma}.
 \tag{SAC1.5}
\]

The same estimate holds with v-j. The constant is uniform for
\(\alpha\le\alpha_0<\sigma\). This is stronger than estimating the
clipped tail by the entire growth size \(R^{\alpha-\sigma}\): only
the excess above the anchor-compatible clipping level is removed.

Because the clipping is locally inactive, the local test and transport
derivative are unchanged. The extremals are Lipschitz in their exterior
second differences. Hence u_R satisfies the two-sided viscosity sandwich
on the stated equation box, for t<0, with source bound

\[
                         H_R=C\alpha R^{\alpha-\sigma}.
 \tag{SAC1.6}
\]

No equation at positive times is asserted. The clipping is bounded and
continuous on the full receiving-velocity strip and preserves the sharp
modulus because the same nondecreasing 1-Lipschitz map is used everywhere.

## SAC2. Exact bounded range and retained anchor gap

Set

\[
 a_R=2B_R-1\ge1,\qquad
 f_R={u_R-(1-B_R)\over a_R}.
\]

Then 0<=f_R<=1 globally on that strip, its source is bounded by H_R/a_R,
and the two unchanged anchors have values

\[
 f_R(0)={B_R-1\over2B_R-1}=:\delta_R,\qquad
 f_R(z_*)=1-\delta_R.
 \tag{SAC2.1}
\]

For \(\alpha\log(4C_0R)\le1/4\),

\[
             0\le\delta_R\le C\alpha\log(4C_0R).
 \tag{SAC2.2}
\]

The normalized global modulus constant is at most 1/a_R<=1. TVA/TRC
approximates f_R on every prescribed compact strictly inside the equation
region with exact source bound H_R/a_R and whole-space range
[-epsilon_n,1+epsilon_n], epsilon_n->0. A final affine normalization
\((w_n+\epsilon_n)/(1+2\epsilon_n)\) puts each approximant exactly in
[0,1], keeps its ellipticity and increment evenness, and only decreases
its source bound. There is no sharp-seminorm claim for those classical
approximants. If an anchor is at t=0, first use negative-time points
approaching it; continuity supplies their values. TVA is not applied
across an unprovided future time interval.

## SAC3. One independent testing channel

The following statement concerns an actual bounded smooth classical f,
0<=f<=1, solving the target equation with |h|<=H on a compact stopping
region. All possible exit values, including velocity overshoots, are
in the nonnegative receiving strip. Stop spatially on a compact
subdomain, so exit boundary values are defined.

For a completely explicit process interface, suppose its even kernel
has a constant stable baseline and only a finite-intensity adaptive
remainder. Every TVA realizing kernel has exactly this property: below
its selected epsilon it is the constant lower kernel. Interlacing the
additive stable process and finite upper-rate proposals constructs the
actual process directly. No limiting rough martingale problem is needed.

Choose an even, state-independent finite measure J(w)dw with

\[
 0\le J(w)\le {\lambda\over2}|w|^{-d-\sigma},\qquad
                 q=\int J(w)\,dw\in(0,\infty).
 \tag{SAC3.1}
\]

Split J off as an independent Poisson channel. The residual density
K-J remains increment even and between the full stable bounds lambda/2
and Lambda. Its state-independent Levy baseline is the original stable baseline
minus J; this remains a positive Levy measure. Together with the finite
adaptive remainder it defines an actual process. For the annular J used
below, the baseline also remains exactly stable at sufficiently small
increments.

Use backward physical time: from z0=(t0,x0,v0), the residual path has
time t0-s, spatial drift dX_s=-V_s ds, and the indicated velocity jumps.
Let eta be its exit time from the chosen compact receiving region,
and T a deterministic stopping horizon within the time strip. The first
testing-channel time S is independent exponential with rate q. Before S
the full process and residual process agree.

Ito/Dynkin applied to the full smooth solution up to
\(S\wedge\eta\wedge T\) gives

\[
 E f(Z_{S\wedge\eta\wedge T})
 =f(z_0)-E\int_0^{S\wedge\eta\wedge T}h(Z_r)\,dr
                         \le f(z_0)+HT.
 \tag{SAC3.2}
\]

The sign follows from the backward generator -T+L and the original
equation Tf=Lf+h. Bounded f and the fixed compact stopped jets justify
the martingale identity; every jump exit retains its actual f value.

Drop the nonnegative terminal contributions on paths where the first
testing jump does not occur before eta and T. Conditional on the entire
residual path, integrate the independent exponential time and its mark.
One obtains the exact useful inequality

\[
 E_{\rm res}\int_0^{T\wedge\eta} e^{-qs}
     \int J(w)f(t_0-s,X_s,V_s+w)\,dw\,ds
                         \le f(z_0)+HT.
 \tag{SAC3.3}
\]

The factor q from the time density cancels the 1/q in the mark law.
Simultaneous residual and testing jumps have probability zero. A testing
jump may exit the velocity region; its actual nonnegative receiving
value is still counted, so there is no missing overshoot term.

This is a FIRST-jump killed-resolvent identity. Replacing it by a sum
over every testing jump would introduce a different counting problem
and is not justified by (SAC3.3).

## SAC4. A common receiving annulus and an overlap upper bound

Assume pre-exit velocities obey |V_s|<=Vmax, with Vmax>=1. Choose
J to be a sufficiently small positive constant j0 on one symmetric
increment annulus, zero elsewhere, satisfying (SAC3.1), so that

\[
 J(a-v)=j_0\quad\hbox{whenever }|v|\le V_{\max},\quad a\in A,
\]

where A is one fixed absolute-velocity annulus outside
\(B_{2V_{\max}+1}\). For example an increment annulus with inner
radius 1/2 and outer radius 4(Vmax+1) contains all the required
differences for \(2V_{\max}+1<|a|<2V_{\max}+2\);
take \(j_0\le\lambda/[2(4(V_{\max}+1))^{d+\sigma}]\).

Write the receiving-fibre mean

\[
                  m(t,x)=|A|^{-1}\int_A f(t,x,a)\,da\in[0,1].
\]

Formula (SAC3.3) then yields

\[
 E_{\rm res}\int_0^{T\wedge\eta}e^{-qs}m(t_0-s,X_s)\,ds
                       \le {f(z_0)+HT\over j_0|A|}.
 \tag{SAC4.1}
\]

Apply the same construction to 1-f at a second starting point z1.
The kernel and residual dynamics are exactly the same; its source is
-h. Let nu_i be the discounted projected occupation measure on PHYSICAL
(t,x), so that its definition uses (t_i-s,X_s), not just elapsed s.
Then

\[
 \int m\,d\nu_0\le {f(z_0)+HT\over j_0|A|},\qquad
 \int(1-m)\,d\nu_1\le {1-f(z_1)+HT\over j_0|A|}.
\]

For the measure-theoretic common part, use a common dominating measure
and the pointwise minimum of the two densities. Since 0<=m<=1,

\[
  (\nu_0\wedge\nu_1)(\mathbb R^{1+d})
       \le {f(z_0)+1-f(z_1)+2HT\over j_0|A|}.
 \tag{SAC4.2}
\]

The same statement holds for initial probability distributions by
averaging their initial f or 1-f values. In particular sharp endpoint
fibre purity can be used to average initial velocities. No spatial
density, adjoint L1 estimate, or terminal Lebesgue minorization has been
assumed.

For SAC2 profiles on a fixed large box, the right side of (SAC4.2) is
O(alpha), with constants depending on that box and the testing channel.
The residual process retains the full all-scale lower bound lambda/2.
An actual uniform positive lower bound for this projected overlap would
therefore contradict a zero-exponent failure sequence.

## SAC5. What remains open

The inequality is an UPPER bound on overlap. It does not prove the
positive lower bound needed for the target. The laws in (SAC4.2) are
actual residual-kernel laws, killed on the prescribed compact region
and compared at the same physical time coordinate. Their initial
positions may differ and their initial times may differ. The discount
is harmless on a fixed horizon but cannot be silently removed on an
unbounded horizon.

The gain over a generic energy or all-mark likelihood estimate is the
linear near-extremal deficit and the explicit residual-law interface.
It leaves the geometric mixing/overlap obligation intact. Fixed-terminal
concentration, generic weak path approximation, and arbitrary-prior
examples settle neither direction of that remaining obligation.
