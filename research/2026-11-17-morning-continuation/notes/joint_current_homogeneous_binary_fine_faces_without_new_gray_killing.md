# Homogeneous binary fine faces on the continued ordinary law

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Identifier: **HGF27**, version 1.
Status: scoped native face reconciliation, not a new classifier mechanism
or a complete current theorem. Independent audit requested.

The classifier/layer-cake argument is inherited from PFF and its direct
phase version BGR25--26. The point here is its consequence for a bounded,
degree-one Hellinger risk: GGF's NEW expanded hard-gray stop is unnecessary
for that fine face. Its singular exit derivative therefore need not be
introduced into this particular physical identity.

## 1. Exact ordinary-law input

Use CPB/GSM's actual common all-mark smooth q_s law from its prescribed
compact tagged initial population, with original bit I. The law is
continued after the original fixed quarter-gray and box stopping times.
GSM8--9 and the stopped CPB11 estimate, followed by the explicit bounded
continuation error, give on a fixed strip

    E|f_j(t,X_t,V_t)-I|<=C alpha+e_j,
    f_j=clip(W_j),                                   (HGF1)

uniformly at the admitted times, or with the declared original finite
birth/time weights. Here e_j includes the true original-box error and
is removed at FIXED alpha before the other parameters are changed.
Both original colors retain their prescribed positive mass.

This is the UNKILLED ordinary law. The fixed-quarter-gray event was
used to PROVE HGF1 and has probability O(alpha); it is not a sink in
the evolved population. We do not stop the population anew at levels
delta and 1-delta. The Gaussian current below consequently has no new
expanded-gray exit measure.

On the actual growing original box, the same field satisfies the sharp
kinetic modulus

    |f_j(t,z)-f_j(t,z')|
       <=(1+C alpha)rho_0(z,z')^alpha+2e_j.         (HGF2)

The structural full-row maximal moment makes the probability of a box
excursion vanish at fixed alpha as j increases. All physical jumps,
receivers, and overshoots remain in the actual law. No sharp modulus of
the cutoff field outside its box is used.

For a first-source population or another cohort, HGF1 must be verified
for that SAME ordinary law with its own source weights. This note does
not substitute a natural-law raw-X decoder into HGF1; in particular
GSM10's separate alpha^kappa raw-position estimate is not used.

## 2. A fine Gaussian copy with merely vanishing ambiguity

Let f(alpha) tend to infinity sufficiently slowly that alpha f(alpha)
tends to zero, and put delta=alpha f(alpha). Within the original box,
the f_j level sets at delta and 1-delta have rho_0 separation at least

    h_alpha>=c exp[-C f(alpha)]                    (HGF3)

after the fixed-alpha classical passage. Observe the full phase with
the GSP kinetic Gaussian, reconstructed at the actual physical time;
its velocity size is R and its position size is R^(1+sigma), up to
the declared fixed positive covariance amplitudes. The nearest-level
classifier then gives

    B_R<=C/f(alpha)+C exp[-c(h_alpha/R)^2],          (HGF4)

for R small compared with h_alpha. The first term is ordinary Markov
inequality applied to HGF1, not a loss of surviving mass. The box
excursion error is removed first at fixed alpha and a fixed positive
copy floor.

For example, choose R_f=h_alpha/[C_1 sqrt(log(e+f(alpha)))] with
C_1 sufficiently large. Then B_(R_f)<=C/f(alpha) tends to zero.
Equivalently, BGR's complete direct-phase width budget gives a
deterministic selected or independently revealed logarithmic width
window with averaged Brier risk O(1/M), M tending to infinity inside
alpha M<=c_f. These are the same inherited classifier estimates.

## 3. Hellinger risks and positive coefficient channels

For fixed 0<r<=1/2 define the asymmetric homogeneous affinity

    h_r(u)=u^r(1-u)^(1-r),
    H_r=int P h_r(u)=int P_0^(1-r)P_1^r.           (HGF5)

It is concave, bounded, and vanishes at both pure-color endpoints.
Since h_r(u)<=U^r, Jensen on a population of mass at most one gives

    0<=H_r<=B^r.                                  (HGF6)

The symmetrized affinity is bounded by 2B^r. Thus HGF4 proves a
vanishing fine face for either risk on the same CONTINUED population.
There is no density-power inflation and no division by a parameter
p-1 tending to zero. A fixed positive r depending on the structural
coefficient contrast is allowed.

For any literal randomized coefficient channel on this prior, let
P_j,u_j be its observed densities and original-color posteriors. Its
concavity deficit satisfies

    0<=Q_r=H_r-sum_j int P_j h_r(u_j)<=H_r.         (HGF7)

It therefore has the same vanishing fine face. If one channel has a
uniform positive latent likelihood c, its risk is at least c H_r:
the degree-one concave perspective P h_r(P_1/P) is monotone in both
color densities. This also follows from its nonnegative first
variations. Hence a coefficient bit whose negative channel has
likelihood at least 5/6 retains at least (5/6)H_r at a coarse face.

At a fixed positive coarse Gaussian covariance, tightness of the
ordinary phase law and positive masses of both original colors give
a common compact observation ball on which both densities are bounded
below and the total density is bounded above. Consequently H_r has a
strict positive coarse face with structural constants. The same
argument applies to the positive coefficient channel just described.

The full-width Brier budget int B<=C on a parameter domain of measure
O(M) implies

    int H_r<=C M^(1-r),
    M^-1 int H_r<=C M^-r.                           (HGF8)

This is a finite-measure Holder inequality. It is not a bounded
unnormalized Hellinger-width budget, and that factor must remain in
any proposed remainder or boundary calculation.

## 4. What is and is not removed

Using HGF's ordinary population removes the NEW expanded hard-gray
sink from the physical balance. It does not magically bound the hard
exit derivative of h_r: that derivative is singular and must still be
paid whenever a proposed identity actually kills a population. The
original box is only a proof localization here; its error is removed
in the declared classical order before taking the fine-width limit.

No complete signed physical/copy inequality for H_r or Q_r is proved.
In particular full tails, the coefficient score, changing labels, and
all additional covariance directions remain. The two-atom Brier
countertest BSC does not automatically decide this different entropy.
The next action is its exact full current, with HGF8's width factor
and every genuine source/exit term retained.

## Sources

- CPB v2, `../../2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
- GSM v2, `../../2026-11-13-continuation/notes/gray_band_exit_and_all_mark_smooth_baseline.md`,
  blob `56bc611c05c4d75045a0b37a1f0ff2e354fced1a`.
- BGR27 v2, `alternative_binary_gaussian_remainder_and_moving_label_budget.md`,
  blob `bd492bf2be595774ac9e6634a668012f8a67462c`.
- GGF27 v2, `alternative_expanded_gray_gaussian_fine_faces_and_exit_current.md`,
  blob `1586efce4a48fbcfa1844ca5ee67918e88cb2065`.
- BSC27 v1, `alternative_coefficient_bit_score_gaussian_overlap_countertest.md`,
  blob `e75cb8bc2feddc02a91a5f5df781fd7a7b57de7f`.
