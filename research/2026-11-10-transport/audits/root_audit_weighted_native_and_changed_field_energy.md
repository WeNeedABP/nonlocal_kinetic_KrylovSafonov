# Independent audit: weighted native work and actual changed-field energy

Date: 2026-11-10 UTC. Auditor: /root.
Status: NO_GAP_FOUND for the auxiliary estimates explicitly scoped below.

## Frozen sources

- WNC, notes/weighted_native_curvature_for_capped_seeded_source.md,
  Git blob 98ac52f400b5d354e44c762121dfd24f18c3ab16.
- WJD, notes/weighted_changed_field_jump_clock_and_hellinger_drift.md,
  Git blob 51c272e42efe6c50a3b28de6b241386ef7e26050.

Both sources were read completely. The audit also reread the complete CPB
source (9c264371414cff9e6206dfe9c9abb6c36147c00d) and FCD source
(f6bc228d23bce4e0fa99d8f04cefd983bed4ee21). HST and CAC's frozen sources
and existing audits are the previously checked same-law inputs.

## 1. Native second moments

CPB's increasing folded clock controls the full absolute raw curvature
and raw drift variation pathwise. CPB10 gives its second moment of order D.
For either convex clipping function, its martingale jump is at most the
raw field jump in absolute value. Its terminal martingale square is
therefore controlled by the original raw bracket first moment. Solving
the Tanaka decomposition for the increasing clipping compensator gives
E C_k(T)^2 <= C D from the overshoot square, raw variation square and
that martingale square. No fourth raw bracket moment is being assumed.

The even-pair remainder identity pays the entire clipped absolute
curvature, including receiving values at the original exit. It yields
the second-moment bound of WNC6. It also pays the old clipped variation.

For G=F-I, the martingale in the square identity has jumps
G_y^2-G_v^2, whose squares are at most 4(Delta F)^2. The identity for
G^2 therefore gives E Q_T^2 <= C D, since G^4<=|G| and the already
proved variation has a second moment. This correctly proves a predictable
bracket square from a bracket first moment and the native field structure.

Finally J_T=sum(Delta F)^2 satisfies
E(J_T-Q_T)^2=E sum(Delta F)^4<=E J_T<=C D.
Thus E J_T^2<=C D. Bounded clipping is essential here. The original
exit-causing jump is in both J and Q. These arguments can be localized
first; the displayed bracket bounds then justify true square-integrable
martingales and removal of localization.

## 2. Count maximum on the actual capped law

The acceleration likelihood is bounded by A_R=c_R^{K_R}; its compensating
exponential is nonpositive, and all postcap events are left at the native
rate. The fast ground-state product-start factor is uniformly bounded,
so every specified original nonnegative path square transfers with C A_R.

For the actual inverse-intensity shot weight,
sup L_h <= 1+K_R/(h lambda_hi)+N_post/(h lambda_lo).
The postcap marked clock has the deterministic rate lambda_lo conditional
on the cap time. Its conditional second count moment is
lambda_lo(T-S_K)+lambda_lo^2(T-S_K)^2. Multiplication by the exponentially
small cap probability retains its full contribution, even after division
by lambda_lo^2. Consequently E_cap(sup L_h)^2<=C h^{-2}, uniformly for
large R. This is a maximal bound, not merely a fixed-time mean estimate.

Cauchy--Schwarz on that same actual law proves WNC17 and its weighted
exit error. Its quantities are explicitly old curvature/variation clocks
evaluated on new paths. WNC does not misidentify them with new drift.

## 3. Actual new bracket and drift

The optional clipped jump sum J is one path functional under all the
equivalent laws. Combining its transferred square with the actual maximal
weight proves
E_cap sum L_h(t-)(Delta F_t)^2 <= C h^{-1}sqrt(A_R D).
Actual predictable compensation then identifies precisely the full capped
Gamma, including transformed original channels and accelerated resets.
This avoids an unnecessary pointwise row multiplier c_R.

The whole-tail drift inequality is valid:
|C_g f|^2 <= (Gamma_q f+Gamma_{q^g} f) H_g,
where H_g=int q(rho-1)^2/(rho+1) nu.
Indeed it is ordinary Cauchy--Schwarz with weights rho+1. The scalar
inequality (a-b)^2/(a+b)<=2(sqrt a-sqrt b)^2 gives
g_R H_g<=2 Gamma_q(sqrt g_R)<=C R^{-2 sigma}.
The last scaling uses the amplitude R^{-sigma/2} of sqrt(g_R) and the
stable measure scale R^{-sigma}; the fixed smooth square root is bounded
and globally Lipschitz. Both small and large marks are integrable.

FCD's initial normalizer is a_0(R)=int r_0(v)g(v/R)dv >=a_0(1)>0.
Its density contains g_R(V_t)R^{sigma}/a_0(R), exactly the endpoint
factor needed above. The same shot functional under the original law has
bounded mean because kappa_R/lambda_t is bounded before AND after the cap.
Therefore the weighted Hellinger integral is at most C A_R R^{-sigma}.
Combining it with the old and new jump squares gives WJD14.

The accelerated-reset drift is paid by its actual reset jump square and
the total weighted added intensity, at most C R^2 because E_cap L_h=1.
This gives WJD15. The sum with the old clipped drift is the full new
semimartingale drift by the localized jump change-of-measure formula.
The estimates establish the integrability required to remove localization.
Initial tilting has no extra time drift.

## 4. Diagonal and exact limitations

For h=R^{-1/2}, R tending to infinity with
R^2 log R=o(log(1/D)), one has A_R=D^{-o(1)}.
The weighted old work and actual new bracket are D^{1/2-o(1)};
the full new drift is D^{1/4-o(1)}. These are compatible with HST's
bounded spatial source/refit on the identical capped family.

The sources correctly keep the classical order: fix alpha, R and h;
remove the specified classical/cutoff/true-exit errors; then choose the
native diagonal. A classical derivative constant does not enter.

This audit does not establish a spatial density, a literal Borel birth
trace, or a copied receiver estimate. The full phase immigration remains
mu R-nu_h. Its spatial projection has the separate HST source payment.
The same-prior spatial transport/current remains unresolved. There is no
complete target theorem in WNC or WJD.
