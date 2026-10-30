# Reconstruction of the material and binary-current interfaces

Date: 2026-10-30. Auditor: `/root`.
Verdict: NO_GAP_FOUND at the exact scopes and frozen versions below.
This is a mathematical reconstruction, not formal verification or a
resolution of the unrestricted target.

## 1. CMD: separate material derivative

Audited `current_classical_material_derivative_budget.md`, Git blob
`207ec1c8e0ae26df5aeab4a8c216f433476b3ec9` in full. The core proposal
to pay the material derivative separately was reached by the author and
root independently; this audit is a reconstruction of the written proof,
not a claim of independence from that proposal.

The smoothed concave cap equals its input below kappa-epsilon and is
constant above kappa. Its active derivative therefore lies entirely
inside the saturated-selector region. The two active regions are
disjoint, giving g'(U)=(s0+s1)/(2 kappa_epsilon). On an active branch,
the exact original equation supplies the curvature term with its actual
row k; the changed row q has a negative margin lambda/2 on the retained
annulus. The paired concavity gap J_i is nonnegative on every mark,
including the unchanged complement of that annulus.

The cap sum has initial value kappa_epsilon plus the initial near-bit
error and lower bound kappa_epsilon minus the terminal overshoot. Taking
stopped expectations thus pays both increasing compensators. The same
positive source in their decompositions cancels in the cap difference.
The active original curvature then pays |T G| and the paired identity
pays the full |D_w G| integral, retaining Tail_E explicitly. No uniform
classical Hessian bound or diagonal rate has been inserted.

The scope limitation is essential and correct: these are integrals
against the ACTUAL occupation. The product with a smooth test retains
I L_q phi after the small field source and cross term vanish. It gives
the tagged forward equation, not free-flight invariance of the spatial
decoder. The original exterior and stopping boundary are retained.

## 2. SPR: signed passive action

Audited `current_signed_passive_risk_bound.md`, Git blob
`e8b356df1223f8cc81e552c91a9127d01160f255` in full, using the previously
audited SPA score bounds. For small marks, centered posterior derivatives
and copy-shift comparison give E|A(w)|<=C R |w|^2/r^2. Integrating the
stable measure below r=h^(1/sigma) gives C R/h.

For large marks, the exact identity is current = old squared prediction
loss minus the mean of the two shifted losses. It is bounded above by
the old loss pointwise. Multiplication by an arbitrary correlated
NONNEGATIVE coefficient bounded above by Lambda is legitimate: on a
negative-current sample the desired upper bound is automatic, and on
a positive-current sample use both inequalities. The stable tail rate
is C r^(-sigma). Thus the signed bound T_k<=C Lambda R/h holds without
any coefficient regularity or finite-feature representation.

This proof would fail for a sign-changing multiplier or after replacing
T_k by its absolute value. Dividing by risk still leaves C/h. The note
correctly does not turn this into CAR's normalized-current integrability.

## 3. LPD: all-coupling cost and the correct order of limits

Read and reconstructed `cutoff_log_coupling_posterior_dini.md`, version
`484dc034eefecd0376ab0d30580301b148cf161e`, including its inherited-priority
reconciliation. One finite bottom-up matching exhausts the smaller mass
in EVERY nested dyadic cell. Since higher matchings only pair opposite
child surpluses, they cannot disturb an already saturated child. The
same single plan pays the sum of all levels through its logarithmic
cost; no supremum is interchanged with a divergent scale sum.

The exact posterior cross-plan has marginals bounded by the original
two priors and total mass equal to their posterior variance. Its distant
pairs require at least one large observation displacement. The marginal
bound pays that tail before integration. A random grid of side comparable
to sqrt(e) captures at least half of the close pairs, and the remaining
tail integrates against de/e because the noise has a positive moment.
The grid term has coefficient 4K. Bounded costs justify finite-depth
truncation. Joint spacetime noise can be removed from the time coordinate
by data processing while retaining the same hidden prior.

LDB already contains the nested matching and Dini mechanism; LDN even
permits only a logarithmic noise moment. LPD adds an alternate exact
posterior coupling proof and the explicit joint-time interface. The
compact microconcentration example correctly warns that a bounded family
of logarithmic costs need not have uniformly vanishing microscopic
Dini tails. Only a fixed limiting prior has that latter property here.

## 4. GRS: original construction and later addenda

Reconstructed GRS1--7 at `a875de766c2b54cf2ec9c53c52ba01395f8d87fc`.
Root proposed the geometric weight, so this is a joint-contribution
check rather than its independent audit; the separate cutoff audit
records that independent reconstruction. The literal receiving kernel
is dominated by the stable lower bound globally. Summing the optional
deficit estimates with deterministic weights 2^(-(j-1)) is valid and
compensation gives exactly the weighted receiving prior.

At a selected jump the additional product increment is minus
W_pre phi(receiver)/2, so the weighted forward equation has a receiving
sink. Subtraction from the original law gives a POSITIVE source, with
the exact same deterministic prelimit row. The pathwise identity
sum birthweights = 1-W makes the born population and all its nonnegative
future budgets dominated by the original population. The probability
law itself has not been changed.

The source prior has positive mass and the same null sets as the
limiting original spatial occupation when the count/control variables
are retained. This does not identify the row after conditioning only on
phase, or imply uniform microscopic-tail control. Sections added after
the frozen GRS1--7 version require their separately recorded audits.

## 5. Exact conclusion

CMD, SPR, LPD, and GRS each close a concrete interface at their stated
scope. GJL separately combines GRS with STE into a joint all-couplings
log budget, with its own independent audit. None removes the fresh-source
uncertainty edge or the normalized positive-age current. The exact
unrestricted Holder problem remains unresolved.

## 6. EBS: equivalent born population and its own common colored row

Independently reconstructed `cutoff_gaussian_equivalent_born_source_system.md`,
frozen Git blob `ae8dfc6eb5289c05920b5aa760ac28f165ff44b4`, in full.
The Gaussian receiver is globally dominated by the original lower stable
kernel because its tail absorbs the polynomial in the receiving velocity.
Every actual nonzero jump then has strictly positive marking probability.
The stable lower bound implies a jump before every deterministic positive
time. Conditional independent marking has summable acceptance probabilities,
so the product formula for E[W|unmarked path/control] is valid and gives
strictly positive E[1-W|unmarked path/control]. This proves beta_i(t)
equivalent to rho_i(t) on this FIXED freshly marked actual law.

The weighted collision measure of the born population is bounded above
and below by structural constants times beta times the stable mark measure.
Its Radon--Nikodym row is measurable and can be chosen increment-even.
The product increment at a selected birth is W_pre phi(receiver)/2,
giving the stated positive source. Since the already established bit
is a function of (t,x), each colored born collision measure is the same
restriction of this total collision measure. Thus the TWO born colors
share k_beta, without identifying it with the original or surviving row.

The source base is equivalent to the born spatial occupation but not
necessarily to its phase occupation, and their density ratio is not
bounded. PSH's bounded normal-current test extends to a finite positive
source and yields the stated affine-hyperplane restriction on the singular
spatial base. It does not promote the receiving Gaussian directions to
positive-age occupation directions. The Gaussian sharp joint modulus
costs 1+O(alpha), by its uniformly finite logarithmic moment. A freshly
marked limiting law has no automatically inherited quantitative Dini
constant from another marking. These caveats are all retained correctly.

Verdict for EBS at this frozen version: NO_GAP_FOUND at its exact auxiliary
scope. It strengthens the positive-source formulation, not its missing
initial-tangent trace or the unrestricted theorem.
