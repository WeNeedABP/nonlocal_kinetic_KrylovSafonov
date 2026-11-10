# Scoped reconstruction: even gain defects and natural source chronology

Date: 2026-11-10 UTC. Reviewer: /root.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: direct written reconstruction by the parent worker after reading each complete frozen source and the relevant inherited formulas. The reviewer did not author either current note. The even-gain extension was proposed in the previous window; the current author supplied its exact proof. This is additional mathematical scrutiny, not formal verification.

## 1. Even-gain native color defects (EGD)

CANDIDATE_VERSION: notes/even_gain_native_color_defects.md, Git blob 8cfe1433d1147c70732eb3dd4ee4df265441685d.

VERDICT: **NO_GAP_FOUND in the stated auxiliary scope.**

The finite joint measure is precisely dc M_c(ds,dx,dv,di) K(v,y)dy. The gain is independent of the tag conditional on the original phase. Consequently the conditional means are first the ordinary phase posterior b, then the receiving-gain posterior beta. This establishes EGD3 without replacing the original law by a copied or successor-jump law.

The actual trace is legal because the same gain is a subchannel of the original jump compensator. Conditional orthogonality gives both EGD4 and

    r(N_c) = r(M_c kappa) + int M_c K |b-beta|^2.

The latter identity uses the exact rate int K(v,y)dy=kappa(v). Thus the native square pays the new variance without a second reservation or a source-count multiplier.

For the vector flux, the absolute source moment under the joint measure is bounded by

    int_0^A int |v|^q_* kappa(v) dM_c dc <= C A p,
    q_* = min(2,d+sigma) > 1.

Hölder with conjugate exponent q_*' >= 2, together with |b-beta|^q_*' <= |b-beta|^2, gives exactly the exponent 1-1/q_* in EGD10. This calculation does not require either the original law or the receiving Student to have an absolute first moment. The reaction bound follows from |L_q^v K| <= C K and Cauchy--Schwarz.

The identities for the colored flux and production retain the source velocity and the original row. Absolute continuity with respect to N follows from the same positive kernel and the proved finite variation; multiplication by beta is legitimate. Substitution in ERN7 therefore proves EGD12 as an identity of measures.

MOST_FRAGILE_STEP_RECONSTRUCTED: the receiving conditional projection and its exact rate. A receiving posterior for a different measure would not justify EGD4. The source uses the correct joint measure throughout.

SCOPE_CHECKED_AND_NOT_CHECKED: EGD3--12 and the fixed-positive-copy-floor consequence are checked. No renormalization of the rough common transport, uniform fine-copy derivative payment, or bound on ERN9 follows. The author retains all three limitations.

SOURCE_AND_HYPOTHESIS_CHECKS: ERN source 925e0cfa0a573dad110e80a968e440b4c627c9c2 and its exact audit a39b9b806f9d56df3368b8fb95866321768248f6 were read in full. CFR source 02185e35f4e597933a3e33d227b5e1d211bf8cdb was also read in full. The actual first-source and receiving-energy premises remain inherited assumptions of this auxiliary statement.

## 2. Natural-source age rectangles and native bit (NRR)

CANDIDATE_VERSION: notes/natural_source_age_rectangles_and_count_free_native_bit.md, Git blob 9e74d22d92bacdc822a9cd8c2d6000fe2b79df67.

VERDICT: **NO_GAP_FOUND in the stated auxiliary scope.**

The killed generator orientation is essential. Removing the conservative marked component J-kappa Id, then killing at its rate, gives A-J. It does not give A-kappa Id on the unchanged full law. In particular J kappa = a_* kappa, so the stopped Dynkin derivative is

    a'(h) = eta Qhat_(t,t+h) (L_(q_(t+h)) kappa - a_* kappa).

The full original even row supplies |L_q kappa| <= C_kappa kappa. Positivity of the killed transition then gives the two scalar differential inequalities in NRR9. Their constants are uniform in starting position and time and contain no inner-jump cutoff. The source-subtracted conservative process need not be increment-even.

Compensation at the first mark gives the exact next-source measure dh Rcal^eta_(t,h)(x,dy) r(v')dv'. The lower estimate concerns its total mass. Reapplying it after each actual reset, using the strong Markov continuation, produces the factors a_0 a_*^(n-1) and the exponential of the total elapsed age in NRR14. It is a density in the age tuple, as stated. Integrating a fixed rectangle gives NRR15; no positive-probability event at a single exact time is asserted.

For the all-event classifier, the genuine product receiving posterior is exactly the kappa-weighted spatial posterior. The conditional variance identity gives NRR18 with its own ordinary receiving trace. The deterministic Borel classifier is predictable at a velocity jump because position is continuous and unchanged by that jump. Compensation therefore gives the expected sum of classification errors directly:

    E sum_(S_j<=T) 1_{I != chi(S_j,X_(S_j))}
      <= 4 int_0^T r(N_t)dt
      <= 4 (kappa_* T + 1) D.

This avoids multiplying an error estimate by the random number of source events. The count itself is finite because the rate is bounded. For one selected first birth, its n-th subsequent event is a subset of these actual records, so restriction to an age rectangle only decreases this nonnegative error.

MOST_FRAGILE_STEP_RECONSTRUCTED: the distinction between A-J and A-kappa, and the exact source-conditioned rate J kappa = a_* kappa.

SCOPE_CHECKED_AND_NOT_CHECKED: the killed-generator calculation, age-density and finite-rectangle floors, and all-event classifier bound are checked for the supplied conservative native common law. No spatial density, minorization, uniform conductance, or target theorem is established. True exits stay in the original native error; there is no additional unrecorded physical killing.

SOURCE_AND_HYPOTHESIS_CHECKS: RPT's full-tail multiplier estimate and receiving variance identity were reconstructed from source 5aacd0b9148bc27869f1a364911f2effb49a4aeb and audit 3637061424e3d03b9d75c192cb5279fc5689d13f. DCA's fixed first-source product and per-color birth-strip premises were read in full. The existence/selection of the common Hunt family and its native energy are not newly reproved here.

## 3. Consequence for the research frontier

Both notes establish auxiliary improvements. EGD settles the saved unreviewed even-gain probe. NRR gives a uniform chronological component for the exact source chain. Neither controls the spatial transport that remains in ERN/RPT, and neither alone proves a common spatial component for the two colors. The exact Hölder target remains unresolved.
