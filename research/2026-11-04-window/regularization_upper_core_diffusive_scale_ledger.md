# Upper-core envelopes: exact diffusive normalization and the tail ledger

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Status: complete parameter/interface calculation; independent audit requested.
Abbreviation: ODS. This is not a target resolution or an impossibility theorem.

This note optimizes the elementary normalization of OEG before comparing its new laws with UDR or MOC. A common initial velocity is removed by a common Galilean boost. An anisotropic envelope penalty then avoids an artificial long-horizon shear loss. Even with those improvements, the directly proved tail-suppression estimate has an exponential clock cost. The exact outstanding parameter inequalities are recorded below.

## ODS1. A common marked velocity and the optimal compact-start normalization

DSC3/NCI use one common compact receiving-velocity distribution `rho(da)` for both tags, at positions zero and the reflected sharp position `x_*`, with structural bounds `c_* <= |x_*| <= 1`. Keep `a` as common side information and condition on it. Galilean-boost the two conditional laws by `a`; both now start at velocity zero. A decoder may depend on this common mark. A uniform lower bound valid for every pair of conditional laws therefore remains valid after averaging over `a`.

Write

\[
 p=1+\sigma,\qquad\kappa=2-\sigma.
\]

Choose a physical large-jump cutoff `0<R<=1` and set

\[
 T=R^{-\kappa/3},\qquad S=\sqrt{T R^\kappa}=R^{\kappa/3},
 \qquad TS=1.
                                                               \tag{ODS1}
\]

For the bounded-jump physical process define normalized variables

\[
 \tau=t/T,\quad y=X_t-a t,\quad v=(V_t-a)/S.
\]

Because `TS=1`, exact transport becomes `dy/dtau=v`. Both conditional initial phases remain in one structural compact: `(0,0)` and `(x_*,0)`.

The dimensionless tail clock, normalized maximum jump, and full stable prefactor are

\[
 N={T\over R^\sigma}=R^{-2p/3},\qquad
 \varepsilon={R\over S}=N^{-1/2},\qquad
 A_N=T S^{-\sigma}=N^{\kappa/2}=\varepsilon^{-\kappa}.
                                                               \tag{ODS2}
\]

Conversely,

\[
 R=N^{-3/(2p)},\quad T=N^{\kappa/(2p)},\quad S=N^{-\kappa/(2p)}.
\]

These are exact identities. Normalizing at fixed physical horizon with `R -> 0` without checking the spatial initial separation would give an expanding initial compact and would not meet UDR's uniform geometry. The common boost removes the otherwise unnecessary initial velocity-spread constraint; it does not remove the spatial separation constraint.

## ODS2. Native field, anisotropic penalty, and sharp gap

For each fixed `N` and common mark `a`, pull back the native field by

\[
 F_n^{N,a}(\tau,y,v)
       =W_n(T\tau,y+aT\tau,a+Sv).                           \tag{ODS3}
\]

Its equation has full normalized multiplier `A_N k_n`, and its source tends to zero as `n -> infinity` at fixed `N`. Its SAME-TIME modulus is at most the original normalized sharp modulus, since

\[
 \rho_0(\Delta y,S\Delta v)\le\rho_0(\Delta y,\Delta v)
 \quad(S\le1).
\]

Apply OEG in normalized time `0<=tau<=1` with penalty
`alpha b(|a_shift|^2+|w_shift|^2)`. In physical coordinates this is

\[
 \alpha b\left(|a_{\rm phys}|^2+
                      {|w_{\rm phys}|^2\over S^2}\right).
                                                               \tag{ODS4}
\]

The physical free-flight shift is correct because
`T tau * S w_shift = tau w_shift`. Therefore OEG's gap coefficient is the fixed-horizon one

\[
 D_b={1+\log(bp)\over2p}-\log\left(1+2^{1/(2p)}\right),
                                                               \tag{ODS5}
\]

independent of `N` and `a`. No amplitude normalization has reduced the initial unit gap, and no extraneous factor `T^2` occurs in the normalized curvature loss.

Let the normalized constant upper core be `|w|<=beta epsilon`, with fixed `0<beta<=1/2`. Equivalently the physical core radius is `r=beta R`. Its normalized one-sided source cost is exactly of order

\[
 \alpha b A_N(\beta\varepsilon)^{2-\sigma}
                    =\alpha b\beta^\kappa.                \tag{ODS6}
\]

This is the useful anisotropic cancellation.

## ODS3. Range cost before deleting the large jumps

Run the new law with marks restricted to `|w|<=epsilon`, constant upper core below `beta epsilon`, and the OEG high/low selected outer rows between these radii. Its normalized covariance is bounded above and below by structural constants, and its fourth moment is at most `C epsilon^2`, uniformly in `beta`. Its initial phases, after the common boost, are compact. Thus normalized phase moments are uniform.

The physical time horizon is `T`, so the AHB sharp two-anchor range estimate cannot be replaced by a horizon-free constant. In the normalized coordinates and under these laws it gives an expected envelope overshoot bounded by

\[
 C\alpha L_{N,\alpha},\qquad
 L_{N,\alpha}:=[1+\log(2+N)]N^{\kappa\alpha/(2p\sigma)}.
                                                               \tag{ODS7}
\]

The bound is uniform over the compact mark `a`, over `b>=1`, and over `beta`. To check the envelope optimization without inserting an extra power of `log N`, let `R_N(z)>=2` dominate the physical spacetime gauge from the center to the two anchors. A normalized shift of size `q` increases that gauge by at most `Cq`. For `q<=R_N(z)`, the sharp overshoot is bounded by `C alpha[1+log R_N(z)]R_N(z)^alpha`. For `q>R_N(z)`, subtracting `alpha b q^2` leaves a supremum bounded by `C alpha`, since the exponent is below one and `b>=1`. The normalized phase moment bound then pays the center gauge exactly as in AHB3. This proves ODS7.

The same estimate, integrated against a fixed finite receiving kernel, is available at receiving points. For the deleted tail, it gives

\[
 E\left[A_N\int_{|w|>\varepsilon}
        o_F(\tau,Z_\tau+(0,w))\nu(dw)\right]
               \le C\alpha N L_{N,\alpha}.                 \tag{ODS8}
\]

Indeed the near tail `epsilon<|w|<1` has total mass `C epsilon^(-sigma)`, while `A_N epsilon^(-sigma)=N`; a fixed moment exponent below `sigma` pays the remaining far receivers. All Borel-tail and essential-source repairs remain those in OEG, with the native diagonal chosen after the fixed parameters.

## ODS4. Deleting the tail produces an exact raw-deficit potential

Let `Y=H` for tag zero and `Y=1-G` for tag one. On the full selected row, OEG gives

\[
 T Y+L_{\rm full}Y
 \le-c A_N\mathcal W_F+C\alpha b\beta^\kappa+\eta_n,
 \qquad\eta_n\longrightarrow0.
                                                               \tag{ODS9}
\]

The truncated selected row is zero for `|w|>epsilon`. At every receiver `Y>=-o_F`, so

\[
 -\delta_w^2Y\le2Y+o_F(z+(0,w))+o_F(z-(0,w)).
\]

Using evenness and the upper multiplier `u A_N`, the omitted tail obeys

\[
 -L_{\rm tail}Y
 \le q_NY+q_No_F(z)
         +uA_N\int_{|w|>\varepsilon}o_F(z+(0,w))\nu(dw),
                                                               \tag{ODS10}
\]

where

\[
 q_N=uA_N\nu\{|w|>\varepsilon\}
       ={u|\mathbb S^{d-1}|\over\sigma}N.                  \tag{ODS11}
\]

The source overshoot in ODS10 is necessary when `Y<0`: replacing the actual tail rate by its upper bound otherwise has the wrong sign. Combining ODS9--10 gives a linear potential `q_N Y` on the actual truncated law. OEG's linearized weak Dynkin argument applies unchanged, since the remaining outer region is finite and the inner driver is still additive.

Multiplying by `exp(-q_N tau)` and integrating yields, after the native limit and expanding exits, the weighted ledger

\[
 E[e^{-q_NS}Y(S)]
 +cA_NE\int_0^S e^{-q_N\tau}\mathcal W_Fd\tau
 \le C\alpha\left[L_{N,\alpha}+{b\beta^\kappa\over N}\right]
                                                               \tag{ODS12}
\]

for the relevant bounded own-law stopping times, with harmless structural changes in constants. The initial raw deficit is `O(alpha)` after averaging the common initial mark. The factor `N` in ODS8 cancels against the integral of the exponential weight. Dropping the weight costs `exp(CN)`. A convenient, slightly weaker consequence is

\[
 \sup_{\tau\le1}E|\operatorname{clip}F(\tau,Z_\tau)-I|
 +A_NE\int_0^1\mathcal W_Fd\tau
 \le C\alpha e^{CN}
             [L_{N,\alpha}+b\beta^\kappa]+o_n(1).          \tag{ODS13}
\]

One can retain the `1/N` improvement in the core contribution from ODS12. It does not alter the exponential-versus-logarithmic interface below. ODS13 is derived directly on the new truncated law; no likelihood transfer of an arbitrary measurable decoder has been asserted.

## ODS5. The unobserved UDR route and its precise order of choices

The paired receiver calculation and the ordered gap still apply on the truncated law, with ODS13 paying their premises. Its normalized velocity has a uniform second moment, so the receiver-ball tail is at most `C R_rec^(-2)`. After first `n -> infinity` and then `alpha -> 0` at fixed `N,b,beta`, a common spatial decoder has risk bounded by

\[
 C\left\{R_{\rm rec}^\sigma
      {e^{CN}[1+\log(2+N)+b\beta^\kappa]\over D_b}
                         +R_{\rm rec}^{-2}\right\}.        \tag{ODS14}
\]

The factor `A_N` on full curvature only improves its curvature contribution; the near-bit term already has the displayed size. Optimizing the receiver radius gives the power `2/(sigma+2)` of the displayed ratio when that ratio is small.

For each FIXED `beta`, AIC/UDR supplies a class-dependent threshold `N_*(beta)` after which the unobserved risk is at least `c_0/2`. If one takes `b=beta^(-q)` with `0<q<kappa`, a sufficient parameter regime for contradiction by the PRESENT upper bound would require simultaneously

\[
 N\ge N_*(\beta),\qquad
 {e^{CN}[1+\log(2+N)]\over\log(1/\beta)}\ll1.              \tag{ODS15}
\]

In particular it would require an onset no larger than order `log log(1/beta)`, with the appropriate strict constants/margins. The established fixed-`beta` theorem contains no such quantitative onset statement. Choosing `beta` after `N` to improve the second inequality is not legitimate unless the first inequality is rechecked for that SAME `beta`.

CRC quantifies polynomial deterioration of the occupation constants in the existing fixed-ratio proof. That is a price of that proof, not a lower bound on the true onset. No diagonal existence follows from those constants or from pointwise-in-`beta` convergence. Conversely, ODS15 is not a proof that a better onset estimate or a different tail mechanism is impossible.

## ODS6. The observed MOC route bypasses that onset but pays its scale

MOC11 supplies a universal risk floor at the Gaussian spatial observation scale `epsilon^3`, uniformly over ALL bounded-jump controls with the normalized covariance bounds. It therefore has one structural large-`N` onset, independent of `beta`.

OEG's one-sided semiconvex/semiconcave observation estimate MOC13, however, adds

\[
 C\frac{b\varepsilon^6}{D_b}
                    =C\frac{b}{N^3D_b}.                   \tag{ODS16}
\]

Together with ODS14, the sufficient smallness conditions now include

\[
 {e^{CN}[1+\log(2+N)+b\beta^\kappa]\over\log b}\ll1,
 \qquad {b\over N^3\log b}\ll1.                           \tag{ODS17}
\]

The second condition restricts `log b` to order `log N` for large `N`; the first condition would require it to dominate `exp(CN)`. Thus these PARTICULAR estimates have no large-`N` parameter closure, even though MOC has removed the inner-ratio-dependent onset. This conclusion concerns the displayed sufficient estimates. It is not a lower bound on actual decoder risk, nor a counterexample to a sharper one-sided observation or tail estimate.

The remaining executable alternatives are a tail-preserving observed compactness theorem, a materially sharper actual-law tail ledger, or a different native mechanism that does not compare an exponential clock price with a logarithmic sharp gap. No such interface is supplied here.

## Dependencies

- OEG, `regularization_upper_core_ordered_envelopes.md`, frozen `071c35ad2341df54ff0f8a12f5eabbf892149953`, and its independent audit `core_audit_upper_core_ordered_envelopes.md`.
- MOC, `regularization_mesoscopic_observed_spatial_compactness.md`: universal observed floor and one-sided position-observation payment.
- UDR, `regularization_universal_diffusion_risk_floor.md`, frozen `c39de81d9b53d3a623c93ee5c31221a9ac37a8d3`: unobserved fixed-class onset.
- CRC, `regularization_cutoff_ratio_constants.md`, frozen `1c44a4b4d2a41c2711fa28bf1a5cd3f1df9904c3`: explicit proof-constant degeneration.
- AHB, `../2026-10-30-window/current_ancient_horizon_curvature_budget.md`: the explicit `alpha log T` range price.
- DSC3, `../../direct_same_time_contact_overlap_reduction_20261027a.md`: the common initial receiving-velocity law and macroscopic spatial separation.
