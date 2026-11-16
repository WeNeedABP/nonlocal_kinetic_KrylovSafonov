# Audit of iterated forecast corrections and compact-path reachability

Date: 2026-11-16 UTC. Reviewer: /root.

CANDIDATE_VERSION: IFC v1,
`../notes/challenge_iterated_forecast_corrections_and_weighted_spatial_reachability.md`,
Git blob `5adba58800b2772c59c101b9b80e2585390e0561`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent reconstruction by the
parent agent after the author froze the complete argument. I had read
the earlier one-jump AJS result and received the author's short theorem
description, but did not derive the correction cascade. This is a
written mathematical review, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: the existing-law conditional small-ball
bound, a successful event whose complete velocity path lies in one
radius-independent compact, endpoint-ground weighting, and the stated
same-population blurred overlap and decoder debit. The inherited native
birth construction is a conditional input. Arbitrary Borel-law existence,
confinement within the target's unit velocity ball, an unblurred overlap,
a decoder-noise upper bound, and the exact target are not asserted.

VERDICT: **NO_GAP_FOUND in this auxiliary existing-law theorem.**

## 1. Full-law maximal estimate and filtration

The assumptions explicitly retain all physical marks, increment
evenness, no continuous velocity martingale and zero symmetric drift.
At any stopping time S, split actual marks at L/4. The large-mark
count has conditional expectation at most C Lambda u L^(-sigma).
The remaining compensated small-mark martingale has conditional
quadratic variation at most C Lambda u L^(2-sigma). Conditional L2
maximal control gives the same probability bound for exceeding a
fixed fraction of L. On the event without large marks, this is the
original velocity increment: the finite-annulus drift correction
vanishes by evenness. This argument works also for sigma<=1 and
does not take a full-tail first moment.

Predictable finite-rate marking may be carried out on an independent
augmentation of the original jump measure. It only labels actual
jumps. Conditioning on its retained past preserves the original
future characteristics and the maximal estimate. No changed physical
law is used in the successful event.

## 2. Forecast cancellation and the predictable gate

For Y_t=X_t+(T-t)V_t-y, semimartingale integration by parts gives

    Y_t-Y_s=(T-t)(V_t-V_s)+int_s^t(V_u-V_s)du.

The two nonnegative time coefficients sum to T-s=h. This proves
IFC7, including at T, and it remains valid after a stopping time.
The initial forecast bound is uniform because T belongs to [a,b]
with a>0 and the initial and target sets are compact.

The correction window [T-2 rho h,T-rho h] lies within the stage
because rho<=1/4. Before the first selected jump and before the
first velocity departure, the forecast is bounded by
(A+B_0)h^(1+1/sigma). The selected center therefore has magnitude
at most C rho^(-1)h^(1/sigma). The receiving ball has radius
(rho h)^(1/sigma). The proposed finite density is dominated by
lambda |w|^(-d-sigma) everywhere in that ball. This remains true
if it contains zero; a finite Lebesgue density is being dominated
by the infinite-activity measure, and the point zero is null.

Multiplying the selected density by its ball volume gives the live
rate

    qbar=j_0 |B_1| h^(-1)rho^(d+sigma+d/sigma).

Multiplication by the window length rho h gives rho^E_*, where
E_*=(d+sigma)(1+1/sigma). The exponent bookkeeping is correct.

At any deterministic time in the window, previous departure has
conditional probability at most 1/8 under the ORIGINAL law, and
a previous selected jump has probability at most qbar rho h<=1/8.
The live-gate probability is therefore at least 3/4. The selected
count is at most one. Its stopped compensator supplies IFC13 with
no future-survival event inside that compensator. If the selected
jump itself causes velocity departure it is still counted, since
the gate is predictable and uses the pre-jump state. This detail is
essential and is correctly retained.

## 3. Receiving history and one successful stage

The selected jump cancels the complete pre-jump forecast. Its
receiving error is at most
2 rho h (rho h)^(1/sigma)=2(rho h)^(1+1/sigma).
Conditional on the complete receiving history, the remaining stage
has duration at most rho h. The future maximal estimate gives
the stated 7/8 event. The post-jump forecast change is at most
2B_1(rho h)^(1+1/sigma), because the remaining age at the selected
time is at most 2 rho h. Thus A>2+2B_1 restores the next-stage
forecast bound.

Before selection use the live velocity gate; at selection use the
explicit mark bound; afterward use the fresh conditional maximal
event. Their sum is at most C_1 rho^(-1)h^(1/sigma), uniformly in
the previous stage history. Multiplying the first selected-jump
probability by the conditional 7/8 bound is legitimate; no
independence is asserted. This proves IFC18.

## 4. Finite cascade, fixed compact, and the exponent

The times s_n=T-T rho^n are deterministic for a fixed T. Applying
the conditional stage bound and the tower property successively
gives (c_*rho^E_*)^N. For each target radius N is finite, so no
construction at an accumulation time is required.

On success the full velocity increments sum to

    C_1 rho^(-1)T^(1/sigma)sum_(n<N)rho^(n/sigma).

The geometric sum is bounded independently of N and hence of the
target radius. A final unchanged-law interval contributes only
B_2(T rho^N)^(1/sigma) on its own conditional event. The asserted
uniform compact contains every time, including selected jumps and
the final interval. The position bound follows directly from X'=V.

If N is least with C_f T^p rho^(Np)<=r, p=1+1/sigma, then for
r sufficiently small N>=1 and

    (c_*rho^E_*)^N
       >=c_*rho^E_* [r/(C_f T^p)]^kappa,
    kappa=d+sigma+log(1/c_*)/[p log(1/rho)].

This follows by using the strict reverse inequality for N-1;
the base c_*rho^E_* lies in (0,1). Choosing rho small after delta
is fixed makes kappa<=d+sigma+delta. Uniformity over T in [a,b]
is obtained by replacing the remaining fixed factors by their
compact extrema. The terminal spatial error is at most r/2, so
the claimed strict ball causes no endpoint issue. The method does
not prove the limiting exponent d+sigma, since its constants and
velocity compact may diverge as delta decreases to zero.

## 5. Ground weight and exact native application

The endpoint ground is paid on the retained actual event by its
positive minimum on the fixed velocity compact. There is no
radius-dependent Student-tail power. Other trajectories remain in
the original law; the proof estimates a subevent and never replaces
the law by its success-conditioned version.

I read the complete NCM source
`../../2026-11-15-continuation/notes/native_compact_color_mass_and_the_actual_output_bridge_cost.md`.
NCM explicitly retains full descendants after the first true birth,
and its per-color compact birth mass is the pinned inherited input.
Under that input, restricting true initial receivers to one fixed
compact preserves positive mass. If every observation age belongs
to [a,b], IFC can be integrated over those very birth fibers.
The row is assumed available throughout IFC's possibly large fixed
compact. It is not implicitly confined to the unit equation box.

The convolution lower bound uses k>=k_*>0 on B_(1/2): an epsilon/2
ball has mass at least c epsilon^(d+sigma+delta), and the kernel
normalization removes precisely epsilon^d. Thus the common blurred
overlap has exponent sigma+delta in every dimension. This is a
lower bound tending to zero, with no absolute-continuity or
unblurred-overlap conclusion.

For any common decoder the two-color squared loss is at least
ab/(a+b)>=min(a,b)/2 pointwise in the blurred output. The same
decoder's blurred loss is at most twice its original loss plus
twice its actual squared noise increment. Combining those two
facts gives IFC28 with the stated order of limits: fix epsilon,
then pass along a native sequence whose original fidelity vanishes.
The argument supplies a debit, not an upper bound on that increment.

## Outcome and remaining obligation

IFC improves the earlier one-jump ground-weighted reachability
because a finite cascade keeps velocity in a compact independent
of the spatial radius. Its proof uses only genuine conditional
characteristics and finite predictable thinning. The result applies
uniformly to the stated existing laws and, conditionally on the
pinned birth inputs, their actual grounded colored descendants.

The exact target remains open. The next required bridge is an upper
bound for this SAME native spatial noise increment strong enough
to beat c epsilon^(sigma+delta). Sharp Holder moduli with exponents
tending to zero and an unweighted logarithmic scale budget do not
supply such a bound. No such bridge is certified by this audit.

MOST_FRAGILE_STEP_RECONSTRUCTED: the lower jump count is formed
before imposing future maximal control, and the full pre-jump
forecast is corrected at a time whose remaining age is rho h.
The tower property then multiplies actual-law successes while the
velocity excursions form a summable geometric series.
