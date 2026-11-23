# Independent review of the scalar separated-prior curvature budget

21 November 2026. Reviewer: `/root`.

Reviewed SCC36 v1, `current_scalar_separated_copy_curvature_budget.md`,
Git blob `7ae7b968e6fe297b517454f86018798810b34f10`.
**Verdict: NO_GAP_FOUND in the stated frozen, compact, spatially separated,
one-dimensional scope.** This is a written mathematical review. It does
not certify propagation of the separation, selection of time-dependent
good sources, or control of true source/exit terms.

## Tail geometry and the full original mark integral

The scalar one-jump measure is the pushforward of
`A_copy |w|^(-1-sigma) dw dr`, `0<r<1`, by `(x,v)=(-rw,w)`.
The Jacobian in `(r,w)` is `|w|`, giving precisely
`A_copy |v|^(-2-sigma) 1_(0<-x/v<1, |v|>1) dx dv`.
At fixed x, its vertical distributional derivative includes both the
interior derivative and the sloping cone boundary at x=-v. Each has
tail total variation at most `C B^(-sigma-1)` on `|v|>B>=2`.
The fixed cutoff boundary at |v|=1 contributes nothing there.

In the N-jump convolution, after restricting the small-jump variable to
|v|<R/2, an output |v|>R requires one summand of size greater than R/(2N).
A smooth partition at B=R/(4N) can select such a summand with one
derivative cost O(1/B). Integration by parts moves one output derivative
to this summand and keeps all remaining derivatives on the small-jump
smooth density. Both the differentiated measure and partition terms
therefore give the extra inverse power R^-1. The coefficient is bounded
by a polynomial in N times ell^(N-1), and the factor 1/N! sums it.
For N>R/8 the full L1 derivative norm and the factorial tail suffice.
The small-jump far part is rapidly decreasing. This verifies S7, including
for the second derivative needed below; no unjustified pointwise
asymptotic expansion of the stable density is used.

For |x|>R, |v|<=R/4, the small-jump coordinates may first be removed
at cost O(R^-M) for arbitrary fixed M. If at most one of the N large
marks exceeds R/(16N), the other marks have total size at most R/16.
The spatial displacement then forces the exceptional mark to have size
at least 7R/8, whereas its uncancelled velocity has size greater than
3R/4. This contradicts the velocity restriction. Thus two such marks
are necessary. Their independent product intensity costs O(R^-2sigma)
times a polynomial in N. The factorial sum proves S8. This is an
integrated outside-cone estimate, not a statement that every remote
spatial point is in a two-jump regime.

## Overlap floor and posterior identities

In scaled coordinates every source lies in the square of radius
R_*=(1+R_0)h^(-1-1/sigma). A fixed-area proportion of the cone with
16R_*<v<32R_* and -3v/4<x<-v/4 stays a distance comparable to R_*
inside the one-jump cone after all permitted source translations.
Convolving its one-jump density with one fixed small-jump ball of
positive mass gives the uniform lower bound c R_*^(-2-sigma).
Integrating over area c R_*^2 gives S13. Both colour masses enter
through min(m_0,m_1); the asserted dependence on their ratio is necessary.

Relative first and second vertical score bounds of the same additive
copy pass through arbitrary positive mixtures. For b=p_1/(p_0+p_1)
they yield |b'|<=C b(1-b) and |b''|<=C b(1-b). The original conditional
rows enter only algebraically, and a>=lambda-A_copy>0. Completing the
square gives [j_*]_+<=C[b(1-b)]^2. The paired Taylor estimate at small
marks improves this by |u|^2, giving S14.

The identity p Delta b=Delta p_1-b' Delta p is exact, where b' here
denotes the translated value. Pairing its two orientations gives S16
with both products of first increments retained. For |u|<=1, the global
posterior Lipschitz bound then gives S17. For any u, S15 gives the first
bound in S18, while square completion gives its mass bound. These
estimates involve no differentiation or regularity of the physical row.

## The two output regions and scaling

Let e=h^(1+1/sigma), R=delta/(2e). At every output position, one entire
colour lies at spatial distance at least delta/2, because the two closed
spatial supports have distance at least delta. On
|v_out|<=delta/(16h), source translations change the scaled velocity
by at most R/4 once hR_0 is small compared with delta. The far colour is
therefore in S8's outside-cone region. Splitting outputs according to
which colour is far and using min(p_0,p_1) proves S20. Applying S14 and
integrating the complete stable mark measure pays this region by
O(R^-2sigma), before the physical h^-1 factor.

On the complementary velocity region, all source translations preserve
an enlarged high-velocity tail. For |u|<=1, second differences and the
product terms in S17 cost C |u|^2 R^(-sigma-1). For
1<|u|<=cR, the translation segment stays in that enlarged tail and the
first derivative bound costs C |u| R^(-sigma-1). For |u|>cR, the mass
bound costs C R^-sigma, which is multiplied by the outer stable mass
O(R^-sigma). The middle integral is
`R^(-sigma-1) integral_1^(cR) r^(-sigma) dr`.
It gives the stated R^(-sigma-min(sigma,1)) bound and the logarithm
at sigma=1. The endpoint marks and true large-mark tails are retained.

Restoring w=h^(1/sigma)u multiplies the current by exactly h^-1.
Dividing by the overlap floor gives S24. Since
R is a fixed multiple of h^(-1-1/sigma), its powers become h^sigma
and, when sigma>1, h^(1/sigma). At sigma=1 the bound is
h[1+log(1/h)]. All three are integrable at zero. The general positive
current bound C D/h pays every age interval bounded away from zero.
The argument works for c_*=1/8 as well as 1/4; its constants depend on
the retained coefficient, which is explicitly fixed and positive.

## Application boundary

The theorem is about a fixed prior during its copy-age integral. A
sequence of priors with gaps tending to zero, unbounded velocity support,
or vanishing colour mass has no common constant here. Native phase
separation alone does not imply its spatial separation premise. Stopping
actual descendants to preserve compact separated spatial supports creates
real exit terms. HFC36 rules out treating that compact restriction as a
conservative full-row law. Those terms may be large relative to the small
coarse overlap and must be estimated on the same current before a
chronological contradiction can be asserted.

Supporting input inspected: the complete SCC36 proof, its explicit
compound-Poisson construction, and the scoped TVA36 result and independent
review cited there. The additive reference kernel regularity is an
inherited input; the new review reconstructs the remote-velocity and
two-jump estimates and the posterior normalization from that input.
