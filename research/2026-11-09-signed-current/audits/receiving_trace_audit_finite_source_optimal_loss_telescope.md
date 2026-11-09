# Independent audit: finite first-source optimal-loss telescope

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.
Reviewed source: `../notes/finite_source_intertwiner_optimal_loss_telescope.md`,
blob `07e369c6251bac0af082c88f31c6719965daef71` (SIT).
Result: **NO_GAP_FOUND in the stated finite signed-telescope scope**.

I read SIT in full and reconstructed the finite source identity and the
posterior orthogonality calculation. I also read STI in full, checking its
exact blob `8cd4c6f32ddcb55411f24ea2b9b097aae60bff63`, and checked the local
DCA and NDC hashes `e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646` and
`8051538753ced208baf029f70db0987ca50bc181`. I previously independently
audited DCA. I authored NDC; the extension to natural Student is therefore
not an independent audit of that supporting source here.

## 1. Common law, exact terminal time, and fiber labels

For `t=s+L-tau`, the shifted pair `(s-delta,L+delta)` has the same terminal
physical time `t`. The two source laws nevertheless belong to different
observed birth-time fibers. SIT explicitly compares their phase measures
using the current fiber's bounded squared-loss estimator; it does not
identify the old observed birth label with the current one.

The identity

`B_s Q_(s,t)-B_(s-delta) Q_(s-delta,t)`

`= zeta_(s-delta) [K_(s-delta,s)J-JQ_(s-delta,s)] Q_(s,t)`

follows from the two actual evolution composition laws, colorwise. Every
operator in the finite formula acts on bounded tests. The future actual
propagation remains before the analytic copy. No starting gradient, time
derivative, or generator domain of that rough propagated test is assumed.

## 2. Optimal-loss orientation and the weight shift

For finite tagged measures `P,Q`, with ordinary posteriors `u,v`, exact
conditional orthogonality gives

`L_u(Q)=Risk(Q)+int Q(v-u)^2`.

Thus `L_u(P-Q)=Risk(P)-Risk(Q)-int Q(v-u)^2`. This verifies the negative
sign and the OLD-prior measure in SIT5. Switching to the older loss gives
the positive square in SIT6; it is correctly excluded from the estimate.

In the older-risk integral substitute
`(s_old,L_old)=(s-delta,L+delta)`. The current weight becomes
`w(s_old+delta,L_old-delta)`, which gives exactly SIT7. The deterministic
weight difference equals the integral of `-(partial_s-partial_L)w`
along that short segment. Nonnegative risk then yields SIT8 on one fixed
larger interior strip. The upper bound is signed. In particular it does
not separately bound the refit divided by delta, and SIT makes no such
claim. The enlarged-strip risk on the right is also retained; it is not
silently replaced by the differently weighted risk on the left.

Compact support and a fixed margin ensure that all older sources and
larger ages are genuine, pre-cap cohorts. A weight depending only on the
terminal coordinate would remove the interior difference but not its
actual support faces, as the source correctly states.

## 3. Native fine face and residual

On the enlarged age strip, the first-source cohort maximal risk is paid
by the original native budget at the varying physical times `s+L`.
The reserved actual additive source pays the own-cohort receiving trace
under the SAME cohort prior. Integrating DCA's candidate-estimator bound
over the age interval gives `4(length)D+D/f_H` for the complete birth
strip, hence for the nonnegative substrip used by SIT.

For each age, the bounded continuous estimator argument gives the needed
limsup fine face. The source masses are uniformly bounded on the fixed
strip, so reverse Fatou (or its elementary bounded domination form) is
legal for the subsequent age and birth integration. Equality of Bayes
risks under weak convergence is not used. The fine-face estimate is
uniform in the legal finite delta because its right side is on one fixed
enlarged strip.

Finally SIT11 is the exact algebraic difference between the full terminal
DCA collision current and the finite starting-source action divided by
delta. This difference is not paid by SIT7. The source-time direction,
terminal physical direction, negative copied square, and full receiver
tails are all retained. No assumed identification of adjacent-birth
refit with OPRT receiving energy occurs.

The useful established result is therefore the clock-free *signed*
source-time telescope with its favorable refit. The remaining obligation
is precisely the weighted terminal residual in SIT11--12, or another
complete bound for DCA16. The authoritative target is not resolved by
this note.
