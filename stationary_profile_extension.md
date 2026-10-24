# Excluding stationary degree-zero puncture profiles in every dimension

**Status: CHECKED author proof, using the independently audited finite-cutoff argument in TP3 of `temporal_profile_probe.md` (blob `b3f822bbc2b38a37beda157ed6cca444e0ae7c24`); separate review requested for this extension.** This extends CP8 beyond spatial dimension one. It is a qualitative counterexample obstruction, not the target Holder theorem.

## SP1 — Exact statement

Let `d>=1`, `0<sigma<2`, `0<lambda<=Lambda`. Suppose `U` is bounded and continuous on `R^(2d) minus {(0,0)}`, locally `C^1` in `X` and `C^2` in `V` there, with derivatives continuous on compact sets, and
\[
V\cdot\nabla_XU\le\mathcal M^+U
\quad\hbox{at every point off }(0,0).
\tag{SP1.1}
\]
The velocity second-difference integrals use all receiving velocities; an arbitrary bounded value at the single missing point does not affect any integral. If `U` attains its global supremum away from the missing point, then `U` is constant on the punctured space.

In particular, a bounded profile satisfying the stated classical conditions and kinetic degree-zero homogeneity
\[
U(r^{1+\sigma}X,rV)=U(X,V),\qquad r>0,
\tag{SP1.2}
\]
cannot be nonconstant if it satisfies the homogeneous extremal sandwich. This includes spatial dimensions two and three without imposing any restriction on angular variation.

## Proof and the additional puncture check

Write `M=sup U` and choose a point `z_0` with `U(z_0)=M`. Assign the value `M` at the missing point for the finite-process argument. Use the exact maximizing coefficient `a_*(z,w)` from TP3 and the finite-rate cutoff process, now with deterministic drift
\[
\dot X=-V,\qquad\dot V=0.
\]
Its generator is `A_delta=L_delta-V dot nabla_X`. On a fixed compact annulus `r<|z|<R`, the deleted small-jump integral is bounded by `C_(r,R) delta^(2-sigma)` for `delta<r/2`: receiving points for those small increments remain a positive distance from the puncture. Stopping at the first annulus exit therefore yields exactly the analogue of TP3.2,
\[
\mathbb E[M-U(Z_{T\wedge\tau_{r,R}})]
\le C_{r,R}T\delta^{2-\sigma}.
\tag{SP1.3}
\]

If `U<M` somewhere off the puncture, choose an open ball `G` with `U<=M-gamma` and closure disjoint from the puncture. Two velocity jumps at distinct times `t_1,t_2` have terminal control columns
\[
(-(T-t_i)w_i,w_i),\qquad i=1,2.
\]
Their scalar block determinant is nonzero. Thus they steer `z_0` to any terminal point. Perturb the terminal target within `G` so that both the intermediate velocity `V_0+w_1` and final velocity `V_0+w_1+w_2` are nonzero, and so that neither jump vector is zero. Each excluded condition is a proper affine subspace in the two-jump control space, while the permitted terminal targets form an open set under the invertible control map.

This two-jump skeleton stays a strictly positive distance from the missing phase-space point. Every intermediate and final moving segment has a nonzero constant velocity. On the initial segment, either the velocity is nonzero or the position is the fixed nonzero `X_0`. A jump includes its pre- and post-jump endpoints, not the intermediate velocities on a connecting line; those endpoints also avoid the puncture. Compactness of the finitely many segments now gives a positive separation. Small perturbations of the prescribed times and marks preserve that separation and the terminal inclusion in `G`.

Choose the annulus to contain a fixed neighborhood of these skeletons. Condition on exactly the prescribed two baseline large proposals, with no others above a fixed small radius `rho`. The conditional small accepted jumps remain a martingale by evenness and have maximal second moment at most `C Lambda T rho^(2-sigma)`, exactly as in TP3. Here the path error is bounded explicitly by `(1+T) sup|M^small|`, because the velocity error is `M^small` and the position error is its time integral. Choose `rho` small enough that the conditional success probability is at least one half. The large-proposal event has a strictly positive probability independent of `delta<rho`. Thus
\[
\mathbb P(Z_T\in G,\tau_{r,R}>T)\ge p_0>0
\]
uniformly in sufficiently small `delta`, contradicting (SP1.3). This proves the attained-maximum statement.

For the homogeneous corollary, the kinetic unit surface
\[
\{|X|^{2/(1+\sigma)}+|V|^2=1\}
\]
is compact and avoids the puncture. Continuity and homogeneity make the maximum on this surface a global maximum on the punctured space. The first part applies.

## Scope left open

SP1 excludes bounded exactly homogeneous stationary puncture profiles. It does not give a uniform modulus for nonhomogeneous profiles, families whose derivatives degenerate with scale, or functions whose supremum is approached only at infinity. No conclusion about the truth of the full target follows from this exclusion.
