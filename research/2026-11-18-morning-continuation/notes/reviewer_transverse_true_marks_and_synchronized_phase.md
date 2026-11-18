# Transverse true marks yield synchronized phase within the physical noise scale

**TMS29 v1, 18 November 2026.** At all contrasts a compact transverse crossing gives a sharpened common-time record supply in one spatial dimension. Write \(\sigma=2s\), \(g=1+1/\sigma\), and \(0<\kappa<1\) for the actual positive-age scalar upper-dispersion power, used below on rows with lower bound \(\lambda/2\). For every sufficiently small temporal mesh width \(h\), two original stopped laws admit a coupling submass of at least \(c h^{1-\kappa}\) at **identical physical rounded-first-tag times**, with
\[
       |V_0-V_1|\le C h^{1/\sigma},\qquad
       |X_0-X_1|\le C h^{1+1/\sigma}.                              \tag{1}
\]
Before rounding, the two genuine first tags have exactly equal postvelocity and exact free-characteristic intercept, in the same mesh cell. The latter supply still holds with a genuinely rare extra stopping rule up to the sending side of the marks. The exponent complements \(h^\delta\) from QFS29 `a522a2a85312dba59349b899a6bde9d53052db0c`. The better power is \(\min(\delta,1-\kappa)\) when both results apply. Relative to zero-lag spatial records, (1) uses a small velocity tolerance and gains the extra kinetic power in spatial precision.

## A robust crossing with two monotone characteristic projections

Consider two conservative original laws with predictable even stable-comparable velocity rows, zero symmetric drift, no continuous martingale component and \(X'=V\). Their initial supports are bounded, and they run on the same positive-length physical strip \(I_0\Subset(0,H)\). Fix bounded output intervals \(K,J\) of positive length in characteristic intercept \(b=X_t-(t-t_0)v'\) and full postvelocity \(v'\), with bounded fixed \(t_0\). Choose smaller intervals if necessary; a fixed positive common mass in the prescribed product is sufficient. All constants may depend on this fixed information.

As in ACR29 `0814c0635459d5a4c966c81b67a8e61aff1ade2e`, the genuine first tag uses an even bounded-density finite increment channel. Its survival law through \(H\) (no tag, density \(e^{\rho H}1_{\{\tau>H\}}\)) has a comparable original row with lower constant \(\lambda/2\). The tag and the uniform compact are fixed after the following construction, which works for every such survival row.

Take an inner time \(m\in I_0\), \(v_+\) strictly above \(J\) and \(v_-\) strictly below \(J\), with both velocity gaps at least three. Expose two compact flights with respective velocities within \(1/2\) of \(v_+,v_-\) on a short fixed interval \(I_*=[m-\ell,m+\ell]\Subset I_0\), whose scalar position difference changes sign between \(m-\ell/4\) and \(m+\ell/4\). Each flight is an event in its OWN original survival copy, and their product has fixed positive probability under the independent survival product. Here are uniform choices. Aim the deterministic affine paths of slopes \(v_\pm\) at the same position near the desired intercept center plus \((m-t_0)v_c\) at time \(m\), where \(v_c\) is an interior point of \(J\). At \(m-\ell\) prescribe small phase neighborhoods of the two corresponding start phases, with position error much smaller than \(\ell\) and velocity error much smaller than \(1/2\). Uniform positive probability of reaching either phase, with the past compact, follows by PKE29's two fixed separated steering marks as in QFS29 §1. On the subsequent short interval the genuine conditional velocity maximal bound gives probability at least \(3/4\) of an additional deviation smaller than \(1/4\), upon taking \(\ell\) small. The separation margin in the two affine slopes now gives the claimed opposite relative-position signs. For all \(v'\) in some fixed subinterval \(J'\Subset J\), choosing \(J'\) and \(\ell\) sufficiently small places the intercepts near this crossing strictly inside \(K\), including a fixed margin. Both true flights through \(I_*\) stay in the fixed compact.

Denote these own-flight events by \(G_i\). For each \(v'\in J'\) the two scalar maps \(b_i(t)=X_t^i-(t-t_0)v'\) on \(I_*\) have opposite orientations, with derivative absolute value uniformly in \([c_0,C_0]\) almost everywhere on \(G_i\). Their ranges on a bin \(I\subset I_*\) are compact intervals up to endpoints, and their ordinary time occupations have densities bounded above by \(1/c_0\) and below by \(1/C_0\) throughout those ranges. This follows from the two Lipschitz bounds for the monotone map and its inverse. The two maps meet at the same time whenever the two physical positions meet.

## Two bin grids and the true mark measure

Choose \(R\) and \(j>0\) in the finite first tag \(j1_{\{|w|<R\}}dw\) for the fixed compact and receiving interval, as in CFM29 `300da3dc9fe8ce72a4d2d010201172e3b0152c86`. On each bin \(I\subset I_*\) retain the following subdensity \(f_{i,I}(b,v')\) of the original true first-tag projection:
\[
  j1_{J'}(v')\,\widehat E_i\!\left[
       1_{G_i}\int_I e^{-\rho t}\,
       \delta_{X_t^i-(t-t_0)v'}(db)\,dt\right]\,dv'.                \tag{2}
\]
This is dominated by the genuine unconditioned pre-gated first-tag measure by ACR's first-mark compensator and positivity. The possibly future-dependent event \(G_i\) is used only to bound the survival-law integral on its favorable paths. It is **not** imposed on the postmark continuation and is not used as a predictable thinning. Original complete records can be lifted back from any submeasure of their pushforward by disintegration.

For all bins \(I\) of length \(h\), (2) and the upper monotone density bound give
\[
       f_{i,I}(b,v')\le C h^\kappa .                                \tag{3}
\]
Indeed any path counted at \(b\) passes within \(C_0h\) of \(b\) in its bent coordinate at the fixed bin midpoint. Under the unchanged survival law WRC29 `955a7ed343a99226d30e4b59a594b14b0d19e28b` bounds the mass of this scalar position interval by \(C h^\kappa\), uniformly over every midpoint in the positive strip and \(v',b\). The bent coordinate here is position translated by the deterministic \((t-t_0)v'\). Its upper bound is not a conditional phase density. The pathwise upper occupation bound is essential to (3).

Use the length-\(h\) grid and its translate by \(h/2\), keeping bins entirely inside \(I_*\). For each pair of successful paths there is a common crossing time in \([m-\ell/4,m+\ell/4]\). It lies in the middle half of at least one bin of these two grids; that whole bin lies inside \(I_*\) for small \(h\). For each \(v'\in J'\) the intersecting ranges of \(b_0,b_1\) on that bin contain an interval about their common crossing intercept of length at least \(c h\). This interval is inside \(K\). The lower monotone occupation bounds and the bounded survival factor consequently give, after integrating the independent original survival paths,
\[
       \sum_{\text{two grids}}\sum_I
          \int_{K\times J'} f_{0,I}(b,v')f_{1,I}(b,v')\,db\,dv'
                          \ \ge\ c h .                              \tag{4}
\]
The bin can depend on the pair; summing first permits independence to factor the two one-path densities. Choose the better of the two **deterministic** grids for this mesh and these two laws. Equations (3)–(4) imply
\[
        \sum_{I\ {\rm in\ that\ grid}}\int_{K\times J'}
                       \min(f_{0,I},f_{1,I})\,db\,dv'
                                \ge c h^{1-\kappa}.                 \tag{5}
\]
Lift and couple each common subdensity over \((b,v')\) to the actual original first-jump records; their two physical times are in the same bin. Within the chosen grid the bins are disjoint and the original first tag occurs only once. Thus the summed marginals stay dominated by the unmodified stopped records, without counting any original record twice.

If a further true removal time \(\omega_i\) satisfies \(\sum_iP_i(\omega_i\le H)\) below a sufficiently small fixed threshold, intersect \(G_i\) in (2) with \(\{\omega_i>H\}\) **under the no-tag survival law**. Its deletion probability there is at most \(e^{\rho H}P_i(\omega_i\le H)\). The robust crossing event therefore retains fixed positive product probability, uniformly in \(h\). The exact first-mark formula with the predictable pre-gate \(1_{\{t\le\omega_i\}}\) dominates this smaller (2), since for deterministic integration times \(1_{\{t\le\omega_i\}}=1_{\{t<\omega_i\}}\) almost everywhere on each path. This proves (5) for original sender-alive receipts. An arbitrary removal may be triggered by the receiving mark itself; post-removal survival is not a conclusion of this argument.

## Synchronize both original continuations

Without an extra postmark-removal requirement, continue the two actual conditional laws independently from their true paired records in each bin to its right endpoint. With conditional probability at least \(1/2\), the genuine upper maximal estimate keeps both velocities within \(A h^{1/\sigma}\) of their shared postvelocity \(v'\) for sufficiently large fixed \(A\). At this common physical time both positions then differ from their *identical* extrapolated position \(b+(t_{\rm right}-t_0)v'\) by at most \(A h^{1+1/\sigma}\). This proves (1) after a fixed loss in the mass of (5). Each time is the actual first-tag time rounded to its own bin edge (terminal \(H\) may be used outside the chosen bins), a bounded stopping time for its own original marked law as in QFS29. Both succeeded continuations stay in a fixed larger compact. Original optional deficits can thus be tested on the individually dominated stopped submarginals. This is a coupling of genuine records and their actual continuations, without requiring a joint coadapted occurrence of the independent first tags.

For \(d>1\) the argument applies to a single fixed spatial projection with full postvelocity equality at the tagged times; any synchronized spatial conclusion is only in that projection. At \(d=1\) the calibrated mass remains a positive power as \(h\downarrow0\). The unrestricted classical Hölder estimate and post-survival for a generic extra stopping rule are not established by this comparison.
