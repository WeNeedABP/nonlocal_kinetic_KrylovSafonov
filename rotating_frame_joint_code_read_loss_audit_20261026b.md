# Audit of the equal-window correlated-code write/read loss

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen source: `rotating_frame_joint_code_read_loss_20261026b.md`,
`48d1730f2e742cc709dbe89781b7d8ec8fd6e633`.
Verdict: **NO_GAP_FOUND in RFJ1--6's fixed-scale equal-window architectures**.

The reviewer read the complete file and reconstructed both the axial
and arbitrary-vector versions against JRC and MRR.

The local phases differ by `tau V/a`. At the next equal window their
coordinates are exactly `(W,2W-U)`. Relative to the first frame the
matrix `[[1-j,j],[-j,j+1]]` has determinant one and integer inverse.
Thus all these frames are automorphisms of one quotient; they preserve
Haar, TV, and the phase Markov property of a common periodic kernel.
They do not resample or erase any physical lift-cell record. The write
before S is arbitrary; only the unstopped read quotient is used.

The physical uniform-increment reset on `[P,2P]`, P=2pi a/tau, is one
constant component throughout the read. Each local central third has
the JRC reset estimate. The central union has length T/3. The integrated
MRR ledger, together with terminal TV at least 1-e and monotonicity of
the full phase TV, gives `gamma T(1-e-q)/3<=e`, hence `gamma T<=6e`
under the stated condition. No loss is charged merely for a coordinate
switch, and no pathwise code-residence premise occurs.

For axial products, absence of every nonzero `(k,-k)` Fourier mode
makes the difference angle exactly Haar. The whole-elapsed-time stable
maximal estimate confines velocity to a radius
`A(S+T)^(1/sigma)` about its deterministic initial value with probability
at least 3/4. If tau/a times that radius were at most pi/4, the difference
angle would place that mass in an arc of Haar mass at most 1/4. Its TV
distance from Haar would be at least 1/2, contradicting the stated
approximation. This proves the missing lower bound on gamma(S+T).

For vector products, MRR's reset multiplier is integrated separately
in each normalized local window. The squared L2 estimates sum as
`J tau=T`, so there is no extra J factor. Time Cauchy--Schwarz gives
the displayed averaged q_bar. Norm lacunarity and n_*>4 exclude the
single Fourier mode `(1,-1)`. Thus the actual difference-angle first
coefficient has modulus at most 2delta. Confinement with tau R/a<=pi/6
would instead give real part at least
`(3/4)cos(pi/6)-1/4>0.39`, contradicting delta<=1/16. This again gives
the same structural lower bound on gamma(S+T). Combining the two
clock inequalities proves `e>=c T/(S+T)` in both versions.

At a paired-product endpoint the explicitly chosen e follows from the
appropriate finite Fourier mean/variance calculation. This yields a
necessary lower bound on `1/(eta^2 N_*)+delta`. The vector version allows
an arbitrary new orientation array at each equal-window boundary, but
holds that array fixed within that window; arbitrary phase shifts within
the window do not affect coefficient magnitudes. These conditions are
correctly distinguished in the source.

This is an actual full-kernel, no-residence correlated-architecture
obstruction after a short write. The fixed spatial scale a, equal
window length tau, one global unstopped periodic quotient, and specified
product priors are essential. General variable scales, physical exits,
nonperiodic coefficients, hidden cell information and arbitrary full-
state decoders are not covered. The original target remains unresolved.

Provenance: the child supplied the integer-frame/low-difference-mode
argument. The reviewer independently checked it after reading the
proposal and suggested appending the per-window vector-product extension;
the child wrote that extension using the already jointly verified MRR
estimate. This review is shared development, not blind discovery.
