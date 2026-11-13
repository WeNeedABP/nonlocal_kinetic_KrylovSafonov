# Independent audit: causal row snapshots and the empty-record cancellation

Date: 2026-11-13. Reviewer: /root/native_communication.
Exact CRS source blob:
`f9cfd1d036cc5fc7706938fc56d980b2ee6b01f0`.
Intended source:
`research/2026-11-13-continuation/notes/causal_row_snapshot_native_ledger_and_empty_record_test.md`.

Exact sources read at the relevant use points:
FRR v2 `fab9cccc36d5bf514b721e4ced50653d2ffd1ac1`;
BSC v2 `88882729ae4723847f06e644d59d3a4c33dbae9e`;
LFB v2 `c70dd6a3dca90da8b3718f11048982872a779bbe`;
BRCI `f2cdcb0798bb547a06b8761f67ddaaaa61b6386a`;
TBC `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc`.
The FRR general-triplet/native-identification calculation already has
the exact scoped audit
`97c094efd5b4a94639605065b0768b6e3f23725d`.

## Verdict

**NO_GAP_FOUND in the exact CRS auxiliary reduction and the stated
empty-record limitation.**

The independent snapshot clock changes the observed record and its
conditional risk, while leaving the underlying physical law and its
original recent-source weight unchanged. The physical/source ledger
survives conditioning. The stored-row split has the right negative
square and compensated mismatch. The empty-record mass is canceled
exactly by the amplification of the same snapshot clock in the
specified comparison.

The mismatch current is not estimated by this audit. The calculation
does not resolve the target, does not make a frozen-row auxiliary
evolution equal to the physical evolution, and does not rule out a
different combined signed use of the nonempty records.

## 1. Actual record and ordinary-source interpretation

A finite list of timestamps and row triplets is a standard Borel
record: a row may be encoded in a weighted L1 space as in the FRR
audit, and finite products followed by a countable disjoint union
remain standard Borel. Sampling a predictable version with an
independent finite-rate Poisson clock ignores dt dP-null version
changes by its compensator formula.

The record is held at every physical jump, including genuine
product resets. Only the independent clock appends to it. There is
almost surely no simultaneous snapshot and physical jump, by
independence and the diffuse time compensators. This preserves the
original process, original reset count, live field, exit record and
path weight W_h exactly.

The true source in CRS1 is understood in BSC4's precise sense:

    B_c^H=(spatial/tag/record marginal of ordinary mu_c^H) tensor eta,

with the original extended records retained and the live field
evaluated at the actual postreset state. It is not the spatial
marginal of Xi_h^H tensor eta. This is the interpretation fixed by
CRS's true-source language and its BSC4 reference.

The reset compensation which differentiates L_h is unchanged.
Snapshot events change H but not L_h or the physical state, so they
are included in A_aug and create no new immigration/death term.
This proves the two equations CRS1 with the same factor 1/h for
nu_h and no factor 1/h for Xi_h's source. A snapshot is never
substituted for an original product birth.

## 2. Conditional risk and the two faces

Let u=E[F|birth,O] and u_H=E[F|birth,O,H] under the same weighted
finite cohort. Since

    B=E F-E u^2,   S=E F-E u_H^2,

conditional Pythagoras gives B-S=E|u_H-u|^2>=0.
Both are nonnegative because the posterior values belong to [0,1].
The distinction from conditional squared estimation error is
correct: S additionally contains E[F(1-F)].

The pointwise inequality S<=B immediately transfers LFB's
integrated fine bound. It does not require the H-observation
experiment to be fixed as tau varies; the dominating B family is
the already fixed original one.

At physical age c=0, the record is literally empty and W_h(0)=1,
so the coarse equality is exact. For fixed finite snapshot rate,
the probability of a record by age c is at most kappa c.
Independence of the schedule from the entire physical path also
holds under its original W_h weight. Since live Brier risk is
bounded by one quarter of the finite mass, this pays the difference
in the limiting coarse trace. No birth-row revelation is inserted
at c=0.

Conditioning on H leaves the independent spatial copy kernel k_tau
unchanged. Its relative derivative bounds therefore pass to every
positive conditional density with the same positive-floor constants.
There is no supremum of a random conditional density norm in this step.

## 3. Snapshot information and chronology

At a snapshot the state and F are unchanged, and the new row label
refines the observation. Conditional Pythagoras gives exactly

    G=E|E[F|birth,O,H,R]-u_H|^2.

This is bounded by the current conditional squared error and hence
by S. The forward physical risk decrement is -G per observation;
compensation gives -kappa G. Since c=L-tau, the contribution to the
tau derivative is +kappa G. Thus CRS's clock has the correct positive
sign in reverse age.

Timestamping makes the new-record boundary distinguishable from
all old record strata. Equivalently, one may condition on the
independent finite schedule, evolve between its times, and apply
the exact conditional-risk decrease at each update. This justifies
the update rate while keeping both old and new optimized predictors.

A deterministic switch of the physical coefficient does not append
a snapshot. In the present continuous classical-field/cadlag-state
setting, fixed deterministic times are almost surely no physical
jump times, and the positive-floor copied joint field law is
continuous through such a switch. Keeping the old record produces
no extra coefficient-revelation atom. This observation does not say
that continuity of an arbitrary marginal distribution alone would
control every unrelated conditional risk.

## 4. The conditioned native ledger

At physical jumps H is fixed. The original homogeneous Brier
calculation may therefore be performed in each H fiber, with the
same full row, same TBC copy subtraction and same retained half
common square. Integrating the conditional nonnegative bracket
terms returns the original actual path/mark bracket.

The small-mark live cross is bounded by conditional
Cauchy--Schwarz and Young with the same half common square.
The large-mark cross, field BV term and true exit value are
bounded by the same original nonnegative path quantities. Since
recording changes none of those quantities, their aggregate
native error bound is independent of kappa.

For the fixed h0 source, the positive augmented measure inequality

    nu_h0^H <= Xi_h0^H/h0

also holds separately for the two live-color coordinates.
The raw Brier derivatives u_H^2 and (1-u_H)^2 are nonnegative.
The true positive postreset source has a negative reverse-age
sign and may be dropped in an upper estimate. Euler homogeneity
then bounds the death part by S/h0. No source record is erased and
no product source is replaced by the ordinary observation.

Together with the explicit snapshot contribution this proves
CRS6--7 in precisely the inherited native limiting order.
The bound +kappa S is a displayed upper estimate for +kappa G;
it is not hidden in the approximation error.

## 5. Stored-row negative square and the full mismatch

Given H, its most recently stored row and canonical physical-mark
drift are fixed coefficients for a homogeneous translation generator.
The empty-record reference is also fixed and known. Conditional on
(birth,O,H), E[F-u_H]=0. Thus the stored row's linear score,
compensator and drift contributions vanish, leaving exactly

    -D_H=-E integral |u_H(O+tau w)-u_H(O)|^2 rho_H(w)nu(dw).

The actual residual triplet is FRR14. Subtracting the stored
triplet gives a signed triplet with finite compensated small-mark
moment, bounded drift and finite full tail, because both original
triplets have those bounds. FRR11 is linear in this pair of
measure and drift. Consequently

    H_(B|H)=-D_H+T_mis

is exact, including all small odd terms and all large marks.
The current uses the same old posterior u_H in both parts.

This proves CRS8--9. It gives no bound on the signed mismatch
merely because the latest snapshot was recent.

For the scalar temporal test, assume kappa>0 and let the stationary
snapshot age A be exponential with rate kappa. Time-period averaging
gives

    average_t [sin(nt)-sin(n(t-A))]^2=1-cos(nA).

Since E cos(nA)=kappa^2/(kappa^2+n^2), CRS10 follows exactly.
These state-independent scalar rows have a favorable common-channel
current; the test concerns temporal prediction only, as the source
explicitly states.

## 6. Critical schedule, independence, and exact empty-record scaling

On a positive floor the deterministic rate

    kappa_L(c)=b/[(L-c)ell(L-c)],
    ell(tau)=log(C0/tau),

has finite total mass. It can be realized by thinning a common
independent Poisson measure; all horizon-dependent constructions
may consequently be chosen jointly measurably in L.

Its cumulative mass through c=L-tau is

    b integral_tau^L dr/[r ell(r)]
       =b log[ell(tau)/ell(L)].

This proves p_empty=[ell(L)/ell(tau)]^b.
The event of no snapshot depends only on the independent schedule.
It is independent of the entire original physical path, the
original reset count and W_h, the stopped live field, the original
birth record and the independent copy.

Therefore the weighted empty-record density and every original
incoming sender density are exactly p_empty times their original
counterparts. The empty-record posterior is the original u.
Homogeneity gives both

    S_empty=p_empty B,
    H_empty=p_empty H_B.

In this statement H_empty is the homogeneous physical/current
component, not a derivative in which the variation of p_empty
has been omitted. The separate snapshot generator already accounts
for that variation.

The same positive comparison clock amplifies from tau to L by

    G_snap=exp[integral_tau^L kappa_L(L-r)dr]=1/p_empty.

Thus G_snap H_empty=H_B exactly. Positivity of p_empty also gives

    G_snap (H_empty)_+=(H_B)_+.

Integrating yields CRS16. No physical dynamics have been conditioned
or changed in obtaining this identity; it is an exact component of
the same augmented observation.

The cancellation holds for every deterministic schedule of finite
cumulative mass on the chosen interval. It depends on inheritance
of H at genuine physical resets. Erasing the record there would
create a different process and would invalidate this specific
factorization.

## 7. Last-snapshot law and precise limitation

A last snapshot at physical time L-r, r in [tau,L], has density

    kappa_L(L-r)
       exp[-integral_(L-r)^(L-tau) kappa_L(c)dc]dr
     =b ell(r)^(b-1)/[r ell(tau)^b]dr.

Its integral is 1-p_empty, leaving exactly the displayed empty atom.
For b=1 the nonempty part is logarithmic averaging in r. This
calculation provides no structural modulus for arbitrary measurable
physical rows.

The proved obstruction is specific: making the empty record rare
and charging its entire adverse current as an error under the
+ kappa S comparison gives no gain, because the apparent small
mass cancels against its own amplification. Retaining the exact
snapshot gain, combining nonempty negative squares, using a
field-sensitive adaptive scheme, or deriving a new signed
mismatch bound are not excluded by this identity. None is proved
by this audit.

## Remaining obligation

The genuine causal record avoids an unpaid derivative of the
measurable row and preserves the original source and endpoint
requirements. The surviving term is the actual compensated
mismatch combined with the stored-row negative square on that
same native population. A bound satisfying the native
amplification/error criterion is still required.
