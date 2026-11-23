# Audit of the native variable-power and separate-width fine face

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.
Exact source: `../notes/communication_native_fine_face_with_variable_power_and_width.md`,
Git blob **e10271fcfcaa0bfb7b1282d87ec46fb4a300d7b5** (NCV35).
Verdict: **NO_GAP_FOUND in the stated native observation and parameter scope**.
The reviewer authored NCF35 and JEM35; this review reconstructs the
new explicit p/width allocation without claiming independent origin
of those inputs.

The native active-pair inequality is exactly NCF9, with kp=beta H.
The actual two-slot JEM measure and its exponential moment are the
same ones. Replacing N by eta/p in the separate physical width
bound gives precisely
`r_v/sqrt(p)+(r_x/sqrt(p))^(1/(1+sigma))`.
Both powers of eta are at most (1+eta)^(1/2). The native inequality
has the correct exponential orientation in V8, and optimizing
`(1+eta)^(q/2)exp(-c eta)` removes p from the constant. The remaining
JEM determinant factor is uniformly bounded for p<=1/4. Thus V9
has the asserted uniformity in p and the native approximation.

Substituting the kinetic widths gives the common factor tau^(1/sigma)
in BOTH terms, with distinct amplitude powers 1/2 and 1/(2+2sigma).
For a/p tending to zero the position term dominates; for a/p tending
to infinity the velocity term dominates. These facts give all three
stated exponents in Section 3, including the correct condition for
the b<1 case.

Keeping kp fixed makes the VPC posterior-KL derivative exact while
p varies. The source root exponent stays 1/(beta H), and its debit
stays 2C/H. A changing covariance still has its own derivative and
has not been absorbed into that favorable KL term. The fixed coarse
covariance and p_0 give the correct zero-birth approximation order;
the same fixed classical fields can be used on all finite terminal
bands afterward.

The source does not assert a differential equation for the displayed
covariance widths or infer a current estimate from the fine face.
Those limitations are correctly retained. No repair is requested.
