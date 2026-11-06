# Stopped near-extremum envelopes and a receiving-velocity deficit budget

Version SEB1, 25 October 2026. Author: `/root/compactness_rigidity`.
**Auxiliary candidate, author reconstructed; separate review requested.**
This note continues the exact target investigation in d=1. It does not prove
oscillation reduction. Unlike CR, the high-envelope statements below do NOT
assume uniform velocity-fiber flatness. They retain a negative collision term
and derive its integral along one deterministic calibrated path.

The explicit classical domain is local C1(t,x)/C2(v), with compact-continuous
derivatives and bounded measurable exterior velocity values. Write sigma=2s.
Normalize a target solution so that 0<=f<=1 almost everywhere on the full strip,
and let H be the essential source bound. Interior continuity supplies the
pointwise normalization at classical bases. Let

    U=(1/4,1) times (-3/4,3/4),  J=(-3/4,3/4).

Fix 0<r<=1/8, c in [-1/2,1/2], and 0<eta<1/8. Define

\[
 G_c(t,x)=\max_{|v-c|\le r}
       \{f(t,x,v)-4\eta |v-c|^2/r^2\},
\]

\[
 D_\eta^+(t,x)
  =b_{\sigma,\lambda}\int_J(1-f(t,x,v')-2\eta)_+\,dv',
 \qquad b_{\sigma,\lambda}
  =\frac\lambda2(11/8)^{-1-\sigma}.                  \tag{SEB1.1}
\]

The functions G_c and D_eta^+ are continuous. The latter depends on values of f
only inside the classical velocity region, not on a chosen exceptional exterior
representative. Set

\[
 B=H+C_\sigma\Lambda\eta r^{-\sigma},              \tag{SEB1.2}
\]

where C_sigma is a fixed sufficiently large constant for the displayed geometry.

## SEB2 — Coercive first-order inequality on the high-envelope region

On the open set {G_c>1-eta}, every maximizing velocity v_* obeys

\[
 |v_*-c|<r/2,\qquad f(t,x,v_*)>1-\eta.             \tag{SEB2.1}
\]

Indeed, f<=1 and G_c=f(v_*)-4eta|v_*-c|^2/r^2>1-eta
imply that the penalty is less than eta. The comparison with the center used in
CR is therefore unnecessary here. Near-global height itself localizes contact.

The upper envelope satisfies, in the viscosity sense on that region,

\[
 (G_c)_t+c(G_c)_x-r|(G_c)_x|
       \le B-D_\eta^+(t,x).                        \tag{SEB2.2}
\]

Here is a version of the coefficient-free inequality that justifies essential
norms at the touching point. Put m=1/8 and

\[
 \mathcal P_m^+f
 =\frac\Lambda2\int_{|w|<m}(\delta_w^2f)_+
                         |w|^{-1-\sigma}dw.
\]

For |v|<5/8, almost everywhere in the base variables,

\[
 Tf\le \mathcal P_m^+f
  +\Lambda(1-f)\int_{|w|\ge m}|w|^{-1-\sigma}dw+H
  -b_{\sigma,\lambda}\int_J(2f(t,x,v)-1-f(t,x,v'))_+dv'.
                                                               \tag{SEB2.3}
\]

To check the last term, put w=v'-v. Its absolute value is at most11/8, and the
mirror value f(t,x,2v-v') is at most one at almost every relevant base/receiver.
Thus

    (delta_w^2 f)_- >= (2f(t,x,v)-1-f(t,x,v'))_+.

The negative half of the symmetrized collision integral, its lower coefficient
lambda, and the lower bound |w|^(-1-sigma)>=(11/8)^(-1-sigma) give the displayed
term. The positive half for |w|>=m is bounded by Lambda(1-f) times the tail
integral. There is no subtraction of a singular unpaired linear tail.

The right side of SEB2.3 is continuous in (t,x,v) on compact comparison sets:
the small-increment term uses the integrable Hessian bound, and the last term
integrates a continuous bounded classical function over J. Hence the inequality
extends to every comparison base by continuity, after the essential source and
exterior bounds were used almost everywhere. This is a genuine pointwise
coefficient-free inequality; it does not presume continuity of the original
kernel.

If phi touches G_c from above at a high-region point, choose a maximizing v_*.
The t,x derivatives of f agree with those of phi there. For |w|<r/2, the contact
quadratic bounds (delta_w^2 f)_+ by8eta|w|^2/r^2. For r/2<=|w|<m, the height
f(v_*)>1-eta and the global upper bound give (delta_w^2 f)_+<=2eta. These give
P_m^+f<=C_sigma Lambda eta r^(-sigma). The separated positive tail is bounded
by C_sigma Lambda eta. Finally

    (2f(v_*)-1-f(v'))_+ >= (1-2eta-f(v'))_+.

Using |v_*-c|<r/2<=r in SEB2.3 proves SEB2.2.

## SEB3 — A stopped calibrated path with an actual deficit integral

Suppose G_c(t_*,x_*)>=1-delta with 0<=delta<eta. Fix T>0 such that its closed
backward cone with center velocity c and uncertainty r is compactly contained
in U. Then there is a backward Lipschitz path gamma(q),0<=q<=T, with

\[
 \gamma(0)=x_*,\qquad -c-r\le\dot\gamma(q)\le-c+r
       \quad\text{almost everywhere}.             \tag{SEB3.1}
\]

Let tau be its first exit from the high-envelope region, capped by T:

\[
 \tau=\inf\{q\in[0,T]:G_c(t_*-q,\gamma(q))\le1-\eta\}\wedge T,
                                                               \tag{SEB3.2}
\]

where an empty infimum is infinity. For every q<=tau,

\[
 G_c(t_*,x_*)\le G_c(t_*-q,\gamma(q))+Bq
                 -\int_0^qD_\eta^+(t_*-a,\gamma(a))\,da.
                                                               \tag{SEB3.3}
\]

In particular

\[
 \int_0^qD_\eta^+(t_*-a,\gamma(a))\,da\le\delta+Bq.
                                                               \tag{SEB3.4}
\]

If the path reaches G_c=1-eta before the cone horizon, then necessarily

\[
 B\tau\ge\eta-\delta.                             \tag{SEB3.5}
\]

When B=0, such an exit is impossible. Thus a near-extremum point supplies a
calibrated path that cannot lose its prescribed near-extremum height arbitrarily
quickly. The bound is quantitative on time r^sigma when delta<=eta/2 and H is
at most a structural multiple of eta r^(-sigma).

Proof of the path statement: set W=max(G_c,1-eta) and

    D_tilde = D_eta^+ times 1_{G_c>1-eta}.

The function D_tilde is nonnegative and lower semicontinuous. On the high open
set, W satisfies SEB2.2. On the low open set W is constant and the cost is zero.
At a boundary touching point, any smooth upper test for W has zero t,x gradient,
because W is everywhere at least the touching constant1-eta. Thus W is a global
viscosity subsolution of

    W_t+cW_x-r|W_x| <= B-D_tilde

on the cone neighborhood.

For a continuous nonnegative cost D, the cone comparison in CR4 gives a one-step
bound with the constant source B minus the minimum of D on that one-step cone.
On a fine equal partition, choose a preceding maximum endpoint at each step.
Polygonal interpolation gives equi-Lipschitz paths and prefix inequalities.
Uniform continuity of D turns the sums of one-step minimum costs into the
integral along a uniformly convergent subsequence of paths. This yields one
path calibrated at EVERY prefix time, now with the state cost D.

For the lower semicontinuous D_tilde, take continuous nonnegative D_j increasing
to D_tilde on the compact cone (for example infimal Lipschitz approximations).
Each D_j has a calibrated path. Extract a uniformly convergent subsequence of
these paths. For each fixed k, D_k<=D_j for all j>=k, so the prefix inequality
passes to the limiting path with D_k; then monotone convergence in k gives the
cost D_tilde. This also works simultaneously for all prefix times by first
using rational prefixes and then continuity of W and absolute continuity of the
integral. Stop at tau. Before tau, W=G_c and D_tilde=D_eta^+; the single boundary
time does not affect the integral. This proves SEB3.3. Since G_c<=1, SEB3.4
follows. At an actual high-region exit, continuity gives G_c=1-eta, and
nonnegativity of the integral yields SEB3.5.

The cone comparison used here is the enlarged-cone barrier proof in CR4 of
`compactness_rigidity_20261025.md`, frozen628bba883f666f40e5646874a589cdd99139be3c.
The present state-cost and stopping arguments are new and require their own
review.

## SEB4 — What receives a uniform charge

Let E be any Borel set of spacetime points such that, at each(t,x) in E,

\[
 |\{v'\in J:f(t,x,v')\le1-2\eta-\kappa\}|\ge m_0,
 \qquad \kappa,m_0>0.                              \tag{SEB4.1}
\]

Then D_eta^+>=b_sigma,lambda kappa m_0 on E. Along the SEB3 path, for every
q<=tau,

\[
 |\{a\in[0,q]:(t_*-a,\gamma(a))\in E\}|
 \le\frac{\delta+Bq}{b_{\sigma,\lambda}\kappa m_0}. \tag{SEB4.2}
\]

This is a deterministic occupation estimate for that ONE calibrated path. It
is not a projected occupation estimate for the original kinetic process, and
it is not uniform control of every path in the cone. Its receiving condition
is a quantified positive-measure velocity deficit, not merely fiber oscillation.

The lower-envelope version follows by applying the preceding proof to1-f. With

\[
 F_c=\min_{|v-c|\le r}\{f+4\eta|v-c|^2/r^2\},
 \quad D_\eta^-=b_{\sigma,\lambda}\int_J(f-2\eta)_+dv',
\]

a near-zero F_c has a backward calibrated path carrying the analogous budget.
At every spacetime point,

\[
 D_\eta^++D_\eta^-
 \ge b_{\sigma,\lambda}(1-4\eta)|J|.               \tag{SEB4.3}
\]

The scalar inequality behind this is(1-z-2eta)_++(z-2eta)_+>=1-4eta for0<=z<=1.
Thus a COMMON positive-duration calibrated spatial path for near-high and
near-low values would force a collision cost. The existing d1 crossing argument
only supplies a common point, which has zero duration. This distinction is
load-bearing.

## SEB5 — One good point allows switching to every velocity-center envelope

Fix a point(t,x). For c in[-1/2,1/2], the interval I_c=(c-r/4,c+r/4) lies in J
and has length r/2. Since

    1-f <= 2eta+(1-f-2eta)_+,

there is v in I_c with

    1-f(t,x,v) <= 2eta+2D_eta^+(t,x)/(b_sigma,lambda r).

The defining quadratic penalty at this v is at most eta/4. Hence

\[
 1-G_c(t,x)\le\frac94\eta
        +\frac{2D_\eta^+(t,x)}{b_{\sigma,\lambda}r}
       \quad\text{for EVERY }c\in[-1/2,1/2].       \tag{SEB5.1}
\]

Thus small D gives simultaneous one-sided near-flatness of the center envelopes,
not just existence of a high velocity somewhere. Combining SEB3.4 with Markov's
inequality selects many times with such control. One may enlarge the next
height parameter by an explicit factor and restart a calibrated path at any
chosen center at one of those times. This gives a finite tree of near-high
controlled paths with explicitly accumulating height losses. It does not yet
give a uniform weighted domination of a spacetime neighborhood by the tree.

## SEB6 — Tests that prevent an unjustified closure

1. **Fiber oscillation alone does not charge the upper contact.** Fix a smooth
nonnegative compact bump phi with maxphi=1, a point v_l in J separated from a
chosen high-contact velocity v_h, and0<kappa<1. The velocity profile

    f_rho(v)=1-kappa phi((v-v_l)/rho)

has fiber oscillation kappa for every rho>0 and equals one near v_h. At v_h the
constant stable kernel has

    -L f_rho(v_h)=kappa integral phi((v_h+w-v_l)/rho)nu(dw)=O(rho).

Also D_eta^+=O(rho) for fixedeta<kappa/2. Thus there is no positive instantaneous
lower collision charge depending only on the fiber oscillation. This is a
counterexample to that one-point inference, NOT a target counterexample: its
static extension has source magnitude of orderkappa rho^(-sigma) near v_l.
No uniformly bounded full-source claim is made.

2. **A crossing point does not charge a time integral.** SEB4.3 is pointwise,
but two calibrated paths may cross once and immediately separate. Neither
SEB3 nor continuity without a quantitative modulus bounds the duration on which
they see a common positive deficit. Replacing that zero-time crossing by a
positive-duration overlap is an unproved step.

3. **Approximate straightness is insufficient.** The calibrated path's slope
lies in[-c-r,-c+r]. Treating this as exact free transport changes the equation.
The repository's small-spatial-drift obstruction shows why a generic small
position-drift error cannot simply be absorbed uniformly over rough receiving
sets. The envelope drift has extra contact structure, but no estimate exploiting
that structure to remove the obstruction has been established here.

## Current precise next obligation

Prove that the simultaneous center switching in SEB5 creates enough shared
positive-duration overlap between the near-high and near-low families to use
SEB4.3, with constants independent of the solution's continuity scale. An
alternative is a quantitative thickening/weighted-branching inequality for
these particular contact-generated paths. A union-dimension statement, a bare
Kakeya estimate, or the mere existence of many curves is not such an inequality.
The full Holder estimate remains unresolved.
