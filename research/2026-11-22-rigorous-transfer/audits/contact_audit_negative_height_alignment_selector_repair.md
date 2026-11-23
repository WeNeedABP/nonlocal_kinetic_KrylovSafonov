# Scoped independent audit of NCA35

Date: 22 November 2026. Auditor: /root/contact_envelope.
Reviewed source: communication_negative_height_mark_alignment_and_selector_repair.md,
identifier NCA35, exact blob
**616db0c2580d130098cb78f1ee33dc29e02be3eb**.
Verdict: **NO_GAP_FOUND in the stated paired-mark and finite-annular
optimization scope.** No complete propagation or target resolution
is inferred.

## Source reconstruction

I read the complete frozen source and reconstructed N1--N18.
I also authored the antecedent JCL35, so this review is independent
of the NCA derivation, but not independent-origin verification of its
JCL input. The true old Gaussian decision is kept fixed under each
source/receiver comparison.

1. At an active source f_i<H, the other field equals its global cap
H. Thus g_j=ell is a global minimum and each receiving increment of
g_j is nonnegative. The active exponential identity is exactly

    delta^2 g_i=-beta t d+B_++B_-.

On d<0 this gives G=beta t|d|+S, with S nonnegative and containing
the full inactive receiving contribution. This uses both true
receivers, including those where the active index changes.

2. For u=g_i'/t, B_s=t(u-1-log u). The scalar inequality in section 2
gives

    (g_i'-t)^2 <= 2 t max(1,u) B_s <=2B_s,

because both t and tu are at most one. The inactive square is at
most its nonnegative increment. Hence the literal sum of four
increment squares is at most 2S. The linear beta t|d| credit is
indeed untouched.

3. The global cap relation implies
h=sqrt(ell)*sqrt(Gsum-ell) at EVERY receiver. Convexity of its negative
gives -2 delta^2h>=-rho G. Expanding the two products then gives the
exact coefficient

    (phi_i+R-rho) beta t|d|=b_i d.

The remaining receiving coefficients are at least R-1. Applying
Young with epsilon=(R-1)/4 spends at most (R-1)S/2 and contributes
exactly -(R-1)^(-1) times the decision increment squares. Thus N9
retains the full linear b_i d and c_R S. N10--N12 follow with the
displayed signs.

All these statements remain valid for arbitrary mark size. At the
fixed classical stage and positive Gaussian band, the paired core
and squared increments are O(|w|^2); the full tail is bounded.
The complete stable integral is therefore legal for every
0<sigma<2. No receiver truncation is hidden in this argument.

## Exact constraint repair

On the finite annulus the minimal-height row is a on d>0 and b on
d<0. Its feasibility follows pointwise from that of any competitor.
The revised source explicitly chooses the d=0 values to agree with
q_free and maximize the raw objective; they do not enter the height
debit. I compared the complete current source with predecessor
a9d77b91: this tie clarification is its only delta.

With zero-objective ties selected minimally, the only costly
height-improving moves are precisely C_+ and C_-. The free constraint
excess e is no larger than Q integral_C |d|, because q_min is feasible.
Moving by sign(d)lambda toward q_min improves the constraint by
exactly integral lambda|d| and loses exactly integral lambda|A|.

Any move outside this conflicting set worsens both the objective and
height constraint and can be removed. Any excess improvement can
be scaled back without increasing cost. This proves the equality
with the constrained fractional-knapsack minimum in N17, including
the exact-e requirement. Weak-star compactness on the finite mark
measure and its linear constraints gives attainment; evenness is
preserved.

Testing q_min and dropping only nonnegative excess contributions
gives N18. N12 bounds its entire adverse d<0 component. The d>0,A>0
repair leaves a nonnegative raw contribution and therefore creates
no additional negative-current term. When both caps are inactive,
the full source constraint is automatic and the constant-a row is
feasible.

## Retained obligations

The source does not claim that D_R has a favorable sign or that its
weighted negative integral is paid by the signed gray functional,
the Jensen gap, or the covariance copy. It also does not remove the
material source term. Those limitations are mathematically necessary
and are retained explicitly. The exact aligned linear height credit
and the knapsack repair are valid new interfaces for that remaining
current problem.

This audit was reconstructed and saved through the GitHub blob API
during the observed local execution-environment outage. No local
write or branch update is claimed.

The first audit draft 7e90e3ea7933169480d3ad4e82454357849c3981
reviewed the predecessor with this same tie interpretation. It is
preserved separately; the present audit also corrects its source
filename to the author's declared repository path.
