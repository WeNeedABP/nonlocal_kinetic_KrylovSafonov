# Root audit of the Gaussian output score identity

Date: 2026-11-13 UTC. Reviewer: /root.
Source: GOT v2, 899c2b20e9267b5feec28ec7df8a80e6205cbae3.
Verdict: **NO_GAP_FOUND in the exact identity and conditional bounded-focal estimate**.
V1 92a4a2b9bad46fd60d6dc3d79e8929e2236fc1c5 is retained as a version.
The centered formulation in v2 follows this reviewer's requested clarification.

## Centered normal equations

For R_N orthogonal to conditional degree <=N, P_N(R_N D_i) lies in the
top degree block: multiplying a degree <=N-1 test by D_i stays in degree
<=N. The Gaussian output score is (X_i+tau Y_i-O_i)/epsilon^2.
Differentiating the normal equations gives GOT1 with
C_N=P_N[R_N(F-O)], F=X+tau V. Since F-O=tau D-epsilon Z, this
definition does not require an unweighted X second moment.

The finite-degree centered integrability argument is valid. Conditional
on (O,X,V,I), the law of Z is the Gaussian multiplied by
rho((O-X-epsilon Z)/tau). The bounded logarithmic gradient of rho compares
this tilt to fixed Gaussian exponential tilts with constants depending
only on epsilon/tau. For a polynomial of fixed degree, the upper
|Z|^2 norm and lower unweighted norm under these fixed tilts are equivalent
by compactness of the finite-dimensional coefficient sphere. This applies
to the actual residual polynomial in Z. Together with SPC-G's D moment
bound, it gives the required global square integrability at fixed degree
and positive floor. No degree-uniform comparison is asserted.

Completing the square in
2 epsilon^-2(<A,C>-tau||A||^2) gives
||Q_N C||^2/(2 tau epsilon^2), with the stated coefficient and sign.

## Triangular block estimate

Under the EXTRA premise |F|<=B, multiplication by F is bounded.
The dyadic decomposition of its strict upper block-triangular part
has O(log(K+2)) depths. Each depth has mutually orthogonal input and
output blocks and hence norm <=B. This proves GOT3 without dependence
on individual block dimensions. Applied to I, the row blocks are
Q_j(F R_j), so orthogonality gives the squared degree sum and GOT5.

The bounded-focal premise is not available for the actual full process.
Truncating F requires a separate tail pairing with the unbounded
polynomial residuals. Neither tail probability nor moments alone
provide that uniform degree estimate.

## Reconciliation with PGRS

Direct conditional Gaussian integration by parts gives
P_N(R_N Z_i)=-(epsilon/tau)[partial_Di p_N+
P_N(R_N partial_i log rho(Y))]. The polynomial derivative has degree
<=N-1. Its top block vanishes. Substitution into
C_N=tau A_N-epsilon P_N(R_N Z) cancels the displayed negative A square
and recovers exactly the PGRS top-degree score expression.

Therefore GOT supplies a valid additional representation and a scoped
bounded-multiplier lemma. It does not supply an extra favorable square
that can be spent after the general score identity has already been used.
The actual unbounded-focal payment and the original target remain open.
