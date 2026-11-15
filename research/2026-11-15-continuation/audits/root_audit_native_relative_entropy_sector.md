# Root audit of the native relative-entropy sector ledger

Date: 2026-11-15 UTC. Auditor: `/root`.

Exact source: `../notes/spatial_native_relative_entropy_sector_with_logarithmic_fidelity_cost.md`,
NRE v1, blob `8d185f432e44d26ada0ae25adb15f09420c35fca`.

Verdict: **CHECKED / NO_GAP_FOUND in NRE1--21 in their stated scope.**
The full note was read. The bounded change of ground, native error,
joint Bregman formula, cancellation, and both endpoint estimates were
independently rederived. The earlier exact QSD/GSL/DPR inputs and their
scope were retained. NLA4--5's fixed-stage global derivative bounds were
rechecked through GSL's explicit localization section. The auditor did
not author the new entropy-sector calculation; the finite-measure
entropy-chain identity in NRE21 was suggested by the auditor during
the collaboration, as the source discloses.

## 1. The new law and its occupation are explicit

On the bounded auxiliary shear range, rho_e=g_e/g is bounded above
and below, with finite full natural square jump rate. The potential
difference R_e^q is uniformly bounded. The displayed exponential
rho_e(V_t)/rho_e(v) times exp(-integral R_e^q) is the ratio of two
ground transforms of the SAME original row. Its bounded localization
is a true martingale and gives the asserted complete-path domination.
Multiplying the initial measure by rho_e(v) cancels its denominator
at later expectations. No physical marks, exits, or later product
events are removed.

The original native martingale has jump Delta F. Its covariation with
the ground-change density contributes rho_e^-1 Gamma_q^g(rho_e,F).
Thus NRE5 retains the SAME continuous possibly singular loss K.
Subtracting L_b^(g_e)F and using Gamma_q-Gamma_b=Gamma_(q_e)
gives exactly NRE6--7, including their signs. Original-even b is
bounded, so the existing full curvature controls L_b^gF. The ground
cross term is controlled by the square root of the native bracket.
Bounded path domination pays their full integrated errors and K;
there is no law comparison between the original q and its shear q_e.

## 2. Relative entropy has the correct orientation

For phi(p,q)=p log(p/q), its joint first-order remainder is
q'[r' log(r'/r)-r'+r], where r=p/q and r'=p'/q'. Summing the two
Bernoulli coordinates gives NRE11 and proves joint convexity. The
receiving coefficient is q', as written, not the sending q.

The affine regularization places both Bernoulli coordinates in
[eta,1-eta]. Differentiation in the native F coordinate costs at
most 2 log((1-eta)/eta). The H derivative may be of inverse-eta
size, but it is retained inside the signed generator identity and
is never charged to a native error. This distinction is essential.

For any signed physical row, the joint chain rule contains its
complete receiving-ground Bregman form. Substituting the two field
equations under q^(g_e) gives B_q-B_(q-q_e)=B_(q_e), exactly as
claimed. This is a positive full-mark form because q_e>=lambda.
It does not require a small ellipticity contrast or a density of K.
All native errors have only the first F derivative as multiplier,
so the logarithmic cost in NRE14 is justified.

At each fixed eta and classical stage the remaining second derivatives
of the divergence are bounded. F has the existing actual curvature
and bracket integrability; H has the fixed-stage global derivatives
of NLA/GSL. Small marks are paired, all large marks have their true
ground factors, and the resulting finite bounds remove localization.
These fixed-stage bounds need not be uniform in eta. NRE correctly
claims logarithmic uniformity only for the native error terms.

## 3. Positive source and paid fine face

Replacing F by the source bit costs the logarithmic F score times
the original source fidelity. The sum of the two bit divergences
has minimum 2(log 2-h_bin(eta)) over the common receiving H, and
this is uniformly positive for eta<=1/4. The initial rho_e weight
is exactly the one in the existing positive GSL source kernel.
Restriction to the sufficiently large fixed bounded shear set
preserves its positive compact common floor.

At the final anchor the spatial shear is zero. Convexity in the
second Bernoulli coordinate bounds each bit divergence by its
opposite-endpoint value times |H-i|. Its coefficient is logarithmic.
Adding the F-to-bit replacement gives NRE17. Returning to the
original natural law FIRST leaves rho_e(V_T), a bounded exponential,
and the same full stable velocity average as GSL's terminal face.
The truncated positive auxiliary measure is dominated by that
average. Thus the terminal bound uses the established actual
time-averaged curvature/value payment, not a new sheared-law fidelity.

## 4. Integrated gate and entropy bookkeeping

Integration gives E-B=Z+S+Err. With the source lower bound, terminal
upper bound, and absolute error bound, this gives NRE20 with the
stated sign of Z. The occupied measure really depends on e; removal
of its ground leaves the unchanged source B/g but the real potential
-L_qg_e/g_e. This bounded weight cannot be dropped in a later
posterior or adjoint calculation.

The finite-measure entropy chain rule follows by expanding the two
colored terms, including their linear masses. Observation uses each
measure's OWN conditional parameters. The note correctly retains
the posterior-prior refit and declines to use a potentially infinite
small-mark likelihood entropy as a finite bound.

The sufficient signed absorption remains unproved. In particular,
the stronger positive joint cost and the logarithmic native error
do not by themselves control Z. Choosing eta with
log(1/eta)=o(d_src^-1/2) is legitimate in the stated native limit
order, but makes no missing current estimate true.
