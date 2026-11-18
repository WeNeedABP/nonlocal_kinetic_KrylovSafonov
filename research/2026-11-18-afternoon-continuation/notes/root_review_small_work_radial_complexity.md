# ROOT-HSX30-A1 — Audit of the lacunary selected-row construction

18 November 2026. Reviewer: `/root`. **NO GAP FOUND in the snapshot and phase-kernel statements.**

Source: `forecast_small_work_selected_row_hilbert_complexity.md`,
blob `c6898e71fe80970d1a7b543641127421af7fdae3`, read in full.
This review does not certify a future solution, exact anchors, or a
counterexample to the target.

## 1. The finite smooth construction

For c_j=C_* K^(j-1), n_j=n_* L^(j-1), the sums controlling height,
first derivative, and absolute stable curvature have respective
geometric ratios K/L^2, K/L, and K/L^(2-sigma). The assumed bounds
make all three uniform in N. The stable scaling of each cosine gives
the curvature estimate alpha^2 C_* n_*^(sigma-2).

The nested target-arc construction is valid for each finite N: choose
a target center strictly inside the previous arc, then retain a
smaller arc. A sufficiently large fixed integer L works at every
stage. Every sign vector therefore has a positive-measure phase cell;
their masses need not be uniform. On w in [1/n_j,2/n_j], the own mode
has magnitude at least 0.9(4/pi^2)c_j. The lower modes cost at most
c_j/(K-1), and the higher modes at most
4c_j(K/L^2)/(1-K/L^2). These leave more than c_j/4 and preserve the
desired sign. The stated tanh saturation and both fixed ellipticity
intervals follow.

The two-plateau common field retains its nonzero G alpha background.
Its velocity second differences are independent of the spatial
plateau. With the prescribed original material jet, direct subtraction
of the ORIGINAL row and the two actual selected rows gives exactly
the nonnegative clocks (2 Lambda-lambda)/4 and lambda/4 times the
complete integral of delta^2 W tanh S. This also checks their signs.
The full stable tails remain in these integrals. The upper modulus
uses only the uniform height margin and first-derivative bound, so G
can be chosen independently of N. It is not an anchor equality.

## 2. The lower bound is intrinsic

Band averaging with dw/(w log 2) and Fubini permit choosing one phase
point in every positive-measure sign cell where the proposed
representation and its remainder bound hold. Let P remove the
constant column vector. Then E<P epsilon,Q_epsilon> is at least
a(N-1)-(a/32)sqrt[N(N-1)], hence at least 3a(N-1)/4 for N>=2.
The arbitrary phase-dependent angular term is annihilated exactly;
the deterministic baseline has zero sign expectation. The Hilbert
term is at most BR sqrt N and the remainder at most
sqrt(N-1) sqrt(E/log 2). Squaring after division by sqrt(N-1)
proves a^2(N-1)<=C[(BR)^2+E] for every alternative factorization.

The proof therefore goes beyond inspecting the displayed Fourier
expansion. It correctly applies to the original comparison row as
well as the selected row, with their respective fixed amplitudes.
For a deterministic GHR envelope, the small-mark GHR weighted square
integral dominates this logarithmic-square budget on the extracted
bands, so that corollary is also valid.

## 3. Essential limits

The conclusion is an almost-everywhere PHASE-KERNEL lower bound.
It is not a lower bound for the occupation-weighted norm of an
arbitrary actual law, since that law might miss some sign cells.
No uniform cell probability is asserted. The material equation is
specified at one time only; bounded future evolution and the required
research anchors are absent. Thus small instantaneous native work
does not imply a structural coefficient budget, but additional actual
time evolution remains a possible source of a usable budget.
