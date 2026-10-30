# Audit of sparse and Osgood moving-hyperplane exclusion

Date: 2026-10-30. Reviewer: /root/scalar_defect.
Candidate: cutoff_sparse_hyperplane_exclusion_all_dimensions.md,
11169960ee326f45097f1dff5d8167f3aad8ee2a.
Verdict: NO_GAP_FOUND at the stated partial-carrier and bounded-reset scope.

The complete candidate and SPG were read. OGE and the original rare-
annulus calculation were independently derived earlier; CVR was audited
separately. The complete pinned RHE and CHE sources were also fetched and
read, at 61166efc0d4d9666c7e2b7170fdff03200d849e3 and
c2b937db0c4377900be9f8954382ca8ccc81aa7e. Their prior strict and
little-critical scopes are represented accurately.

## SHA1. Varying normals on a partial carrier

The reference point chosen from a fixed dense sequence in E is measurable
from the annulus-start history. An empty reference causes no gap: on a
successful trial and a good future event, the terminal position lies
strictly inside the open reference ball, so membership in E would force
one dense-sequence point in that ball.

When the reference exists, choosing one of the two marks +/-R n_0 makes
the initial scalar residual at least R. The original stable lower bound
gives the same desired-jump probability in every past-measurable unit
direction. The total multiple-large-jump and small-martingale losses are
the unchanged O(q^2 eta^(-2sigma)) and O(q eta^(2-sigma)/delta^2).
The direction does not depend on future marks or the terminal event.

On the target velocity bound |V_t|<=B, changing the reference hyperplane
to the terminal one costs precisely

    B|n(X_t)-n_0|+|c(X_t)-c_0|
        <=Omega_B(2hR)<=R/8.

The selected residual after velocity error is at least R-3delta R.
This leaves a strict positive gap. No bound on the starting velocity
or on c itself is required; the bounded quantity is the terminal V in
the normal-change error.

## SHA2. Predictable finite resets

An added reset component of total predictable rate <=Q need not be
independent of the stable component. Subtracting the probability of any
reset during a trial loses at most Qh, whereas the desired original
stable event has probability at least cq. The ratio of this loss to q
is QR^sigma, tending to zero. Discarding finitely many scales therefore
retains a fixed positive fraction of cq without conditioning the stable
noise on an artificial reset-free law.

For the future interval, the union bound gives the stable maximal term
C delta^(-sigma)h_next R^(-sigma) plus Qh_next. Both are paid in the
stated order of choices. The uncompensated reset convention is retained;
the no-reset trial and future-good bound are enough for the exact
position/velocity increment estimates even when reset marks have no
moments. No additional continuous velocity drift is inserted.

The terminal event belongs to F_(t-) because all compensators have no
deterministic-time atom and X is continuous. The conditional terminal
martingale therefore converges to its indicator. Adapted iteration of
the trial lower bounds produces infinitely many successes, without an
independence assertion. On each success the conditional terminal-event
probability is at most one half. This reconstructs the contradiction.

## SHA3. Scales, closure, and population transfer

The sparse construction R=A r^(1/(1+sigma)), h=r/(4R) has constant
q=1/(4A^(1+sigma)), and a subsequence provides the required temporal
separation. OGE's general concave construction applied to omega(2r)
pays the factor two in the restricted hyperplane modulus. Its boundary-
term and clipping arguments are not replaced by an unproved majorant.

For bounded nonclosed carriers the sparse estimate gives uniform
continuity separately for n and c. Their extensions to the compact
closure retain |n|=1. Testing the extension at radius r_j/2 uses only
the original estimate at r_j and changes the finite constant by a fixed
factor. Fixed-time application and Fubini do not require a measurable
selection of the auxiliary covers over time.

CVR's spine has exactly the stable component and a finite Gaussian
reset rate bounded by n. Applying this theorem for fixed n and s>0,
then using the bounded positive Feynman--Kac weight and OBS old-cohort
equivalence, transfers zero occupation within the stated population.
The argument uses neither a phase semigroup nor position strong Markovity.

The theorem does not supply a regular normal/center representative for
PSH's arbitrary Borel hyperplane. It also does not claim a quantitative
tube rate merely from a sparse sequence or a general Osgood modulus.
Those limitations are retained throughout the candidate.
