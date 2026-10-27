# Independent audit of the commensurate variable-frame reset ledger

Date: 2026-10-26. Reviewer: `/root/assignment_coupling`.
Result: **NO_GAP_FOUND within the stated full-prior, fixed-quotient scope.**
Frozen source: `commensurate_variable_frame_reset_loss_20261026b.md`,
Git blob `f4d7e7abf4d3123d79be197278225a784dacceec`.
Read in full: the frozen source, MRR, RFJ, and previously audited JRC.

The local/global matrix is correct: subtracting r_j V and r_(j+1)V
from X+rV gives its two rows, and the determinant is
(a_0/a_j)^2 tau_j/T_0>0. An integer matrix of nonzero determinant
defines a surjective finite torus covering. It pushes normalized Haar
measure to Haar, so p(A_j z) is a probability density and all its
Haar L1/L2 integrals agree with the corresponding local integrals.
Its pushforward by A_j is exactly p times local Haar.

The FULL-law approximation is essential and is correctly imposed.
For arbitrary global priors, close local pushforwards do not control
label information in the covering fibers. Under the stated stronger
approximation, global translation convolution takes p(A_j z) to the
pullback of the local convolved density. This is because A_j commutes
with translations and the global Haar reference is translation invariant.
Markov contraction pays at most delta for each actual prior before
applying the local JRC or MRR reset estimate. No inverse of A_j is
assumed, and no lift-cell information is silently discarded.

The reset component on [P_j,2P_j] has exactly the asserted rate.
Its finite asymmetric removal needs the compensating drift specified
in the source. Common global quotient periodicity supplies one residual
Markov family across the changes. A deterministic piecewise-constant
rate gamma has last-reset weight
gamma(r) exp(-integral_r^b gamma), with the full actual prior at r.
On an interval of length at most h, TV contraction and monotonicity
give the lower bound exp(-||gamma||_infinity h) times the integrated
reset loss. Telescoping and h decreasing to zero proves CVF3. The
finitely many positive finite rates make this passage legitimate even
when their sizes differ greatly. No derivative of TV is required.

On each central third, the local normalized time spans [1/3,2/3].
Axial nonresonance gives its pointwise reset bound; the fixed-orientation
vector estimate gives its average bound with factor tau_j. Since the
physical rate is constant within that window, both give exactly the
weighted sum in CVF4, with no window-count factor. The final distance
lower bound implies D(r)>=1-e throughout the read and
D(S)-D(S+T)<=e. Thus e+q<=1/2 yields
e>=sum_j gamma_j tau_j/6 as stated.

The maximal estimate is applied to the entire physical interval
[0,S+T], from the same deterministic initial velocity. Consequently
both populations lie in the same deterministic velocity interval of
radius R=A(S+T)^(1/sigma) with probability at least 3/4. At every
admitted central age, the local angle U_j-W_j equals tau_j V/a_j.
For axial products its exact Haar law follows from exclusion of all
nonzero modes (k,-k), by the same dominant-digit proof as JRC. If
tau_j R/a_j<=pi/4, the actual angle occupies an arc of Haar mass at
most 1/4 with probability at least 3/4, contradicting delta<1/2.

For vector products, every nonzero support frequency has norm at least
3n_*/4>sqrt(2), so its (1,-1) coefficient vanishes. Actual expectation
of that unit-modulus character has magnitude at most 2delta. Confinement
with tau_j R/a_j<=pi/6 gives, after rotating the deterministic center,
real part at least (3/4)cos(pi/6)-1/4>0.39, contradicting
delta<=1/16. The positive-length central third supplies an admitted
age in every window, hence each gamma_j>=c/(S+T). Substitution in
the ledger proves e>=c T/(S+T).

Terminal decoding moments also pass through the covering by Haar
integration, so the final digit-count consequence is valid. The
constant does not depend on covering degree or the number and lengths
of windows. The result remains restricted to a global unstopped common
Markov quotient, fixed global torus, full pulled-back prior approximation,
and the stated per-window orientation restrictions. It gives no theorem
for arbitrary scale changes, hidden physical cells, local killing, or
general correlated phase laws. No source repair was needed.
