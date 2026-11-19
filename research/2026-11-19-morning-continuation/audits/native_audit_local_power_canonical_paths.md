# Independent audit of the ratio-local coefficient energy comparison

Date: 2026-11-19 UTC. Auditor: `/root/native_law`.

CANDIDATE_VERSION: CPE32 v1,
`../notes/alternative_local_power_canonical_paths.md`, exact Git blob
`29138241c1f7d8a2d1e708a472d3381a7df86ee1`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent reconstruction of the
complete analytic proof. The reviewer did not develop this argument
with its author. The primary author-hosted Chen--Zhang paper was opened
and its precise isotropic stable-density display was inspected. This
is written mathematical scrutiny, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: CPE4--5 and CPE15, for one fixed measurable
scalar or Hilbert-valued coefficient field with the stated convex range,
common positive denominator and local density-ratio premise; the
isotropic-observer ratio corollary and the stated kinetic-plane length.
No diagonal summation over different physical-mark coefficient fields,
physical entropy-current sign, native occupation estimate, or target
regularity theorem is established by this audit.

VERDICT: **NO_GAP_FOUND in the stated fixed-field analytic scope.**

## 1. Degenerate density direction is retained correctly

For F(f,q)=f^(p-2)|q|^2, write df=f a and
dq=f(Ba+b). Direct differentiation gives the three terms

    f^p[p(p-1)|B|^2 a^2+4(p-1)a B.b+2|b|^2].

In the density coordinate sqrt(p-1)|B|a and the parallel component
of b, the matrix has determinant 2(2-p) and trace p+2. On the
declared interval 1<p<=3/2 these imply eigenvalues between 2/7
and 7/2. The transverse coefficient is two. Thus the density
quadratic form really has its factor p-1; no false positive
eigenvalue independent of that factor has been inserted.

Along the ordinary segment in (f,q), B is the stated positive
density-weighted convex combination of endpoint B values. Hence
its norm stays between b_0 and b_1 by the hypothesis on K. Its
derivative is exactly f_0 f_1(B_1-B_0)/f_s^2. Integration of the
Hessian along this segment is the symmetric Bregman form D_p.

For all three masses in [r,Rr], the density coefficient is
comparable to (p-1)r^(p-2), with factors bounded by R^(-1)
and one. The B coefficient is
f_s^(p-4)f_j^2f_k^2; it lies between R^(-3)r^p and R^4 r^p.
The deliberately weaker common bounds R^(-3), R^4 in CPE9 are
therefore valid uniformly as p decreases to one. Applying the
squared triangle inequality in these two coordinates yields
exactly the R^7 local comparison in CPE10.

## 2. Canonical paths produce the correct dimensional kernel

For |w|<=ell, every pair of y, y+u, y+Jw with
u in B_(|w|/8)(Jw/2) is separated by at most ell. The SAME
denominator's ratio premise consequently bounds the ratio of
the largest to smallest of these three masses by R, not merely
R squared. This permits CPE10 with that R.

After integrating in y, translation and the reflection
u -> Jw-u identify the two leg integrals. For fixed u, membership
in the intermediate ball implies 3|w|/8<=|u|<=5|w|/8. The set of
eligible w has d-dimensional volume at most C|u|^d. The factor
|w|^(-d-sigma-n) thus integrates to at most
C|u|^(-n-sigma). Its support is contained in |u|<=5ell/8.
This proves CPE4 with the full-angular cutoff ell. The argument
uses nonnegative Tonelli throughout, so it remains valid for
extended nonnegative energies. No domination of the directional
Levy measure by n-dimensional Lebesgue density was asserted.

## 3. The full tail and the epsilon exponent

The gradient components have size at most C_b1 f^(p-1).
Expansion of their products with the endpoint differences is
bounded by endpoint powers and the two mixed expressions
f(f')^(p-1), f' f^(p-1). Young's inequality bounds each mixed
expression by f^p+(f')^p with constants uniform for p in the
declared interval. Convexity supplies the nonnegative lower bound.
Integration over all |w|>ell gives precisely the displayed
C ell^(-sigma) M_p tail. It is not discarded.

When R(ell)<=C_0(1+ell)^N, multiplication by epsilon and the
choice ell=epsilon^(-1/(7N+sigma)) give exponents
sigma/(7N+sigma) on E_full and 1+sigma/(7N+sigma) on M_p.
These are CPE15. Its warning about a subsequent logarithmic
age integral is necessary and correct: a fixed small coefficient
of M_p/h does not make that integral finite at zero.

## 4. Primary kernel input and remaining scope

The primary source was inspected at its author-hosted URL:
https://sites.math.washington.edu/~zchen/nonsymmetricHK-arXiv.pdf .
It is Chen--Zhang, arXiv:1709.04614v1, dated 14 September 2017.
On page 2, immediately before Theorem 1.1, its isotropic stable
display gives p(t,x) comparable to t/(t^(1/sigma)+|x|)^(n+sigma).
At t=1 this is exactly the input in CPE16. The proof uses only
that constant-coefficient stable fact, not the later theorem's
state-dependent Hölder hypotheses.

The triangle inequality gives both polynomial translation ratios
of that kernel. Integrating either ratio against the SAME positive
measure proves the denominator ratio premise. The numerator ratio
q/f is the density-weighted convex average of the latent B values,
so it remains in K. No phase density of the latent measure is used.

The coordinate calculation diag(h I,I)^(-1)(-h w,w)=(-w,w)
has length sqrt(2)|w| as claimed. Applying CPE to that plane
therefore requires the explicit rescaling of the stable mark
measure; the source explicitly retains it.

MOST_FRAGILE_STEP_RECONSTRUCTED: the ratio-local Bregman triangle
comparison is uniform near p=1 only because its density component
retains p-1 on BOTH sides. That comparison then applies to all
three masses using the same denominator's translation ratio.

ISSUES: no material issue found. Ordinary measurability and finiteness
of f,q at the points under discussion are understood in the energy
statement. The stated conclusion remains one fixed coefficient
potential; a family q_w depending on the physical jump mark is
not converted into one finite dissipation by this proof.
