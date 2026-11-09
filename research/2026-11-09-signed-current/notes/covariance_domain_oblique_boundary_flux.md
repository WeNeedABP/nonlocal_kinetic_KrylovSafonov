# Covariance domains retain an oblique rank-boundary flux

Date: 2026-11-09 UTC. Author: /root/coefficient_potential.
Abbreviation: CDF.
Status: **exact finite-dimensional geometric diagnostic for the matrix
potential route; not a no-go theorem for all covariance arguments**.

The matrix version of SLP produces a covariance-parameter divergence.
This note tests the natural attempt to integrate that divergence over
the positive covariance cone. Its boundary contains many observations
other than a pure-velocity fine face. The corresponding flux is
nonnegative and generally nonzero. A determinant cutoff transfers it
to an explicit singular interior debit rather than eliminating it.

## 1. Covariance conservation form and conventions

Write a full phase Gaussian half-covariance as
\(\Theta\in\operatorname{Sym}_{2d}^{++}\), with phase order \((x,v)\),
and put
\[
B=\begin{pmatrix}0&I_d\\0&0\end{pmatrix},\qquad
\iota_v=\begin{pmatrix}0\\I_d\end{pmatrix},\qquad
F(\Theta)=B\Theta+\Theta B^T.                                \tag{CDF1}
\]
Suppose a smooth finite-floor identity has the form communicated by
the companion covariance calculation,
\[
\big(\partial_t+F(\Theta):\nabla_\Theta\big)E
=\frac12\operatorname{div}_{\Theta_{vv}}L+S,\qquad E>0,
\quad \ell_*E I_d\le L\le L_*E I_d.                         \tag{CDF2}
\]
Only the displayed covariance geometry is used here; no assertion
about the full sign of the kinetic remainder \(S\) is made.
The matrix-coordinate convention is the one for which a direction
\(M\) in half-covariance differentiates Gaussian convolution by
\(M:D^2\). Use the associated Frobenius pairing in divergence
theorems. The conclusions are invariant under an equivalent choice
of independent symmetric coordinates.

The linear map \(\Theta\mapsto F(\Theta)\) has zero divergence on
\(\operatorname{Sym}_{2d}\). For example, its trace is
\((2d+1)\operatorname{tr}B=0\). Set
\[
A=L/E,\qquad
V(\Theta)=F(\Theta)-\frac12\iota_vA\iota_v^T.
\]
Then CDF2 is exactly
\[
\partial_t E+\operatorname{div}_\Theta(VE)=S.                 \tag{CDF3}
\]
The derivative of \(A\) is included in this divergence. Replacing
CDF3 by a nondivergence characteristic equation for \(E\) would
discard a real term.

## 2. Every smooth rank face has a determined flux sign

At a rank-\((2d-1)\) boundary point \(\Theta\succeq0\), let
\(n=(n_x,n_v)\) be a unit null vector. The positive covariance cone
has outward normal \(-n\otimes n\) there. Since \(\Theta n=0\),
\[
n^TF(\Theta)n=0.
\]
Consequently
\[
\boxed{
(VE):(-n\otimes n)=\frac12 n_v^TLn_v
\ge\frac{\ell_*}{2}E|n_v|^2\ge0.}                           \tag{CDF4}
\]
Thus the generic oblique rank-deficient face is an OUTFLOW face for
the covariance conservation equation. It cannot be discarded from
an upper bound for earlier coarse overlap obtained by integrating
CDF3 toward a later fine face.

At a pure-velocity observation
\[
\Theta=\begin{pmatrix}0&0\\0&C\end{pmatrix},\qquad C>0,
                                                                    \tag{CDF5}
\]
every null vector has \(n_v=0\). Every corresponding normal flux in
CDF4 is therefore zero. This includes the higher-codimension normal
cone by positive linear combination. The directly available native
pure-velocity trace is not a substitute for the nonzero flux on
oblique rank faces.

This statement concerns covariance-space transport. It does not say
that the pure-velocity observation has no physical information loss.

## 3. A scalar constant-coefficient characteristic witnesses the mismatch

In dimension one write
\(\Theta=\begin{pmatrix}a&b\\b&c\end{pmatrix}\). Absorb the factor
\(1/2\) in CDF3 into a positive scalar constant \(k\). A covariance
characteristic with fixed coefficient obeys
\[
a'=2b,\qquad b'=c,\qquad c'=-k.                             \tag{CDF6}
\]
The determinant has the exact derivative
\[
(ac-b^2)'=-ka.                                             \tag{CDF7}
\]
Fix \(h>0\), \(k_0>0\), and start from the positive definite
kinetic Gramian
\[
\Theta_0=k_0
\begin{pmatrix}h^3/3&-h^2/2\\-h^2/2&h\end{pmatrix}.           \tag{CDF8}
\]
If \(k=k_0\), then
\[
\Theta(t)=k_0
\begin{pmatrix}(h-t)^3/3&-(h-t)^2/2\\
               -(h-t)^2/2&h-t\end{pmatrix}
\]
remains positive until it reaches the zero corner at \(t=h\).

For \(k\ne k_0\), the explicit entries are
\[
a(t)=k_0h^3/3-k_0h^2t+k_0ht^2-kt^3/3,
\quad b(t)=-k_0h^2/2+k_0ht-kt^2/2,
\quad c(t)=k_0h-kt.                                        \tag{CDF9}
\]
If \(k<k_0\), the matrix at \(t=h\) is the positive definite
Gramian with coefficient \(k_0-k\) and positive cross term.
At \(t_c=k_0h/k>h\), \(c(t_c)=0\) while
\(b(t_c)=\frac{k_0h^2}{2}(k_0/k-1)>0\). Hence the first rank
exit occurs strictly between \(h\) and \(t_c\), with
\(a,c>0\) and \(b>0\).

If \(k>k_0\), then \(t_c<h\) and the same formula gives
\(b(t_c)<0\). The quadratic \(b(t)\) has no real zero, since its
discriminant is \(k_0(k_0-k)h^2<0\). Thus the first rank exit
occurs before \(t_c\), with \(a,c>0\) and \(b<0\).

Both mismatched constants therefore exit at an oblique rank-one
covariance, rather than at the paid pure-velocity corner. No rough
coefficient or compressibility issue is needed for this example.
It shows why a Gramian tuned to one elliptic coefficient cannot be
assumed to provide the same fine boundary for all allowed coefficients.

## 4. Vanishing boundary weights retain a singular interior term

One may try to remove the rank-boundary flux by integrating with
\(W(\Theta)=(\det\Theta)^\beta\), \(\beta>0\), and first
restricting to a bounded positive-floor covariance domain. Jacobi's
formula gives
\[
V:\nabla_\Theta\log\det\Theta
=2\operatorname{tr}B
 -\frac12\operatorname{tr}\big[(\Theta^{-1})_{vv}A\big]
=-\frac12\operatorname{tr}\big[(\Theta^{-1})_{vv}A\big].       \tag{CDF10}
\]
Thus the weighted equation acquires the exact term
\[
E V:\nabla_\Theta W
=-\frac\beta2 WE
       \operatorname{tr}\big[(\Theta^{-1})_{vv}A\big].         \tag{CDF11}
\]
When the weighted conservation law is used to bound earlier mass by
later mass, the negative term in CDF11 becomes a positive debit.
It is singular at an oblique rank face with \(n_v\ne0\), precisely
where CDF4 had nonzero outflow. It has not been bounded by a native
fine trace or an integrable structural clock in this note.

In scalar dimension, the spatial conditional covariance is
\(q=a-b^2/c>0\). Equations CDF6 imply
\[
q'=-k b^2/c^2,\qquad
(\log q)'=-k b^2/(c^2q).                                  \tag{CDF12}
\]
A weight vanishing as \(q^\beta\) therefore transfers the same
oblique loss to a singular bulk term; it does not select only the
pure-velocity face \(b=q=0\).

## 5. Scope and next possible repair

CDF does not exclude all covariance integration schemes. It identifies
the terms that a proposed scheme must actually pay: oblique boundary
overlap, an equivalent singular interior weight term, or an additional
hierarchy/comparison that controls those terms. A specially constructed
domain with more coordinates or a new native estimate could change
the conclusion. Positivity of \(L\), or replacing its matrix divergence
by a trace, cannot by itself do so.

The load-bearing algebraic input is SLP,
`sublinear_overlap_linear_tensor_potential.md`,
`7879700e381e7b3ac2a2572ad3c697e79888163c`. The full Gaussian
covariance transport identity CDF2 was communicated by
/root/native_regularization and is recorded in its companion note;
this note independently proves the domain-normal, scalar-characteristic,
and determinant-weight conclusions conditional on that exact identity.

The unrestricted target remains unresolved.
