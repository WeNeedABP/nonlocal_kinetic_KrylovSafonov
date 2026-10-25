# A core condition at an anchor gives an actual stopped emission window

Author: `/root/kinetic_abp`, 2026-10-25.

Status: author-checked auxiliary consequence of JWP and JOC. The future
core condition is proved by a first-exit argument rather than assumed.
There is no all-scale counting or projected occupation conclusion.

Dependencies are `joint_weight_core_persistence_20261025.md`, frozen
`d86cd4a07d12ca1c0ccff61dee5d3648b0e4fadc`, and
`joint_weighted_odd_center_20261025.md`, frozen
`7b25f6ba0fcc2b792e0ab3db79710a84a4f61558`, together with AEB1--4,
`94dc58c677f4bcdb9c5a8521723debe0fb82a8c2`. Their actual-law and common-time
chain-rule hypotheses are retained. In particular, this result does not
construct a full limiting process or authorize an arbitrary reassignment
of a local center after a jump.

## SCE1. Parameters and an anchor-time condition

Fix the JOC compact product H=psi W, exact score F, and physical scale
`delta=L r^(1+sigma)`, with `r<=r_0`. Let `M,Z` be the associated masses,
and write `R=Z/M`. Allow bounded nonnegative killing `q<=Q` as in JOC;
for first-large-jump killing, all anchor shells are below the killing
threshold and all windows discussed below survive that kill.

Choose a core radius gamma and an outside-core fraction epsilon_0 below
the fixed JOC thresholds. Set

\[
 c_\gamma=\inf_{|a|\ge\gamma}(1-\psi(a))>0,
 \qquad 0<\theta_1<\theta_2<c_\gamma\epsilon_0.
\]

For definiteness take `theta_1=theta_2/2`. Thus `R>1-theta_2` implies
that the W-posterior has outside-core mass less than epsilon_0 in
`|v-b|>gamma r`. On this region the root matrix remains bounded below
by `c M I`. Shrink theta_2 further if needed to make all JOC root
nondegeneracy margins strict.

Let s be an actual anchor time with

\[
 r<|\Delta V_s|<2r,\quad
 |V_{s-}-b_s|\le\eta r,\quad
 F(s,X_s,b_s)=0,\quad R(s,X_s,b_s)\ge1-\theta_1,
 \tag{SCE1.1}
\]

where `0<eta<=1/32`. The initial root b_s is selected predictably from
the pre-jump state, together with its local branch label. M is positive.
The smoothed fields have common-time AC versions, and X is continuous,
so the field and its selected root at `(s,X_s)` do not change when the
velocity jumps. Only the actual receiving velocity changes.

## SCE2. First-exit continuation along the actual path

Continue this same local root along `(t,X_t)` as long as possible. Up
to the first core or tracking exit and on the AEB good event,

\[
 |V_t-b_t|\le(2+3\eta)r<3r.
\]

JOC3 and JWP/JOC4 therefore give constants B,C_R,C_M such that

\[
 |\dot b_t|\le B r^{1-\sigma},\quad
 |\dot R(t,X_t,b_t)|\le C_R r^{-\sigma},\quad
 |\dot{\log M}(t,X_t,b_t)|\le C_M r^{-\sigma}.
 \tag{SCE2.1}
\]

They depend only on the displayed fixed parameters, including
`Qr_0^sigma`, and not on a small-jump cutoff. Here B can be taken of
size `C(gamma+epsilon_0)(Lambda+L^(-1)+Qr_0^sigma)`, although only its
finiteness is needed for the argument.

Choose a positive structural epsilon_time satisfying

\[
 \epsilon_{\rm time}\le\epsilon_{\rm AEB},\qquad
 C_R\epsilon_{\rm time}<\theta_2-\theta_1,
 \qquad B\epsilon_{\rm time}<\eta,
 \tag{SCE2.2}
\]

with strict margins, and let `h=epsilon_time r^sigma`.
The AEB good event on `[s,s+h]` forbids jumps at least `eta r/4` after
s and requires `sup |V_t-V_s|<=eta r`. If there is additional killing
at hazard at most Q, decrease epsilon_time so that the AEB noise
failure bound is at most 1/8 and `Qh<=1/8`; then the good surviving
window still has conditional probability at least 3/4.

**Claim.** On this good event, the same local root continues throughout
`[s,s+h]`, with

\[
 R(t,X_t,b_t)>1-\theta_2,\quad
 |b_t-b_s|<\eta r,
 \quad M(t,X_t,b_t)\ge e^{-C_M\epsilon_{\rm time}}M(s,X_s,b_s)>0.
 \tag{SCE2.3}
\]

Proof: stop at the first weak-core exit, center displacement eta r,
failure of the root continuation, or the endpoint. Before this stop,
SCE2.1 holds. Its integrated bounds and SCE2.2 exclude the first two
exits. The center has a finite limit at a putative branch endpoint,
since its path derivative is bounded. X also has a finite limit, the
smoothed fields are continuous in the common-time version, and M has
the positive lower bound in SCE2.3. The limiting root matrix is still
strictly positive. The local implicit-function continuation therefore
extends the same root beyond that endpoint, a contradiction. This
proves the claim. Equivalently, one can stop inside compact parameter
sets and then use the preceding bounds to exclude every finite stop.

For an interior receiving-path use, keep M,Z,F defined by the global
reference law with only the bounded hazard or first-large-jump killing
already allowed above, and additionally stop the receiving path at the
domain boundary. Impose the exact spatial and velocity collars in AEB4;
its good-event argument excludes that receiving-path exit through the
whole proposed window. The reference law itself is not killed at this
spatial/velocity boundary: such a law has an additional boundary loss
measure in the equations for M,Z,F, and a collar for the single receiving
path does not control the losses of other particles under the positive
weight. No assertion of this lemma covers that different reference law.

## SCE3. An actual emission inequality with an anchor-only core premise

Let the predictable anchor predicate at scale r include SCE1.1 and
any required AEB4 collars. Select at most one labelled root at each
pre-jump state. The predicate may depend on the actual pre-jump history;
the selection rule is fixed before seeing the annular mark. Write

\[
 m_r=\mathbb E\int_I\mathbf1_{\{\text{selected strong-core anchor state}\}}dt.
\]

At an annular anchor, retain all actual later jumps and use the AEB
good event. SCE2 shows that every such retained receiving point has
the weak core in SCE2.3 and, relative to the *continued anchor root*,

\[
 (1-3\eta)r<|V_t-b_t|<(2+3\eta)r.
 \tag{SCE3.1}
\]

The annular compensation and post-jump conditional probability argument
of AEB2 gives

\[
 \mathbb E\sum_{s\text{ selected anchor}}
       \int_s^{s+h}\mathbf1_{G(s,t;r)}dt
 \ge c_0\lambda\epsilon_{\rm time}m_r.
 \tag{SCE3.2}
\]

There is no future-core probability loss in this inequality: future
core persistence follows on the good event from the anchor condition.
The future event is handled by conditioning at each post-jump stopping
time before compensation of the predictable anchor count, exactly as
in AEB2. First-large-jump killing is covered when the good event forbids
its killing jumps; for an additional bounded hazard one may include
survival and decrease epsilon_time so `Qh` is within the fixed failure
allowance.

At any fixed scale and observation time, at most one anchor contributes:
a later annular jump would violate the earlier anchor's no-large-jump
condition. This uniqueness does not require the two anchors to select
the same root. Across different scales, the ordering in OED1 still
holds solely from those no-large-jump conditions.

## SCE4. The exact remaining counting problem

SCE3 is not the original all-shell AEB3 with its tracking defect deleted.
At different scales, or after distinct earlier anchors, the continued
roots can be different local velocity clusters. The receiving annuli
SCE3.1 are then centered at different b_t, and need not be disjoint.
The usual single-common-center proof of AEB3 cannot be applied to them.

Likewise, the time constant epsilon_time in SCE2.2 becomes small as
the gap between the two core thresholds shrinks. An estimate of rare
outlier mass proportional to that same gap does not automatically
absorb the emission lower bound: the latter also carries
epsilon_time. This parameter dependence cannot be suppressed.

What has been removed is precisely the need to assume that a strong
anchor's same local core persists for its whole short good window.
What is still required is an actual weighted overlap or branch-tree
argument across scales, with the branch multiplicities and core-entry
mass charged. No unproved density, free-flight Jacobian, or projected
occupation premise was used in SCE1--SCE3.
