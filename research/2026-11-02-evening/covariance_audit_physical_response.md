# Independent reconstruction of the finite-proposal response

Date: 2 November 2026. Reviewer: `/root/covariance_tests`.

CANDIDATE_VERSION: `physical_finite_proposal_response.md`, Git blob
`d521caf4f09e72250d16f80eea2f5ca6eb70a5e8`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent written algebraic
reconstruction by a separate active worker. The reviewer read the full note,
BCI, FMC and SAP, recomputed the score bracket and both product formulas,
and independently constructed the calibration in
`covariance_proposal_information_calibration.md`. This is not formal
verification or a whole-target audit.

SCOPE_CHECKED_AND_NOT_CHECKED: FPR1--4 as auxiliary identities on one actual
law with the explicit square integrability, stopping and semimartingale
premises. No estimate of the continuation remainder, rough-posterior chain
rule, common Markov selection, quantitative kinetic communication or final
Holder theorem was checked or inferred.

VERDICT: NO_GAP_FOUND in the stated auxiliary scope after the FPR4
integrability qualification below was added.

## Most fragile step reconstructed

Write r=2 Lambda, with accepted compensator k and rejected compensator r-k.
At an accepted event Delta S=a; at a rejected event Delta S=-ak/(r-k).
The compensators cancel exactly. Since the independent rejection driver is
causally adjoined, original martingales remain martingales and the added
events do not change the physical phase. The quadratic compensator is

    a^2 k + a^2 k^2/(r-k)=a^2 k r/(r-k)
                           =a^2 k/(1-k/r).

For Q_t=E[H|F_(t wedge tau)], the martingale product contains the accepted
postevent mean q+ times ak and the rejected mean q- times -ak. Their
predictable preevent means cancel. Thus the integrated crossvariation is
int a k(q+-q-). This is a genuine branch continuation difference and not an
old-future translation. With H=M_tau, optional sampling makes q+-q- the
literal receiving increment Delta U, since rejected events do not change M.
Conditional Jensen gives E|M_tau-I|^2<=E|M_T-I|^2. This reconstructs FPR2
with its stated constants and sign.

For the frozen readout Y=F_t(Z_t,I), define C=q+-q--Delta F. Substitution
then gives exactly T=E[(H-E[H|F_s])S_tau]-E int k C. Taking H=M_tau
leaves C=Delta U-Delta F, which has not been estimated.

If dY=dL+dA and A has no simultaneous jump with S, the finite variation
product contribution is int S_- dA. Consequently

    T=E[Y_tau S_tau]-E int S_- dA.

The sign agrees with both Dynkin's formula and the branch future-drift
identity. Restoring the complete original generator yields

    T=E[Y_tau-Y_s]
       -E int [partial_t F+V.grad_x F+L_(A complement)F]dt,

including both actual faces and actual exit overshoots.

## Integrability qualification requested and applied

The initial version stated predictable finite variation for A but did not
explicitly state the integrability needed for E int S_- dA. Predictable
finite variation alone does not pay this expectation. The author added
E int |S_-| d|A|<infinity and integrable endpoint products; absent these,
the result is only localized and requires a separately justified uniform
integrability passage. This repair is part of the frozen version above.

## Independent failure test

CPI2--3 gives an exact-profile martingale with zero terminal label error
but positive frozen reveal current on a genuine finite-proposal kinetic
model with convolution observation. In the pure four-state chain that
current is exactly a positive physical-time information derivative. Thus
FPR3's retained continuation term and FPR4's readout faces cannot generally
be discarded, consistently with every sign in the note. CPI4 computes the
large stable-floor cost that prevents this calibration from being a
counterexample to the actual target.

SOURCE_AND_HYPOTHESIS_CHECKS: the complete target is retained in
`../../launch_message.txt`; finite-annulus restriction changes only the
score/testing operator, and all original physical jumps remain in FPR4.
No source-receiver symmetry or coefficient differentiability is used.

