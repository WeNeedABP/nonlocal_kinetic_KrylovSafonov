# Independent composition audit: radial-window variance Holder theorem

Date: 2026-10-28. Auditor: `/root/label_rigidity`.
Result: **NO_GAP_FOUND** in the frozen RWV proof, with the explicitly
identified inherited sharp-profile and communication inputs.

Frozen source: `entropy_approximation_radial_window_variance_holder.md`,
blob `dcb5eaffe46c3680088b57c524be6320218c0a7b`.
The auditor read RWV in full, reconstructed its angular-control delta
directly from RWV3, and reread ARE, AE4--AE5, RWL, and the frozen OCM
proof. OCM `068d2fd8522ac6671baa878b2fabea2983697aa6` was independently
audited earlier in `label_rigidity_original_classical_row_budget_audit.md`.
The separate angular realization note is not needed as an unaudited black
box here: every changed control step is explicitly proved in RWV3 and
checked below. This does not replace the separate detailed DSC/LSP audits.

## RWA1. The precise restriction and its normalization

Polar coordinates give dmu_c=dq dtheta when w=exp(q)theta. At each base
and direction, the radial mean is the unique least-squares constant on
the finite q interval. It is jointly measurable, lies in [lambda,Lambda],
and is antipodally symmetric because the original multiplier is even.
Integrating the optimized directional costs over the sphere is equivalent
to minimizing over even angular reference functions. The displayed mean
provides the minimizer directly, without any abstract selection theorem.

The longer-window class is contained in the shorter-window class with
the SAME budget: embed the shorter interval in a longer one, use the
longer angular mean as competitor, then minimize separately in direction.
The condition is invariant under kinetic dilation because dilation only
translates q. Galilean/base changes do not alter q or theta.

The added condition restricts radial variation alone. Persistent angular
variation incurs no cost, and the source correctly credits the inherited
angular theorem rather than claiming that zero-variance case as new.

## RWA2. Compact angular controls and lower semicontinuity

The bounded even angular fields form a weak-star compact metrizable subset
of L_infinity(S^(d-1)). The sphere's L1 space is separable, including in
d=1 where the sphere consists of two points. The original multiplier
space U is compact metrizable under the already checked finite-m weak-star
topology. Their product is therefore an admissible relaxed-control space.

On each fixed annulus E_R, the radial lift of A is weak-star continuous:
integrating an L1(dmu_c) test in q produces an L1 angular test. The
coefficient k converges weakly against the same tests because m and
dmu_c have bounded density ratios on E_R. Every L2(dmu_c) test there is
L1(dmu_c), so the difference k-A(theta) converges weakly in L2. Its square
norm is lower semicontinuous. The sublevel set is also convex.

Choose the ONE original centered-window angular mean A_j(z,theta).
Its variance on the entire normalized window is <=B. Every fixed E_R
lies inside that window for large j, so it has cost <=B with this same
A_j. There is no incoherent choice of angular references separately for
different annuli.

After OCM's fixed-lambda replacement below delta_j, each fixed E_R is
eventually unchanged. Hence its constraint still holds for the ACTUAL
paired cutoff controls, even if the entire centered-window budget no
longer does. No relationship between delta_j and exp(-L_j/2) is required.
Extending both fields by lambda outside the equation region makes the
constraints automatic there. The fixed-j phase-density argument from
OCM continues to pay null base repairs and the original almost-everywhere
PDE; it does not depend on the retained reference coordinate.

Weak limits retain each closed annulus sublevel set. Their countable
intersection, followed by increasing annulus exhaustion, gives a global
budget <=B for almost every limiting relaxed control. Predictable
barycentering preserves the same budget by joint Hilbert-space Jensen.
The angular barycenter has a jointly measurable predictable representative
by finite angular partitions/countable dual differentiation, exactly as
for the kernel. Bounds and evenness survive. There is no claim that the
reference depends only on the current state.

## RWA3. Both compactness limits retain the right information

Negating the existential Holder statement supplies failures for every
finite L and every positive exponent. Fix alpha<beta/4 first. STF2 says
a uniform same-time alpha estimate would imply a positive Euclidean one,
so choose a sequence L_j->infinity whose normalized same-time alpha
seminorms diverge. All STF compactness is performed at this FIXED alpha.

After the exact normalization, the original condition holds on the
centered window because it held on every original window. The angular
control delta in RWA2 can therefore be attached to OCM's already checked
direct classical realization. The generator still depends only on k;
enlarging the control space changes neither the test martingale proof,
the original receiving-tail payment, the overshoot/UI argument, nor the
exact sharp profile u_alpha realized in the limit.

For each alpha this supplies an actual law with global B and the compact
tagged initial law from DSC. STE and the martingale/clipping identities
give the O(alpha) source, bracket, and label budgets with uniform
constants. Only now is alpha sent to zero through LSP.

The ORIGINAL paired angular/kernel controls must remain in that outer
limit even though the residual generator uses k-j. The fixed correction
j is bounded and even, so it does not change controlled-generator
continuity. The original global sublevel set is closed by its countable
annulus characterization. Its outer weak limit and predictable barycenter
therefore retain B, giving exactly

    k_res(w)=A_t(theta)-j(w)+r_t(w),
    int |r_t(w)|^2 dmu_c(w)<=B.

There is no hidden prelimit global-budget claim and no exchange of the
two limiting procedures.

## RWA4. The analytic input matches the residual law

ARE uses one common triangular smoother for both contributions. AE4's
integrated directional posterior estimate pays the angular field. The
same smoother's vertical score bound pays the real increment-indexed
remainder by EAD3's original-label second moment, whose h integral is
C min(1,|w|^sigma). Thus global B gives uniform conditional restart
entropy on every rescaled cylinder. The correction -j is deterministic
in the observation variable and has zero posterior displacement.

The full residual kernel remains even and between lambda/2 and Lambda.
These are exactly the stable bounds, angular bound, deterministic-correction
bound, and global remainder hypothesis required by ARE6. Its deterministic
restart/TFS/density-cylinder argument therefore excludes the exact spatial
label supplied by LSP. The contradiction yields some finite L_*, positive
gamma_*, and finite structural C_* for the stated radial-window class.

The proof allows arbitrary measurable base and angular dependence and
infinite total radial variance over all radii. It does not cover arbitrary
radial activity at every scale: the required finite-window budget does
not follow from ellipticity. The unrestricted authoritative target remains
unresolved.
