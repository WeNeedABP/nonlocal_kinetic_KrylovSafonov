# Independent reconstruction of the entropy moving-cutoff reduction

Date: 3 November 2026. Reviewer: `/root`.
Candidate: `defect_entropy_moving_cutoff_residual.md`, exact Git blob
`badd6e46f0e7380cf14d952d7efcbc87311aee0f`.

**Verdict: NO_GAP_FOUND within the stated scope.** I read and reconstructed
EMR1--7 in full. This is written mathematical scrutiny, not formal
verification. The author supplied the candidate after independently
proposing its entropy and moving-cutoff refinement. I previously helped
derive HIE, but did not supply the new EMR derivation. The inherited MRP
input and PSC derivative estimate were previously checked from their
complete source arguments; this audit does not assume a new density,
Markov selection, or absolute action budget.

## 1. Actual positive color and source ledger

For either immutable initial color, the wrong-color process is bounded
between zero and one and has the actual decomposition C=C0+N+A, with
continuous predictable finite variation A and m+S=O(alpha). Consequently
ECt<=m+S at each deterministic time. Clipping is performed on the already
realized original profile; its source is not asserted to have a classical
pointwise density. The physical receiving values remain literal values
of this same clipped field at the unchanged source position.

The regularized entropy has second derivative 1/(r+delta), nonnegative
value bounded by r log(1+1/delta), and bounded derivative. Its exact jump
remainder is at least (C'-C)^2/[2(delta+C+C')]. Applying the convex
semimartingale identity retains the nonnegative continuous martingale
bracket and pays the signed continuous source by S log(1+1/delta).
The terminal entropy costs at most (m+S) log(1+1/delta). This gives
EMR8 with its factor 2(m+2S), including all receiving overshoots.
There is no jump of A and hence no omitted source POSTvalue product.

## 2. The receiving-mass bootstrap is not circular

On a deterministic mark region with finite dominating total intensity
A_E, absolute receiving work B_E is finite before any inequality is
used: |C'-C|<=1 gives B_E<=A_E. Weighted Cauchy--Schwarz gives

    B_E^2 <= D_delta E integral_E (C+C'+delta) k nu dt.

Use C'<=C+|C'-C|. The departure term is at most
(2(m+S)+delta)A_E by the actual upper intensity, leaving B_E itself
as the receiving correction. Solving the resulting quadratic gives
EMR11. No density of the original law, receiver-row substitution, or
source--receiver symmetry enters. Reflection of marks is used only
at the same fixed pre-source/history, after the literal receiving
bound has been proved. The factor (Lambda-lambda)/lambda in EMR12
is correct.

## 3. Both complete age integrals have the same exponent

For r(h)=rho h^((2-alpha)/(2sigma)), the coarse mark intensity is
C rho^(-sigma) times integral_0^1 h^(-1+alpha/2) dh, hence finite
and equal to C rho^(-sigma)/alpha for each alpha>0. The fine
second-difference response is bounded by the global PSC estimate
C h^((alpha-2)/sigma) r(h)^(2-sigma). Its exponent simplifies exactly
to -1+alpha/2 as well. This simplification does not require r(h) to
lie below the ordinary smoothing scale. The global Hessian estimate
and Taylor formula apply even when their numerical bound is coarse.

With delta=alpha, D_delta=O(alpha log(e/alpha)) and m+S=O(alpha).
The receiving-mass estimate is therefore

    B_E <= C[alpha log(e/alpha)
                   +rho^(-sigma/2) sqrt(alpha log(e/alpha))].

The fine continuation contribution is C rho^(2-sigma)/alpha. All
constants here remain independent of the individual classical
derivatives and of small alpha in the stated fixed range.

## 4. Terminal passage and the exact remainder

The coarse drift of the bounded additive continuation is absolutely
integrable by its finite total mark intensity; the fine drift is
integrable by the displayed Hessian estimate. Localized original
Dynkin can thus pass to the full horizon. The uniform terminal alpha
modulus, shrinking reference increments, absence of a deterministic
terminal jump, and the retained small stable moment of V give the
stated L1 terminal convergence. Equivalently, bounded u plus the
integrable total drift makes the localized martingale uniformly
integrable. No original local law is continued past an unrecorded
exit: the input here is the conservative whole-space MRP realization.

The split Delta u=Delta(u-c)+Delta c is made on precisely the same
moving mark region. On the upper branch the entropy estimate uses
1-c, whose receiving increment is the negative of that of c; the
remainder and terminal reference nevertheless use the common field
c on both branches. This verifies EMR18--19 without changing the
law, the test, the physical clock, or a receiver.

Balancing the last two errors gives
rho=(alpha^3 log(e/alpha))^(1/(4-sigma)), and both resulting powers
are alpha^[2(1-sigma)/(4-sigma)] log(e/alpha)^[(2-sigma)/(4-sigma)].
The leftover alpha log(e/alpha) term is smaller for 0<sigma<1.
Adding the two exact PGC identities and the O(alpha) terminal
wrong-color means gives EMR22 with the sign R1-R0 as stated.

## 5. Limits of the result

The estimate for the original coarse color holds at every stable
order. Its displayed optimization vanishes only when sigma<1.
The signed full-horizon continuation-error contrast is still wholly
unpaid. EMR neither bounds that contrast nor transfers PEV's Haar
mean to the actual occupation. It is a sharper exact reduction, not
a complete proof of the unrestricted target.
