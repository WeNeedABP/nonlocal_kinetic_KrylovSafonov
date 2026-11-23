# Independent audit: drift-augmented original-height obstacle

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Candidate: `../notes/challenge_drift_augmented_height_obstacle_and_gradient_reserve.md`,
exact `244563e27e9c7ef885fb11d6f86ae4e44527c84d`.
Verdict: **NO_GAP_FOUND in the stated finite-law scope.** The height and
gradient construction covers every stable order; the bounded-drift CTS
extension is checked only for `0<sigma<=1`, as stated.

The reviewer authored HSC35/NHC35 and the SGC35 countertest and supplied
the critical-order drift-tube observation in discussion. This review
independently reconstructs the new finite drift-corner dynamic program,
source reserve and operational-law extension; it is not an
independent-origin review of all inherited results.

Exact inputs inspected include HSC35
`0e8249ad3d1424af7cec8284c31d0acd452aa368`, NHC35
`d99422dbfbe2df3417f760f58a3ba86576e0eabb`, and the complete CTS35
source `a64ea57212d09783c5fa0f01cfb97ae128b88042`.

## 1. Full-tail finite actions and attained original reward

Every added action is an actual constant stable-floor row plus finite
excess Poisson channels and a deterministic bounded velocity drift.
There are finitely many row/corner pairs. Their continuously killed
observation kernels are Borel, and their one-step original F reward is
integrable by the same sub-sigma stopped moment as in HSC, with the
additional bounded displacement `sqrt(d)B h`.

The decreasing minimum iteration consequently has the same Borel limit
and attained finite-list selector. On each continuation interval its
conditional original value S decreases by q times expected actual
duration. Nonnegativity bounds the expected clock; every nonterminal
interval lasts exactly h, so the observation count is integrable before
the global ledger is used. The terminal/survivor decomposition retains
the unbounded original exit reward and passes the exact height-drop
identity by monotone convergence of the accumulated terminal term and
the bound `H P(N>n)` on surviving values. Bounded drift changes none of
these signs or integrability arguments.

Optimality is explicitly restricted to policies with the same
observation and forced-exit rules. No arbitrary rough drift SDE or
limiting feedback process is invoked.

## 2. Contact test and gradient reserve

At an attained buffered contact S=F, the obstacle inequality and S<=F
give the original one-step F comparison for EVERY chosen row and drift
corner. Stopped Dynkin and the fixed-stage full operator modulus then
give D7. The deterministic displacement is absorbed by first taking h
below the selected buffer radius divided by `2 sqrt(d)B`; the stable
bad-displacement event is estimated exactly as in HSC.

The finite list of corners realizes

    min_b b.grad_v F=-B |grad_v F|_1.

Combining this identity with the residual minimum
`eta0 P_F-M N_F`, including its original finite-cell approximation,
gives

    M N_F-eta0 P_F+B|grad_v F|_1<=q+error.

The finite-stage physical mesh passage uses the actual original
gradient and receiving-extremal moduli. It is legal after B, alpha,
the source/receiving regions and the classical stage have been fixed.
The expected positive-violation error is uniform under the stated
bounded piecewise physical controls because their extra displacement
on a mesh interval is uniformly bounded.

The strict original row split has the correct orientation:

    (Y+L_c)F
       <=C_src-(lambda-c)P_F+M N_F
       <=C_src+q-eta1 P_F-B|grad_v F|_1+error.

The physical force u obeys coordinatewise `|u_l|<=theta B`, so its
actual scalar product is at most `theta B|grad_v F|_1`. This leaves the
positive reserve `(1-theta)B|grad_v F|_1` in D10. The gradient estimate
therefore belongs to the NEW actual drift-augmented law. It is not the
false bare-contact inference excluded by SGC35.

Conditional on each physical restart, its prescribed constant force
produces only a deterministic polynomial translation of the kinetic
stable reference. Its positive-age occupation is absolutely continuous;
thus the original a.e. source remains legal. The pointwise native
source is a stronger available input.

## 3. Unscaled ledger, absolute action and exponential fields

The physical source D10 and the exact auxiliary height drop telescope
to D11 with all terms nonnegative. The separate bounded-live-height
clock bound at each of finitely many physical resets justifies the
telescope without a circular integrability argument. True exit values,
including a giant stable overshoot or a continuous drift exit, remain
the original F values.

Dropping the nonnegative gradient term in the contact inequality and
using D11 reconstructs D12. The signed physical action is at least
`-H0`, since the terminal F and total auxiliary decreases are
nonnegative. The pointwise/integrated positive part is at most
`(C_src+q)T+epsilon`. Hence D13 follows from
`|A_uF|=2(A_uF)_+-A_uF`. Subtracting the paid force term and full
constant-row collision gives the original |YF| action; the original
collision is bounded by Lambda times P_F+N_F.

The operational clock formula is unchanged and indeed independent of
B. This does not mean the operational velocity law is independent of
B: its predictable drift is explicitly retained with Euclidean bound
`B_*=sqrt(d)B`.

For G=exp(-aF), the added continuous drift contributes only its ordinary
first-order chain term. The jump Bregman remainder has exactly the HSC
sign and full receivers. The auxiliary exponential argument uses the
conditional S drop and therefore survives unchanged. In particular

    |grad_v G|_1=a G |grad_v F|_1
                <=a |grad_v F|_1

and D11 gives D15 directly. This bound is an unweighted PHYSICAL
occupation estimate. It is not an auxiliary-time or singular trace
gradient estimate, as the candidate explicitly states.

## 4. Actual exits under bounded drift

Write the operational velocity as the even stable jump semimartingale
J plus the bounded predictable drift integral. On the event
`U<=R/(2B_*)`, that integral has magnitude at most R/2. The stopped
large/small-mark estimate bounds the jump maximum by
`C E U R^(-sigma)`. Markov's inequality bounds the complementary
clock event by `2B_* E U/R`. This reconstructs D16 and retains the
actual stable exit mark. No second moment of a stable receiver is used.

Position remains the physical-time integral of V and is frozen during
auxiliary intervals. The velocity maximal estimate therefore controls
joint source-box exits after enlarging the radius by fixed initial
and horizon constants. The literal terminal height gives `2K/H` for
height-related exit. There is no extra clock cap hidden in these
failure bounds.

## 5. Bounded-drift CTS at and below order one

I checked the modification against the full CTS annulus proof. The
early compensated-small-jump guard applies to J. Choosing the early
window additionally below `1/B_*` bounds the deterministic velocity
shift by one, which only enlarges the fixed early position and
velocity constants. The predictable first-large-proposal compensator
still gives a relative lower bound `a0 R^(-sigma)` for each disjoint
inward annulus. The no-earlier-proposal indicator includes the counted
first proposal, as in the corrected CTS source.

After that accepted jump, use duration `kappa R^sigma`. The conditional
jump maximal estimate confines J within R/8 with fixed positive
probability. Taking `kappa B_*<=1/8` gives, for R>=1 and sigma<=1,

    B_* kappa R^sigma<=R/8.

Thus the actual velocity stays in the same inward tube. Completion
during the tube forces the endpoint into the desired half-space;
otherwise the actual clock lasts at least its tube length, unless the
already declared premature-failure event occurs. Summing the disjoint
annuli yields precisely the CTS critical cancellation
`R^(-sigma) times R^sigma`, including sigma=1. Selecting finitely many
annuli from the fixed expected-clock bound gives a positive constant.

The post-stop extension is used only to define the tube event and keeps
physical time frozen; no source is asserted there. For sigma>1 the
displayed drift bound on an R^sigma tube fails, and the candidate
explicitly makes no CTS extension in that range. The preceding height
construction remains valid there.

## 6. Native order and unresolved conclusion

ZBU's global structural source C0 permits q=C0+1 before selecting a
radius or height. At fixed B and theta the native clock bound is at
most 3T in the declared limit. For sigma<=1 one may therefore select
the CTS constant first, then R and H to make true exits sufficiently
rare, and only afterward choose the classical, finite-cell,
observation and physical-mesh accuracy. This order is not circular.

The resulting dimension-one spatial meeting applies to the actual
chosen physical-force laws. The auxiliary minimizing drift may oppose
those physical forces and has bounded, rather than vanishing, total
clock. Thus neither pathwise free steering nor phase meeting follows.
The candidate preserves this remaining comparison obligation, and no
substantive repair is needed in its stated scope.
