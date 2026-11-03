# Audit of the positive homogeneous-degree floor

Date: 2026-11-03. Auditor: `/root/entropy_gate`.
Reviewed source: `copy_homogeneous_profile_positive_degree_floor.md`,
Git blob `bce0c588fe2736e07aa10a94633621902342516f`.
Result: **NO_GAP_FOUND** in HPD1--7 in its stated scalar, stationary,
global homogeneous scope. This is an auxiliary exclusion, not a proof
of the repository's unrestricted target.

## Primary-source application checked independently

I opened the primary PDF at <https://arxiv.org/pdf/1109.3247>. Its first
page identifies arXiv:1109.3247v2, 16 May 2012. Theorem 5.1, printed page
26, gives interior Holder regularity for the two parabolic extremal
inequalities with a weighted L1 tail norm. The kernel class is defined
in (2.3), printed page 5, and its second difference includes the factor
one half. Choose the theorem's lower order parameter below the fixed
sigma, for example sigma/2. Dividing by positive velocity, or reversing
the x-time orientation on negative velocity, and enlarging its one
ellipticity parameter covers HPD2's stated interval. No coefficient
continuity or translation invariance is required for this estimate.
The homogeneous sub-sigma growth pays its tail norm and time continuity.

## One-scale upper-contact calculation

At the chosen maximum of `v+theta beta`, the patched sum is constant
locally and no receiving value exceeds its contact value. Receivers in
the positive-measure set `{u<=0}` have a fixed negative deficit and
bounded distance from the contact point. Their stable lower-row weight
therefore gives the fixed negative contribution in HPD4. The bump
generator and its drift derivative cost `O(theta(Lambda+B))`.

Clipping only the positive exterior excess changes either extremal at
interior departures by at most `C Lambda tau_0`; the stated tail weight
is comparable there to the displaced kernel. The upper-contact
inequality has the required direction `M^+v+bv'>=-epsilon_0-C Lambda tau_0`.
Its contradiction with the negative maximum calculation is consequently
valid. The contact patch can avoid the good set because the original
value at the contact is strictly positive. Applying the same argument
to -u handles the other measure alternative.

## Centered iteration and tails

Nested containing intervals give exactly
`|m_j-m_l|<=a_l-a_j`, hence
`|u_j(z)|<=2(2|z|)^eta-1` on the intermediate annuli. The integral of
its excess above one is `O(eta)` for eta bounded strictly below sigma.
On the outer region the two contributions are

    C(K/M) r_j^(sigma-eta),
    C[r_j^(sigma-eta)-r_j^sigma].

The second is uniformly `O(eta)` by bounding
`eta(-log r)r^(sigma-eta)`. Thus the tail error is uniformly
`C eta+C K/M`, including j=0. The source after scaling is at most
`D/M`, and the drift coefficient is `r_j^(sigma-1)b(r_j z)`, bounded
by `B r_j^(sigma+1)` on the unit interval. This is the precise reason
the argument still works for sigma<1; it is not a bounded-drift
regularity theorem iterated at arbitrary centers.

The reduced oscillation fits in a nested interval of the next chosen
half-length because `2^(-eta)>=1-theta/2`. This verifies all center,
radius, tail, and amplitude inequalities in HPD4.

## Homogeneous compactness and the final contradiction

The homogeneous profile calculation gives exactly the drift `z^2/k`
and source `(gamma/k)zF` in HPD9 on both half-planes. A profile test
lifts to a valid nearby homogeneous test of U; its nonlocal receivers
on the fixed x-fiber are precisely those of the one-dimensional profile.
HPD2 and the centered lemma together cover the entire compact kinetic
sphere. Uniform sub-sigma growth pays nonlocal stability, including the
single receiving mark landing at the origin, which has zero measure and
is separated from the singular zero increment when the contact is on
the nonzero velocity axis.

A degree-zero limit attains its global maximum on that sphere. The
constant upper test and the positive lower kernel force equality on
its whole velocity fiber. Homogeneity and continuity therefore force
both nonzero velocity-axis values to equal that maximum. Each remaining
half-plane profile has that same limit at both infinities. Any lower
value would attain a finite global minimum, where the constant lower
test has strictly positive minimal nonlocal operator and zero drift,
contradicting the profile inclusion. Hence the limit is constant.
Uniform sphere convergence preserves its nonzero norm and both weak
signs, which excludes a constant limit.

The result rules out arbitrarily small positive degrees in this exact
global homogeneous architecture. It does not provide a quantitative
numerical degree threshold, a time-dependent regularity theorem, or a
reduction of every possible target failure to a homogeneous profile.

## Provenance supplement

The source's provenance-only extension is now frozen at
`181e5251f4d9ec5830596c950295f8a30ade25ca`.
Its mathematical HPD1--6 argument is unchanged. The exact inherited
`../../stationary_holder.md` blob
`6284deb73f74ef832b40ac7e9d3773ce692776c7` and
`../2026-10-28-window/planar_stationary_holder_all_velocity_dimensions.md`
blob `ca515cb48068f2035f7e33d02cae35c98bcd2384` were fetched and read
in full for this supplement. They already establish structural
stationary Holder estimates at arbitrary contrast for bounded
classical extremal solutions, including one active position coordinate
and arbitrary velocity dimension in PSH.

Consequently HPD is not a first exclusion of classical stationary
counterexample architectures or a new general stationary estimate.
The present receipt verifies its exact global sub-stable-growth,
continuous patched-viscosity class with the equation imposed off
the origin, and its centered oscillation and direct compactness
arguments. It makes no unproved classical-to-viscosity or
removable-origin comparison. The source now records precisely this
distinction. The original audit result remains **NO_GAP_FOUND**.
