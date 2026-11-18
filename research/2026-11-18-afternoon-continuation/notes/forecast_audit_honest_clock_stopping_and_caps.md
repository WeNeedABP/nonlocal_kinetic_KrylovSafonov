# Independent audit of honest clock stopping and truncated own-bit work

Date: 2026-11-18 UTC. Auditor: /root/forecast_energy.
Identifier: **FE-HKS-DTC30-A1**.

Frozen sources:

- HKS30 v1: 6530a02272d4911661cf1c7526ca4187ebf4bc43.
- DTC30 v2: df2d855408a27eff36a79821b439058ea22c5eb8.

Verdict: **NO_GAP_FOUND in the declared auxiliary scope of either source.**
Neither source proves the remaining signed auxiliary dilation estimate.
The early-gray receiving loss in DTC remains explicitly unpaid.

## 1. HKS: the additional stops are honest and share one law

The first clock passage K>=k0 and phase exit |X|+|V|>=R are stopping
times of the one original CPB/RHI law. Their parameters do not depend on
a prospective horizon or current output. Stopping sooner preserves the
inherited first clock and maximal overshoot estimates.

The actual probability bounds follow directly from Markov's inequality
for K and the original stable phase maximal estimate. On the retained
phase box, the pointwise AHB envelope yields O<=C_M delta at fixed alpha
after the classical limit. Thus every live hinge is at most C0 delta.
The approximation error is removed first at fixed alpha; it is not
silently treated as uniform in the shrinking margin.

A clock receiver occurring strictly before the phase and original stops
still lies in the bounded-range region, so its particle loss is bounded
uniformly over every allowed receiving decision. A phase receiver is
instead paid by its TRUE raw overshoot and the finite 2q-th moment.
The source's tie convention avoids using the interior range bound at
a phase overshoot. The original gray/box receiving event is retained
when it occurs first.

## 2. HKS: the removal inequality and horizon weight are correct

For a positive particle loss and any removed submeasure nu,

    inf_a Q_mu(a)-inf_a Q_(mu-nu)(a)
        <=Q_nu(a_(mu-nu)).

The minimizing decision of the surviving population is the correct
test for this upper bound. Since the source has a bound uniform over
all allowed decisions, no old optimizer is substituted after removal.

At outer power one, normalized observation integrates the deleted
receiving value exactly against its actual measure. For gamma<1,
the integral of (T-tau)^(-gamma) over all later horizons is uniformly
finite. Tonelli applies to the positive actual receiving measure.
This proves HKS15 without an extra age singularity and without a
conditional posterior moment.

Its constants can depend exponentially on q. HKS correctly fixes q;
it makes no vanishing claim for an uncontrolled growing power.

## 3. HKS: the relative gain includes small hinges

With N=delta/(8qk0), K<=k0 and s<=C0delta, the three cases in HKS
are exhaustive:

- If Z=s/(2qK)<=4, then s<=delta/N and the base ratio q/s already
  dominates qN^(1-chi)/delta.
- If 4<Z<N, the exact PCM integral supplies c Z^(1-chi). Multiplying
  by q/s and using K<=k0 gives
  c q^chi delta^(-chi)k0^(chi-1)
  =c' q N^(1-chi)/delta.
- If Z>=N, integrate to N and use s<=C0delta.

The K=0 formula is the finite-cutoff coefficient from PCM.
The inequality for the augmented loss follows from L<=2ell.
Thus the gain is relative to EVERY positive hinge, with no unpaid
small-hinge region.

The conclusion is correctly kept under the actual dK-weighted law.
A high-probability statement for K alone would not justify it, but the
new stopping rule gives the needed pathwise bound on every live state.

The optional amplitude scaling applies to the whole scaled profile:
the stable mark measure gains exactly 1/a_noise. It does not apply
automatically to a fixed physical heavy component. HKS states that
qualification and leaves the separate compatible dilation open.

## 4. DTC: the sharper stopped clock moment is valid

Before the first own-gray stop the folded height H is at most g.
The integration-by-parts identity for K H yields

    (1/2)E K_S²
       <=E(K_S O)+g E K_S+e_* E K_S.

Young and the true overshoot second moment give
E K_S²<=C(alpha g+alpha²). Only the sender height under dK is bounded
by g; the actual terminal overshoot is not replaced by g.

This is the same valid stopped-clock mechanism as FLG. DTC correctly
does not infer a full untruncated martingale bracket bound from it.

## 5. DTC: tangent-linear energy and the raw extension

For Psi_g(h)=h² below g and 2gh-g² above g, the full Bregman remainder
dominates [min(h',g)-h]² when h<=g. The positive terminal growth is
linear, so E H_S^+=O(alpha) pays it by O(alpha g). Negative terminal
growth is paid by O_*². This proves the folded work bound.

For the raw own-bit height Y, CPB gives |dB_Y|<=C dK+e dt.
The additional product in its energy identity is bounded by

    E[O TV(B_Y)]
       <=C (E O²)^(1/2)(E K_S²)^(1/2)+e_* E O
       <=C(alpha g+alpha²).

All factors concern the SAME path law. The raw height may differ from
the folded height at an opposite endpoint receiver, and DTC retains
that distinction.

The capped scalar labels min(H,g) and min(Y,g) therefore have the
claimed bracket bound. Their compensators are the actual full-mark
integrals of (H'-g)_+ or (Y'-g)_+. No physical receiver is projected
in the underlying process; only the auxiliary scalar label is capped.

## 6. DTC: cap and killing are not double-counted

At a true early-gray jump, the capped unkilled current contains
G'ell(g)-Gell(Y). The actual killing subtracts the same receiving
G'ell(g), leaving -Gell(Y). This algebra is exact.

If g lies below the common zero-loss middle interval, ell(g) may be
positive. Neither the capped bracket estimate nor the positive cap
compensator removes that sink. DTC explicitly retains the receiving
secant and leaves its payment open.

The Poisson calibration is correctly scoped: it shows that the stated
semimartingale premises alone cannot imply a small full bracket. It
is not represented as an admissible elliptic kinetic counterexample.

## 7. Relation to the current continuation

HKS is compatible with the fixed-q variable-profile construction FQS30,
subject to that source's independent audit. Its hypothesis is only a
positive normalized observation until the separate inverse-kernel
amplitude discussion. The stopping and receiver arguments do not
presume a signed dilation conclusion.

DTC and GBC use consistent tangent-linear convex tests. DTC obtains a
small bracket for a scalar capped label; GBC uses a larger fixed-q
test to dominate every decision's full hinge Bregman remainder.
Their true receiver conventions agree. Neither allows one to carry
an unweighted output normalization argument into outer p<1.

No gap was found within these precise scopes.
