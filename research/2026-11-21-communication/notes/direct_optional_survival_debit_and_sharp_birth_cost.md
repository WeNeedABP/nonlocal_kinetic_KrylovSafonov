# OSD36 — The survival endpoint pays disjoint first births, and its local loss can be order one

21 November 2026. Author: `/root/direct_proof`.

**STATUS:** elementary auxiliary ledger plus an exact auxiliary-law obstruction.
Independent audit requested. This is neither a target counterexample nor a
new construction of the realized HSP law.

## 1. Purpose and inherited interface

OFH36, `particle_optional_first_receiver_with_original_height.md`, version
`645e4859cca9b40aeacf4b238c879fd7c1277f57`, selects the first marked
finite-channel receiver on one realized HSP parent. The exact receiving
velocity factor is retained and

    E[1_birth H_tau | F_S] <= H_S + A delta.

Dividing by a birth mass of order delta gives a possible height cost of
order `H_S/delta`. This note keeps the no-birth endpoint that was dropped
in that inequality. It answers precisely what this refinement can buy.

The actual all-time optional inequality and finite nonnegative cadlag height
are the HSP35 v2 interface; the exact source is
`../../2026-11-20-duality-contact/notes/original_singular_height_superposition_and_optional_trace_v2.md`,
blob `fe42198eb3ab21c7ab8715666a791b6ec58385e8`.
Its actual physical law has `X'=V`, no physical continuous martingale,
and the full predictable increment-even stable-comparable row. No row or
future continuation is replaced below.

This is distinct from LFR36: this note retains unweighted first births and
removes a successful path from the surviving population. It does not claim
to pay all overlapping later births; LFR's concave jump debit is needed
for that different task.

## 2. The exact nonnegative survival debit

Let `S<=R<=T` be bounded honest stopping times on one realized parent,
with `E H_S<infinity`, and assume

    E[H_R | F_S] <= H_S + A E[R-S | F_S].                (OSD1)

Let `E` be the first-birth event, measurable at `R`, where on `E` the
time `R` is the true birth time tau, and on `E^c` it is the failed-attempt
endpoint. Define the conditional optional debit

    d(S,R) = H_S + A E[R-S | F_S] - E[H_R | F_S] >= 0. (OSD2)

All terms are integrable; no Doob--Meyer regularity beyond OSD1 is required.
Keeping rather than dropping the survivor gives the identity

    E[1_E H_tau | F_S]
      = H_S + A E[R-S | F_S]
        - E[1_(E^c) H_R | F_S] - d(S,R).              (OSD3)

In particular the successful cohort's height is paid by the actual loss of
the surviving height reservoir plus its elapsed-time input. The optional
debit `d(S,R)` is favorable. It must not be replaced by the pathwise
negative variation of a martingale, which need not have finite variation.

If the stopped process is class D and has a Doob--Meyer representation

    H_t = H_S + A(t-S) + (M_t-M_S) - (D_t-D_S),

with `M` a uniformly integrable martingale and `D` predictable increasing,
then `d(S,R)=E[D_R-D_S | F_S]`. Under only local special-semimartingale
assumptions, apply this identity on a suitable localization first; OSD3
already remains valid without making that identification.

Notice the different roles of the two losses. The conditional optional
debit is nonnegative, but

    H_S - E[1_(E^c)H_R | F_S]

can include redistribution by the martingale at its selected birth jump.
It is not bounded by the predictable Doob--Meyer decrease. The construction
below has `D=0` and still makes this survivor loss order one in arbitrarily
short time.

## 3. Adaptive disjoint trials telescope, with no repeated entrance charge

One may choose a predictable marking rule that changes after failed
attempts and at honest stopping times, while leaving the parent dynamics
unchanged. Let tau be the first selected physical jump under that entire
rule, and put `R=tau wedge T`. The selected-success events from different
trial intervals are disjoint and their union is `{tau<=T}`. Applying OSD3
to this single `R` gives

    E[H_tau; tau<=T | F_S]
      + E[H_T; tau>T | F_S]
      + d(S,tau wedge T)
        = H_S + A E[(tau wedge T)-S | F_S].            (OSD4)

Thus arbitrarily many failed trials do not require charging `H_S` again,
provided that a successful path really leaves the surviving population.
The same identity follows by summing conditional OSD3 across a finite
sequence of trial endpoints and passing to increasing limits when those
limits are legitimate stopping times. Any gaps between trials count as
real elapsed time and evolve the real surviving height.

For one fixed receiving density rho, each first-mark intensity still
factors as `j_t rho(u) du`, with predictable sender-dependent `j_t`.
The union of these first-birth measures consequently has the same exact
rho factor. If different trials use different receiving densities, their
trial index has to be retained; an unlabelled common product is not asserted.

OSD4 is precisely global first-event optional sampling. It does not create
a new source at every failed trial for free. If a successful path is kept
and contributes new descendants, then the birth populations overlap and
the left side is no longer the disjoint terminal decomposition of `H_R`.
OSD4 does not bound that sum.

## 4. Exact full-stable-law example saturating the delta-normalized height cost

Fix any dimension `d>=1`, order `0<sigma<2`, and stable intensity `c>0`.
Let `V` be the symmetric isotropic stable Levy process with velocity-jump
measure

    c |w|^(-d-sigma) dw dt,

started at `V_0=0`, and put `X_t=X_0+integral_0^t V_a da`. This is a
genuine full even stable kinetic law with a fixed ellipticity tuple.

Choose a continuous gate `0<=chi<=1` supported in a bounded set B and
identically one on a neighborhood of zero. Choose a bounded probability
density rho supported in a bounded set U separated from B. Fix `j0>0`
small enough that

    j0 chi(v) rho(u) <= c |u-v|^(-d-sigma).              (OSD5)

Independently mark actual physical jumps in this channel as in OFH.
The counting process N has predictable intensity

    lambda_t = j0 chi(V_(t-)),

and each mark's actual receiving velocity has the exact rho factor. Write
`J_t=integral_0^t lambda_a da`, and let tau be the first mark.

For a deterministic `delta>0`, put `b=1/(j0 delta)` and define, up to
time delta,

    Z_t = (1+b)^(N_t) exp(-b J_t),
    H_t = 1+Z_t.                                       (OSD6)

After time delta keep H constant and continue the same physical process.
This height is finite, nonnegative, and cadlag on every finite interval.
It has initial value `H_0=2`, independent of delta. Since

    dZ_t = b Z_(t-) (dN_t-lambda_t dt),                 (OSD7)

Z is a positive local martingale. It is a true martingale on `[0,delta]`:
localization and the bound `lambda<=j0` give the usual integrable
exponential-moment domination for a counting process of bounded intensity;
alternatively the second-moment estimate

    E Z_(t wedge L)^2 <= 1+b^2 j0 integral_0^t
                               E Z_(a wedge L)^2 da

gives a finite bound for fixed b and delta and hence uniform integrability
of each stopped localization. Therefore H is a true martingale, so OSD1
holds with `A=0` at every bounded stopping pair.

More strongly, every increasing concave C2 transform phi(H) is a
supermartingale when its local martingale is integrable, and each bounded
HSP resolvent is a bounded supermartingale. The pointwise drift of that
transform is

    lambda [phi(H+b(H-1))-phi(H)-b(H-1)phi'(H)] <= 0. (OSD8)

Thus the example satisfies the entire family of favorable concave-height
inequalities; it is not exploiting a missing resolvent estimate. The
physical row remains the fixed symmetric stable row at every delta.

The mark mass satisfies `p_delta=P(tau<=delta)<=j0 delta`. Moreover

    p_delta = j0 E integral_0^delta 1_(t<=tau)chi(V_t)dt
            = j0 delta (1+o(1))                       (OSD9)

as delta decreases to zero. Indeed stable stochastic continuity at zero
and the gate plateau imply
`delta^(-1)E integral_0^delta chi(V_t)dt -> 1`, and deleting earlier
marks costs at most `j0 delta^2/2` inside the last expectation. In
particular `p_delta>=j0 delta/2` for all sufficiently small delta.

On the actual first-birth event, `J_tau<=j0 delta`, so

    H_tau >= 1+(1+b)exp(-1).                           (OSD10)

Consequently

    E[H_tau; tau<=delta] >= (1+b)e^(-1) p_delta
                         >= 1/(2e),                  (OSD11)

and

    E[H_tau | tau<=delta] >= e^(-1)/(j0 delta).         (OSD12)

The upper first-moment bound is still `E[H_tau;tau<=delta]<=2`, by
optional sampling. Hence the normalized `delta^(-1)` entrance cost in
OFH is sharp under these actual-law assumptions.

There is even an asymptotically exact survivor accounting. On no birth,

    H_delta = 1+exp(-b J_delta).

The gate plateau gives `J_delta/(j0 delta)->1` in probability and the
last exponential is bounded by one; also `p_delta->0`. Therefore

    E[H_delta; tau>delta] -> 1+e^(-1),
    E[H_tau; tau<=delta] -> 1-e^(-1).                  (OSD13)

This is OSD3 with zero predictable debit. The surviving reservoir itself
loses a fixed positive amount while the probability of success tends to
zero. A constant native lower trace bounded by one is dominated by H, so
merely adding a nonnegative all-time lower-trace domination does not change
this auxiliary conclusion.

The example does not realize the two separated native fields in an actual
sharp-failure HSP construction. It gives no counterexample to the target,
and it does not exclude a stronger estimate using that additional geometry.

## 5. Consequence for the next mathematical action

Keeping no-birth height is useful for an honest disjoint renewal ledger.
It does not improve the height bound at a short spatial crossing merely
from the optional/resolvent hypotheses, even when the physical law itself
has the smoothest constant stable kernel. A useful new communication proof
has to use more than those scalar height axioms: for example the actual
native transverse defect at a birth, a full signed current cancellation,
or a geometric lower bound forcing a paid debit before a failed trial can
return to the same separated configuration.

The exact remaining test is whether the original envelope/current
construction prevents the martingale redistribution in OSD6 from carrying
the native separating height. The physical source and the actual receiving
native fields have to enter that test. Repeating OSD3 alone cannot settle it.
