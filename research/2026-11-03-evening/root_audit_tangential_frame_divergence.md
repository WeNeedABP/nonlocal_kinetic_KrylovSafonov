# Independent reconstruction of tangential-frame cancellation

Date: 4 November 2026. Auditor: /root.
Source: counter_tangential_frame_divergence_holder.md,
Git blob 7a5ec334782f6d2cd3e7e97707e82f19a442bd01.
Disposition: NO_GAP_FOUND for the stated proper class.
This is an independent written reconstruction, not formal verification.

## The exact differential identity and quantitative hypothesis

Differentiating w=O^T(v-b) at fixed physical velocity gives the complete
constant, linear and quadratic terms in TFD6. The quadratic field is
Q(w)=sum_i(Ow)_i Omega_i w. Each Omega_i is skew, so its scalar product
with w is zero separately. Thus the actual field is tangential even
though its magnitude may be arbitrarily large. Restricting the Reynolds
cancellation premise to tangential quadratic maps is valid.

At the actual symmetry sources the gradient is R_j D_wG. The average
therefore conjugates the linear matrix A and acts on Q as R_j^T Q(R_jw).
The first matrix moment removes both free transport and center
acceleration; no derivative is estimated before its cancellation.
The symmetric part of the retained linear matrix is exactly TFD3.

Along the bounded center trajectory the matrix equation P'=-Abar P
has a classical solution on the selected compact strip. Its metric
derivative uses only sym Abar=S. Integrating the norm-square identity
forward and backward gives both singular-value bounds with constant
51/50. No bound on the full spatial derivative of b or on the skew
matrix is being inferred from this estimate. The spatial path itself
needs only the size bound on b, not a bound on its flow derivative.

The cutoff, physical source margins, true-tail truncation before
essential-norm promotion, and fixed ordinary parabolic estimate are
the previously reconstructed RCG/MVF interfaces. The mark Jacobian
is |det P| and the density is |Pz|^(-d-sigma), giving the stated
structural stable interval. At the terminal comparison time P=Id;
the frame O is an isometry. The final time and spatial modulus is
obtained from the ORIGINAL kinetic equation via inherited VM25, so
there is no new composition by a rapidly moving frame in that step.

## Planar quadratic classification

Write Q=(Q_1,Q_2) in coordinates (x,y). The polynomial identity
xQ_1+yQ_2=0 implies that Q_1 is divisible by y and Q_2 by x. Equating
the two remaining coefficients gives Q=ell(w)Jw, with ell linear.
For rotations, both R^TJR=J and JRJ^{-1}=R hold. For a reflection,
R^TJR=-J and JRJ^{-1}=-R; together these are the two determinant
identities in TFD4. Consequently

    average R^T Q(Rw)
      =Jw ell((average (det R)R)w)=0

whenever average R=0. This proof permits arbitrary nonnegative weights
and does not presume group closure.

Conjugating a symmetric traceless 2 by 2 matrix by planar rotation
rotates its two coefficients with twice the angle. Its threefold
average is therefore zero. Trace is unchanged by O and by all
conjugations, proving S=(div b)/2 Id. The divergence-only constant
claimed in TFD is thus correct. Conjugation by an arbitrary planar O
leaves the cyclic group unchanged as a set, so TFD correctly does
NOT present this planar frame allowance alone as new symmetry scope.

## Tetrahedral verification

The four determinant-one diagonal sign matrices form a subgroup,
normalized by the three-cycle. Their products with the three powers
of that cycle are twelve distinct rotations. Their average matrix is
zero. The group contains no minus identity because d=3 and every
member has determinant one.

Averaging Q by R^T Q(Rw) produces an equivariant quadratic map and
preserves tangency term by term. Checking the sign of each of
x^2,y^2,z^2,xy,xz,yz under the two diagonal generators leaves only
yz in component one, xz in component two, and xy in component three.
The three-cycle equates their coefficients. Tangency then gives
3c xyz=0 as a polynomial, hence c=0. This is a proof for the required
quadratic vector maps; it does not rely on the false assertion that
all invariant third-order tensors vanish.

The same diagonal average kills every off-diagonal entry of a matrix,
and the cycle average equalizes the diagonal entries. Thus the full
matrix Reynolds average is tr(A)/3 Id, and S=(div b)/3 Id. Arbitrary
orthogonal conjugation really changes this finite spatial group in
general, so the tetrahedral example is a moving-frame extension.

## Limits of this receipt

TFD retains a TWO-SIDED norm bound on its averaged symmetric matrix;
its divergence examples use absolute divergence bounds. The separately
written DVS one-sided argument needs its additional isotropic-strain
structure and scalar clock calculation. It is not proved merely by
the singular-value estimate audited here. Every exact solution symmetry
remains an extra premise, and the unrestricted target is unresolved.
