# Independent actual-law and source audit of PFC32

Date: 2026-11-19 UTC. Auditor: `/root/native_law`.
Candidate: PFC32 version 1.1,
`../notes/alternative_actual_padded_posterior_feedback_law.md`, exact blob
**`1564ce77441c9849912e893879daee284b4f9298`**.
Verdict: **NO_GAP_FOUND in the stated fixed-classical-stage scope.**

The complete candidate was read, with particular attention to its
actual-law construction, historical stopped label, original source,
and native limiting order. NCR32 at
`7bcc66dbb9f1842c82728ef53a47f244c3ecb7a1` was reread in full;
its preceding audit by this reviewer is
`native_audit_negative_conflict_curvature_history.md`, blob
`cce39815ab3d13cb533d3a9de4dbe10c11e5600e`.
The exact CPB v2 and NBC sources cited in NCR were previously read
and used in that audit. This is a mathematical review, not formal
verification, a uniform native limit, or a payment of conflict curvature.

## 1. The stored label and the physical row remain different objects

The augmented state records the physical phase, the honest-exit flag,
and the frozen label after exit. While live, its label is the actual
classical f_j at the current time and phase. After exit it is the
literal receiving value at that exit and remains frozen. The phase
itself continues under the common row.

The candidate never replaces the resulting conditional mean by f_j
at a current post-exit phase. It uses the first-label marginal and
its Radon--Nikodym derivative with respect to the phase marginal.
Such derivatives have jointly Borel versions on the standard Borel
state and probability spaces, for example through dyadic averages.
Null-set choices remain in [0,1]. At self-consistency they do not
alter the integrated physical compensator. Once the marginal curve
is fixed, the coefficient is one Borel function of physical time,
phase, and mark; the individual tag, stored label, and exit flag are
not supplied as extra arguments to that coefficient.

The auxiliary zero-label law is explicitly different from the real
law. Its q_lo generator and its density evolution are retained.
This avoids a common but invalid assertion that denominator padding
automatically follows an arbitrary real feedback row.

## 2. The denominator padding has the stated global lower bound

For the full additive kinetic baseline, initial phase to current
phase is a determinant-one linear shear plus an independent random
translation. The shear and its inverse have bounded operator norms
on the fixed time strip. A fixed ball captures a uniformly positive
fraction of the translation law. On that event the polynomial initial
density is bounded below by a fixed multiple of the same polynomial
weight at the target phase. Convolution with K_h preserves this
bound because the observer family has uniformly positive mass in
one ball on the declared compact positive-age interval.

No second moment of the additive stable law is used. Only its
uniform tightness on the finite strip is needed. The high moment
in PFC2 belongs to the chosen bounded-jump observer, not to the
full stable baseline. The audit treats PFC2 as the precise declared
observer premise; the fixed-stage construction does not require
its constants to be uniform when the fine age tends to zero.

## 3. The continuity estimate controls exactly the proposal measure

With common dominating marginal densities p,q and conditional
means a,b, the identity

    p(a-b)=(pa-qb)+(q-p)b

proves PFC6, including the sets on which one marginal vanishes.
This is an integrated estimate against the first incoming marginal,
not a false pointwise continuity statement for conditional means.

For the observed ratios, the denominators are at least delta R.
Writing the difference of the two ratios and using Q/Ptilde<=1
gives the polynomially weighted PFC7. Convolution on a compact
set costs only the PFC2 observer moment. All phase points used
by the excess row, including its two annular receivers, belong
to one fixed compact because both cutoffs are compact.

The term containing the conditional mean is bounded by PFC6,
while the backprojection differences are uniformly bounded on
that compact. This gives PFC9 after integration against the actual
incoming phase marginal. On the excess annulus, r(w)>=rho^2;
the Lipschitz threshold therefore turns this into an integrated
acceptance-probability estimate. Its constants can be large, but
are finite at fixed j, delta, h_f, epsilon, rho, and R.

Changing the incoming measure at a fixed Markov proposal kernel
is a total-variation contraction. Changing the acceptance rule
at a fixed incoming measure is bounded by the preceding integrated
estimate. The receiving state update is identical for the two
candidates. These two observations establish PFC10 on the
augmented state, not only on its unlabelled phase marginal.

## 4. The positive renewal fixed point yields a genuine common law

The baseline kernel S contains the actual additive stable paths and
their honest first source exit, including a jump overshoot. It also
contains the deterministic live-label update and the frozen stored
label afterward. Thus S is a time-inhomogeneous Markov kernel on
the augmented state and composes correctly across restart times.

The renewal formula PFC11 is the last-PROPOSAL formula, with rejected
proposals retained as identity state updates. Its mass is exactly
one: the no-proposal mass plus the integral of the last-proposal
density equals one. Positivity is preserved at every Picard step.
No differentiation of a moving delta mass in total variation is
required. Borel probability kernels can be integrated setwise,
and uniform total-variation convergence preserves measurability,
countable additivity, and unit mass.

PFC10 makes the renewal map a contraction on sufficiently short
intervals; finitely many such intervals cover the fixed strip.
The construction is causal. It never conditions the current source
on future proposal times or uses future marginal measures in the
coefficient.

After this deterministic marginal curve is frozen, finite-rate
proposals over the full additive baseline construct an actual
path law directly. Conditional on each present phase and proposal,
the prescribed Borel acceptance probability is used. The resulting
augmented marginals solve the LINEAR renewal equation with those
frozen proposal kernels. The fixed-point curve solves the same
linear equation. The bounded-rate total-variation uniqueness
inequality therefore identifies them. This proves PFC12 and the
posterior self-consistency on that one actual law.

The excess modifies only a finite annulus. The q_lo baseline keeps
all small and far marks, the increment-even compensator, and no
continuous martingale covariance. Honest exits are part of the
baseline and proposal updates before any limiting construction;
there is no weak exit-time convergence claim.

## 5. The source inequality is proved anew on the constructed law

Before the original exit chi_z=1. The regularized extremal row
q_eps^*=q_lo+Lambda A_eps differs from the exact extremal selector
only when a<0 and |a|<epsilon r(w). Its source loss is bounded by
Lambda epsilon r(w).

The actual q_M is the convex combination of q_eps^* and q_lo with
weight chi_w B_eps,M. The extremal estimate retains the strict
curvature/gap reserve; the lower-row estimate has the same reserve
plus Lambda b_-. Their convex combination therefore gives exactly

    Lambda[chi_w(1-B_eps,M)+(1-chi_w)]b_-
                           +Lambda epsilon r(w)

as the adverse debit, while retaining the common negative reserve.
This is PFC13. The first term is the same-history soft conflict
curvature. It vanishes when the actual padded objective is
nonnegative. No expectation of this term is transferred from an
old source law.

The omitted excess core and tail are paid with ORIGINAL classical
curvature: C_j|w|^2 near zero and 4M_j at infinity. Integration
gives C_j rho^(2-sigma)+M_j R^(-sigma), with all physical marks
still present through q_lo. The paired factor one half only
changes the displayed structural constant. The original PDE
tangent remains k_j^*, not q_M.

NCR's concave-fold/Tanaka and first-moment clipping arguments now
apply to this actual bounded-row law. Their raw drift, clipped
drift, bracket, immutable-bit fidelity, fold curvature, and complete
receiving-gap costs are all controlled by the PFC16 ledger.
The literal exit postvalue and native range error remain in e_j.
The conflict term is still an unresolved resource, exactly as stated.

## 6. The padded current has no unrecorded auxiliary-row error

Both the real and auxiliary components contain the same q_lo
baseline. Their combined mass is Ptilde and their combined first
moment is Q; the auxiliary first moment is identically zero.
The baseline quadratic identity gives q_lo D_(0,delta,h).
Only the real component has the excess beta. Its first moment is
beta fbar mu, so its exact paired current is the c_M term in PFC19.
This verifies the use of the actual stopped conditional mean.

The age-integrated excess uses ONE C_M and ONE physical row. Where
that excess is nonzero and C_M is negative, C_M>=-epsilon r(w).
Hence its current loss is at most Lambda epsilon I_r/2, without
an additional W_omega factor at this step. The threshold tolerance
was imposed on the already integrated C_M.

Subtracting a state-independent observer birth row from both prior
components reduces the common baseline to at least q_lo-a_birth.
The real live-label cross energy is bounded by the padded total
mass because P_real<=Ptilde. NBC absorption is therefore legitimate
with the stated structural constants. Its SOURCE payment does
carry W_omega, as PFC21 explicitly records.

Finally,

    Q^2/P-Q^2/(P+delta R)
       <=delta R

with the zero-density convention proves the risk-face padding
error. This also checks that the auxiliary mass changes actual
face values, rather than being silently removed from them.

## 7. The native limit remains a separate obligation

At a fixed j, the clipped original field is bounded and globally
uniformly continuous in phase. Evaluating that field at the copied
phase gives the estimator inequality PFC22; exits cost their actual
probability. Consequently a positive fine floor can be chosen
before constructing the feedback law, without circular dependence
on its unknown posterior.

Version 1.1 correctly warns that a j-dependent fine floor does not
automatically respect the inherited classical-then-native limit.
The weight W_omega can diverge, and the phase modulus and source
cutoffs are not uniform in j. The cutoff, padding, regularizer,
fine-face, and W_omega D_conf errors must be controlled jointly
in any later application. The large renewal-contraction constants
do not enter the already derived source/current ledger, but their
finiteness alone proves no uniform limiting theorem.

PFC32 therefore removes NCR's fixed-stage feedback-existence
premise in the stated regularized, padded construction. It does
not pay the original negative conflict curvature, finish an age
rectangle argument, or resolve the target. No revision is requested
for that precise auxiliary conclusion.
