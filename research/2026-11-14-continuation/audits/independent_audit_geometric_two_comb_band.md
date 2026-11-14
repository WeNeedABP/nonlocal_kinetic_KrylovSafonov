# Independent audit of the geometric two-comb age band

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.
Verdict: **PASS within the stated frozen one-step scope.**

Audited source: `../notes/geometric_graph_rounding_has_a_uniform_two_comb_age_band.md`,
GLB version 1, exact Git blob
`1940a0917f861d0bbc3a0d180acc9c601ddd9390`.

This is an independent reconstruction of the local proof, with shared
design provenance: this auditor proposed the global recursive graph;
the source author supplied the short fixed-parent phase blocks and the
global density comparison. The audit does not assert that the proposed
recursive stages satisfy the hypotheses; that is checked separately in
the global construction.

## 1. Geometry and normalization

On an old parent with constant C_i, the pre-round map is
(1-r)x+r C_i. A complete grid cell therefore has input length
delta_n/(1-r). At h=(1-epsilon)h_n its image has width
epsilon delta_n/(1-r), density 1/epsilon, and period
ell=delta_n D_epsilon/(1-r), where D_epsilon=1-r+r epsilon.
Its mean density is exactly 1/D_epsilon for both colors. Rescaling
the full stable convolution by ell gives precisely GLB8. The fair-bit
factor 1/2 in GLB9 and the common mean factor 1/D_epsilon in GLB13
are both necessary and both retained.

The circle gap is nonnegative by stable data processing. Its strict
lower bound on phases [1/3,2/3] follows from the nonzero first Fourier
coefficient of the tooth convolved with the fine stable kernel, a
uniform upper density bound, and a positive uniform component in the
additional stable convolution. The parameter ranges used for these
three bounds are compact, uniformly for 0<r<=1/4.

## 2. Every discarded sign is paid

The old unrounded output maps are monotone degree-one lifts with
slope D_epsilon and positive jumps. Their parent-image unions have
length D_epsilon, so the common complement has length at most 2r.
The rounded output maps have slope epsilon and positive jumps;
their full circle densities are bounded by 1/epsilon_0. Stable
convolution preserves this bound, including on the old-parent gaps.

Away from O(delta_n) old-parent endpoint strips, the unblurred
rounded density is the displayed complete local tooth pattern.
Keeping a local convolution radius R delta_n costs endpoint length
O(R delta_n/delta_prev); the complete omitted stable tail costs
O(R^(-sigma)). The same upper bounds control both the actual and
comparison densities. This proves a GLOBAL L1 estimate at each
amplitude, including O(r) old gaps. The bounded binary perspective
is globally Lipschitz in its two color measures, so the source does
not discard a possibly negative potential-density difference.

On each common parent overlap, the two local densities have the
same period and their exact sum remains the posterior denominator.
Removing incomplete periods costs O(ell) per overlap, hence
O(delta_n/delta_prev) in total. This verifies GLB12--13 and the
normalization repair identified during the collaborative derivation.

## 3. Fixed-parent phase sweep

Old-parent output endpoints move with speed at most
h_n sup_i ||v_i||_infinity in epsilon. A block of length K rho_n
therefore requires only O(K delta_n) endpoint strips. On its retained
outputs, the same parent constants C_0,C_1 remain valid throughout.

Solving the old unrounded map at a fixed lifted output f gives
C_i=f+h_prev D_epsilon v_i(x_i). Since the two velocities are
uniformly near 0 and 1, C_1-C_0 is positive and comparable to
h_prev D_epsilon. Differentiation of the unwrapped relative phase
gives exactly

    phi'=-r(1-r)(C_1-C_0)/(delta_n D_epsilon^2)
        =-[(1-r)/D_epsilon]
                   [v_1(x_1)-v_0(x_0)]/rho_n.

Its sign is fixed and its speed is comparable to 1/rho_n. A fixed
large K forces multiple complete phase periods and a fixed
good-phase time fraction. The excluded area is exactly of the
order in GLB15, and the terminal block remainder is K rho_n.
Thus GLB18 follows by Fubini without any assertion about phase
continuity across parent switches.

## 4. Parameter order and scope

The order K, then R, then sufficiently small r, then sufficiently
small rho_n is consistent. The strict circle lower bound is
independent of these last two choices. The optional uniform-limit
comparison uses the full stable L1 translation bound at scale
delta_n and is valid as stated.

No correction is required. The source proves a frozen one-step
posterior-potential band estimate. Actual kinetic chronology,
native source fidelity, and all-scale likelihood spread are outside
its hypotheses and conclusions.
