# Independent audit of weighted projected compensated integrability

Date: 2026-10-27. Reviewer: `/root/fresh_noise`.
Verdict: **NO_GAP_FOUND** for the frozen theorem and its stated conditional
uniform-integrability consequence.

Frozen source:

- `projected_weighted_compensated_integrability_20261027a.md`, blob
  `1d762b3b0f152ea96e8d4ef8a0125599f144223c` (PWI).

The complete source was read. Its weighted-current input PSH had already
received this reviewer's full reconstruction in
`projected_velocity_hyperplane_independent_audit_20261027a.md`.

The reviewer separately opened the primary source
`https://arxiv.org/pdf/1803.02641`, identified there as Denis Serre,
arXiv:1803.02641v3, 7 May 2018. The determinant-measure definition on
printed page 5, Theorem 2.2 and its measure-valued extension on printed
page 6, and the adjoining cutoff argument were checked directly. The
compensated-integrability theorem is used as an external proved input;
it is not independently reproved here.

The theorem was first audited at blob
`2cb974d503ebd695b36b4266ddbd0e8bd55a140e`. The current version additionally
contains PWI4a: its Gaussian-mass tail argument was supplied by this
reviewer, and the author added the bounded-velocity ordinary-covariance
comparison and direct-cutoff alternative. Those additions are checked
explicitly below; this provenance is not described as blinded review.

## PIA1. Exact source theorem and whole-space passage

Serre's theorem concerns a positive symmetric matrix field or matrix
measure, with measure-valued row divergence and finite normal trace.
Its determinant root, defined as a homogeneous degree-one measure using
the trace as dominating measure, is absolutely continuous and has an
L^(m/(m-1)) density. Its norm is bounded by the sum of the divergence and
boundary-trace total variations, with a constant depending only on m.

The source explicitly extends the theorem from integrable fields to
positive matrix measures. Thus singular occupation is within the scope
of the cited result, rather than excluded by an unstated density hypothesis.

For a finite whole-space matrix measure S, multiplication by a smooth
cutoff phi_R gives

    Div(phi_R S)=phi_R Div S+S grad(phi_R).

The total variation is at most ||Div S||+C||S||/R. Applying the theorem
inside a larger ball containing the cutoff support makes its boundary
trace zero. The determinant-root measure scales exactly by phi_R.
Restriction to B_R and passage to infinity therefore yields the claimed
whole-space norm bound. The local densities agree on overlaps, and Fatou
pays the final norm; monotonicity of the chosen cutoffs is unnecessary.

## PIA2. Apply it to the stopped actual-law matrix

PSH supplies a finite positive matrix M=A mu on the full time-space after
extension by zero. Its row divergence includes the initial endpoint, the
true stopped endpoint, and the bounded weighted generator source. The
Gaussian velocity weights make every endpoint and generator contribution
bounded without an unweighted velocity moment. Hence the bound
D<=C[1+Lambda T], or C[1+(Lambda+q)T] after bounded-rate resets, is valid.

Using mu instead of Tr M as the dominating measure gives

    (det M)^(1/m)=(det A)^(1/m) mu.

The two definitions coincide because determinant root is homogeneous of
degree one. Strict positivity of A_00 ensures Tr A>0 at mu-almost every
point. The measure theorem consequently gives both

    (det A)^(1/m) mu_s=0

and g=(det A)^(1/m)rho on the absolutely continuous projected part, with
||g||_(m/(m-1))<=C_m D. Raising to the appropriate power proves exactly
PWI1.2. Here m=d+1; the integrand exponent is (d+1)/d and the determinant
exponent is 1/d, as stated.

On {det A>=kappa}, the singular part vanishes. Hölder's inequality gives
the set estimate with kappa exponent -1/(d+1) and volume exponent
1/(d+1). The powers of D and of spacetime dimension have been retained
correctly throughout.

## PIA3. Covariance interpretation and the uniform criterion

The block determinant identity follows from subtracting b times the first
row from the lower rows of

    A=z0 [[1,b^T],[b,Sigma+b tensor b]].

Thus det A=z0^(d+1)det Sigma. All weighted moments exist, and the strictly
positive weight preserves affine supporting hyperplanes. In d=1,
expanding the symmetric pair integral yields

    a0 a2-a1^2
      =(rho^2/2) int int e^(-v^2-u^2)(v-u)^2 pi(dv)pi(du),

with the factor one half correct. This interpretation does not require a
full phase density.

Splitting an arbitrary set E between det A<kappa and det A>=kappa proves
the stated sufficient uniform-integrability criterion. If the determinant
tail is O(kappa^delta), balancing its bound against
kappa^(-1/(d+1))|E|^(1/(d+1)) gives the exponent
delta/[(d+1)delta+1]. The argument correctly leaves that determinant-tail
premise unproved under the original ellipticity assumptions.

## PIA4. Gaussian-mass tails and the stopped ordinary covariance

For z0<epsilon and R^2=(1/2)log(1/epsilon), the conditional mass in |V|<=R
is at most exp(R^2)z0<sqrt(epsilon). Thus the conditional beta moment is
at least (1-sqrt(epsilon))R^beta on that base set. Integration proves the
stated exact tail bound for mu{z0<epsilon}. Uniform stable beta moments
therefore pay this part of the determinant degeneration.

In the canonical stopped region, |V|<=V_* at every alive observation.
The positive matrix inequality A>=exp(-V_*^2)B for the unweighted block
moment matrix B is immediate. Positive-matrix determinant monotonicity
gives det A>=exp(-(d+1)V_*^2)det B; the Schur complement of its mass-one
entry gives det B=det Cov(V|t,x). Both remain valid in the singular case
by a limit from positive definite matrices.

The direct cutoff alternative is also correct. Take a smooth nonnegative
velocity cutoff equal to one on B_(V_*) and zero outside B_(2V_*+2), and
replace the Gaussian weight in the currents by it. All bounded-generator
and endpoint estimates remain valid with constants depending on that
fixed cutoff. On alive occupation the moment matrix is exactly B, with
mass entry one. The actual overshoot endpoint is still tested by the
bounded cutoff-weighted functions, so it creates no unbounded moment or
missing stopping term. Serre's theorem then gives the ordinary conditional
covariance estimate directly, without the exponential comparison factor.

## PIA5. Scope

The unconditional result is a weighted projected L^(1+1/d) bound and a
quantitative estimate away from conditional velocity degeneracy. It is
compatible with singular or concentrating receiving velocity laws. It
does not by itself establish projected uniform integrability, control of
arbitrary moving conditional velocity hyperplanes, or common mass of two
tagged projected occupations.
