# Independent audit: increasing-amplitude face and copy balance

Date: 2026-11-19. Auditor: regularisation_challenge.

Candidate: notes/duality_increasing_amplitude_face_and_copy_balance.md,
frozen Git blob **5290ce9abd85b73f285e7d89ee61e7b30f3af515**.

Verdict: **NO_GAP_FOUND in the declared fixed-prior Gaussian scope.**
This is an obstruction to paying the entire copy by bounded auxiliary
amplitude potentials alone. It is not a counterexample to the original
kinetic theorem or an actual-law chronology estimate.

## Materials and scope

I read the complete candidate and had previously read the complete HAO
source, blob **76724138506cf16803e04fc7a75944d89e85531f**. I also reopened
the complete projected Hardy note PHR, blob
**82d33dfdfc3066e424927c2e79c8fabc19fcc841**, to compare its exact critical
Palm leverage. PHR is corroborating scale context, not a premise of the
candidate's elementary Gaussian calculation.

The sublinear prescribed-amplitude theorem is used only as motivation in
Section 1. The candidate's counterexample to an o(N) bound for the full
copy follows independently from I1--I7 and does not require that theorem.

## Reconstructed matrix calculation

For a=2/sigma>1, direct integration and the inverse kinetic shear give
\[
 \Sigma_r=\begin{pmatrix}
 2r^{a+2}/[a(a+1)(a+2)]&-r^{a+1}/[a(a+1)]\\
 -r^{a+1}/[a(a+1)]&r^a/a
 \end{pmatrix}.
\]
Its determinant is
\[
 \det\Sigma_r=r^{2a+2}/[a(a+1)^2(a+2)].
\]
Consequently
\[
 (\Sigma_r^{-1})_{vv}=2(a+1)r^{-a},\qquad
 (\Sigma_r^{-1})_{xv}=(a+1)(a+2)r^{-a-1},
\]
as in I3. Also
\[
 \det\Sigma'_r=(a-1)r^{2a}/[a^2(a+1)]>0
\]
and the diagonal entries are positive, so the asserted strict covariance
ordering holds exactly for a>1.

Writing z_r=\Sigma_r^{-1}e_v, differentiation of the inverse entry gives
\[
 z_r^T\Sigma'_r z_r
 =-\partial_r(e_v^T\Sigma_r^{-1}e_v)
 =2a(a+1)r^{-a-1}.
\]
This verifies I4 without any uncontrolled comparison.

## Heat normalization and exact ratio

The note explicitly uses heat matrix theta Sigma_r, hence actual covariance
2 theta Sigma_r. The two equal Gaussian components have means (0,-1) and
(0,1). Their posterior gradient is a scalar multiple of z_r at every
observation point. The homogeneous Brier heat identity is
\[
 E'_\theta(r)=2\theta\int p\,\nabla b^T\Sigma'_r\nabla b.
\]
The vertical Fisher is the same nonnegative scalar integral multiplied by
\([2(a+1)r^{-a}]^2\). Dividing these two expressions yields exactly
\[
 \theta r^{a-1}F_v=\frac{a+1}{a}E'_\theta.
\]
The factor 2 in the heat identity and the square in the vertical component
are both necessary and both are present. Under the forward shear the
vertical direction is mapped to D_r=(r,1); hence this is the stated
Gaussian copy, rather than a different directional Fisher.

## Coarse and fine faces

The equal-prior Gaussian testing risk depends only on the Mahalanobis
separation, which here is a fixed positive multiple of
\((\theta r^a)^{-1}\). Thus E tends to zero as theta r^a tends to zero,
and to 1/4 as theta r^a tends to infinity. These limits follow from Gaussian
testing and bounded convergence. Common convolution gives monotonicity of
the risk in theta; no false Fisher monotonicity is used.

Choose theta_0 from the fixed coarse age R. For each finite amplitude
family theta_j=2^j theta_0, choosing epsilon_N after the family makes all
fine risks at most half the fixed coarse lower bound. Integrating the exact
ratio then gives I7 with N+1 amplitudes. The copy is therefore bounded
below by a positive constant times N+1 under fixed labels, balanced compact
priors, and an invertible full phase shear.

## Interpretation

The example is a static observation family. It does not satisfy or
replace an evolving kinetic law, and the candidate says so. It shows
precisely that an N-sized sum of coarse/fine Gaussian releases can coexist
with an equally large characteristic copy. Source-paid feature freezing,
a native classifier estimate, or a bounded amplitude potential does not
alter this exact identity.

A proof using increasing amplitudes must provide a further actual-current
coercive term or a signed cancellation. I found no hidden source,
conditioning, moment, or covariance-direction substitution in the stated
diagnostic.
