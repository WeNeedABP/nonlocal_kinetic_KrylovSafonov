# Hitting audit and a deterministic projected-source reduction

CANDIDATE_VERSION: `projected_hitting.md`, PH1–PH2, originally read at Git blob hash `1dae80a3cd94f2fb1e51b6a2ed8a08e88940a253`, with the repaired process-characteristic assumptions reread at hash `74d190becf40462d9a469b9a74a21972569cb871`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent written review by `/root/finite_time_audit`, assigned by `/root`, of the argument authored by `/root/nonlocal_bridge`. The reviewer read the entire file and reconstructed PH1–PH2 below. The process-characteristic repair was made by `/root` after the reviewer identified the omission. The deterministic reduction DR1 below is a new derivation by the reviewer and has received self-review only; it is not represented as independently audited. No computation or formal proof assistant was used.

The original file was read at 2026-10-23T12:59:53Z; the repair was inspected at 2026-10-23T13:03:54Z. The exact target remains the target read previously in `checkpoint.md`, Git blob `e8579ff43849f6f1b0240c342d22cd8875721d6d`; the governing procedure was read in full at `64805277286a091ae28f0cbea6b485e5fb8ce8d3`.

## Scope and audit verdict

SCOPE_CHECKED_AND_NOT_CHECKED: Checked PH1 for arbitrary Borel target sets, including measurability, debut stopping, predictable compensation, non-attainment of the debut, and horizon/domain-exit ties. Checked PH2's stopped confinement estimate under the repaired zero-drift, zero-continuous-covariance pure-jump semimartingale assumptions. PH3 was read for context but is not assigned an audit verdict here. The projected-occupation hypothesis PO is not proved. Neither process existence for rough coefficients nor a stochastic representation for the target classical solution is proved.

VERDICT: **NO_GAP_FOUND for the conditional PH1–PH2 implication at the repaired hash.**

ISSUES: The original introductory assumptions did not explicitly exclude an additional compensated velocity drift. Specifying a jump compensator and a symmetric truncation convention alone does not fix that characteristic; stable noise plus an arbitrarily large deterministic drift defeats the parameter-only PH2 confinement bound. The repaired text explicitly assumes a pure-jump semimartingale, zero continuous covariance, and zero compensated velocity drift. This is the hypothesis used below. The issue does not affect PH1 if confinement is supplied separately.

## PH1: arbitrary Borel sets and the compensation calculation

Let `U=B_R`, `W=B_L`, `D=W x U`, and let

\[
A=\{(t,x):|G_{t,x}|\ge |U|/2\},\qquad
B=([0,T]\times W)\setminus A.
\]

For Borel `G`, the function `(t,x) -> integral_U 1_G(t,x,v) dv` is Borel measurable, so both sets are Borel. On `B`, the complementary velocity fiber has measure greater than `|U|/2`. Integrating yields

\[
|B|\le 2|([0,T]\times W\times U)\setminus G|/|U|.
\]

The process `(t,X_t,V_t)` is progressive, and the inverse image of the deterministic Borel set `G` is a progressive set. Its debut `tau_G` is a stopping time under the complete right-continuous filtration by the debut theorem. This theorem concerns the infimum; it does not require that the process be in `G` at the debut. In this use it is a standard measurable-stopping result, not a regularity or process-existence theorem.

Set `theta=T wedge tau_D wedge tau_G`. The multiplier `1_{0<t<=theta}` is predictable: as a time process it is left-continuous and adapted away from the harmless initial endpoint. Since `X` is continuous and `V_-` is predictable, the jump integrand

\[
1_{\{0<t\le\theta\}}
1_G(t,X_t,V_{t-}+w)
\]

is predictable jointly with the mark `w`. Thus compensation applies, first with `1/n<=|w|<=n` to make each jump count finite, then by monotone convergence.

There is at most one counted landing: a landing before the debut would contradict its definition, and the stopped interval includes at most the landing at the debut itself. If the debut is not attained, there is no counted landing at that time. This only reduces the count. It does not create a later counted landing, because the multiplier already vanishes after the debut.

The count is bounded by `1_{tau_G<min(T,tau_D)}`. For the two possible ties:

- A nonzero jump cannot occur at the deterministic time `T`: compensation on any annulus gives expected jump count zero at that time, and the countable union of annuli covers all nonzero jumps.
- A counted landing cannot be a domain exit, since its post-jump velocity belongs to `U` and its continuous spatial coordinate belongs to `W`. The first exit from the open domain is attained whenever it is finite: right continuity and a sequence of times outside the domain approaching the infimum put the state in the closed complement at the exit. Thus a post-jump state in `G subset D` cannot be an exit state.

Consequently, writing `P_G=P(tau_G<min(T,tau_D))`, compensation gives

\[
\mathbb E\int_0^\theta\int
1_G(t,X_t,V_{t-}+w)
k_t(w)|w|^{-d-\sigma}\,dw\,dt\le P_G.
\]

No upper integrability of the unrestricted landing intensity is assumed. The truncated counts increase to a count at most one, and their compensators increase with the same expectation. This justifies the conclusion even if a fiber accumulates at the pre-jump velocity.

For Lebesgue-almost every pre-stop time, `V_{t-}=V_t in U`. On `(t,X_t) in A`, the intensity is at least

\[
\lambda(2R)^{-d-\sigma}|U|/2
=\lambda 2^{-d-\sigma-1}|B_1|R^{-\sigma}=q.
\]

Boundary pre-limits would also obey the same distance upper bound. On the event `tau_D>T` and `tau_G>=T`, the stopped time equals `T`. Therefore

\[
\mathbb E\theta\ge T(1-\epsilon_D-P_G),
\]

and subtracting the projected bad-set occupation gives

\[
\mathbb E\int_0^\theta1_A(t,X_t)\,dt
\ge T(1-\epsilon_D-P_G)-\omega(|B|).
\]

Combining the last two displays with compensation yields

\[
(1+qT)P_G\ge qT(1-\epsilon_D)-q\omega(|B|),
\]

which is PH1.2 with the claimed constant. If a non-attained debut is strictly before horizon and exit, actual target times occur before those bounds by the defining infimum property; hence the debut event is a legitimate hitting event with this convention.

## PH2: stopped confinement

Under the repaired characteristics, split velocity jumps at size `R/4`. The expected number of larger jumps up to the stop or horizon is bounded by `C_{d,sigma} Lambda T R^{-sigma}`. The compensated smaller-jump vector martingale satisfies

\[
\mathbb E|M_T|^2
\le C_{d,\sigma}\Lambda T R^{2-\sigma}.
\]

Symmetry makes the finite-annulus compensation drift zero when changing truncation radius. The explicitly assumed zero velocity drift excludes any other continuous finite-variation term. On the event of no larger jump, velocity displacement is exactly this martingale. Doob's inequality for its squared Euclidean norm therefore gives

\[
\mathbb P(\sup_{t\le T}|V_t-V_0|\ge R/2)
\le C_{d,\sigma}\Lambda T R^{-\sigma}.
\]

All compensator integrations use the stopped predictable indicator, so the same proof includes the possible exit jump and needs the kernel bounds only before stopping.

If `|V_0|<=R/2`, absence of this displacement event keeps `V` in `B_R`. With `|X_0|<=L/2` and `TR<=L/2`, the literal integral transport also keeps `X` in `B_L`. Hence exit is contained in the same exceptional event. The stated choices `L=R^{1+sigma}`, `T=theta R^sigma`, `theta<=1/2`, and `C_{d,sigma}Lambda theta<=1/4` give the claimed confinement error. This checks all constants' structural dependence.

## DR1: a deterministic projected-source barrier implies measure-to-point

**Status: CONDITIONAL derivation, written and self-checked by this audit's author.** Its projected-source barrier hypothesis is unresolved for the full kernel class. The argument uses only pointwise comparison and the target kernel bounds; it needs no rough martingale-problem construction or stochastic representation.

Let

\[
\mathcal A=\partial_t+v\cdot\nabla_x-\mathcal L_K,
\qquad C=(0,T]\times W\times U,
\]

where `W=B_L`, `U=B_R`, and the cylinder closure at equation points lies inside the target's admissible region. Translate the initial time if needed. The kernel is the actual measurable increment-even kernel; its two-sided bounds hold at every base point of `C`. Functions are defined at all velocities needed by the collision operator.

Assume the following deterministic projected-source property for this cylinder and kernel:

> **PSB.** For every continuous projected source `b:[0,T] x closure(W) -> [0,1]`, there is a nonnegative bounded function `R_b(t,x,v)`, with sufficient classical regularity at equation points for comparison, such that
> \[
> \mathcal A R_b\ge b(t,x)\quad\text{in }C,
> \qquad \|R_b\|_\infty\le\Omega(|\operatorname{supp}b|).
> \]
> Here `Omega` is a nondecreasing modulus tending to zero at zero; support measure is in time and position, and `R_b>=0` includes initial, spatial boundary and exterior velocities. A uniform conclusion requires this property uniformly in the allowed kernels.

It is enough to have the bound for a nonnegative classical solution of the projected-source problem with zero initial/spatial/exterior data, provided that solution's existence is also supplied. An a priori bound for hypothetical solutions alone does not imply PSB and is not sufficient for the construction below. Conversely, PSB is stated only for continuous sources; it does not make a problematic pointwise classical-barrier assertion for arbitrary dense null Borel sources.

Let `epsilon>=0`, and let `f` be a bounded classical supersolution, continuous on the closed cylinder for velocities in `closure(U)` and with the specified traces at exterior velocities, satisfying

\[
\mathcal Af\ge-\epsilon\quad\text{in }C,
\qquad f\ge0
\]

at all cylinder points, initial/spatial traces, and exterior velocities. Write

\[
G=\{(t,x,v)\in[0,T]\times W\times U:f(t,x,v)\ge1\},
\quad m_*=|([0,T]\times W\times U)\setminus G|.
\]

Fix inner spatial and velocity balls whose closures lie in `W,U`, and let `Psi(x,v)` be a smooth cutoff supported in `W x U`, between zero and one, equal to one on those inner balls. The kernel upper bound and increment evenness give a structural cutoff bound

\[
|v\cdot\nabla_x\Psi-\mathcal L_K\Psi|\le C_\Psi
\quad\text{in }W\times U.
\]

For fixed proportional inner balls, one may take

\[
C_\Psi\le C(d,\sigma,\text{cutoff shape})
\bigl(R/L+\Lambda R^{-\sigma}\bigr).
\]

Define

\[
S(t,x,v)=\frac{t\Psi(x,v)}{1+TC_\Psi}.
\]

Then `0<=S<=T`, `A S<=1`, and `S` is zero on the initial, spatial, and exterior-velocity boundary. On the inner balls for `T/2<=t<=T`,

\[
S\ge s_*:=\frac{T}{2(1+TC_\Psi)}.
\]

Choose a smooth nondecreasing function `j:[0,infinity)->[0,1]` which is zero on `[0,3/4]` and one on `[1,infinity)`. Its soft high-fiber mass is

\[
F(t,x)=|U|^{-1}\int_U j(f(t,x,v))\,dv\in[0,1].
\]

For a classical continuous `f`, this is continuous in `(t,x)` by dominated convergence. Let `b=h(F)`, where `h:[0,1]->[0,1]` is smooth, equals one on `[0,1/2]`, and zero on `[3/4,1]`. Then

\[
1-b\le2F,
\qquad |\operatorname{supp}b|
\le\frac{4m_*}{|U|}.
\]

Indeed the support is contained in the closed set `F<=3/4`, where `1-F>=1/4`; also

\[
\int(1-F)\,dt\,dx
=|U|^{-1}\int_C[1-j(f)]\,dt\,dx\,dv
\le m_*/|U|.
\]

The continuity and buffered thresholds avoid any need to solve a pointwise classical source problem for the indicator of an arbitrary measurable bad projection.

Set

\[
q=\lambda(2R)^{-d-\sigma}|U|/2,
\qquad \kappa=\min\{q/4,1/(2T)\}.
\]

Take the PSB supersolution `R_b` and form, for an arbitrary `delta>0`,

\[
z_\delta=\kappa(S-R_b)-(\epsilon+\delta)t.
\]

It is at most zero on every prescribed boundary and at most one half everywhere because `S<=T`, `R_b>=0`, and `kappa T<=1/2`. Its operator satisfies

\[
\mathcal Az_\delta
\le\kappa(1-b)-\epsilon-\delta
\le(q/2)F-\epsilon-\delta.
\tag{DR1.1}
\]

We claim `f>=z_delta`. Otherwise, on a cylinder truncated at a time where the difference is negative, `H=f-z_delta` attains a negative minimum at an equation point `(t,x,v)`. Boundary nonnegativity excludes all boundary and exterior velocities. At that minimum the kinetic derivative of `H` is nonpositive, and `H(v')-H(v)>=0` for every velocity `v'` at the same `(t,x)`.

Whenever `j(f(t,x,v'))>0`, one has `f(t,x,v')>3/4`, while `z_delta(t,x,v')<=1/2`; hence `H(t,x,v')>1/4`. Since the minimum value is negative,

\[
H(t,x,v')-H(t,x,v)\ge\tfrac14j(f(t,x,v'))
\quad\text{for }v'\in U.
\]

Using `|v'-v|<=2R` gives the collision lower bound

\[
\mathcal L_KH(t,x,v)
\ge\frac{\lambda(2R)^{-d-\sigma}}4
\int_Uj(f(t,x,v'))\,dv'
=\frac q2 F(t,x).
\]

All other velocity contributions are nonnegative at the minimum. The high-fiber term is also locally away from the singularity: at the minimum `f(t,x,v)<z_delta(t,x,v)<=1/2`, so continuity makes `j(f)` vanish in a velocity neighborhood. Consequently

\[
\mathcal AH\le-(q/2)F.
\]

On the other hand, the supersolution inequality for `f` and DR1.1 give

\[
\mathcal AH=\mathcal Af-\mathcal Az_\delta
\ge-(q/2)F+\delta,
\]

a contradiction. Sending `delta` to zero proves

\[
f\ge\kappa(S-R_b)-\epsilon t.
\]

Thus on the inner spatial and velocity balls for `T/2<=t<=T`,

\[
\boxed{\displaystyle
f(t,x,v)\ge
\kappa\left[s_*-\Omega\!\left(\frac{4m_*}{|U|}\right)\right]
-\epsilon T.}
\tag{DR1.2}
\]

In particular, if `Omega(4m_*/|U|)<=s_*/2` and `epsilon T<=kappa s_*/4`, then

\[
f\ge\kappa s_*/4>0
\]

throughout that inner late cylinder. This is a precise deterministic large-high-set measure-to-point implication from the projected-source barrier property. Every constant is determined by structural parameters and the fixed cylinder/inner-cylinder geometry.

## Remaining obligations and relation to the target

The pointwise contact calculation in DR1 is checked within its stated assumptions. The unresolved analytic premise is PSB: a uniform small projected-source supersolution barrier, with existence and comparison-compatible regularity, for the full measurable kernel class. It is not proved by the single-mode Fourier decay in VS5, and it is not a consequence of the finite-time full-density estimates that the concentration construction refutes.

Even after PSB, the displayed lemma is one large-high-set propagation step. Completing a Hölder proof would still require the appropriate normalization, cylinder iteration, treatment of the source and nonlocal tails, and an oscillation-reduction argument. No equivalence with, proof of, or counterexample to the exact target is claimed here.
