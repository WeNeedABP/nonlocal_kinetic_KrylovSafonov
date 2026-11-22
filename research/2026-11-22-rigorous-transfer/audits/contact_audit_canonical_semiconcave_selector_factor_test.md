# Independent audit of CSF35

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Source: `../notes/challenge_canonical_semiconcave_selector_factor_bound_test.md`,
exact Git blob **333288295067d1f4ba54b7f14f2634139589ec0c**.
Verdict: **NO_GAP_FOUND in the unweighted coefficient-class diagnostic**.
No native two-height or actual-law weighted obstruction follows.

I read the complete candidate and reconstructed all of its source and
envelope claims. The HFA nuclear-norm criterion and its exact hypotheses
were read independently in the earlier GEF35 work.

## 1. Smooth encoding and positive-measure rectangles

At every phase at most one spatial cutoff and one radial bump contribute.
The amplitude A r_1^2 dominates the negative bump. The velocity Hessian
is O(d_0), the mixed Hessian O(d_0 r_1/ell), and the spatial Hessian
O(d_0 r_1^2/ell^2); hence a single fixed d_0 gives the full absolute
Hessian bound. All lower derivatives are uniformly bounded as claimed.

At a spatial plateau and v=0 the paired increment is exactly
2d_0 H_ij r_j^2 on the declared mark bands. The fixed epsilon=d_0/4
puts positive codes beyond the cutoff threshold and negative codes
below zero. For |v|<r_N/20 and marks between 1.4r_j and 1.6r_j, both
receivers remain strictly inside the bump plateau, the sender remains
outside every bump, and the L>=16 separation excludes every other band.
Thus the Walsh samples hold on genuine open rectangles, with evenness
and smooth source dependence, rather than at exceptional representatives.

## 2. Complete sources

The global Hessian and amplitude bounds give
|delta_w^2 U_N|<=C d_0 min(|w|^2,r_1^2). Its full stable integral is
C_sigma d_0 r_1^(2-sigma), including all large receivers. The spatial
derivative can occur only where |v|<=2r_1, so the material term is
O(d_0[r_1^2+r_1^3/ell]). Since r_1/ell is fixed and r_1<1, this is
bounded by C r_1^(2-sigma). The same absolute source estimate applies
to EVERY row in the fixed interval, not just the canonical selector.
The optional smooth time factor has zero initial value and bounded
derivative, so it preserves these conclusions.

## 3. Genuine quadratic envelope

With Q=4, Gamma=Q|z|^2/2-U_N has Hessian at least 3 Id and quadratic
exterior. Its conjugate is smooth, and Gamma<=Q|z|^2/2 implies
Gamma^*(Qy)>=Q|y|^2/2, proving F_N>=0. Fenchel duality gives the exact
inf-envelope C10. Its minimizer map is
y=z-Q^{-1}grad U_N, with inverse derivative uniformly bounded.
The displayed height formula, gradient formula, Hessian formula and
fixed-y time derivative all have the stated signs.

The material discrepancy is exactly (v_y-v_z)partial_x U_N, of size
O(r_1^3/ell). The transformed function has uniformly bounded Hessian
and O(r_1^2) amplitude, so its complete stable action has the same
O(r_1^(2-sigma)) bound. This verifies C13 for the actual original
height, including its full tails and exact zero birth.

## 4. Factor lower bound and scope

The canonical sampled matrix is a_0 J_N-e_0 H_N. Its nuclear norm is
at least e_0 N sqrt(N)-a_0 N. Any Hilbert factor with uniform source
and mark norms has sampled nuclear norm at most N B_*C_*, proving
C15. Fubini on the finite positive-measure rectangles makes the same
argument valid for almost-everywhere factor representations and
time-dependent factors at almost every time in the plateau interval.

The candidate therefore excludes an UNWEIGHTED uniform Hilbert factor
bound inferred solely from canonical selection, full-phase semiconcavity,
nonnegativity, zero birth, an exact quadratic envelope, and small full
source. It does not provide the complementary sharp native pair, does
not bound information along the actual selected law from below, and
does not exclude a height- or label-weighted source theorem. Those
limitations are explicit and are preserved by this audit.
