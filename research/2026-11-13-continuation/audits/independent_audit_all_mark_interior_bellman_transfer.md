# Independent addendum: all-mark interior laws for the fixed Bellman field

Date: 2026-11-13. Reviewer: /root/native_communication.
Exact reviewed source: FRT v2,
`a068751ba8137d64ace7efcb140d82286d453397`.
Scope: only its new Section 7, FRT18--26.
Intended source path:
`research/2026-11-13-continuation/notes/fixed_bellman_finite_rate_laws_and_counted_sources.md`.

The FRT v1 audit
`75b5f55542dac243f7bc6762fdd3461a4db3e6e0`
remains unchanged and fixes its own earlier source version.
The exact GSM v2 and IRB v1 constructions were read in the preceding
audit; their stated fixed-index value modulus is retained here.

## Verdict

**NO_GAP_FOUND in FRT v2 Section 7's stated auxiliary extension.**

For one fixed deterministic phase-Lipschitz all-mark control b in a
strictly smaller amplitude ball, the actual strong laws and the
same-space convergence are supplied. Matching its truncation to the
Bellman truncation pays the work without a below-cutoff mismatch.
The same continuous Bellman limit consequently has the claimed
curvature, fidelity, jump-energy and conditional-potential bounds
under that actual all-mark law.

No arbitrary measurable all-mark control, larger amplitude ball,
uniform derivative bound in the native classical index, or
structural spatial overlap follows from this review.

## 1. Structural bounds and measurable radial inverses

The GSM baseline satisfies q_s>=lambda/2. With q0=lambda/4 and
|b|<=eta'<lambda/8, every residual c_n=q_n-q0 and c_infinity
has a structural positive lower bound. Its upper bound is
structural, and its phase-Lipschitz constant is bounded by the
fixed GSM constant plus L_b, independently of n.

For every direction theta, the radial tail

    Phi_z(R)=integral_R^1 c(t,z,r theta)r^(-1-sigma)dr

is continuous and strictly decreasing from infinity to zero,
even when c has a radial cutoff discontinuity. It has a unique
inverse at rho^(-sigma)/sigma. Joint measurability follows from
the measurable monotone inverse construction. Evenness gives
the odd amplitude relation F(t,z,-w)=-F(t,z,w).

Structural bounds imply

    R comparable to min(rho,1),

with the sharper behavior 1-R comparable to rho^(-sigma) for
large rho. No radial derivative of the cutoff is required.

## 2. Direct phase-Lipschitz comparison

For two phases z,z',

    |Phi_z(R)-Phi_z'(R)|
       <=(L/sigma)|z-z'|(R^(-sigma)-1).

The positive lower bound on c gives

    |Phi_z'(R)-Phi_z'(R')|
       >=(c/sigma)|R^(-sigma)-R'^(-sigma)|.

For sufficiently small |z-z'|, these two estimates first make
R and R' comparable and then yield

    |R-R'|<=C_j |z-z'|R(1-R^sigma)
            <=C_j |z-z'|min(rho,1).

For larger phase differences, the structural bound on each
radius gives the same estimate after enlarging C_j. This
proves FRT19 uniformly in the cutoff index. It applies to
Borel radial coefficients as stated, not only to differentiable
ones.

## 3. Exact support of the cutoff error

If R_infinity>=delta_n, the two tail integrals from that radius
to 1 agree, since the physical coefficients differ only below
delta_n. Strict monotonicity therefore gives R_n=R_infinity.

If R_infinity<delta_n, the defining tail equation and the
structural lower bound imply rho<=C delta_n for sufficiently
small delta_n. Both radii are then bounded by C rho.
Consequently

    integral |F_n-F_infinity|^2 nu(dw)
       <=C integral_{|w|<=C delta_n}|w|^2 nu(dw)
       <=C delta_n^(2-sigma),

uniformly in time and phase. This verifies FRT20 including the
location of the cutoff in auxiliary mark coordinates.

## 4. Actual strong laws and the stopped coupling

The residual amplitudes are globally phase-Lipschitz in L2(nu),
with square-integrable bounds C min(|w|,1). Together with the
linear kinetic drift and independent truncated additive stable
noise, they give the small-jump strong laws by the same direct
Picard construction as GSM. Borel time dependence is sufficient
for that construction.

The full large physical rows are identical functions q_s+b
for delta_n<1. A common dominating finite proposal process,
with common proposed mark and acceptance uniform, couples their
large jumps. Before the first unmatched proposal, every accepted
large jump is shared and cancels exactly in the phase difference.

Freezing the difference at the PRE-JUMP value of the first
mismatch is essential. This omits the unmatched large mark from
the L2 difference. One may use the predictably stopped small-noise
equation: a large proposal and an independent small-noise jump
are almost surely not simultaneous, so this stopping gives the
same pre-jump difference.

Split the small-noise difference into its phase-Lipschitz part
and the coefficient-cutoff error from Section 3. The Poisson
maximal inequality and Gronwall then give FRT21. Global
Lipschitz constants keep this estimate valid after arbitrarily
large common jumps, whose individual second moments may be
infinite.

The integrated large-row mismatch intensity is bounded by
C_j|Z^n-Z^infinity|. Compensation up to the first mismatch
and Cauchy--Schwarz give FRT22. For every fixed tolerance a>0,

    P(sup_[0,H]|Z^n-Z^infinity|>a)
      <=P(mismatch)+a^(-2)E sup|pre-mismatch difference|^2,

which tends to zero. This establishes uniform path convergence
in probability, not merely weak convergence of marginals.

The same independent driving noises can be used for all n and
the limiting law, giving the common probability space needed
later. No moment of the individual full-tail phase paths is
used in the difference estimate.

## 5. Work estimates on the matching changing laws

For each n, b_n=b 1_{|w|>=delta_n} is an admissible actual
finite-cutoff control of size at most eta'. The Bellman and
control cutoffs coincide, so

    J_n V_n-L_(b_n)V_n
       >=(eta-eta')A_(V_n,>=delta_n)/2-C epsilon_n

has no small-mark residual. The same exact Dynkin, binary
affinity and bounded square calculation as in FRT v1 therefore
gives FRT23, with constants independent of the diverging finite
rates of b_n. The uniform near-bit reward input is evaluated
on each actually constructed controlled law.

From an arbitrary start (s,z), Dynkin gives

    E integral_s^H (J_n V_n-L_(b_n)V_n)
        =V_n(s,z)-E integral_s^H a theta
        <=V_n(s,z).

Nonnegativity of the reward is the required sign. Combining
this with the pointwise coercivity and V_n<=1 proves FRT24.
No native initial-tag estimate is needed for this conditional
potential bound.

## 6. The strong same-space limit

Choose a subsequence with almost sure uniform path convergence
using the convergence in probability just proved. A cadlag
limiting path has bounded range on a compact time interval;
uniform convergence places the entire subsequence in one
random compact phase set.

IRB/GSM local uniform convergence of V_n in time and phase,
and its common fixed-index modulus, then imply convergence
of every centered and first receiving increment at each
fixed finite nonzero mark. The receiving state v+w lies in
another finite random compact set for that mark.

At the same time t and fixed nonzero w, the cutoff is eventually
absent and phase Lipschitz continuity gives

    q_n(t,Z_t^n,w)->q_infinity(t,Z_t^infinity,w).

No continuity in t or w of b is needed for this pointwise
passage, because neither variable is shifted. The nonnegative
curvature and jump-energy terms therefore pass by Fatou on
the one common probability space times dt nu(dw).
Bounded convergence gives fidelity at each deterministic time;
taking the supremum afterward preserves the uniform bound.
This proves FRT25, with an innocuous enlargement of the common
constant if the three separate bounds are summed.

For every deterministic start (s,z), the same construction and
Fatou applied to FRT24 give FRT26. The limiting bound does not
depend on the phase-Lipschitz constant, although the convergence
proof at that fixed index does. Taking the supremum over starts
is legitimate because the estimate has the same constant for
each constructed starting law; a common exceptional set over
all starting points is unnecessary.

Thus a family b_j with arbitrary finite individual Lipschitz
constants is covered in the stated order: fix j and b_j, remove
the matching control cutoff, then take the original native limit.
This is not a theorem for arbitrary triangular controls changing
uncontrolledly within the cutoff limit.

## 7. Supermartingale passage and remaining scope

Before the reward interval,
V_n(t,Z_t^n)-C epsilon_n t is a supermartingale in the common
driving-noise filtration. Every coupled process is adapted to
that filtration, whose future Poisson increments retain their
independence. Testing the conditional inequality against any
bounded nonnegative past-measurable random variable and passing
by bounded convergence gives the limiting supermartingale
property under the actual q_infinity law.

The statement concerns the process. It supplies no classical
transport derivative of V_infinity. The conditional curvature
potential and full-mark actual jump work are valid conclusions;
a structural communication or overlap lower bound remains the
separate unresolved requirement.
