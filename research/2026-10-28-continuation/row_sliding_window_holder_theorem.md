# Holder regularity under a sliding logarithmic square budget in each coefficient row

Date: 2026-10-28. Author: `/root/row_budget`, with the original-coefficient
realization bypass independently identified by `/root`.
Status: complete proper-class theorem candidate; whole-chain audit requested.
This strengthens the common-envelope SLW theorem by allowing the exceptional
increment scales to depend arbitrarily on the base point. It does not resolve
the unrestricted exact target.

## RSH1. Exact theorem, including every additional parameter

Fix d>=1, s in (0,1), 0<lambda<=Lambda, and B<infinity with B>=0.
Put sigma=2s and dmu_log(w)=|w|^(-d)dw on R^d\{0}.
There exist L_*>0, alpha_* in (0,1) and C_*<infinity, depending only on

    d,s,lambda,Lambda,B,

with the following property. Retain every domain, classical convention,
kernel bound, increment evenness, source norm and full receiving-velocity
strip in the exact target `launch_message.txt`. Write

    K(t,x,v,v+w)=k(t,x,v,w)|w|^(-d-sigma).

Assume additionally that there exists a deterministic Borel even function
a:R^d\{0}->[lambda,Lambda], independent of (t,x,v), such that at almost
every equation base (t,x,v),

    sup_(r>0) integral_(r<|w|<exp(L_*)r)
                  |k(t,x,v,w)-a(w)|^2 dmu_log(w) <= B. (RSH1.1)

Then

    ||f||_(C^(alpha_*)((1/2,1) x B_(1/2) x B_(1/2)))
       <= C_* [||f||_(L^infinity(D))+||h||_(L^infinity(Q))].
                                                       (RSH1.2)

The constants are uniform over all permitted baselines a and coefficients
k. No common pointwise increment envelope is required. In particular,
different base points may spend their square budget on completely different
radial and angular sets. There is no physical-variable regularity assumption.

The classical interface is the repository's saved one: local C1 in t,x,
C2 in v, with the required derivatives continuous on compact equation
regions, and bounded measurable exterior velocities. No extension to a
merely conditionally convergent PV notion of classical solution is claimed.

The length L_* is existential. No numerical dependence L_*(B) is supplied.
It is essential that B is fixed BEFORE L_* is chosen; substituting the
unrestricted bound B=(Lambda-lambda)^2 |S^(d-1)| L_* would be circular.

## RSH2. Imported statements and their exact roles

- STF (`same_time_sharp_failure_profiles_20261027a.md`) turns failure of
  every positive exponent in a fixed coefficient class into ancient sharp
  profiles for arbitrarily small alpha, retaining an original normalized
  classical sequence for each profile.
- STE (`sharp_temporal_extension_of_same_time_profiles_20261027a.md`)
  gives the sharp two-anchor range, hence O(alpha) overshoot moments.
- DSC (`direct_same_time_contact_overlap_reduction_20261027a.md`, DSC3)
  gives common compact initial receiving fibres with O(alpha) tag deficit
  and spatial separation bounded below structurally.
- ROR (`row_original_classical_martingale_realization.md`) realizes each
  sharp profile using ITS ORIGINAL CLASSICAL COEFFICIENT SEQUENCE, retaining
  its row-window budget and obtaining MRP's O(alpha) clipped source/energy.
- LSP (`limiting_spatial_label_partition_20261027a.md`) turns such actual
  sharp near-binary laws into a limiting nontrivial immutable Borel spatial
  label after removing one fixed finite testing channel.
- RWC (`row_window_relaxed_control_compactness.md`) carries increasing
  row windows into a global square budget along the SAME actual limit.
- RGL (`row_global_budget_label_rigidity.md`) excludes that label under
  the global budget. Its analytic input is actual-law entropy EAD; its
  geometric input is CB2 open-box support, not endpoint smoothing.

DSC's proof may use unrestricted viscosity approximation to prove an
intrinsic statement about the profile u. That is harmless here: none of
those auxiliary DSC kernels is used to realize the actual law in ROR.
By contrast, substituting unrestricted MRP/TVA for ROR would lose the
row class and invalidate this proof.

## RSH3. The exact contradiction sequence

For L>0 let C_L(B) be the class in RSH1 with L in place of L_*.
Suppose no finite L admits ANY uniform positive Euclidean Holder estimate.
Choose L_n->infinity and fix once

    0<beta<min(1,sigma),
    0<alpha_n<min(beta/8,1/n).

For each fixed n the C_(L_n)(B) class has no positive uniform estimate.
By STF2, a uniform same-time estimate of exponent alpha_n would imply
a positive Euclidean estimate. Thus that same-time estimate fails.
Apply the weighted sharp blowup STF3--5 to a classical failure sequence
inside C_(L_n)(B). The rescaled baseline becomes a(r_j w); Galilean
translations affect only the base variables. The logarithmic measure
is dilation invariant, so the row constraint is unchanged.

Obtain an ancient profile u_n with exact sharp same-time alpha_n modulus,
two cap-time anchors of values zero and one at unit kinetic separation,
and the original normalized classical sequence retained. STE and DSC
apply with constants independent of n,L_n,B. In particular choose the
initial mixture with tag probabilities 1/2, spatial positions 0 and x_n,
and the SAME fixed compactly supported receiving-velocity density, with

    c_*<=|x_n|<=1,
    E|u_n(0,Z0)-I_n|<=C alpha_n.                       (RSH3.1)

Apply ROR to that original classical sequence. It gives one actual law P_n
with the exact martingale u_n(-t,Z_t^n), stable bounds lambda,Lambda, and
one deterministic baseline a_n such that every used control obeys
the L_n-window square budget B. Clipping the profile yields precisely
LSP1's continuous field, its sharp modulus, its O(alpha_n) mean deficit
and continuous BV source. Stable moments and the compact initial mixture
supply all tightness constants uniformly in n.

## RSH4. One actual limit has both a visible tag and a global row budget

Use LSP's fixed finite positive even channel J(w) and its no-selected-jump
change of law Q_n. Define j(w)=J(w)|w|^(d+sigma). Subtract j from both
the control and its deterministic baseline. These remain in
[lambda/2,Lambda], and their difference is unchanged. Every L_n-window
budget is therefore still B.

Take a joint subsequence of the tag, actual path, deterministic baseline
and relaxed controls. LSP's proof uses precisely this type of joint limit;
retaining the extra baseline variable does not change any risk convergence.
RWC's closed-support and barycenter argument gives one deterministic a,
one actual predictable control k_t and

    integral |k_t(w)-a(w)|^2 dmu_log(w)<=B
                                    for dt times Q-a.e. (RSH4.1)

The law remains conservative, stable comparable with lower lambda/2,
and has the uniform initial moment. Along the SAME limit law, LSP gives
a Borel chi satisfying

    I=chi(t,X_t), dt times Q-a.e.,    Q(I=0)=Q(I=1)=1/2.
                                                       (RSH4.2)

There is no pointwise limit of Borel state coefficients and no selection
of a new unrestricted Pucci kernel. The control/baseline square constraint
passes as a closed convex condition on relaxed control occupations.

## RSH5. Actual entropy and positive-volume communication contradict the tag

RSH4.1 is exactly RGL1.1 with parameters lambda/2,Lambda,B. Its rank-one
baseline plus square remainder lets EAD bound actual full-phase occupation
entropy. The global logarithmic budget is invariant under all kinetic
dilations and remains true under actual conditional restarts. Thus RGL2
has one uniform normalized occupation modulus at every small scale.

RGL3 combines that modulus with a density point of any positive-volume
future spacetime set, a short-time confinement estimate, and CB2 access
to an open starting box. It proves strictly positive occupation of that
set from either initial tag branch. Conditioning on the earlier history
is justified by actual martingale disintegration; Markov uniqueness is
not used.

The I=1 spatial occupation is absolutely continuous and has positive
mass on each positive subinterval. Its carrier {chi=1} therefore has
positive Lebesgue measure there. RGL3 applied to the I=0 branch forces
positive occupation of this same carrier, contradicting RSH4.2.

Hence the supposition in RSH3 is false. Some finite L_* admits a uniform
positive Holder exponent and finite constant. This is RSH1.2, with exactly
the stated allowed parameter dependence.

## RSH6. Scope and useful examples

At the SAME window length and budget, SLW's common-envelope hypothesis
implies RSH1.1 by pointwise domination. The two existential length thresholds
need not coincide; the present statement removes the common-envelope
requirement at its own sufficient length. It also permits,
for example, one full-amplitude logarithmic annulus per base whose radial
location is an arbitrary Borel function of that base: the row budget is
at most its fixed logarithmic width times
(Lambda-lambda)^2 |S^(d-1)|, while a common pointwise envelope can cover
every scale. The total budget of each such row is finite in that example;
infinite rows with sufficiently separated base-dependent bands are allowed
as well when their L_*-window occupancy is bounded as in RSH1.1.

This theorem removes the common-envelope restriction of SLW. It leaves
the unrestricted target open: arbitrary coefficients may have full
amplitude roughness on every logarithmic scale of every row, with no
uniform fixed B on the required long window. No threshold estimate on
L_*(B) is established that would include those kernels.

Verification requested: whole-chain written reconstruction of ROR's
original-law/essential-source interface, RWC's closed constraint passage,
RGL's conditional communication, and the quantifiers in RSH3. A written
audit is additional scrutiny, not formal verification.
