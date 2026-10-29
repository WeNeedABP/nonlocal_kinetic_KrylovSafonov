# Independent audit of the Hilbert sliding-window Hölder theorem

Date: 2026-10-28. Reviewer: /root/counterprobe, separate live agent from
the author /root/row_budget.

CANDIDATE_VERSION: row_hilbert_sliding_window_holder.md,
Git blob 7f8df955679eb86e06161880e0e2be58d8e72ea1.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent written reconstruction.
Read the complete HSH candidate, HGC and its separate audit, ROR, RWC,
RGL, TBI and EAD; read STF completely and the precise STE/DSC statements
and their supporting sharp-contact/range sections. Previously audited
RTB's time-dependent baseline and reverse-time pullback independently.
No numerical experiment or formal proof assistant was used.

VERDICT: NO_GAP_FOUND in HSH's new theorem/interface chain, with the
explicit imported STF/STE/DSC/LSP/EAD results retained at their stated
hypotheses. This is a proper coefficient-class result. The unrestricted
target is not proved by this audit.

## Frozen new dependencies and review scope

- HSH: 7f8df955679eb86e06161880e0e2be58d8e72ea1.
- HGC, row_hilbert_gram_control_compactness.md:
  c72f893075097809571c97a369a79bb7adf02c12, already independently audited
  by /root/audit_row, with a further localized-trace reconstruction.
- ROR, row_original_classical_martingale_realization.md:
  e1d7c45d9de47a7899638bd64c6e40d005e209c3.
- EAD, ../2026-10-28-window/entropy_approximation_square_dini.md:
  01b85bee9cf659fa60f1be7253d29aa7fa47751e.

The audit checks the fixed-alpha varying-window construction, selecting
one common increment factor per original classical input, the scalar
small-jump cutoff with only eventual annular constraints, PDE/source
null-set payment, original classical martingale passage, two successive
limits, finite-channel removal, and the Hilbert entropy/communication
application. It does not independently re-prove the entire historical
Pucci-contact theorem DSC/NPC, LSP's complete sharp-label theorem, or
EAD's entropy rectangle and external kernel estimate. Those remain
specified imported statements; none of their missing hypotheses is
replaced by agreement between reviewers.

## HSA1. The negation licenses a fixed-alpha sequence with varying L

For fixed d,s,lambda,Lambda,R,B, failure of HSH means that every finite
L class lacks every positive uniform Euclidean Hölder estimate. Fix a
sufficiently small alpha with 4alpha<beta<min(1,sigma). STF2 says that a
uniform same-time alpha estimate would imply a positive Euclidean
estimate, with structural geometry independent of the Hilbert class.
Therefore the weighted same-time alpha seminorm is unbounded separately
in every failed L class.

For any prescribed L_j increasing to infinity, one may select a normalized
classical input in that class with seminorm S_j as large as all current
STF thresholds require. The selected inputs share the original stable
ellipticity and source/data normalization. STF's compactness proof uses
only these properties, the fixed alpha, and S_j increasing to infinity;
it never requires one fixed kernel subclass. Thus it produces one sharp
ancient profile u_alpha from this varying-L sequence.

Keeping alpha fixed in this inner construction is essential. The local
Arzelà--Ascoli estimates need not remain compact as alpha tends to zero.
HSH correctly completes the entire inner actual-law construction first,
and only later runs the outer alpha limit through LSP.

## HSA2. The factor window is selected after the exact blowup

Let r_j be the velocity radius selected by STF's near-maximizing pair.
The normalized central window
exp(-L_j/2)<|w|<exp(L_j/2) corresponds to the single ORIGINAL increment
window with origin

    q_j=log r_j-L_j/2.

HSH1.1 supplies a factor pair for this deterministic q_j. It is shared
across all equation base points, not chosen separately for each row.
That distinction is required for a deterministic Gram coordinate later.

Under the exact Galilean and kinetic rescaling, the increment factor is
pulled back as

    c_j^norm(t,w)=c_(q_j)(t_j+r_j^sigma t,r_j w).

Its dependence remains only on normalized physical time and increment.
The spatial/Galilean part affects b, not c. Strong measurability, evenness
and both norm bounds are unchanged. The logarithmic increment measure
is dilation invariant, giving HSH3.1 with the same B.

Only one pair is needed per j. An uncountable measurable selection in
q is neither required nor used. If a further subsequence n(j) is chosen
for ROR's growing compact tests, its selected windows still have lengths
L_(n(j)) increasing to infinity; the annular argument is unaffected.

## HSA3. The extension and small-jump cutoff are class-correct in the limit

On a Borel good equation base set E, retain the original coefficient and
the selected baseline h=<b,c>. Off E extend the coefficient to lambda
and use

    b_ext=(1_E b,sqrt(lambda)1_(E^c)),
    c_ext=(c,sqrt(lambda)).

The product equals h on E and lambda off E. The c factor remains
deterministic in time and increment. Its squared norm is at most
R+lambda; b_ext has squared norm at most max(R,lambda), hence also at
most R+lambda. The residual square norm is unchanged on E and zero off E.
No lower bound, positivity, or stable-operator interpretation of h itself
is used. Only the FULL actual k is elliptic.

For each fixed classical compact test W_j, replace k by lambda below
delta_j, choosing delta_j after its velocity Hessian bound, with
delta_j tending to zero. The generator error is bounded by

    C Lambda ||D_v^2 W_j|| delta_j^(2-sigma),

so it tends to zero at the chosen rate. This cutoff need NOT preserve
the Hilbert row constraint at all increments. HSH explicitly avoids
claiming that false assertion.

For every fixed A_Q={Q^(-1)<|w|<Q}, eventually delta_j<Q^(-1) and
2 log Q<L_j. On that annulus the actual cutoff coefficient equals the
extended original coefficient and the selected window contains A_Q.
Therefore its squared difference from h_ext is at most B there.
Those are exactly HGC1.2's eventual annular hypotheses. The same single
B applies to every fixed annulus before exhausting them, so the limiting
global budget is B rather than a sum of annular budgets.

All triples also satisfy HGC's compact Gram/domination constraints with
R0=R+lambda. Borel/essential representative repairs can be made on a
joint base null set and increment-null fibers. They preserve the row
integrals. There is no use of arbitrary unrestricted Pucci selectors
inside the law being constructed.

## HSA4. The actual law pays null sets and preserves the sharp martingale

The fixed scalar lambda noise below delta_j is an additive independent-
increment process. Its integrated-position/velocity law has a smooth
density at every positive age by TBI's coercive Fourier exponent.
Finite proposals above delta_j, with Borel state-dependent acceptance,
give the literal cutoff kernel. Conditioning on the independent proposal
skeleton leaves a positive final additive segment at every deterministic
positive time. Hence the actual phase law there is absolutely continuous.

Tonelli pays every joint Lebesgue-null equation/source/representative
exception. This is a fixed-cutoff fact; no cutoff-uniform density estimate
or unrestricted endpoint smoothing has been asserted.

The ROR clock must be and is the reflected one:

    U_j(t,z)=u_(n(j))(-epsilon_j-t,z),
    X'=-V,
    k^elapsed(t,z,w)=k_(n(j))(-epsilon_j-t,z,w),

so the generator residual is minus the original h at that pulled-back
time. The factors and their Gram coordinate are pulled back by the
same deterministic map. No time derivative of c is taken.

The receiver-tail error is still

    C_T R_j^(alpha-sigma)+C e_(n(j)),

using the intermediate same-time alpha growth and the normalized original
whole-strip bound outside the expanding radius. Because alpha<sigma,
and the original STF exterior-tail quantity tends to zero, this error
vanishes. Large receivers do not need Hilbert approximation to pay this
function-tail estimate.

Stopping on the growing phase compact retains actual overshoot values.
Before exit the tests converge locally uniformly to u_alpha. At exit
their global bound C_T R_j^alpha is at most a fixed polynomial in the
actual path supremum. The stable beta moment and 4alpha<beta therefore
give uniform fourth moments and uniform integrability of the squares.
The stopped residual has vanishing expected total variation. Passing
jointly with the compact Gram/h/k control history yields the exact
square-integrable martingale u_alpha(-t,Z_t) in the limiting tagged
filtration.

The added Gram and h coordinates were predictable before passage, so
their past may be retained in martingale tests. The actual generator
uses only k; adjoining the coordinates does not change it.

STE's sharp range and DSC3's common compact receiving fibres depend only
on the profile's structural normalization. In particular DSC3 gives
c_*<=|x_*|<=1 and O(alpha) tag deficits at the two original spatial
anchors with one fixed compact velocity law. The possible unrestricted
viscosity approximations used to prove that intrinsic fibre statement
do not become the actual kernels used here. ROR's martingale algebra
and clipping then give the LSP O(alpha) budgets, uniformly in j and
factor dimension.

## HSA5. The outer limit and finite-channel correction are compatible

After completing each fixed-alpha inner construction, all resulting
laws share global residual budget B and factor bound R+lambda.
Their reconstructed increment factors are deterministic in time and
increment in one separable Hilbert space. Their initial phase/tag laws
have a uniform compact support and positive tag masses from DSC.
Thus HGC and LSP can be applied along one joint outer subsequence as
alpha decreases to zero.

Under LSP's no-selected-jump law, the ACTUAL multiplier is k-j, whereas
the compact algebraic coordinate k still lies in [lambda,Lambda].
This is a legitimate explicitly stated variant of HGC: its closed
factor/residual constraints are imposed on (G,h,k), while the smooth
test generator is the continuous affine function of k given by k-j.
The actual residual law retains lower ellipticity lambda/2, upper
Lambda, and the same moment/tightness estimates. Jensen gives
k_bar-h_bar with the original budget B; the actual limiting multiplier
is k_bar-j. No mismatched actual law is introduced.

To represent its Hilbert summand append to b the coordinate
sqrt(lambda/2), and to c the deterministic coordinate
-j(w)/sqrt(lambda/2). Since 0<=j<=lambda/2, both squared norm bounds
increase by at most lambda/2. Thus the final parameter is at most

    R+lambda+lambda/2=R+3lambda/2,

and the residual square budget stays B. The separate Hilbert summand
may again have either sign. Its positivity is not needed by EAD.

## HSA6. Global Hilbert entropy and the contradiction

The resulting actual law has k=<b_t,c(t,w)>+r_t with deterministic c,
bounded predictable b_t, and a pathwise global logarithmic square budget.
Conditional averaging onto the current phase leaves c unchanged,
contracts the b norm, and reduces the residual square norm. EAD applies
to the same one-time forward measures, not to a replacement path law.

Actual conditional restart at a deterministic time retains the
martingale identities and the pathwise budget for almost every past.
Kinetic dilation preserves the global logarithmic measure and both
factor bounds. EAD consequently gives the same normalized occupation
modulus uniformly over restarts and scales. These are precisely the
inputs in RGL's positive-volume communication proof. The argument never
requires the Hilbert summand to be an elliptic generator.

Along this SAME outer law LSP supplies I=chi(t,X_t) at almost every
physical time. Each nonzero tag branch has an absolutely continuous
spatial occupation by EAD, and RGL communication forces the other branch
to visit any positive-volume carrier. The tag is impossible. This
contradicts the initial exact negation and establishes existence of
some finite L_*, positive alpha_*, and finite C_* with the stated
d,s,lambda,Lambda,R,B dependence.

## Issues, scope, and verdict

No material correction to the frozen HSH source was needed.

Most fragile steps reconstructed: the fixed-alpha varying-L diagonal;
choosing one shared factor window after the classical blowup; using a
scalar lambda cutoff while retaining only eventual annular constraints;
and keeping original k as an algebraic coordinate after the actual
generator becomes k-j.

The conclusion remains a proper-class theorem. The unrestricted bound
on k does not bound the needed Hilbert norm and row residual on
arbitrarily long logarithmic windows. No estimate on L_*(R,B) closes that
gap. This audit therefore does not convert HSH into a resolution of the
saved unrestricted target.

