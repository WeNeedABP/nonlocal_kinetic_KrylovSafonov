# Audit of the directional future inverse-Gram lemma

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic`.
Source: `stable_diagnostic_directional_inverse_gram.md`.
Verdict: NO_GAP_FOUND under the stated deterministic lower clock
intensity and finite observation covariance assumptions.

The selected 2d time/angular cells are disjoint and each has positive
surface-time intensity, including d=1. For each coordinate the ideal
two-row block has determinant at least 1/2 and operator norm at most
2, hence smallest singular value at least 1/4. A directional error
of size delta contributes at most sqrt(2)delta per row. Its total
Frobenius norm is at most 2sqrt(d)delta<=1/8. The true frame therefore
has least singular value at least 1/8. After conjugating by
H=diag(ell I,I), this gives exactly Sigma>=tau M H^2/64.

Infinite lower activity makes every selected maximum positive almost
surely. Finiteness above each positive threshold ensures that the
supremum is attained, so there is no implicit maximizer assumption.
The Poisson void probability in DGI4 has the correct upper-cutoff
subtraction. Its negative-moment integral is finite for every positive
order and scales ell^(-p/alpha) on bounded time intervals. Taking the
minimum over finitely many maxima costs only their number, without
requiring independence or comparable cap masses.

The inverse matrix consequence is

    H Sigma^(-1) H <=64/(tau M) I.

This verifies both displayed DGI conclusions. It also gives the
spatial inverse-Schur-block estimate needed in AOE:

    E||(Sigma_ell^(-1))_xx||
                <=C_(T) tau^(-1) ell^(-2-1/alpha).

This follows by taking p=1 in DGI1 and projecting H Sigma^(-1)H
onto its spatial block. It is a full inverse block, not the inverse
of the spatial covariance alone.

The same warning as in FSH applies: an additional lower-q cutoff
destroys the uniform negative moment through its no-atom event. This
lemma is for the full infinite lower clock with an upper cutoff.
It proves an auxiliary Gaussian observation property and makes no
Gaussianity assertion for the actual adapted physical increments.
