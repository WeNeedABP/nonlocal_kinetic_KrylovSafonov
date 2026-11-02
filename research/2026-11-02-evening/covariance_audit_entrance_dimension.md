# Independent audit of the entrance-age exponent and entropy bill

Date: 2 November 2026. Reviewer: `/root/covariance_tests`.

CANDIDATE_VERSION: `entropy_entrance_dimension_and_required_dissipation.md`,
Git blob `222d010cb49aa67bd9d7cc6d8d8898c0eb96ae37`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent written reconstruction by a
separate worker. The reviewer read EDR1--6 in full and checked the cited JRS1--7
and ASP1--4 source statements. The proof below was independently recomputed;
this is not formal verification or a whole-target audit.

SCOPE_CHECKED_AND_NOT_CHECKED: the deterministic finite-measure Laplace
exponent theorem, its source-integrated consequences, the conditional
necessary dissipation coefficient using JRS7, the logarithmic-density
calibration and the sufficient cumulative-density gate. The existence or
favorable dimension of an ACTUAL source entrance kernel is not established
by this audit; all inherited same-law/whole-graph/bounded-jump hypotheses
remain in force.

VERDICT: NO_GAP_FOUND in this auxiliary scope.

## Most fragile step: both exponent directions

For M(r)=kappa([0,r]), g_h=h^(-1) integral exp(-r/h)dkappa and
L_h=log(1/h), the lower bound g_h>=exp(-1)M(h)/h gives

    liminf log(1+g_h)/L_h >= (1-d_+)_+,
    limsup log(1+g_h)/L_h >= (1-d_-)_+.

The sign is correct: division by log h<0 reverses the monotonicity of
log M(h). For every q<d_- one has M(r)<=r^q eventually. Splitting at
r=h^(1-epsilon) then gives the reverse limsup bound
max(1-(1-epsilon)q,0), followed by epsilon->0 and q->d_-.
For the reverse liminf choose a sequence r_n with M(r_n)<=r_n^q for
q<d_+, put h_n=r_n^(1+epsilon), and split there. The exponent is
max(1-q/(1+epsilon),0). Let epsilon->0 and q->d_+. These arguments cover
infinite dimensions by arbitrary finite q, and dimension zero by the
universal bound g_h<=Q/h. Q=0 is immediate. No regular-variation assumption
is hidden in either direction.

## Source integration and the physical jump atom

The fixed source beta is finite: ASP1--2 gives total source mass lambda T,
and JRS uses fixed submeasures of it. Therefore

    0<=log(1+g_h)/L_h<=1+log(1+Q),   h<=exp(-1),

is an integrable domination, using JRS2. Fatou, reverse Fatou and dominated
convergence yield the stated lower/upper bills and equality when the local
age exponent exists almost everywhere. A positive atom gives M(r)->m0>0
and thus dimension zero, regardless of how small the positive atom is.
Its leading logarithmic coefficient is the entire beta mass of its sector,
not the atom's amplitude. The additional p>0 beta-almost-everywhere
qualification correctly identifies {p theta>0} with {theta>0} only for the
specified genuine source measure; no global positivity of p is claimed.

## The current/dissipation balance and its lower face

JRS7 gives the SUM h C_h+h E R_non, with the same source and both faces.
Dividing by L_h removes the finite atom integral and o(1) term. An upper
bound C_h<=C/h alone yields only the lower bound for the dissipation.
EDR8 separately supplies the missing lower-current control from ASP8:
nonnegativity of the centered entropy and dissipation gives

    h C_h(I)>=-h H_h(a).

At an ordinary/generic endpoint, ASP's shot-noise entropy bound is
H_h(a)<=C(1+L_h). Hence h C_h/L_h has liminf at least zero. The assumed
upper bound gives limsup at most zero. This proves the claimed equality
for the dissipation coefficient in exactly that endpoint convention.
It does not assert equality for unsupported endpoint traces.

## Dimension-one example and sufficient gate

For density [log(1/r)]^p on (0,exp(-2)), p>0, integration near zero gives
M(r)=r[log(1/r)]^p(1+o(1)). After r=hy, the normalized Laplace integral
is dominated on (0,1) by exp(-y)(1+log(1/y))^p. On [1,L_h^2] its
factor tends to one uniformly and is at most one; the remaining tail is
bounded by exp(-L_h^2). Thus g_h/L_h^p->1 and
log(1+g_h)=p log L_h+o(1). Dimension one therefore does not pay the
uniform additive source-logarithm gate.

If M_z(r)<=L(z)r up to r0, the atom at zero vanishes. Integration by parts
on [0,r0] bounds its contribution to g_h by L(z); the remaining age mass
is at most Q(z)h^(-1)exp(-r0/h). The scalar factor has global supremum
1/(e r0), so the assumed logarithmic integrability of L+Q yields a uniform
source-logarithm bound. Nonnegative reverse dissipation and JRS7 then give
the desired current upper bound, CONDITIONALLY on this new density gate.
No implication from absent atom or dimension>=1 to that gate is asserted.

SOURCE_AND_HYPOTHESIS_CHECKS: JRS source blob
`669d0ae0eef7a3a29a5dceaee6cb05fdf376073b`; JGI physical-atom identity
`1f377af301f47e885a6f62f6156351c2dd6d4069` is an inherited dependency;
ASP finite source and endpoint entropy facts are explicitly inspected.
The exact unrestricted target remains unresolved.

