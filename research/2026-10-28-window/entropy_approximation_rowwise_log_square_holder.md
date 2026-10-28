# Holder regularity from row-wise logarithmic square control

Date: 2026-10-28. Author: `/root/entropy_approximation`, with direct
classical-law realization by `/root/entropy_approximation/square_dini_audit`.
Status: complete candidate; fresh full composition audit underway.
This is a further proper-class theorem, beyond a single common increment
envelope. The unrestricted stable-kernel target remains unresolved.

## RWL1. Exact additional hypothesis and conclusion

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, and B>0. There exist a finite
logarithmic window length L_*>0, gamma_*>0, and C_*<infinity, depending
only on d,sigma,lambda,Lambda,B, with the following property.

Let f be a bounded classical solution in the exact original target domain
and conventions, for the original measurable increment-even kernel
K(z,v+w)=k(z,w)|w|^(-d-sigma), lambda<=k<=Lambda. Suppose there is a
measurable SCALAR a(z) in [lambda,Lambda], allowed to depend arbitrarily
on the full base z=(t,x,v), such that at every admissible base

    sup_(r>0) int_(r<|w|<exp(L_*)r)
                    |k(z,w)-a(z)|^2 |w|^(-d)dw <=B.     (RWL1.1)

Then the exact Euclidean interior estimate holds:

    ||f||_(C^(gamma_*)((1/2,1) times B_(1/2) times B_(1/2)))
       <=C_*[||f||_(L_infinity(D))+||h||_(L_infinity(Q))]. (RWL1.2)

The base-dependent rows need not share any increment support or common
majorizing envelope. The total logarithmic square integral in a row may
be infinite. The exponent and sufficient window length are qualitative
existence conclusions, not numerical bounds. The coefficient on every
row still satisfies the original stable bounds and increment evenness.

The scalar a(z) is part of the hypothesis; no measurable-selection theorem
is needed to construct it. A longer-window bound with the same B implies
(RWL1.1) by restriction. Cases B=0 or lambda=Lambda are already covered
by the scalar-factor theorem.

## RWL2. Inputs and the new closure interface

The proof uses the fully saved fixed-alpha sharp blowup STF, its sharp
temporal/range extension STE, and the raw-contact initial-fibre statement
DSC. These depend only on the original stable Pucci bounds and retain
the exact source and classical conventions.

The new direct realization is
`original_classical_row_budget_martingale_realization.md` (OCM), source
`068d2fd8522ac6671baa878b2fabea2983697aa6`, independently reconstructed
in `label_rigidity_original_classical_row_budget_audit.md`. It works
with the ORIGINAL normalized classical failure sequence, rather than
invoking unrestricted viscosity selectors. For each fixed alpha it gives
a conservative actual predictable kinetic law with a true martingale
u_alpha(-t,Z_t), and additionally a predictable scalar A_t in [lambda,Lambda]
such that

    int |k_t(w)-A_t|^2 |w|^(-d)dw<=B                    (RWL2.1)

pathwise for almost every time. All standard MRP moment, clipped-source,
energy, and sharp-modulus conclusions then hold. The construction accepts
the prescribed tagged compact initial law from DSC.

The final communication input is RCE1--RCE6,
`entropy_approximation_restart_entropy_communication.md`, source
`192cc2f995bf99323b666e823bfb47d3a65cb758`, independently audited in
`entropy_approximation_restart_entropy_communication_audit.md`. RCE6
excludes a nontrivial initial label visible in current position for any
actual predictable law with bounded-Hilbert reference and uniform GLOBAL
logarithmic square remainder. It uses conditional-restart EAD entropy,
kinetic Lebesgue differentiation, and tagged full support, not a common
Markov realization or a generic posterior-entropy sign.

## RWL3. Keep alpha fixed during EACH sharp classical blowup

Assume for contradiction that no finite logarithmic window length admits
any positive uniform Holder exponent and constant for the class (RWL1.1).
Choose once a stable moment exponent beta in (0,min(1,sigma)).
For EACH fixed

    0<alpha<beta/4,                                     (RWL3.1)

the same-time alpha estimate therefore fails at every finite window
length. STF2 justifies this implication: a uniform same-time estimate
would already give a positive full Euclidean exponent.

For this fixed alpha choose window lengths L_j->infinity and normalized
classical inputs whose weighted same-time alpha seminorms tend to infinity.
Apply STF to that sequence. The logarithmic measure is dilation invariant,
and the scalar a(z) simply composes with the Galilean/base rescaling, so
every normalized row retains its own window budget B.

STF's fixed-alpha temporal compactness and tail estimates give one
ancient continuous sharp profile u_alpha with a low and high unit-separated
same-time anchor. The outer parameter alpha is NOT sent to zero inside
this Arzela argument.

OCM constructs its actual martingale realization directly from these
original classical inputs. Here are the constraint details that distinguish
this step from an unrestricted Pucci realization. Each approximating law
uses the constant lambda small-jump part below delta_j, with delta_j->0,
and finite adaptive proposals above delta_j. Its kernel is extended by
lambda outside the growing equation region, with the scalar control also
set to lambda there. The cutoff need NOT preserve the row budget at
increments below delta_j. For any FIXED compact annulus A_R={R^(-1)<|w|<R},
however, it is eventually absent from A_R, and L_j>2log R. Hence

    int_(A_R)|k_(j,delta_j)(w)-a_j|^2 |w|^(-d)dw<=B       (RWL3.2)

on every actual control row, for all sufficiently large j.

Retain the scalar and kernel jointly as relaxed controls in the compact
set [lambda,Lambda] times U, where U is MRP's weak-star compact set of
even stable multipliers with respect to (1 wedge |w|^2)nu_sigma(dw).
The functional in (RWL3.2) is weak-star lower semicontinuous jointly
in (a,k), since on A_R the measures are equivalent with bounded weights
and it is a squared L2 norm. Therefore the limiting relaxed controls
satisfy (RWL3.2) for every integer R. Monotone annulus exhaustion gives
the global bound. Barycentering preserves it by Hilbert-space Jensen:

    int |bar k_t(w)-A_t|^2 |w|^(-d)dw<=B,
    A_t=integral a q_t(da,dk).                           (RWL3.3)

This is a PATHWISE uniform bound, not just an averaged occupation estimate.
The actual generator depends only on k, so adjoining the scalar changes
neither the martingale problem nor its characteristic identification.

The other load-bearing OCM interfaces are the finite-law phase absolute
continuity paying original equation null sets, the cutoff error paid by
each original classical test's own Hessian, the growing stopped-cylinder
exit/overshoot estimate, and convergence to the EXACT u_alpha. These are
proved in OCM; they are not replaced by a claimed support-preserving TVA.

## RWL4. Only now take the outer sequence alpha_n to zero

For every sufficiently small alpha, DSC gives two compact receiving-fibre
initial laws at the raw low/high anchors, with respective discrepancies
O(alpha), a uniform compact phase bound, and positive structural spatial
separation. Mix them with equal initial label probabilities. Use OCM with
this prescribed tagged law.

The true martingale u_alpha(-t,Z_t), the sharp same-time modulus, and
STE's pointwise O(alpha) overshoot yield the same clipped-color facts
as MRP5--MRP6: in elapsed time put
b_alpha(t,z)=clip_[0,1]u_alpha(-t,z), with the stated spatial reflection
if changing transport from X'=-V to X'=V. Then

    db_alpha(t,Z_t)=dN_t+dB_t,
    E TV(B)<=C alpha,
    sup_(t<=T)E|b_alpha(t,Z_t)-I|<=C alpha,
    E int_0^T Gamma_k b_alpha dt<=C alpha,                (RWL4.1)

with constants uniform in alpha. The control bound (RWL3.3) also has the
SAME B for every member of this family. A continuous martingale part of
u_alpha is allowed and is paid by the full bracket, exactly as in MRP.

Choose alpha_n decreasing to zero and apply LSP to these actual laws.
It removes its ONE fixed globally positive finite channel J, retains
both initial labels, and produces an actual subsequential limiting law
with an exact conserved spatial label

    I=chi(t,X_t) for dt tensor Q-almost every point.      (RWL4.2)

One must retain the augmented scalar controls through this LAST weak
limit as well. Before taking the limit, write the residual multiplier as

    k_n^res(w)=k_n(w)-j(w),       j(w)=J(w)/nu_sigma(w).

Retain the pair (A_n,k_n) of ORIGINAL controls; the residual generator
uses k_n-j. Its weak-star continuity is the same as MRP4 because j is a
fixed bounded even increment function. All original pairs satisfy the
GLOBAL sublevel condition (RWL3.3), a closed convex condition on the
compact-annulus exhaustion. Consequently their limiting barycenters
A_t,bar k_t retain it. The ACTUAL limiting residual multiplier is
bar k_t-j, still between lambda/2 and Lambda.

## RWL5. The reference after testing-channel removal is rank two

The limiting actual residual multiplier has the decomposition

    bar k_t(w)-j(w) = [A_t-j(w)] + [bar k_t(w)-A_t].      (RWL5.1)

Its remainder has the global logarithmic square budget B. The first
term is the bounded two-dimensional Hilbert factor

    b_t=(A_t,1),       c(w)=(1,-j(w)),

whose factor product has one structural bound because 0<=j<=lambda/2.
The full residual law retains the required stable lower bound lambda/2.

RCE6 therefore applies and forbids (RWL4.2). This contradiction proves
that some finite L_* admits a positive uniform Holder estimate, exactly
(RWL1.2). All input data and the contradiction class are fixed by
d,sigma,lambda,Lambda,B; the resulting exponent and constant depend on
no individual coefficient or solution.

## RWL6. Exact scope and distinction from the common-envelope theorem

There is no common deterministic increment envelope in this theorem.
Different base points may put their permitted rough energy on entirely
different logarithmic bands. Only each row's sliding square budget
relative to its own scalar a(z) is controlled.

This proof does not assert a general constrained TVA theorem for a
non-product L2 ball of increment controls. Such a theorem would require
a new one-sided Jensen estimate; the pointwise positive-part argument
of the fixed-endpoint TVA does not automatically apply. OCM bypasses
that issue by testing the original classical equations and retaining
their actual controls until the needed global-budget limit exists.

Likewise, the small-jump cutoff need not satisfy the row budget at its
very smallest increments. Only compact increment annuli are used before
the cutoff vanishes; the GLOBAL bound is obtained AFTER the actual-law
limit. No assumption about a state-dependent scalar stable SDE is needed
to implement that cutoff.

Infinite full-amplitude sparse rows can have infinite global square
budget, so this is not merely EDH restated. It includes SAH's strict
Rademacher-band examples and permits additional arbitrary base dependence
of band placement. Its scalar reference is different from SLW's arbitrary
fixed increment profile; neither should be silently substituted for the
other without the corresponding realization variant.

Arbitrary kernels with full rough activity on every small increment scale
need not satisfy (RWL1.1) for the sufficiently long required window.
Neither RCE nor the compact-annulus argument supplies that missing bound.
The original unrestricted target consequently remains unresolved.
