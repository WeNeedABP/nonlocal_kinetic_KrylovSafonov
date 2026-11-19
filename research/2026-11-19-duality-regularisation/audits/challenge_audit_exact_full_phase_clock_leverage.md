# Independent audit: exact full-phase stable-clock leverage

Date: 2026-11-19. Auditor: regularisation_challenge.

Candidate: notes/root_exact_full_phase_clock_leverage.md,
blob **bc4e8a54a6c2144e7844114d6adb77569137126c**.

Verdict: **NO_GAP_FOUND in L1--L8, clock-only scope.**

I read the complete candidate and had independently audited its full
inverse-moment input 3d8fb266 at
23d5ee1be752c1ba483f8e4a2ad8b6b2477f7b0c.

On a positive-age interval, the Gramian is positive definite and has
positive semidefinite jumps. The matrix determinant lemma gives the
factor d in L2 because the scalar clock produces a two-by-two matrix
tensored with I_d. Localization and the nonnegative jump increments
justify the finite-variation identity and compensation. The two-interval
lower bound gives all inverse moments and hence the negative logarithmic
integrability; a stable positive moment of order less than a gives the
positive logarithmic integrability. Thus both expected endpoint
log-determinants are finite.

The matrix J_r is an involution and maps E_u to E_(r-u). Reversal is
only of the independent scalar Poisson clock. Algebraically
\[
 E_r^T\Sigma^{-1}E_r
 =E_0^T(J_r\Sigma J_r^T)^{-1}E_0,
\]
so L_edge and L_r have the same law. No physical process reversal is used.

The scaling matrix has determinant r^{d(1+1/a)}, giving
d(2+2/a)log(R/epsilon) for the expected log-determinant difference.
The vertical leverage scales as r^{-1/a}, and its a-th moment as r^{-1}.
Integration by parts verifies
I_a=pi/[a sin(pi a)]. Compensation of L2 consequently gives exactly
\[
 c_\nu I_a E L_1^a=2+2/a.
\]

Substitution of this identity into the Psi radial integral
1/[a^2(1-a)] gives L7. Woodbury's formula with ACTUAL covariance
2b[Gamma+q(1-s)D_rD_r^T] gives
\[
 \kappa_s=\frac{L_r}{2b[1+q(1-s)L_r]}.
\]
The complete fraction integral is log(1+qL_r)/(2b), and its exact
mean is (1+1/a)/(br), as in L8.

The inverse amplitude, both mark tails, and the critical 1/r measure
are all retained. The computation is only a clock normalization and
does not supply a future-conditioned source inequality, a variance
bound, or an amplitude-copy cancellation.
