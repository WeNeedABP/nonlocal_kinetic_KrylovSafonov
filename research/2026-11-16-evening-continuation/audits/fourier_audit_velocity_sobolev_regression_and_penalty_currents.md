# Independent audit of velocity Sobolev regression and its two penalty currents

Date: 2026-11-17 UTC. Auditor: /root/fourier_contrast.
Identifier: **VSR26-A**.
Verdict: **NO_GAP_FOUND at the fixed-reference theorem scope and the
explicitly conditional actual-weight diagnostic scope.**

## Frozen target

Target: `notes/native_velocity_sobolev_regression_and_two_penalty_currents.md`,
VSR26 version 3, Git blob
`695e220b5e8ee3fb891079bfbcf142c39d7ec930`.

The complete version 2,
`91955d47cae11b5873ea8bfa1cc3b91d053c5363`, was independently
reconstructed. Version 3 was then fetched and compared: its Sections
1--6 are exactly unchanged. Its parked Section 7 now correctly
distinguishes an arbitrarily-large-gain argument with unspecified
O(alpha) constants from a possible quantitative argument with a
known constant. The version history records that clarification.

The current RGR, NRT, BCV and NVR sources had previously been read in
full by this auditor. The inherited actual NLA law is retained;
no new existence or uniqueness result for that law is audited here.

## 1. Fixed-reference Hilbert minimization and native faces

For k>d/2+2, zero extension maps H_0^k(B_R) into C_b^2(R^d).
Evaluation and the first two velocity derivatives are continuous
under its displayed Sobolev norm. Multiplication by v_j is a bounded
map on this space because R is fixed. These properties justify both
the physical generator estimate and the later transport variation.

After the free intercept is eliminated, the quadratic form in f is
the actual conditional covariance form plus theta times the Hilbert
norm. The latter is strictly coercive, so there is a unique optimizer
in H. Its normal equations are exactly E_y e=0 and
E_y[e h(V)]=theta<f,h>_H.

Since U-u=e+(f-E_y f),

    sqrt(Var_y U)<=sqrt(E_y e^2)+C_emb||f||_H.

The optimal elementary two-term inequality gives the exact lower
factor theta/(theta+C_emb^2) in VSR5. Choosing f=0 gives the upper
bound. This comparison is uniform in the conditional velocity law
and observation width, at fixed theta and feature space.

At a genuine product birth, the immutable bit is conditionally
independent of V given noisy X, so its covariance functional against
every h in H is zero and f=0 is the optimizer. The exact birth value
and the same-prior contraction-quadratic-form transfer VSR6 follow.
They do not establish a new coarse-face timing.

The positive Student relative scores and the uniformly invertible
Hilbert normal equation give finite output derivatives at fixed
parameters. Approximation by finite-dimensional subspaces can be
passed in the H norm; Sobolev embedding then controls the physical
generator and full jump squares. Output localization uses the
actual first velocity moment. No derivative of the original row
is needed for this fixed-reference theorem.

## 2. Complete physical collision

At fixed output Y, the full harmonic product rule applied to
(U-a-f)^2 cancels the L_Q U terms and gives reverse collision

    2E[e L_Q f]-E Gamma_Q(U-f).

A velocity jump does not change raw noisy X, hence does not change
the reference penalty's output mass m. There is no omitted
physical penalty derivative in this case.

The uniform bound |L_Q f|<=C||f||_H is valid for the actual natural
row: pair the ORIGINAL even q at small marks, retain the ground
correction, and bound both terms by C||f||_(C^2)|w|^2.
The complete natural large-jump activity is uniformly bounded, so
the compact predictor support does not truncate receiving marks.

Two applications of Cauchy--Schwarz give

    2|E[e L_Q f]|
      <=C theta^(-1/2)
                [E e^2+theta int m||f||_H^2].

Thus VSR9, including the untouched negative complete physical
square and its epsilon-independent clock, is correct.

## 3. Reference-penalty transport and every Leibniz term

Reverse transport of the loss is 2E[e V dot grad_y F].
Reverse transport of the penalty is
-theta int m vbar dot grad_y||f||_H^2. Apply the normal equation
to h=v_j partial_(y_j)f, which belongs to H, and retain the separate
intercept variation. This gives precisely VSR10,

    2 int m E_y[eV] dot grad_y a
     +2theta int m sum_j
                    <f,(v_j-vbar_j)partial_(y_j)f>_H.

The first term cannot be removed by using an unbounded affine
function as an H variation.

For each multi-index gamma,

    D_v^gamma[(v_j-vbar_j)partial_(y_j)f]
      =(v_j-vbar_j)partial_(y_j)D_v^gamma f
          +gamma_j partial_(y_j)D_v^(gamma-e_j)f.

Integrating the first product in y gives the negative derivative
of m(v_j-vbar_j), with the exact minus sign on
m partial_(y_j)vbar_j inside that derivative. The second product
has the factor 2theta gamma_j. This reconstructs every term of
VSR11. Its velocity integrations are the fixed reference Lebesgue
integrations, not actual posterior velocity averages.

Consequently VSR12 is a complete ledger for this potential. No
transport sign or uniform epsilon-independent estimate has been
proved by the Hilbert norm. The theorem does not obtain one by
combining a different penalty's cancellation.

## 4. Actual phase-weighted derivative penalty: conditional algebra only

For VSR13, existence and regularity of a stationary optimizer and
admissibility of the displayed variations are explicit additional
premises. Under them the normal equation is VSR14. Taking
h=V dot grad_y F differentiates the factor V once, so

    grad_v h=grad_y F+(V dot grad_y)grad_v F.

The second term cancels the transported derivative penalty,
leaving exactly 2theta E[grad_v F dot grad_y F]. Thus VSR15 is
correct as conditional algebra, with its mixed gradient unpaid.

The complete collision of THIS potential has the further term
-theta E L_Q|grad_v F|^2. This gives VSR16. In general L_Q F
also depends on hidden actual X, so it is not an admissible
variation in a space of predictors of (Y,V). Version 2 and the
audited version 3 explicitly retain that obstruction.

Conditioning on (Y,V) gives exactly

    E[(U-F)L_Q F]
      =E[(U-F)bar_L_Y F]
               +E Cov(U,L_Q F |Y,V).

Only after assuming a sufficiently smooth conditional operator
extension and admissibility of bar_L_Y F may the normal equation
be used on the first term. The conditional product rule then gives

    -E Gamma_Q(U-F)-theta E Gamma_(bar_Q)(grad_v F)
     +2theta E[grad_v F dot [grad_v,bar_L_Y]F]
     +2E Cov(U,L_Q F |Y,V),

which is VSR17 with all signs and factors correct. The unreduced
negative square still belongs to the original actual field and
row; it has not been replaced by an invented posterior law.

The canonical cutoff is independent of v, so differentiation of
the conditional generator gives exactly VSR18: a drift-derivative
term and the compensated increment paired with partial_v bar_Q.
No extra derivative of the cutoff occurs. Neither smoothness of
this conditional row nor a bound on its derivatives follows from
the native hypotheses.

The two-point snapshot correctly shows that an actual-measure
derivative penalty need not be coercive under mere moments: a
smooth predictor flat at the two velocity support points has
zero loss and zero sampled derivative cost. The note explicitly
does not call this an actual full-row native example.

## 5. Literal recent source and endpoints

At a fixed current predictor, the variational objective is linear
in the input population, including the reference penalty's
OUTPUT-MASS weight. A source B/h and sink nu/h therefore give
the reverse term

    h^(-1)[P_nu-L_B(F_nu)]
      =h^(-1)[P_nu-P_B-(L_B(F_nu)-P_B)].

The last difference is nonnegative by the definition of P_B.
This proves VSR19 at its stated finite-value scope. In particular
m_B is the source output density in the reference penalty; one
cannot retain m_nu when evaluating a different incoming prior.
The current predictor and literal source are unchanged, the
unsigned value difference remains, and the true physical reset
has already been counted in the full collision once.

Endpoint losses and any changes of theta, observation scale or
retained birth fiber require their own terms. None has been
silently supplied by the source refit.

## 6. Parked reachability wording and final scope

Version 3's Section 7 is properly qualified. A polynomial lower
bound for p(r) does not by itself produce unbounded
p(r)log(1/r). That blocks the stated arbitrarily-large-gain
argument based only on unspecified structural O(alpha) constants.
A bounded explicit gain could still exceed a separately known
defect constant, and the note now expressly leaves that possibility.

The proven positive result is the fixed-reference Hilbert
potential, its uniform scalar-risk comparison, and its complete
paid collision. Its remaining macroscopic and reference-moment
transport terms are exact. The actual-weight penalty has a
different conditional ledger, mixed gradient, hidden-row
covariance and coefficient commutator. The two favorable pieces
cannot be combined as though they belonged to one potential.

No pressure/source closure, infinite-feature limit, or target
Holder conclusion is established.

Storage: GitHub blob only; parent owns tree and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
