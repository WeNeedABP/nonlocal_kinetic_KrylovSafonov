# Independent reconstruction of the bounded-cone native matrix ledger

Date: 2026-11-17 UTC. Reviewer: `/root/fourier_contrast`.

CANDIDATE_VERSION: NCM26 v1,
`../notes/native_bounded_cone_matrix_risk_and_complete_kinetic_ledger.md`,
Git blob `6f0089762906965e7e1f3752547c47d74484abe1`.

VERDICT: **NO_GAP_FOUND in the stated same-law identity, derivative
bounds, feature injection and native-face comparison.**
The receiving covariance and the literal source remain open exactly
as stated in NCM6. This review is not formal verification.

## 1. Review provenance and exact source packet

The reviewer independently reconstructed NCM's population equation,
observation derivative, physical/copy/source signs, Sylvester scores
and positive-floor full-tail passage. The reviewer DID author SMB26
and NCF26, and communicated the relative Sylvester derivative idea
before NCM was written. Consequently this is an independent review
of the resulting NCM ledger, not an independent origin or independent
review claim for those shared helper lemmas.

The following complete source statements and their load-bearing
proofs were inspected:

- NCM26 v1, exact candidate above.
- SMB26 v1, `d90b6f4e2c44ac36c162b1fb3c7a360c02d1bb42`.
- NCF26 v1, `2f13418b8e84a6e5243070a0be7848c747f66b07`.
- Their separate root audit,
  `root_audit_symmetric_bayes_and_natural_chart.md`,
  `6d0d27e52a4400d2f29f46812db2ae289ba50e20`.
- NLA v2,
  `research/2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`,
  especially its unchanged actual law, marked reset, and canonical
  non-even natural drift.
- HVR v1,
  `research/2026-11-13-continuation/notes/harmonic_variance_reduction_and_product_reset_commutator.md`,
  `39f5d7e13dbbb32466bbae912a7c1c5a05834c14`.
- TBC,
  `research/2026-11-10-transport/notes/tempered_ballistic_copy_scores_and_conditional_native_ledger.md`,
  `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc`.
  Its full kernel proof was reopened: TBC6, not an unstated new
  heat-kernel estimate, supplies NCM7.
- BLC26 v2,
  `../notes/native_recent_brier_logarithmic_moment_condition.md`,
  `9675387c07ba3257a62d1e6d53048a951022ab4a`,
  including its actual phase-box construction. That source is used
  here only for positive definiteness at fixed floors.

The later all-order algebra companion SPD26 has a separate frozen
version. It is not needed to establish NCM's first/second-order
estimates and is not silently included in this verdict.

## 2. Same population and scalar-risk comparison

HVR1 is a positive seeded mixture of the SAME actual natural
continuations of the literal product sources. Differentiating that
mixture gives

    partial_c nu_i=A_c^*nu_i+h^(-1)(B_i-nu_i).

Thus NCM1 is correct. The coefficient h^(-1) is a population-source
rate, and is not confused with NLA's actual marked-reset rate a_*.

The normalized feature vector has norm at most one and pairwise
inner product at least (1-a^2)/(1+a^2). Applying SMB's sharp cone
bound gives exactly

    ((1-a^2)/(1+a^2))^2 Bcal<=Rcal<=Bcal.

The constants do not involve a conditional Gram inverse, a birth
color mass, or the classical index. Therefore the established
scalar native fine and coarse faces transfer with their original
law and parameter order. This does not establish a new source
estimate at a moving fine face.

On a nonzero birth fiber and positive physical/observation floors,
BLC's actual phase boxes give positive mass in d+1 velocity balls
whose normalized feature vectors span R^(d+1). Positivity of k_tau
then makes M positive definite pointwise. A uniform lower
eigenvalue is unnecessary. Zero-mass fibers contribute zero.

## 3. Sylvester bounds and the risk-weighted score

TBC6 proves

    |D k_tau|<=C a_tau^(-1)k_tau,
    |D^2 k_tau|<=C a_tau^(-2)k_tau.

Multiplying by the positive rank-one G and a positive color measure
gives NCM7 as quadratic-form inequalities. Differentiation under
these finite integrals is justified by the same relative bounds.

For MX+XM=2H, write C=M^(-1/2)HM^(-1/2) in an eigenbasis of M.
The two displayed entry identities in NCM2 are exact. The integral
Sylvester inverse preserves Loewner order, so ||X||<=b when
||C||<=b. The weighted similarity has Frobenius norm at most
2||C||_F<=2sqrt(n)b. No claim that the similarity is selfadjoint
is needed.

For the first differentiated equation, for example,

    M^(-1/2)(DM)W M^(-1/2)
       =[M^(-1/2)(DM)M^(-1/2)]
                          [M^(1/2)W M^(-1/2)].

Both factors have the stated uniform norms. The transpose gives
the other product. At second order the same calculation applies
to D^2M times W and DM times DW, since DW already has both bounds.
This proves NCM8 without differentiating an eigenbasis or invoking
a matrix condition number.

For NCM9, stationarity is

    sum_i int [(iI-W)psi] dot H psi k_tau dnu_i=0

for every fixed symmetric H. Differentiating at the observation
point gives the source's score identity. The interchange of
Tr[(DW)MH] and Tr[(DW)HM] is legitimate because all three
matrices are symmetric and trace is unchanged by transposition.
Taking H=DW gives a nonnegative left side
int |(DW)psi|^2 k_tau dnu. Cauchy--Schwarz with the current
squared loss gives NCM9. No source posterior is fitted in this
calculation.

## 4. Full natural feature injection

NCF uses NLA's genuine constant-rate product channel to obtain

    Gamma^g(b.beta)>=a_* c_eta |b|^2,

and the exact ground identity to bound |L^g beta| uniformly.
Both use every actual receiving tail. The natural canonical
drift is included.

For the normalized feature, the coefficient b_a in NCM10 has
the required factor 1/(1+a^2). If phi=z.psi, then

    |z|^2<=2(1+a^2)phi^2+(1+2a^2)|z_v|^2.

Adding phi^2 to the separated block bound proves NCM11 with
the displayed C_a and c_a. This full-I constant is positive
for fixed a>0 and degenerates when a tends to zero, as stated.

Testing that Loewner inequality against the fixed positive loss
matrices E_i(y)^2 gives

    Fcal<=C_a Rcal-c_a Tcal.

Expanding the two squares around pI proves

    Tcal=int P Tr[(W-pI)^2]+n Bcal.

The retained Euclidean deviation term and scalar-risk term have
the displayed signs. They do not acquire a factor 1/tau.

## 5. Reconstructing the reverse-age signs

Set c=L-tau. The derivative of the recent measure contributes
minus its forward natural generator and plus h^(-1)(nu-B).
The derivative of k_tau(y-x-tau v) contributes its additive-copy
derivative and -v dot grad k_tau. The latter cancels the
negative of the physical transport term. This cancellation is
performed before any expectation of an unweighted velocity.

For the physical velocity jump, the first shifted kernel is
k_tau(y-x-tau(v+w)). Changing its observation integration
variable gives the predictor at y+tau w. Thus the exact reverse
physical contribution is

    -sum_i E PV int Q(z,w)
       {Tr[G(v+w)E_i(y+tau w)^2]
                       -Tr[G(v)E_i(y)^2]}nu(dw).

Holding E_i(y) fixed in the feature difference yields Fcal.
The remaining square uses the receiving G(v+w), so its matrix
is exactly A_i in NCM12. With Delta W symmetric,

    F_A(W)-F_A(W+Delta W)
      =2Tr[Delta W(A1-AW)]-Tr[Delta W A Delta W].

This gives Jcal-Dcal. Replacing G(v+w) by G(v) would change
both matrices and is not done.

The copy jump changes the output but not the physical feature.
It gives F_M(W+Delta W)-F_M(W). Its linear term vanishes because
Sym(M1-MW)=0 and Delta W is symmetric, leaving the POSITIVE
copy square Ccal. The one-sided jump notation has no missing
factor 1/2: it is the equivalent form of the even paired
generator integrated over the full symmetric mark measure.

Finally, minus the forward population source gives

    h^(-1)[Rcal-current literal source loss].

SMB's finite gap identity decomposes that loss into the source's
own risk PLUS Tr[(Z-W)N(Z-W)]. Therefore NCM14 and every sign
in NCM15 are correct. The source refitting gap stays nonnegative
with a minus sign inside Scal. It does not determine the sign
of the complete source.

## 6. Full-tail and chain legality at a positive floor

Fix 0<tau_min<=tau<=tau_max and fixed h>0 at the smooth native
classical stage. NCM8 gives global first/second observation
derivative bounds. G and its first two velocity derivatives
are bounded.

For |w|<=1, the ratio g(v+w)/g(v) is uniformly bounded and its
odd part is O(|w|). The paired original q is even. Pairing w
with -w FIRST therefore cancels the linear term in the full
physical expression. The remaining integrated bound is
C_(tau_min)|w|^2 times the finite input mass. The receiving
feature has the same bounded first/second derivative expansion.

The same pairing works for Jcal by itself: Delta W(w) has an
odd linear part, and the odd part of the receiving A_i is
O(|w|) after integrating its positive input measure. Its
paired remainder is O(|w|^2). The Dcal and Ccal integrands
are already squares and satisfy that bound directly. Their
small-mark integrals are finite for every sigma<2.

For |w|>1, NLA/HVR's COMPLETE natural large-mark rate is
uniformly bounded in the incoming state. Bounded G,W and
the finite copy tail therefore pay all terms absolutely.
The receiving neighborhood of zero for a large velocity
sender is retained in this rate estimate. It is not replaced
by a receiving cutoff.

These estimates also give a locally L1 observation-density
derivative AFTER transport cancellation, using the relative
kernel scores. The matrix risk has bounded gradient loss
matrices W^2,(I-W)^2 and is differentiable on the pointwise
positive-definite fibers. The ordinary envelope chain rule
therefore gives the integrated identity; it can equivalently
be obtained with mark annuli, phase localization and positive
matrix regularization first, followed by the stated bounds.

No separate first moment of V is needed for the transport
cancellation argument. One may localize actual trajectories,
combine the generator with the moving observation test, and
then remove the localization by its bounded combined operator.
The recent positive mixture and its literal finite source
preserve this passage.

## 7. Exact accepted scope and remaining obligations

Accepted:

- the same-law identity NCM15 with F,J,D,C,S exactly as written;
- the bounded and condition-free symmetric predictor scores;
- the risk-weighted spatial score NCM9;
- the full natural Loewner injection and retained negative
  Euclidean deviation term;
- the uniform scalar-risk comparison and hence the inherited
  native fine/coarse faces.

Not proved here or in NCM:

- a bound for the actual receiving covariance Jcal against
  the retained Dcal, Ccal and Tcal at an integrable clock;
- a sign or vanishing bound for the literal source Scal;
- an Osgood estimate reaching zero observation age;
- unrestricted spatial overlap, a density theorem, or the
  authoritative kinetic Holder target.

In particular NCM9 alone has the critical copy scaling; after
the stable mark integral it can still cost 1/tau. A favorable
bounded feature reaction does not change that clock. These
limitations are explicit in the candidate and are preserved
by this verdict.
