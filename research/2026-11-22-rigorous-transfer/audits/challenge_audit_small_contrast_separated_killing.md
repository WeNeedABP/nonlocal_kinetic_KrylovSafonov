# Audit of the separated-support killing lemma at small contrast

Date: 22 November 2026. Auditor: `/root/proof_challenge`.

Source read in full: `../notes/communication_small_contrast_separated_support_killing_lemma.md`,
exact **7abbc2c67262b1ffc4e4647376abb12e8dda2501** (SGC35).

**Verdict: NO_GAP_FOUND in the stated scope.** No repair requested.
The auditor suggested the fixed-stage fine-face argument and authored
COL35, so this is a full independent reconstruction of the author's
weak-chain, averaging, and native-instantiation argument, with that
contribution disclosed. It is not a claim of independent origin.

## 1. Weak Gaussian entropy chain

The source-square current formula in SGF retains the bit and every
held row index. Splitting off the same constant floor is legitimate
even when the two color rows differ. No common projected row is needed
for C7.

On a band bounded away from the terminal covariance collapse, the
compact source support gives uniform bounds on each fixed posterior
derivative: derivatives are conditional moments of bounded Gaussian
centres, multiplied by fixed inverse covariance matrices. Convolving
C1 consequently gives a smooth spatial density with a distributional
time derivative consisting of an integrable generator term and a
finite signed measure. The Brier first variations lie in `[0,1]`.

Paired finite mark annuli, time smoothing, and observation cutoffs
therefore justify the chain identity before passage to the full row.
Second-order small-mark estimates are integrable because `sigma<2`;
the outer jump rate is finite. Gaussian derivative bounds permit the
cutoffs to be removed without any unobserved density premise. At a
killing atom, nonnegativity of the two endpoint populations permits
integration along their removal segment; the entropy change is bounded
by the actual removed mass. For a signed-source atom, global L1
Lipschitz continuity of Brier gives the same variation bound.

These observations reconstruct C7, including the actual initial trace.
They do not require the hidden state-dependent rows to be continuous.

## 2. The terminal face and its order of limits

On the fixed interval of terminal parameters, the free-coordinate map
and its inverse have bounded norms. The Euclidean phase gap delta thus
gives a positive uniform gap in free coordinates. The largest covariance
eigenvalue is at most `C theta (T-t)^(2/sigma)`. Nearest-support decoding
then gives C9 for the actual same-time populations at every admissible
Lebesgue time. Its decay beats every fixed power as `t` increases to T.

The experiment-dependent delta is held fixed in this passage. It may
depend arbitrarily badly on alpha and the classical stage. A sequence
of admissible times approaching T is sufficient for the integrated
distributional inequality. If the weighted debit is infinite, C11 is
trivial; otherwise the passage follows by monotone convergence of the
nonnegative weighted debit. The subsequent terminal average ensures
finiteness for almost every T.

The coarse lower bound uses only the declared positive initial masses
inside a fixed compact set. Additional initial mass cannot reduce the
Brier perspective. The integrating-factor calculation is exactly

    integral_(T1)^T2 integral_[0,T) [T/(T-t)]^gamma dD(t)dT
       <= T2/(1-gamma) D([0,T2]).

The SAME D is present for every terminal T. Completion at T3>T2 is
outside this average. No law depending on the terminal parameter is
substituted. These facts establish a positive debit independent of the
live-support gap and the larger experiment-dependent support compact.

## 3. Native physical slices and positive virtual killing

COL35's exact C13 was reopened for this audit. Applied separately to
each own-height IPB experiment, its physical occupation disintegrates
as the actual calendar-time physical population `mu_i(t)dt`. Residual
intervals freeze calendar time; the physical calendar slice is defined
for almost every t. Its mass is at most the initial mass and its live
support satisfies the actual source-box and own-height guards.

The collapsed interior killing is the NONNEGATIVE measure
`kappa_p_noncalendar+kappa_a_tilde`. Virtual residual continuation keeps
the original exit calendar time and x. Its mass equals that of the
actual auxiliary exit. Hence its total interior mass is exactly the
corresponding actual termination probability. The complete original
height estimate still evaluates the TRUE receiver, not the virtual
endpoint. Thus the two uses of the endpoint are consistent, and C18
does not conceal a signed-source or completion-time debit.

For C14, the strict residual reserve is positive, and the residual
row is `epsilon_0 lambda` times a row in the fixed interval `[1/2,4]`.
Rescaling the exponential resolvent time in COL gives C15 with a
constant independent of epsilon_0. Consequently the collapsed contrast
is `O(epsilon_0)` relative to `c=(1-epsilon_0)lambda`. The IPB height
and curvature constants may depend badly on epsilon_0, but epsilon_0
is fixed before alpha decreases. This is allowed in the contradiction.

The height exit bound uses the full nonnegative terminal reward and
the threshold proportional to `1/alpha`. Geometric exits are charged
by the actual upper-row maximal bound and the expected clock, with
the source box enlarged before the classical stage and the final mesh.
The note does not use the height estimate to pay geometric exits.

## 4. Literal fixed-stage support separation

The globally common smooth classifier `psi(alpha F0)` is zero on the
first live support and one on the second, by the complete lower bound
on `F0+F1` and the two own-height guards. On the fixed compact
phase-time box it is uniformly continuous. Thus the closures of the
two live same-time supports have a positive uniform phase separation.
This needs no mesh rate, no sharp-modulus extrapolation, and no limit
field regularity. The Gaussian terminal limit is taken at this fixed
experiment, exactly as required by Section 2.

The resulting definite-debit lemma contradicts C18 as alpha tends to
zero. Conditional on the repository's established sharp-failure and
time-bridge reduction, this returns its already known small-contrast
Hölder theorem. It does not prove the target for unrestricted contrast.
The old theorem is explicitly credited in the source, and no improved
threshold or exponent is claimed.
