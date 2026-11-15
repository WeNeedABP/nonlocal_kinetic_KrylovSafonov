# Independent audit of the multimode inverse search, version 2

Date: 2026-11-15 UTC. Reviewer: /root/lag_flux.

**CANDIDATE_VERSION:** complete
`../code/multimode_inverse_cauchy_search.py`, Git blob
`29e8bb94f0eb8008e1e5551c9c6c6a8002644468`, SHA256
`642428035dedce1416fb420d741bb571ff5b18a8896eb20a456766b8f7926273`.
The original frozen-row v1 is preserved separately in
`../versions/multimode_inverse_cauchy_search_v1.py`, blob
`e148a6eeec55bf3c2d14068b4ec478a38139e8c8`.

**PROVENANCE:** separate LLM worker from the root author. The reviewer
authored the already audited FRC/IRC continuum identities and interval
backend used as mathematical inputs, and had discussed the inverse
architecture with the root. Thus the review of the new search code is
independent at the implementation level, with collaborative mathematical
provenance disclosed. No external human or formal verifier is claimed.

**SCOPE:** exact algebra of the finite profile, actual physical transport,
full Cauchy symbol before numerical quadrature, Bernstein-control norm
logic, positive-quadrature supporting-functional LP, explicit rational
profile export, and the limitations of sampled source validation.

**VERDICT: NO_GAP_FOUND within the explicitly diagnostic numerical scope.**
This is NOT a certificate of any reported continuum source supremum, LP
optimality in exact arithmetic, or countersequence. Floating quadrature,
floating LP tolerances and all unsampled parameter regions remain outside
that scope. The code and output label those limitations directly.

## 1. Profile, physical transport and full marks

The real basis is cos(n theta+m pi v/R), with n>=1 and signed m, together
with cos(m pi v/R) for n=0. It is a legitimate restricted real Fourier
space. It has the additional simultaneous (x,v) reflection symmetry; no
claim that this spans every real profile is made. Bernstein differentiation
uses D(B_(j-1)^(D-1)-B_j^(D-1)), with correct endpoint zeros. The transport
matrix multiplies the actual velocity v by -2pi frequency n sin(angle).
No periodic surrogate for v is used.

For each mark phase theta_w, the centered increment is
-2 sin^2(theta_w/2) times the finite polynomial

    P=sum_(n,m) coefficient_(n,m) cos(angle) D_|m|(theta_w).

The grouped absolute-m arrays combine precisely the terms sharing the
same D_|m|. The full physical Cauchy periodization cancels the displayed
sin-squared factor, giving L_0 f=-(pi/R)sum |m| amplitude and
A=(1/R)int_0^pi |P|. No small-mark or physical-tail cutoff occurs in this
algebra. Numerical Gauss quadrature is applied only AFTER that exact
cancellation. Its constant-symbol error check is a useful calibration,
not a proof that the absolute-value integral is accurate.

For q=c-d xi sign(P), the sign is correct because sign(D_w f)=-sign(P).
The row is at the actual sender. Its collision value is cL_0 f+d xi A,
so clipping xi to [-1,1] gives the pointwise inverse residual. The v1
frozen row multiplication is also at the sender and has the correct
minus sign and Bernstein tensor ordering.

## 2. What the v2 support LP proves exactly

Let A_Q(f)=R^(-1)sum_j w_j|P_f(theta_j)|, with the POSITIVE Gauss weights.
For the previous profile f_old define

    ell_old(f)=R^(-1)sum_j w_j sign(P_old(theta_j))P_f(theta_j).

Then ell_old(f)<=A_Q(f) for every new profile, with equality at f_old.
The convention sign(0)=0 preserves both statements. Set B=Tf-cL_0 f.
The two linear inequalities

    B-d ell_old(f)<=H,  -B-d ell_old(f)<=H,  H>=0

therefore imply the DISCRETE inverse residual (|B|-dA_Q(f))_+<=H.
The code's `moments`, `support`, and both signed matrix blocks implement
exactly these inequalities. The support uses sign(P_old), without the
old scalar clipping factor xi. Thus a previously zero-residual field can
still improve; the overly restrictive frozen-row feasible set is avoided.

After updating the sign, the old profile is feasible for the next inner
LP with H equal to its current discrete residual maximum. The norm and
oscillation constraints are unchanged. Hence in exact arithmetic the
discrete objective M+H cannot increase. Actual floating tolerances can
produce small violations and are not promoted as exact monotonicity.

Crucially, this is an exact supporting functional for A_Q. It is NOT an
automatic one-sided bound for the CONTINUUM A. Gauss quadrature of |P|
can err on either side. The code correctly requires the separate exact
interval certificate before mathematical use of a source bound.

## 3. Norm grid and time interval

For a trigonometric polynomial of spatial phase degree N_x and velocity
phase degree M_v, a nearest point on an N_u by N_v periodic grid is at
phase distances at most pi/N_u and pi/N_v. The trigonometric Bernstein
inequality gives

    ||p|| <= grid_max + (pi N_x/N_u+pi M_v/N_v)||p||.

The code checks positivity of the complementary factor and constrains
the positive and negative grid values of EVERY Bernstein control
polynomial by that factor times M. Thus each whole control polynomial is
bounded by M, and positivity/partition of unity of the Bernstein weights
bounds f for the entire physical [0,1] interval. No time sampling is used
for this norm statement. The velocity grid covers the entire receiving
period; periodic wrapping is legitimate for this norm, independently of
the physical transport term.

The norm matrix block order matches the time-major coefficient ordering.
The scalar variables M and H are constrained nonnegative. The target
oscillation row is the difference at t=3/4,v=0, phases 0 and pi. With
frequency>=2, both exported physical points lie strictly in the target
interior. A reported equality of one is numerical until the rational
export is independently evaluated.

## 4. Export, refinement and exact limitations

The profile export turns each binary-floating coefficient's displayed
17-digit decimal into an exact rational, and inserts conjugate Fourier
pairs with the correct factor one half. The exported finite rational
function is therefore a concrete new classical profile. Its exact
oscillation and residual can be checked without a numerical solution
existence theorem. The decimal conversion itself makes no assertion
that the original LP constraints hold exactly for the export.

The warmstart time degree elevation is the exact Bernstein combinatorial
formula. Optional integer velocity-mode scaling defines an initialization;
it is not presented as a kinetic rescaling theorem. Dropping unsupported
initialization coefficients below the stated tiny threshold affects only
that initialization, not a later exact certificate.

Source grids include time and velocity endpoint limits. Since the optimal
inverse residual of the finite smooth f is continuous, these limits are
legitimate tests of its essential supremum on the open equation cylinder.
The full spatial phase period has length at most one half for the allowed
frequencies, so every sampled phase has an interior spatial representative.
Neither a double-resolution grid nor a fourfold mark quadrature refinement
controls all unsampled points. The substantial source increases observed
at higher frequencies are correctly retained as evidence of that issue.

Fixed time degree and fixed velocity degree are already closed asymptotic
classes in the scopes proved in TCG; multiple modes and unrestricted mark
rows do not remove those gates. This does not invalidate finite-scale
calibration, and no such invalidation is inferred here.

## 5. Independent mixed calibration

`../code/lag_audit_multimode_search_algebra.py` independently expands
Bernstein time polynomials into ordinary powers, differentiates those
powers, and evaluates the mixed physical transport. It also compares a
nonconstant sender-dependent mark row q=2+a(z)cos(theta_w), |a|<=1/2,
against the exact identity

    int_0^pi cos(ell theta)D_m(theta)dtheta=pi(m-ell)_+.

It checks the positive-quadrature support equality at the old profile,
the support inequality for forty genuinely different profiles, and the
norm-grid matrix against a separate dense periodic sample. The saved
result is `../results/lag_multimode_search_algebra_audit.json` and records
both source and audit-code SHA256 hashes. Errors in the independent
algebra comparisons were below 2.4e-14. These are floating consistency
checks complementing the proof reconstruction, not continuum certificates.
