# Independent audit of the second dense-packet interaction

Date: 2026-11-01. Reviewer: `/root`, separate from both authors.
CANDIDATE_VERSION: direct_second_packet_occupation.md, Git blob a8f7f0db28dbc23c224318b1baef013b0fd93f3d; geometric input direct_second_packet_geometric_kernel.md, Git blob 309c46384fafc92b311f667b8387c79782d27009.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: complete written-source reconstruction
of both notes, after reading the inherited first-interaction estimate.
VERDICT: NO_GAP_FOUND in the finite second-order statement and its stated
Sobolev/Fourier-tail corollary. No full-series or target audit is claimed.

The variation word has total mass at most q^2 by two nested exact hazard
integrations. Jensen therefore contributes q^2, while the two Fourier
variation bounds contribute epsilon^2. The early-interaction hazard
payment has q epsilon=epsilon^2/a0, which is legitimately absorbed in
its stated a0-dependent constant.

For a positive early free time, the free factor controls both translated
spatial and velocity frequencies. On |xi|~R, the final h-line integral
has coefficient xi and supplies R^(-1), including its dh scaling. The
translated spatial exponential then integrates uniformly in its shift.
The remaining middle flight has the normalized fixed parameters M,N.
For small normalized time, affine coercivity gives
exp[-c tau|M|^sigma-c tau^(1+sigma)|N|^sigma] times
(|M|^sigma+tau^sigma|N|^sigma+1) after the stable mark integral.
Each term has a uniform time integral. The large-time endpoint bound
instead gives C/tau and hence exactly one logarithm.

The dk and stable-mark dilation factors cancel. The resulting shell
cost R^(-1)min(|w1|^2 R^(2/(1+sigma)),1)(1+logR) has the stated
stable-integrable outer-mark weight after summing shells. Equivalently,
integrating that mark first gives R^(-1/(1+sigma))(1+logR), which
proves every Sobolev exponent beta<1/[2(1+sigma)]. The two early-time
long-flight cases preserve this same bound or better exponential decay.

MOST_FRAGILE_STEP_RECONSTRUCTED: the order of coefficient integration.
The later time s and its frequencies n1,m1 remain fixed throughout the
earlier k,w2 integration. Earlier frequencies n2,m2 may depend on u=s-k
and w2 and are replaced by a supremum only after the h,xi integral.
Uniformity in the later frequencies is used afterward. This licenses
arbitrary time/mark-dependent dense packets; a simultaneous pointwise
supremum over all frequency data would not prove the assertion.

SOURCE_AND_HYPOTHESIS_CHECKS: exact ODP/BCS Fourier convention, arbitrary
initial phase probability, complete stable measure, both finite variation
budgets, and positive-time buffer were maintained. No Haar start, sparse
spectrum, moment, or phase-density assumption entered. The estimate is
for T^2 F0, not for an arbitrary intermediate characteristic on an oblique
terminal frequency slice. Such a replacement would lose the free-before
damping and is not justified by this proof.

The stronger fixed-order extension in its separate note is outside this
frozen audit. The unrestricted target lacks the absolute Fourier budget;
this audit supplies no extension to it.
