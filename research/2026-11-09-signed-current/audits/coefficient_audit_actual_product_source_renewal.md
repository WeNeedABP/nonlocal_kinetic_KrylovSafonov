# Independent audit of actual product-source renewal

Date: 2026-11-09 UTC. Reviewer: `/root/coefficient_potential`.
Source: `../notes/actual_product_source_renewal_and_native_conductance.md`.
Frozen source blob: `1eeeb144c7952306654a2a108172302157545fc4`.
Verdict: **NO_GAP_FOUND in the stated actual-renewal, posterior-energy,
and native-conductance scope**.

This review reconstructs the common spatial source chain and the
information estimates from the displayed OPRT and fixed-source inputs.
It does not establish a lower conductance bound or a target theorem.
The review uses HSA/EBT/RSE's complete-cap conventions and does not
replace the original process by a newly reset process.

## 1. Product marks and common continuation

The source in ASR2 is a positive finite subkernel of the actual jump
measure. Marking those jumps by independent uniforms leaves the
original physical law unchanged. Its intensity is bounded by `kappa`,
so the number of marked events on the fixed strip is finite almost
surely. Removing this source would generally break increment evenness;
the source does not remove it or use such a residual law here.

At an actual marked event, its compensator factors as the predictable
incoming intensity times `r_b(v')dv'`. Thus the receiving velocity is
independent of the tag and earlier record conditional on the event time
and position. The first-birth selection is restricted to the prebirth
record, or a fixed receiver submark has already been absorbed into the
source. This restriction is sufficient for ASR3.

The same factorization holds at the second, third, and every subsequent
actual marked event. Hiding the event index preserves the factorization
because ASR counts each retained event without a future-dependent
weight. In contrast, a last-event-conditioned receiver need not be a
product. ASR correctly puts the last-event survival in the separate
kernel `H`, rather than inserting it into the successful source law.

Strong Markov continuation of the original physical family and the
independent marking mechanism gives a common future once the receiving
state is fixed. Averaging its product velocity therefore yields one
common kernel on `(time,position)` at successful source records. The
terminal record retains full phase. No incoming velocity, source index,
or hidden first-birth time must be added to that successful-state kernel.

## 2. All-event decoder error uses compensation, not stopping estimates

For `|v|<=R0` and fixed `R>=max(1,2R0)`, the actual lower receiving
kernel on `v' in B_R` dominates a constant times
`R^(-d-sigma)dv'`. Dividing by `|B_R|` in Jensen gives the exact
`C R^sigma` factor in ASR5. The OPRT receiving version is therefore
defined on the source sections that are used in ASR4--6.

The threshold inequality is valid also at ties:

    1_(I!=1_(g>=1/2))<=4|I-g|^2.

The deterministic Borel function `chi_R(t,x)` evaluated at the
continuous adapted position is predictable. The immutable tag is
known initially. Hence the compensated identity for the all-event
error is legitimate. Its two terms are bounded by

    C kappa int_0^T rho(t)dt
       +C kappa R^sigma E_phys
       <=C kappa[T rho(T)+R^sigma E_phys].

Monotonicity of the ordinary physical risk gives the displayed time
bound. This proves ASR6 directly. Restricting the nonnegative event
sum to the selected first source and its later sources is pathwise
domination; it does not condition the original posterior on an
uncontrolled future count. The use of a fixed `R` is justified because
only the bounded incoming source velocity enters this estimate.

## 3. First, potential, and last faces

The successful transition kernel `K` and the true-terminal kernel `H`
satisfy `K1+H1=1`. With count rate at most `kappa`, the no-event
survival probability on a remaining interval is at least its
`exp(-kappa duration)` lower bound. This follows from the survival
differential inequality; no conditional-Cox assumption is needed.

The total source potential `L` is finite. Conditional on the selected
first event, the expected number of later events is at most
`kappa(T-S)`, giving `L(total)<=p[1+kappa(T-a)]`. This step uses the
common continuation after the actual first event.

Index shifting the actual source chain gives, tag by tag,

    L=F+LK.

Each path has one unique last successful source, followed by its true
cap state. Conditioning there proves

    LH=B_T.

The terminal phase is not a cemetery record. These two identities
retain the initial source and the complete last-source face exactly.
They also explain why summing source endpoints does not create
multiple terminal tag masses.

## 4. Posterior energy over all actual iterations

For the common absorbing chain, `I -> Y_n -> Y_(n+1)` is a Markov
information relation. Consequently

    b_(n+1)(Y_(n+1))=E[b_n(Y_n)|Y_(n+1)]

and conditional Pythagoras proves ASR9. The posterior on the next
record is the next-index posterior; replacing it by the posterior on
the source potential would require an additional refit and is not
done in ASR9--10.

Couple every index to the same original path and the same true terminal
record. The two records differ only if the chain still has a successful
event at that index. Finite count implies convergence in total variation
to `B_T`. Homogeneous binary risk is Lipschitz for the sum of tagwise
total variation norms, since every candidate squared loss is bounded
by one. The energy sum therefore telescopes to

    Risk(B_T)-Risk(F).

The original ordinary terminal posterior is an admissible estimator on
the selected terminal measure, so this is at most `rho(T)`. This is a
single native information budget for arbitrarily many ACTUAL source
iterations; no event-count multiplier appears.

## 5. Conductance of one fixed spatial bit

For a successful edge, the bit inequality

    |chi(y')-chi(y)|
       <=1_(I!=chi(y))+1_(I!=chi(y'))

gives an incoming error at most `e_L`. The outgoing error is exactly
that of `LK=L-F`, so it is `e_L-e_F`. This reconstructs ASR11 with
the stated constant and the same fixed classifier at both ends.

For cap edges, use `LH=B_T` and the full-phase terminal classifier.
Its selected error is at most the original Bayes classification error,
which is at most `2rho(T)`. The complete graph estimate is therefore
bounded by `2e_L-e_F+2rho(T)`, in particular by ASR12. The integral
starts from successful states only, so terminal self-loops do not
repeat this error.

If each initial selected tag has mass at least `p_*`, its spatial
classifier mass loses at most `epsilon_R`, proving ASR13. The source
correctly leaves a lower bound for this Borel-set conductance open.
Neither full support nor coarse-ball steering proves that missing
bound.

## 6. Adjacent complete scales

For RSE's positive scale transition

    K_(r,h)=(r/h)Id+(1-r/h)R_h,

conditional Pythagoras yields ASR14. The identity branch gives both
`mu_r<=(h/r)mu_h` and ASR15. The nonidentity branch gives ASR16.
Thus the later posterior is defined on every measure used in these
comparisons.

Splitting `b_h(y)-b_h(y')` through `b_r(y)` and using the elementary
two-square inequality yields

    int mu_r R_h|b_h(y)-b_h(y')|^2
       <=2[h/r+(1-r/h)^(-1)][rho(h)-rho(r)].

At doubling scales the constant is exactly eight, while ASR15's is
two. Summing consecutive dyadic intervals telescopes the actual risk
increments. There is no logarithmic factor in these squared bounds.
Setting `r=0` is not allowed; the source retains EBT as the separate
birth-trace input.

## 7. Entropy at both scale endpoints

For `b in [0,epsilon]`, convexity in `b` shows

    KL(Bern(b)||Bern(epsilon))<=-log(1-epsilon).

The symmetric upper clipping interval has the same bound. Thus ASR18
is valid for a finite measure of mass `p` without a pure-birth
assumption. The clipped log losses are bounded, and they are Lipschitz
in their clipped estimator.

At zero age, continuous approximation of the clipped birth estimator
in the finite birth measure, followed by the actual right-continuous
postbirth path, proves the required upper limit for entropy. Data
processing gives the opposite inequality. At infinite age, complete
arrival convergence in total variation controls the infimum of the
clipped bounded losses. Sending the clipping parameter to zero proves
the other endpoint. This argument supplies the stated endpoint
justification without inferring entropy convergence solely from
quadratic-risk convergence.

## 8. Supported scope

ASR establishes an exact common source-record chain on physical time
and position, a finite actual source potential, all first and last
faces, a single fixed spatial classifier with all-event error `O(D)`,
and native posterior and conductance bounds. The adjacent-scale and
entropy refinements also check.

The remaining mathematical obligation is an actual communication or
conductance estimate compatible with this source potential and with
the common native profile. A replacement by independent new resets,
time-erased positions, or an unproved pointwise density lower bound
would go beyond the audited result.
