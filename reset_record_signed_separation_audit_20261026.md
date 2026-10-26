# Independent auxiliary audit: offset-record separation and zero-offset roughness

Date: 2026-10-26. Reviewer: `/root/clock_variance/receiving_energy`.

```text
CANDIDATE_VERSION:
  reset_record_signed_separation_20261026.md
  Git blob 0cc4286e4b8afcc8012ba0ce7740005fea44bf5e
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate agent review requested by /root and the source author. Complete
  RSS1--RSS5 read and reconstructed. Complete OCG and PAT sources, GSF1--3,
  and the invariant-measure dependency had been independently reconstructed
  by this reviewer during the preceding auxiliary audits. Reviewer did not
  author these constructions. This is not formal verification or a fresh-
  context whole-target audit.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked high-probability structural retuning of OCG; forward offset
  feedback; actual focused unchanged coordinate; explicit signed cosine
  separation and TV lower bound for offset-target successful records;
  deterministic-start extraction; zero-offset INDIVIDUAL marginal
  translation failure for the high-probability RSS1 variant.
  Not established: zero-offset DIFFERENCE separation; a fixed-window or
  fixed-count crossing obstruction; opposite near-extremal solution values;
  a violation of the actual solution-specific comparison or target Holder
  theorem. The structural retuning in RSS1 is part of the scope.
VERDICT: NO_GAP_FOUND
ISSUES:
  No material gap found. The zero-offset claim is understood for the
  explicitly retuned RSS1 version of the OCG construction, not as a new
  claim about an unchanged numerical choice of its earlier constants.
MOST_FRAGILE_STEP_RECONSTRUCTED:
  The half-period target offset flips the high-frequency cosine exactly.
  Record displacement errors cost only O(theta), while the unchanged
  coordinate's focus bias remains at least 3b/4 under the joint controls.
  Restricting to the high-probability successful event loses at most four
  times its failure probability, leaving a fixed positive signed gap.
SOURCE_AND_HYPOTHESIS_CHECKS:
  geometric_shell_focus_integrability_20261025c.md
    1e212dc58dc9425eef19c04ab04c1bd068d9f6f1 (GSF1--GSF3 used)
  invariant_measure_probe.md
    f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676
  one_coordinate_geometric_steering_20261026.md
    0d7cdbfeb77664d6d9e3ed111b870007e93ef84b
  reset_translation_positive_age_obstruction_20261026.md
    cited original 7a9fbb42678af36ea624e37cff9afbe8e5a526ff;
    separately audited repaired c0fed2cf8e7cb3fc0297cc81962022a01eb04d4f.
  RSS itself explicitly includes the global-coordinate continuation repair.
  Exact target read in checkpoint.md; no target resolution follows.
```

## 1. High-probability steering and offset sign

Shrinking the structural r_0 can make the global and stage-local original
noise failure sums at most epsilon_*/4 each. The new stage rate gives
failure epsilon_* 2^(-k-5), summing to at most epsilon_*/16. Choosing
the final coefficient with exp(-kappa/4)<=epsilon_*/4 yields total
failure at most 13epsilon_*/16. The final-event estimate can be expressed
through the independent final exponential threshold, without an invalid
independence claim involving the noise event. These changes affect only
structural constants in OCG's contraction and logarithmic entropy sum.

For forward transport, Y=X_0-X_1-d has derivative V_0-V_1. Setting the
controlled receiving center to V_1-Y/(remaining time) therefore gives
W=-Y/(remaining time)+error and cancels Y at the endpoint. This is the
correct sign-reversed counterpart of OCG. The fixed offset does not
translate either kernel: every jump intensity is evaluated at the actual
position and velocity. The initial offset-distance hypothesis is the only
changed geometric condition, and the proposed mixed starts satisfy it
for sufficiently large J because d_J tends to zero.

## 2. Unchanged focused coordinate and the half-period test

The actual focusing kernel has the same finite-shell construction and
ellipticity as PAT. Its focus coordinate on the circle has generator
((G-t)/a)^sigma M_J. Coordinate 1 receives no controls, so its globally
continued original focus variable retains the invariant modulo law even
when coordinate 0's control reads it. This gives the individual-frequency
expectation E psi_J(X_1(G))>=3b/4. The explicit continuation on failed
paths is essential for using that unconditional expectation; it makes
no invariance claim for a commonly killed marginal.

Since d_J=pi a/L^J, psi_J(x+d_J)=-psi_J(x), and its derivative is at
most pi/d_J. The final successful hazard enforces offset error below
rho_J=theta d_J for every successful record, hence full positional
distance less than l_J=2d_J whenever theta<1. Its final time window
has length rho_J/4 and its rate is structurally O(1/l_J). The entropy
is O(log(1/l_J)); the control count is O(log log(1/l_J)).

On the full good event, the unchanged position moves by less than
3rho_J/16 after G. The two Lipschitz errors are therefore
3pi theta/16 and 19pi theta/16. Subtraction yields the exact combined
error (11pi/8)theta in RSS3.3.

## 3. Signed expectation and variation lower bound

Let D be the difference of the two record tests. It is bounded by two
in absolute value. On B_J it is at least 2psi_J(X_1(G))-Ctheta.
Writing the expectation on B_J and its complement shows

    E[1_success D]
       >=2E psi_J(X_1(G))-4P(B_J^c)-Ctheta.

The factor four accounts for both restricting the focus test and the
possibly negative successful-record contribution off B_J. With
epsilon_*=b/64 and theta<=b/(16pi), the lower bound is at least

    (3/2-1/16-11/128)b>b.

The test has supremum norm one, so this is a valid lower bound for the
full total-variation norm of the two finite successful marginals. Their
equal masses and common clock/U coupling are retained. The offset is
small in Euclidean distance but remains half a period of the selected
test, which is exactly the mechanism of the separation.

The mixed expectation is the average of the deterministic-pair
expectations for the same kernel and protocol. A positive uniform lower
bound therefore supplies at least one admissible deterministic pair
(or the stated arbitrarily close version). All support and entropy
bounds are uniform over the mixed starting region and are inherited
by that pair.

## 4. What the zero-offset refinement proves

With zero offset, the high-probability RSS1 protocol can be combined
with the GSF concentration set instead of the half-period test. Its
focus probability is at least kappa_0, its successful good event loses
at most epsilon_*<=kappa_0/8, and its post-focus displacement and pair
separation are bounded by structural multiples of l_J. PAT's choice
l_J<=ab/(16D_J) therefore puts both successful positions in the same
vanishing spatial set, with mass at least 7kappa_0/8. The convolution
argument proves failure of a uniform individual translation modulus.

It does not prove that the two zero-offset marginals differ: equally
rough marginals may agree. The source preserves this distinction.
Neither the cosine test nor the concentration indicator is an actual
near-extremal solution of the target PDE. The source's explicit
velocity-independent cosine candidate would require an unbounded
transport source, so it supplies no missing target counterexample.
