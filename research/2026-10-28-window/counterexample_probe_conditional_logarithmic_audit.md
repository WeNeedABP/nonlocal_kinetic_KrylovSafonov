# Independent scope audit of conditional logarithmic separation

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND** in SCL1--SCL4 within the stated scope.
Frozen source: `sharp_profile_conditional_logarithmic_separation.md`,
`766c76142ace8a00585203303dc942847864ab49`.

I read the entire candidate, reopened LSP1--LSP4's actual finite-channel
removal/receiver identities, and reopened the conditional-parent note.
The same-time logarithmic inequality in SCL1 is explicitly inherited
from LNM, not credited here as a new mechanism. This audit focuses on
the weighted actual-limit passage, conditional live-defect budget and
arbitrary-coupling phase-path consequence. No spatial crossing trace
is inferred.

## 1. Weighted receiver bound and same-time coupling passage

The globally positive fixed channel satisfies
J(u-v)>=c(1+|v|)^(-d-sigma) for every |u|<=1. Since the label is binary,
averaging |b-I| over this fixed absolute-velocity ball equals |m-I|.
Thus LSP's discounted receiver identity gives the weighted defect
bound directly; no velocity-cutoff optimization or changed law is used.

Sharpness bounds the difference of the TWO receiver means at distinct
spatial points. Rearranging and dividing by alpha gives exactly
F_alpha(log_+(1/|x-y|)) bounded by a constant plus the two defects
divided by alpha. Integration uses only the marginal domination of a
same-time subcoupling, so it holds uniformly over ALL such subcouplings.

For passage to the limit, the actual limiting velocity has no fixed-time
jump because its compensator is absolutely continuous in time. Hence
joint tagged state laws converge at each deterministic time. The bounded
continuous velocity weight preserves weak spatial convergence there.
Choose spatial partition cells whose boundaries have zero integrated
limiting occupation. For almost every time their weighted masses then
converge, and boundedness gives L1 convergence in time.

The proposed matrix coupling lift is valid: multiplying each target
cell-pair mass by the minimum of its row and column prelimit/limit ratios
keeps BOTH marginal sums admissible. Empty rows or columns carry no
mass. The factors tend to one at every positive limiting row/column.
Normalized products inside cell pairs then give genuine measurable
same-time subcouplings. Refine space and exhaust compact sets; physical
time is never discretized or erased.

The capped logarithm min(log_+(1/|x-y|),N) is bounded and continuous,
including on the diagonal. F_alpha of that cap converges uniformly to
the cap divided by 1+sigma. Weak passage followed by monotone convergence
therefore proves the uniform limiting logarithmic transport cost exactly
as stated. Merely weak convergence of integrated occupations, without
the time-section input, would not have justified the coupling lift.

## 2. Exact conditional supermartingale

On the residual law, binary linearity gives

    dD=dM+dB^I+(qD-A)dt,
    B^I=(1-2I)B,

where A is the actual finite-channel receiver deficit. Discounting
removes qD. Write the conditional remaining weighted variation as

    E[total weighted |B| variation | F_t]
           -int_0^t exp(-qu)d|B|_u.

The first term has a cadlag uniformly integrable martingale version,
and the second is continuous finite variation. Consequently the S in
SCL3 has drift

    exp(-qt)(dB^I-d|B|)-exp(-qt)A_tdt,

a nonpositive measure. S is nonnegative and integrable, hence a true
supermartingale. Optional sampling in the ORIGINAL marginal filtration
at a bounded stopping time gives both the conditional future A budget
and E S_tau<=E S_0<=C alpha. The sign and the use of total variation
are correct; no semimartingale formula for the spatial receiver mean
has been inserted.

At a deterministic restart s, A>=c W delta_I turns this into a future
weighted spatial defect bound for each conditional past. Applying the
same pointwise logarithmic inequality to any subcoupling of two such
conditional future measures yields SCL3.3. The total subcoupling mass
is bounded by the fixed horizon, paying its constant term.

The random budget S_s/alpha has bounded first moment, not a pathwise
uniform bound. Conditioning on a rare event costs exactly its displayed
probability denominator. The source correctly refrains from asserting
uniform rare-history communication or a conditional limiting theorem
without retaining these random budgets.

## 3. Arbitrary path couplings need no enlarged-filtration stopping theorem

Discounted D is bounded above by S. Marginal Doob maximal inequalities
therefore give P(sup_t D_t>alpha R)<=C/R, including conditional tag laws
because their masses stay bounded below.

If two opposite-tag paths ever have kinetic phase distance below
exp(-R), the sharp same-time PHASE modulus forces the sum of their
live defects to be at least c alpha R, for R above a fixed constant
and alpha R<=1. Thus the near-meeting event is contained in the union
of two MARGINAL large-defect events. This is valid for every coupling
of the two marginal path laws, including anticipative/non-coadapted
couplings. No stopping time of the coupled filtration is used, and
no marginal martingale is presumed to remain a martingale after an
arbitrary coupling enlargement.

For any limiting path coupling, standard gluing of convergent marginal
couplings on Polish Skorokhod spaces supplies prelimit path couplings.
Finite collections of deterministic evaluations are continuity points
almost surely, by the absence of deterministic jumps in each marginal.
The event that one of these phase distances is below exp(-R) is open
in the finite evaluation vector, so Portmanteau passes the same bound.
At fixed R the condition alpha_n R<=1 holds eventually.

Exhaust rational times and include T separately. Right continuity means
an actual phase intersection at any t<T forces zero rational-time
distance infimum; T was explicitly included. Finally let R increase.
This proves the asserted absence of simultaneous PHASE intersections
under every prescribed-marginal coupling. The argument does not claim
an arbitrary stopping-time state-evaluation convergence.

## 4. Exact remaining limitation

The receiver mean is controlled against dt times weighted occupation,
and its future conditional INTEGRAL is controlled by S. It does not
inherit S's semimartingale structure. A spatial crossing of two paths
with different velocities is fully compatible with the phase-separation
statement, and a transverse crossing has locally integrable logarithmic
spatial-distance cost. Hence neither the logarithmic occupation bound
nor phase-path nonintersection supplies a receiver trace on a singular
crossing current. The source's remaining-obligation statement is correct.
