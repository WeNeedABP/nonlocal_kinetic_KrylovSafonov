# Independent audit of SPC38 v1: simplex completion and native history

Date: 24 November 2026 UTC. Auditor: `/root/repository_state`.

**CANDIDATE_VERSION:**
`../notes/root_simplex_completion_and_native_history_transfer.md`,
Git blob `75a082771ff9f6ac2ed8a438f46e1dc0532dfeb0`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** separate collaborating-agent written
reconstruction. The auditor did not derive or edit SPC38. The complete frozen
candidate and the four inherited mathematical sources below were read; their
local Git hashes were checked. Earlier QSE/PTO reviews were inspected as scope
records, not used as substitutes for the reconstructions here. No formal proof
assistant or numerical proof certificate was used.

**SCOPE_CHECKED_AND_NOT_CHECKED:** the same-law variational extension, bounded
three-slot raw-test/actual-selector interface at a fixed classical stage and
finite controlled annulus, zero-slot convention, exact baseline and material
identities, and action/energy histories with actual receivers. The underlying
SLO construction is an inherited dependency through the inspected QSL proof;
this audit does not independently reconstruct its entire historical martingale
construction. No uniform small-mark current estimate, enhanced stable reserve,
limiting copy comparison, new regularity sector, or target theorem is certified.

**VERDICT: NO_GAP_FOUND** within that stated auxiliary scope. The finite-annulus
current identity must retain the candidate's explicit combined-limit convention;
it does not itself justify separating potentially divergent full-mark pieces.

## Exact source and hypothesis checks

The following preceding-window sources were inspected in full, at these hashes:

| Source | Git blob | Interface used |
|---|---|---|
| QSE37, `potential_quadratic_source_envelope_relative_gap_and_current.md` | `ffc8eb9089f566b50757e9585d72eb0c371b3139` | One-slot infimum, Euler/material derivatives, nonnegative gap, receiving square, and copy |
| QSL37, `repair_quadratic_source_envelope_actual_law.md` | `6a6785bc7c7751d3f270abc2f932e53d56fc5a68` | Weak-prior continuity, bounded zero-slot continuation, and actual bounded-test selector |
| VSL37 v2, `potential_powered_cap_source_law_and_chain_birth.md` | `2e9f66627ea66e4c359768e9340fdaa44491b746` | Original powered fields, source constraints, inactive-constraint automaticity, and full square ledger |
| PTO37 v2, `challenge_price_transport_and_pooled_native_action.md` | `9d9658fc62b7ef59c2feadd6a1236d3d38b14f60` | Pooled action with honest entrance defects and all receiving tails |

These files are in `../../2026-11-23-selected-repair/notes/`. The native power in
VSL is a fixed integer at least two; the third field is a linear combination of
those already classical bounded fields. The row remains increment-even in the
same box, on one conservative common law. No source-receiver symmetry or new
source constraint is introduced.

## 1. Complement, baseline, and endpoint comparisons

Put W=v_0+v_1. Nonnegativity and original disjointness give 0<=W<=1, hence
v_2=1-W is a bounded nonnegative classical field on the entire phase space.
Its value outside the two original supports is one. Since A_q1=0,

    A_qv_2=-A_qv_0-A_qv_1.

The action estimate in (2.3) follows pointwise by the triangle inequality.
The displayed energy estimate also holds pointwise at every receiving mark,
before integrating any tail; see the sharper optional observation below.

For the one-slot objective, conditional Jensen gives N_p(s)>=int s^2 dmu.
Pointwise minimization of s^2+k(v-s)^2 gives k v^2/(k+1); multiplying by
c=(k+1)/k recovers the exact baseline int v^2. Testing with s=0 supplies
Q_k(v)<=(k+1)int v^2. Thus

    0<=Z^(3)-Z^(2)<=k int v_2^2 dmu<=kG

is a comparison on the same prior. It does not identify two different
optimized laws. Also, v_0v_1=0 and W+v_2=1 yield

    1-(v_0^2+v_1^2+v_2^2)=1-W^2-(1-W)^2=2Wv_2.

This verifies the baseline identity and its upper bound 2G. Consequently the
additional fine-gap cost is kG_* and no constant macroscopic floor is added.
The honest term k e_0, as well as k times any surviving source-approximation
forcing, must accompany shorthand O(k/H) statements; the candidate explicitly
retains these terms in its displayed estimates and entrance-order discussion.

## 2. Euler, complete current, and zero slots

For each nonzero slot, source stationarity gives

    B_i^obs s_i^(m-1)=k(v_i-s_i),  pi_i=2(k+1)(v_i-s_i).

Writing r_i=v_i-s_i, one has C_i=s_i^m B_i^obs=k s_i r_i. Therefore
pC_i+k r_i^2<=k v_i^2, and J_i^obs<=1 gives

    sum_i Psi_i<=c(3+k sum_i v_i^2)<=c(3+k).

The exact QSE completion of the native quadratic is

    Psi_i-v_i^2=c g_(0,i)+(pi_i/2-v_i)^2/k>=0.

Integrating the Euler expression recovers Q_k(v_i), including its quadratic
penalty, so the integral of this pointwise gap is Q_k(v_i)-int v_i^2.
There is no replacement by the optimized-square baseline int s_i^2.

At a true receiver, direct expansion gives

    Delta Psi_i-pi_i Delta v_i
       =c P_(power,s_i)+c k(Delta r_i)^2.

The square has a positive sign. All three slots use the same physical mark,
prior, and Gaussian. The envelope removes variation of the optimized source
s_i but leaves the literal Gaussian derivative of that slot. Summing creates
exactly the three one-slot copy derivatives, with no fourth term from the
linear relation defining v_2.

An absent slot has v_i=0 mu-almost everywhere and optimum s_i=0. QSL's
one-sided prior derivative gives Psi_i=(k+1)v_i^2 at a newly received phase,
while pi_i=2(k+1)v_i is zero at every actual sending phase for that slot.
This convention is necessary: receiving outside the old support still has
its true positive quadratic cost. For example, at an absent slot the
physical current is (k+1)int q(v_i')^2, the baseline current is int q(v_i')^2,
and the gap current is k int q(v_i')^2. No artificial colored mass is needed.

Finally,

    dU^(3)/dt=int sum_i [2v_i A_qv_i+Gamma_q(v_i)]dmu.

Subtracting this from the three QSE identities gives exactly (4.3), including
the sign and coefficient of the full negative energy term. The oriented-mark
convention is consistent with the even-row paired convention; no factor of
two is missing. This is an identity on the declared finite annulus. Its
combined full-annulus passage has precisely the limitation stated by SPC38.

## 3. Paid native action, energy, and true exterior values

For d_i=pi_i-2v_i, the interval 0<=pi_i<=2(k+1)v_i implies

    -2v_i<=d_i<=2kv_i,  |d_i|<=2kv_i    (k>=1).

Using the complement relation eliminates the third action exactly:

    sum_i d_i A_qv_i=(d_0-d_2)A_qv_0+(d_1-d_2)A_qv_1.

Since v_i+v_2<=1, each coefficient has magnitude at most 2k. This proves
(5.2) directly under the original sending law, without a posterior or contact
transport. Adding the full energy debit gives the stated 2k L_A+3L_E.
If a later inequality spends C_0k times the total three-slot energy, that
coefficient must be added to this same history bill, as the candidate does.

For completeness, summing the original source inequalities gives
A_qW>=-2F. With actual initial gray defect e_0, Dynkin's formula yields
G(t)<=e_0+2D_F. The two negative generator parts integrate to at most 2D_F;
their total signed integral is at most e_0. Hence L_A<=e_0+4D_F. The exact
square rule and W<=1 give

    d int(v_0^2+v_1^2)dmu/dt>=-2MF+int(Gamma_0+Gamma_1)dmu,

so L_E<=e_sq+2D_F. Disjointness gives
e_sq=int(1-W^2)dmu<=2int(1-W)dmu=2e_0. These calculations use all actual
receivers, including the exterior plateau. Separate cohort entrances are
handled by applying the same identity from each actual entrance and adding
its true mass and defect; they do not create a common zero-defect entrance.

### Optional sharper energy constant

At every source/receiver pair, both endpoint pairs are disjoint. Therefore

    Delta v_0 Delta v_1=-v_0'v_1-v_0v_1'<=0,
    (Delta v_2)^2=(Delta v_0+Delta v_1)^2
                    <=(Delta v_0)^2+(Delta v_1)^2.

Thus the factor 3 in the candidate can be improved to 2 throughout its
total three-slot energy bill. The weaker displayed factor 3 is correct and
does not affect the audit verdict. This observation supplies no Fisher or
stable-current reserve.

## 4. Most fragile extension: the third slot in the actual-law construction

The lack of compact support of v_2 causes no loss of the *bounded-test*
interface used at a fixed annulus. Here is the needed reconstruction.

The source minimization can still be restricted to 0<=s_2<=v_2<=1.
Its relaxed graph family is tight whenever the original fixed-mass priors
are tight. The colored measure s_2^m mu is dominated by mu; therefore it is
tight too. QSL's output-tail Holder estimate applies unchanged. The penalty
is bounded and continuous because v_2 is bounded and continuous. Conditional
Jensen collapse and strict source convexity give the same deterministic
unique optimizer. For upper value continuity, bounded continuous compact
approximations to the old source can be clamped to v_2; finite prior mass
controls the discarded source tail. Compact support of v_2 itself is not
required in any of these steps.

At a nonzero limiting slot, its colored mass is positive on some compact.
That compact supplies the Gaussian lower envelope needed for the locally
dominated negative-power backprojection. At a zero limiting slot, local
convolution convergence gives J_2^obs->0 and B_2^obs->infinity on source
compacts; the implicit equation forces s_2->0 and C_2=k s_2(v_2-s_2)->0.
The bounded raw Euler test therefore tends to (k+1)v_2^2, including when the
third colored mass vanishes. No uniform positive third-slot mass is used.

A finite sum preserves these raw-test continuity and boundedness properties.
On the finite controlled mark annulus its paired increments are consequently
admissible in the same SLO/QSL lagged bounded-test construction. The source
constraints, strict reference, and one-active-original-constraint property
are unchanged. The new row must optimize the new raw sum; SPC38 does not
reuse the previous optimizer. Since the resulting new law satisfies the
original constraints, the preceding native ledgers apply to that law.

This establishes the claimed extension at its stated stage and annular
level. It does not supply uniform derivative bounds as the third colored
mass vanishes or justify a new separately evaluated full-mark current.
Those stronger assertions would require the small-mark/copy estimates
that SPC38 explicitly leaves open.

## Remaining obligations

No material correction is required for SPC38 v1 in the scope reviewed here.
Its proposed estimate (7.1) remains unproved, including its constants uniform
in the native stage, p, k, and all priors. Low mass of the complement is not
by itself a bound on its Fisher-weighted current. Any complete target proof
must establish that uniform estimate, count the literal covariance copy
once, retain the combined tail limits, and check the native parameter order.

