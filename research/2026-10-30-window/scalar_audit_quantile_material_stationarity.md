# Independent audit of the actual-quantile stationarity criterion

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.
CANDIDATE_VERSION: QMS, `current_quantile_material_stationarity_criterion.md`,
Git blob `83b48aa6c7398fd31a813fce7fb174cb58c6113d`.
RESULT: NO_GAP_FOUND in the stated conditional criterion and local smooth
coordinate/clock identities. The actual rank path regularity remains a
premise, not an established property of the research family.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent reconstruction after reading
the complete frozen QMS source. This reviewer authored SST and SAE and
previously read the exact PTC and QSP projection inputs; those dependencies
are not represented as newly independent audits in this note.

## AQM1. Marginal rank and continuity

The PTC terminal position projection gives atomlessness at each positive
deterministic time. Actual SAE reachability gives positive probability in
every nonempty spatial interval, so the CDF is strictly increasing. Weak
continuity of X marginals, combined with atomlessness of the limit, gives
uniform CDF convergence on the line. This proves joint CDF continuity and,
on compact time and rank intervals, joint inverse continuity. Therefore
the rank process is continuous and has the uniform one-time law. These
facts alone do not imply an absolutely continuous rank path.

## AQM2. The conditional exclusion uses only its paid path premise

Assume QMS2.1 and the stated almost-sure local absolute continuity. A
bounded primitive of every compact rank test has an integrable path chain
rule. The stationary uniform marginal makes the associated rank current
zero, including the possible constant current that compact primitives
alone would not remove. Multiplication by the readable initial bit is
legitimate for this locally finite signed current. The two tagged
continuity equations then make their rank marginals stationary; path
continuity upgrades the almost-every-time statement to every time.

For a positive-Lebesgue-measure compact rank set E with zero mass under
one conditional rank marginal, the bounded Lipschitz primitive of 1_E is
constant along that conditional rank path. The one-dimensional area
formula handles its nondifferentiability set. Select a positive-probability
compact original phase event on which the initial primitive value lies
in a sufficiently small interval, then select a rank target with separated
primitive value. Joint inverse continuity supplies one fixed open spatial
target for all sufficiently small arrival times. The original actual-law
receiver construction reaches it with positive probability. This
contradicts primitive constancy and gives reverse absolute continuity of
both tagged rank marginals. No stable bounds for a transformed velocity
are used in this proof.

## AQM3. Smooth coordinate and clock calculations

For Z=V-kappa X,

    dZ=-[(beta+kappa)Z+beta kappa X]dt+dM.

Differentiating R=Psi_t+Psi_x Z gives exactly the displayed QMS3 drift,
including both mixed terms and the coefficient of X. The increment
mapping z=Psi_x w gives the multiplier Psi_x^sigma k(z/Psi_x).
The symmetric-truncation correction is an odd integral over a finite
annulus and vanishes. These bounds are local and state dependent.

On compact time/rank sets, the inverse image in x is compact; the
bounded derivatives of a supplied smooth Psi and the original local
absolute velocity flux pay expected local variation. With the additional
clock c=Psi_x^(sigma/(1+sigma)), the multiplier factor is exactly
Psi_x^sigma c^(-(1+sigma))=1. The random clock does not preserve the
uniform marginal at deterministic new times or make the old physical
time a function of the new rank state. QMS explicitly retains both debts.

## AQM4. Exact unproved input

The criterion does not establish a density or a trace for the actual CDF.
Its decisive missing statement is absolute continuity of
`t -> F_t(X_t)` together with finite expected local rank variation.
Neither atomlessness, time-erased spatial density, a formal quantile
formula, nor the small material derivative of a different sharp field
supplies that statement. The reviewed source does not conflate these
inputs. No claim about the unrestricted Hölder target is audited here.
