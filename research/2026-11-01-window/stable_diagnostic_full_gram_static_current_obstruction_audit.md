# Audit of the full-Gram static current obstruction

Date: 2026-11-02. Auditor: `/root/stable_diagnostic/audit_entropy`.
Exact source: `stable_diagnostic_full_gram_static_current_obstruction.md`,
Git blob `6deac89b698e5782375d63dd9aeda4887b4e00d7`.
Verdict: **NO_GAP_FOUND in the static calibration.** If the proposed
inequality is restricted to the actual numerical cap n<=m/h, fix
0<h<=1/2 for this cap-two family; the author has been notified of
this routine scope qualification. No evolving-law conclusion follows.

## 1. Strictly positive signed shear

The observed binary ratio lies in [0,2]. At zero displacement its
entropy is psi(1). At infinite displacement it is psi(2)/2, strictly
larger by strict convexity. Student kernel derivatives are integrable,
and entropy derivatives are bounded on this ratio interval, so f is
C1. The mean value theorem supplies a finite D with f'(D)>0.

Under the shear e^(uJ), entropy invariance under a common coordinate
change sends the displacement to (S a0-u R b0,R b0). Whitening gives
D_u^2=(a0-u R b0/S)^2+b0^2. Hence the exact sign is

    P_St=-partial_u F=(R/S) a0 b0 f'(D)/D>0.

The family has fixed masses, fixed cap and uniformly bounded physical
atom moments. It depends on S and is not asserted to be an actual
whole/recent family.

## 2. Genuine full-clock normalization

The fixed upper q cutoff gives a pure-jump finite-first-moment
subordinator Q_ell. For any fixed epsilon>0, the probability of a
q mark larger than epsilon ell is O(ell^(1-alpha)); the expected
sum below that threshold, divided by ell, is O(ell^(1-alpha)).
Markov's inequality therefore proves Q_ell/ell tends to zero in
probability. With S=ell^(3/2), both diagonal blocks of the normalized
Gaussian covariance tend to zero in probability. Positive
semidefiniteness controls its off-diagonal block.

The normalized mean spatial covariance need not tend to zero;
rare large marks explain that distinction. No inverse-Gram statement
is contradicted: the full covariance is positive for every ell>0.

## 3. Current continuity and a uniform dominating bound

In the fixed whitened coordinates, the atom pair is fixed. Adding a
Gaussian covariance B tending to zero convolves three fixed L1
kernels: k, partial_x k, and u_v k. All converge in L1. The old
density remains positive. The cap bounds the ratio by two, and the
Student x score bounds both observed logarithmic scores uniformly,
even after an arbitrary common Gaussian convolution.

For clarity, the Student current is the pairing of the ratio gradient
with the difference of the two Student-noise first-moment fluxes.
Their total L1 norm is at most (N+2M)E|U_v|. In whitened coordinates
this is a fixed finite constant. Thus the normalized current is
bounded for EVERY B and converges at B=0, by L1 convergence plus
bounded scores. Bounded convergence in probability now proves the
positive normalized expectation in GSC3. This does not assume a
chronological current limit.

The Gaussian contribution obeys the same score estimate, with
E[|G_v||Sigma] replacing the Student first moment. Jensen and the
fixed first q moment give E|G_v|<=C sqrt(ell). After multiplication
by S/R this is O(sqrt(ell)/R), so it cannot cancel the strictly
positive leading Student term.

## 4. Vertical dissipation and exact scope

At fixed R, Student relative velocity scores, Hessians and finite-mark
moderation bounds survive common Gaussian convolution uniformly in S.
The deterministic even selected channel has second moment O(q).
Taylor expansion of the bounded-ratio entropy tests therefore bounds
its common entropy dissipation by C_R q. Its q integral is finite at
the fixed master cutoff. Positivity follows from the common Markov
entropy contraction. Thus J_v remains bounded while E P_St and
E P_phys grow positively like R ell^(-3/2).

For any fixed sufficiently small h, this disproves a universal static
bound by C_R/h plus a fixed multiple of J_v for arbitrary capped
priors. It does not disprove a signed time-integrated inequality for
actual source populations. In particular a very large instantaneous
shear current can be canceled by subsequent actual evolution or by a
time boundary. The source's final chronological limitation is essential.
