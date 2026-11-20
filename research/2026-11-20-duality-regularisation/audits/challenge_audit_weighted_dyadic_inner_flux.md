# Independent audit of weighted dyadic inner-flux absorption

Date: 20 November 2026. Auditor: `/root/native_challenge`.
Candidate: `../notes/root_weighted_dyadic_colour_and_inner_flux_absorption.md`,
exact Git blob **e9ccd673002837de9caf36ebe45a80c6c05b9b62**.
The complete candidate and complete exact SDP34 v2
**43a0b940e5202ef055057cb3d4a0ec0ec0901d2a** were read.

Verdict: **NO_GAP_FOUND in the stated finite weighted inequalities and
conditional absorption**. The complete physical-tail/transport/face
rectangle is not asserted by this audit.

## Weighted risk identity

The substitution h=2s in the second part of
integral w(h)[M(h)-M(h/2)]dh/h gives precisely DPW3. The lower strip
has a negative sign. The identity remains algebraically true if e>H/2;
overlapping strips cancel with their orientations. On the coarse strip,
M(h)<=M(H), and its weighted integral after multiplication by 2^-delta
is [(1-2^-delta)/delta]M(H). Also 1-2^-delta<=delta ln 2. Thus DPW4,
including the delta=0 limit, is exact. The finite positive lower face
must remain in place before any limit; no integrability at zero follows
solely from monotonicity.

## Both finite-flux errors

The source allocation is correct: the physical common stable branch
lambda_0 is reserved first, and only the positive residual row is used
for the finite SFG matrix flux. The potential-ratio mismatch is paid
by the SAME observed common-channel square action. Combining its
R^sigma action bound with the SDP Hessian drop gives
varrho^(2-sigma/2) h^-1/2 sqrt(A Delta M), as in DPW7. Weighted Young
then leaves varrho^(4-sigma) times the exact dyadic integral, not an
uncoloured mass remainder.

For the second term, positivity gives
R_pot=(1-theta)B_1-theta B_0 and
|R_pot|<=C Z_R m theta(1-theta). Squaring and integrating against 1/m
therefore costs at most C Z_R^2 M_Psi. The finite common-channel tangent
dominates its actual risk increment, while its kernel is dominated by
C R^sigma times the stable Lévy kernel. This proves DPW10. Carrier
comparison m<=Ca and the SDP Hessian bound then give DPW11 with its
two distinct powers varrho^(2-sigma) and varrho^(2-sigma/2).

The first DPW11 term is bounded by
C varrho^(2-sigma) sqrt(B I). Young at allocation eps_B delta B leaves
C varrho^(4-2sigma) I/(eps_B delta). The second uses the separately
reserved common stable action exactly as DPW7. Inserting DPW4 proves
DPW12, including the necessary 1/delta factor. DPW13 is a legitimate
conditional choice for each fixed sigma<2, provided the final rectangle
really has the stated positive coarse and delta-bulk terms. The two
uses of eps_A must jointly fit inside the actual reserved common
branch; the candidate explicitly requires this accounting.

## Scope and a distinct small-parameter warning

None of these estimates differentiates R(h), so there is no suppressed
profile derivative in DPW itself. Such a derivative remains mandatory
if a later auxiliary potential contains the moving finite flux. The
positive residual physical tail, of rate C varrho^-sigma/h, is neither
part of the small-flux covariance nor paid by these estimates.

For precision, I reread the exact prior SKR28 v2 source
**d6d1362764f835a282ded962c6af64925e17fe31**, especially sections 3--4.
Its tail factor -C p is for the binary entropy
R_p=P[u(1-u)]^p, 0<p<=1/2. It is NOT the small inverse-height exponent
in the present native height features. Those parameters cannot be
identified merely because both are named p. In particular, the FFD
native diagonal delta much larger than the height exponent does not
automatically make DPW's quadratic passive-colour tail negligible.
