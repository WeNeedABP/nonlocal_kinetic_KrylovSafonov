# Local kinetic viscosity Pucci regularity from uniform diffusion hitting bounds

Status: complete candidate derivation, awaiting independent audit. This is a
local second-order statement. It does not prove the all-order nonlocal target.
The proposed application is the conditional blowup argument in
`near_local_weighted_holder_blowup_20261026b.md`.

Primary source checked: Hao--Zhang, *Harnack estimates for nondivergence kinetic
equations*, arXiv:2609.15534v1, https://arxiv.org/html/2609.15534v1,
especially Theorems 2.8/2.10, Lemmas 2.12--2.14, and the proofs of Lemma 4.4 and
Theorem 4.5. Their stated PDE theorems concern strong solutions. We do **not**
quote them as viscosity theorems. The extension below is an additional
argument. All uses of the probabilistic estimates have zero velocity drift.

## VP1. Orientation and statement

Write

\[
 T=\partial_t+v\cdot\nabla_x,\qquad
 \mathcal P^-(H)=\inf_{\lambda I\le A\le\Lambda I} A:H,
 \quad \mathcal P^+(H)=\sup_{\lambda I\le A\le\Lambda I} A:H.
\]

A continuous function is a lower Pucci supersolution if

\[
                 T w+\mathcal P^-(D_v^2w)\le0                 \tag{VP1.1}
\]

at every smooth lower contact. This is the backward-parabolic orientation
used by the diffusion source. The kinetic Pucci class consists of functions
satisfying (VP1.1) and

\[
                 T w+\mathcal P^+(D_v^2w)\ge0                 \tag{VP1.2}
\]

at smooth upper contacts. For this class both `w-m` and `M-w` are lower
supersolutions whenever they are nonnegative.

The claims established below are:

1. The source's double-ball and critical-density estimates extend to
   nonnegative continuous supersolutions of (VP1.1).
2. Their geometric level-set argument then gives a structural weak Harnack
   inequality for these supersolutions.
3. The Pucci class has structural oscillation decay and an exponent
   `alpha_0>0`. This includes forward cylinders anchored at their earliest
   time, as made explicit in VP6.
4. A continuous member of this class on a future halfspace, with kinetic
   growth `O(R^alpha)`, is constant if `alpha<alpha_0`. Equivalently, a
   forward-parabolic Pucci-class function on an ancient halfspace is constant
   under that growth condition.

All constants depend only on `(d,lambda,Lambda)`. We can decrease `alpha_0`
to be less than one.

## VP2. A left-invariant inf convolution

Use the group law

\[
 (a,b,c)\circ(t,x,v)=(a+t,b+x+t c,c+v).
\]

For fixed `zeta`, both `T` and `D_v` commute with pullback by
`z -> zeta circle z`. In particular this is a LEFT translation; using the
opposite quotient below would not establish the assertion.

Let `Omega_0` be a relatively compact open neighborhood of a compact working
set in the domain of a bounded continuous nonnegative `w`. Set

\[
 w_\epsilon(z)=\min_{y\in\overline{\Omega_0}}
       \left(w(y)+\frac{|y\circ z^{-1}|_{\rm Euc}^2}{2\epsilon}\right).
                                                               \tag{VP2.1}
\]

Here

\[
 y\circ z^{-1}=(y_t-t,\ y_x-x-t(y_v-v),\ y_v-v).                 \tag{VP2.2}
\]

On a fixed smaller compact set, the zero-shift competitor shows that every
minimizing shift has size at most `sqrt(2 epsilon osc(w))`. Thus for small
epsilon its endpoint lies in `Omega_0`; `w_epsilon -> w` uniformly on this
compact set. Also `0<=w_epsilon<=w` there.

To check the viscosity property, take a lower test at `z_0` and a minimizing
shift `zeta_0=y_0 circle z_0^{-1}`. On a neighborhood of `z_0`,

\[
 w_\epsilon(z)\le w(\zeta_0\circ z)+|\zeta_0|^2/(2\epsilon),
\]

with equality at `z_0`. The same test is consequently a lower test of this
fixed translated function. Left invariance gives (VP1.1) for `w_epsilon`.

For fixed `y`, the squared norm in (VP2.2) is a polynomial in `z`. Its
Euclidean Hessian is bounded above uniformly when `y,z` range over the
chosen compact sets. The infimum in (VP2.1) therefore is locally
semiconcave, with an upper Hessian bound `C_epsilon I`. In particular it is
locally Lipschitz, has a second-order Alexandrov expansion a.e., and its
distributional Hessian is a matrix-valued measure whose singular part is
negative semidefinite. These are the standard local semiconcavity facts;
the argument needs full Euclidean semiconcavity, not merely velocity
semiconcavity.

At an Alexandrov point, subtracting `eta |z-z_0|^2` from the quadratic
expansion gives a lower test on a sufficiently small neighborhood.
Letting `eta` decrease to zero proves (VP1.1) a.e. with the Alexandrov
derivatives.

## VP3. Smooth approximation with a vanishing positive error

Fix epsilon and mollify `w_epsilon` by an ordinary nonnegative Euclidean
mollifier of radius delta; write the result `u_delta`. Work on a compact
set with a fixed extra margin. Then

\[
 u_\delta\ge0,\qquad u_\delta\longrightarrow w_\epsilon
          \quad\hbox{locally uniformly},\qquad
 D_v^2u_\delta\le C_\epsilon I.                              \tag{VP3.1}
\]

At a.e. point the mollified first derivatives converge to those of the
locally Lipschitz function. The mollified Hessians converge to its
Alexandrov Hessian: apply differentiation of Radon measures to the
distributional Hessian, whose absolutely continuous part is the
Alexandrov Hessian and whose singular part has density zero a.e. Thus

\[
 r_\delta:=\bigl(Tu_\delta+\mathcal P^-(D_v^2u_\delta)\bigr)_+
                   \longrightarrow0\quad\hbox{a.e.}           \tag{VP3.2}
\]

The positive part is bounded uniformly in delta on each fixed compact set:
the first derivatives are bounded by the local Lipschitz constant, while
the positive eigenvalues of `D_v^2u_delta` are bounded by `C_epsilon`.
Negative eigenvalues can only decrease `P^-`. Consequently

\[
             \|r_\delta\|_{L^p}\longrightarrow0
                          \quad (1\le p<\infty).              \tag{VP3.3}
\]

This is a one-sided assertion. No convergence of the full Hessian in
`L^p`, and no direct nonlinearity/mollification interchange, is claimed.

For completeness, smooth coefficients suffice. For a symmetric matrix H
and `tau>0`, put

\[
 A_\tau(H)=\lambda I+\frac{\Lambda-\lambda}{2}
                 [I-H(H^2+\tau^2 I)^{-1/2}].                 \tag{VP3.4}
\]

This is a smooth matrix function, with spectrum in `[lambda,Lambda]`, and

\[
 0\le A_\tau(H):H-\mathcal P^-(H)
                    \le d(\Lambda-\lambda)\tau/2.            \tag{VP3.5}
\]

The last estimate follows eigenvalue by eigenvalue from
`|h|(1-|h|/sqrt(h^2+tau^2))<=tau`. Use
`A(z)=A_tau(D_v^2u_delta(z))`, and extend it smoothly outside the compact
working region by a convex interpolation with `lambda I`. The resulting
globally smooth uniformly elliptic coefficient admits the usual
nonexplosive kinetic diffusion. This avoids any existence or uniqueness
claim for a Borel feedback minimizer.

## VP4. Transferring the hitting inequalities

Let `E` be compact inside a bounded open `O`, with start `z_0` in O. First
suppose the closure of O has a neighborhood where w is defined. For the
diffusion with coefficient from VP3, ordinary stopped Ito applied to the
smooth nonnegative `u_delta` gives

\[
 u_\delta(z_0)\ge
 \mathbb P_A(T_E<\tau_O)\inf_E u_\delta
 -\mathbb E_A\int_0^{T_E\wedge\tau_O}
       [r_\delta+C\tau](Z_s)\,ds.                            \tag{VP4.1}
\]

The time component increases at unit speed, so the stopping time is bounded
by the finite time span of O. The source's uniform Krylov estimate bounds
the error by `C_O (||r_delta||_Lp+tau)` for some fixed sufficiently large
finite p. The constant is independent of the selected smooth A. Ordinary
localization applies if derivatives outside O are unbounded.

For any of the source's admissible linked triples `(K,B,O)`, its hitting
lower bounds are uniform over all progressively measurable uniformly
elliptic A. Therefore the probability on the right of (VP4.1) has the same
positive lower bound for every approximation. Let delta tend to zero,
then tau to zero, and then epsilon to zero. This proves the double-ball
inequality and the near-full-set critical-density inequality for w.

For a measurable near-full E, use a compact subset with arbitrarily small
measure loss; one can reduce the critical-density threshold by a factor
of two at the outset. For an open O without a compact closure in the
domain, use compact interior exhaustion exactly as for ordinary stopped
Ito. Equivalently, enlarge the bounded geometric O by a fixed margin
within the domain in applications. No boundary value or boundary barrier
for w is being imposed.

What has been proved is transfer of **uniform hitting lower bounds**, not
a supermartingale representation of w for a limiting selected diffusion.
No common approximation of the coefficients or passage to a diffusion
limit is needed.

## VP5. Weak Harnack and two-sided oscillation

The proof of Hao--Zhang Lemma 4.4 uses invariance, double-ball,
critical-density, and their geometric ink-spots theorem. Each is available
for (VP1.1). Its four steps contain no further differential or stochastic
identity for w. Their Theorem 4.5 then sums the level-set decay and uses
positive scalar normalization. Hence, with their structural cylinders,

\[
 \left(\fint_{Q_+}w^{p_0}\right)^{1/p_0}
                        \le C_0\inf_{Q_-}w                 \tag{VP5.1}
\]

holds for continuous nonnegative lower Pucci supersolutions on the stated
larger cylinder. This paragraph invokes the source's geometric proof,
rather than its strong-solution theorem as a black box.

Let u be in the Pucci class on this larger cylinder, with infimum m,
supremum M and oscillation D. On Q_+, at least one of `u-m` and `M-u`
is at least D/2 on a set of measure at least `|Q_+|/2`. Applying (VP5.1)
to that supersolution gives

\[
                \operatorname{osc}_{Q_-}u\le(1-c)D,
 \qquad c=\frac{2^{-1-1/p_0}}{C_0}>0.                        \tag{VP5.2}
\]

An arbitrarily small enlargement handles open-set extrema. Structural
translation and dilation put an inner kinetic cylinder inside Q_- and
the entire required larger set inside a fixed outer kinetic cylinder.
Iteration yields an interior oscillation exponent alpha_0>0. This uses
weak Harnack on both Pucci sides; the source's strong Harnack theorem for
one fixed linear operator is not needed.

## VP6. One-sided time geometry and ancient Liouville

A symmetric-cylinder estimate alone does not immediately give the
halfspace Liouville statement needed by the nonlocal blowup. Here is the
required modification of the preceding geometric proof.

Fix the integer m chosen in the level-set proof. Replace the source
cylinder `Q_-=[-10,-9] x B_1 x B_1` by

\[
 Q_-^S=[-S-1,-S]\times B_1\times B_1,\qquad S\ge m+10.        \tag{VP6.1}
\]

Keep `Q_+=[-1,0] x B_1 x B_1`. The final link in Lemma 4.4 Step 2
still exists uniformly: the last expanded target has bounded diameter,
a fixed interior radius, and a positive time gap from `Q_-^S`.
The constants now depend on S, hence only on the structural parameters.
All other steps of its level-set proof are unchanged.

Inspect the times of every process **starting set** in that proof.

* The initial critical-density sources `G_{z,r}(K_0)`, with
  `z in Q_+` and `r<1`, have times at least -2.
* The backward stacks have times at least `-(m+2)`.
* The dyadic sources up to the final scale `r 2^{j_r}<2` have times
  `t_z+r^2-2(r2^j)^2>-9`.
* The last link starts in `Q_-^S`, whose earliest time is `-S-1`.

Thus no process used in the proof starts before `-S-1`, and every process
then runs only toward increasing time. The bounded open geometric
neighborhoods can be intersected with `{t>-S-1-eta}` for any eta>0
without altering any of these hitting or exit probabilities. The tube
events used to obtain the hitting lower bounds also stay at times no
earlier than their starts. Their constants therefore do not deteriorate
as eta decreases. Only the approximation margin in VP2--VP4 shrinks;
those approximation parameters are sent to zero before use of an
estimate, so no constant depends on that margin.

It follows that (VP5.1) and (VP5.2) hold when w is defined and nonnegative
only on the relevant bounded **forward** region starting at `-S-1`,
with an arbitrarily small open margin below that time. Translate by
`S+1`. The contracted set now contains

\[
 E_1=\{0\le t\le1,\ |x|\le1,\ |v|\le1\},
\]

and the required forward region is contained in `E_A` for a fixed
structural A>1, where

\[
 E_R=\{0\le t\le R^2,\ |x|\le R^3,\ |v|\le R\}.
\]

For the oscillation normalization, first take the extrema on `E_A` with
the small earlier-time margin adjoined; this ensures nonnegativity on
every domain used in the approximation. After applying the uniform
estimate, shrink that margin to zero. Local continuity on the compact
closure makes the extrema converge to those on `E_A`. Consequently every
Pucci-class u defined on a neighborhood of `E_A` satisfies

\[
          \operatorname{osc}_{E_1}u
                   \le(1-c)\operatorname{osc}_{E_A}u.         \tag{VP6.2}
\]

The same statement holds after left translation and dilation; the
arbitrarily small earlier-time margin is not part of the structural
size A. Iterating at a fixed earliest time gives

\[
 \operatorname{osc}_{E_r}u
       \le C(r/R)^{\alpha_0}\operatorname{osc}_{E_R}u,
 \quad 0<r\le R,\qquad
 \alpha_0=-\log(1-c)/\log A.                                 \tag{VP6.3}
\]

Suppose now u is a Pucci-class function on `{t>t_*}` and for every fixed
kinetic base point its growth on expanding forward cylinders is bounded
by `C(1+R)^alpha`, with alpha<alpha_0. Fix an earliest time strictly above
t_* and a compact forward cylinder from that time. Let R tend to infinity
in (VP6.3); its oscillation is zero. Enlarging the fixed cylinder and
lowering its earliest time proves u is constant on the halfspace.

For the forward-parabolic convention

\[
 \mathcal P^-(D_v^2f)\le Tf\le\mathcal P^+(D_v^2f),
\]

the transform `u(t,x,v)=f(-t,-x,v)` has (VP1.1)--(VP1.2).
It sends an ancient halfspace to a future halfspace and preserves kinetic
growth, with structural constants. Continuity extends the constant to a
finite cap when the function is defined there. This supplies exactly the
continuous-viscosity Liouville premise of the weighted nonlocal blowup,
subject to audit of both notes.

## Scope and remaining work

This proof relies on the cited source's uniform diffusion Krylov/hitting
estimates and geometric ink-spots theorem. It does not independently
reprove that paper. The additional steps here are the left-invariant
semiconcave approximation, one-sided source-error transfer, Pucci
oscillation argument, and explicit one-sided-time adaptation. The
nonlocal near-local conclusion additionally requires verification of the
weighted compactness and nonlocal-to-local stability proof in the
companion note. Neither note addresses orders bounded away from two.
