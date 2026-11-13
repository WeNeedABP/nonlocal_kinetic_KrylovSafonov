# A causal row-snapshot ledger on the unchanged native population

Date: 2026-11-13. Author: /root/current_bound.
Abbreviation: CRS.
Status: exact positive-floor augmented-record reduction and an exact
empty-record limitation; independent audit requested. The mismatch
current is not bounded, and no target resolution is claimed.

This tests one fully specified causal transfer of FRR's row-revelation
identity. A finite-rate independent clock records the current full
residual row. Conditioning on the retained record gives a legitimate
native posterior with unchanged fine and coarse requirements. Its
generator has a known-row negative square and a precise prediction
error. It never differentiates a measurable coefficient.

## CRS1. The additional record and the source it actually inherits

Retain LFB's fixed h0 ordinary/recent natural population, original
observed birth coordinate, full true-exit record, live field F, and
physical continuation. At original cohort age c=0 start a record H
empty. Independently of all original randomness, run a Poisson clock
of fixed rate kappa>=0. At each clock time append its timestamp and
the full current residual Levy triplet from FRR14:

    rho_c(w)=Q_nat(c,X_c,V_(c-),w)
                            -(A0+a_*/2)ell(w),

together with its canonical drift. Append to the whole prior record;
do not overwrite it. This is a measurable standard Borel record of
a finite list on every fixed finite age interval. The independent
clock samples a predictable version of the row; any original dt dP
null ambiguity is sampled with probability zero.

The physical process, original reset counts, source age, field, and
exit convention are unchanged. H is held fixed at physical velocity
jumps and at genuine original reset events. A physical reset still
has its product receiver eta, now conditional on the spatial and
record variables. Only the independent snapshot clock appends to H.

In particular the recent weight L_h and mixture weight W_h from BSC
remain the SAME actual path functions of the ORIGINAL reset count.
If mu^H, nu_h^H and Xi_h^H denote their augmented measures, then

    Xi_h^H=(1-h)mu^H+h nu_h^H,
    (partial_c-A_aug^*)nu_h^H=(B_c^H-nu_h^H)/h,
    (partial_c-A_aug^*)Xi_h^H=B_c^H-nu_h^H.          (CRS1)

Here A_aug includes the original physical generator and the independent
snapshot generator. B_c^H is the TRUE postreset source: it inherits H
and the original extended record and refreshes velocity with eta.
It is not a new source with an artificially erased record. In the
immutable-tag notation it is the product of the current spatial/tag/H
marginal with eta. For the live field its true postreset field value
is retained exactly as in LFB/CGD.

CRS1 follows by the same actual reset compensation as BSC4; there is
almost surely no simultaneous snapshot and original jump. Its source
has the same unit mass convention, and no snapshot event is relabeled
as a physical source.

## CRS2. Conditional risk, fine budget, and original coarse birth

At c=L-tau observe the original ballistic output and additionally H_c:

    O=X_c+tau V_c+W_tau,
    u_H=E[ F_c | original birth, O, H_c ].

Use the actual Xi_h0 weight throughout. Define the finite-mass live
Brier functional

    S_L(tau)=int P_H u_H(1-u_H),
    Q_L(tau)=B_L(tau)-S_L(tau).

Conditional Pythagoras and 0<=F<=1 give

    Q_L=int P_H |u_H-u|^2>=0,
    0<=S_L<=B_L.                                      (CRS2)

The conditional squared estimation error is at most S_L; S_L also
contains the unchanged nonbinary term E[F(1-F)].

Thus the SAME LFB fine budget immediately supplies

    int_(z0)^(c_*/alpha) int_L S_L(exp(-z))dL dz<=C.  (CRS3)

At the genuine coarse face c=0, H is empty and W_h(0)=1. Therefore

    S_L(L)=B_L(L),                                    (CRS4)

with precisely the established positive product-birth floor.
For finite kappa the coarse limiting trace also agrees: the
probability of a snapshot before c is at most kappa c, and bounded
risk pays its mass. No positive-age observation of the birth row
is inserted into that trace.

Every conditional observation still uses TBC's k_tau. Its relative
first/second derivative bounds survive conditioning on H, with no
record-dependent constant. This is essential to the positive-floor
current calculation.

## CRS3. Exact snapshot gain and its direction

At a snapshot the physical state and F do not change. The new
observation refines (birth,O,H) by the current full row R_c. Put

    v=E[F | birth,O,H,R_c].

The information gained at that update is

    G_snap=E[(v-u_H)^2],
    0<=G_snap<=E[(F-u_H)^2]<=S_L.                     (CRS5)

Accordingly the snapshot contribution to the FORWARD physical
derivative of S is -kappa G_snap. Along c=L-tau its contribution
is +kappa G_snap.

This formula retains the predictor refit. It follows by conditional
Pythagoras, rather than holding either predictor fixed. Timestamping
the append identifies the incoming boundary of the new record
stratum; equivalently one can condition on the finite independent
Poisson schedule and use the exact risk decrease at each observation
update. Conditional compensation then gives CRS5's rate.

In particular deterministic physical row switches do not make H jump
at their switching time. S is continuous there whenever the original
copied field law is continuous; the new row enters the physical
generator and the next actual snapshot. This removes the unlisted
coefficient atom of the instantaneous-row proposal. It does not
make the row prediction error vanish.

## CRS4. The full native ledger survives conditioning

Repeat LFB16--21 on each observed H fiber. Physical jumps leave H
unchanged, so the native homogeneous residual is exactly the same
retained-half current, evaluated at u_H:

    H_(B|H)=Z_(B|H)-(1/2)D_(B,common|H).

The small-mark live-field cross consumes the same half common square.
The conditional Cauchy--Schwarz estimate sums back to the original
full native bracket, so its integrated cost is unchanged. The complete
large-mark cross, field BV pairing and true exit receiver are paid
with the same bounds. No estimate requires a supremum over H.

For fixed h0 the source obeys the same upper bound S_L/h0.
Indeed nu_h0^H<=Xi_h0^H/h0 as positive augmented measures,
the raw Brier derivatives are nonnegative, and the true positive
postreset birth term has its negative reverse-time sign. Euler
homogeneity supplies S_L. This argument does not replace the source
by the ordinary observation or erase its record.

Together with CRS5, the resulting positive-floor inequality is

    d_tau S_L
       <=[H_(B|H)+(C_h0+kappa)S_L]d tau+dR_L^H,      (CRS6)

where R_L^H is nonnegative and has the same native strip bound

    int_L R_L^H([tau_min,L])dL<=C sqrt(alpha).        (CRS7)

The constant in CRS7 is independent of the snapshot rate: recording
does not change any underlying nonnegative path/mark work. The
snapshot information is displayed in the kappa clock, not hidden
in R_L^H. At the classical prelimit all original approximation
errors are retained in the same prescribed order.

## CRS5. A known stored row and the exact remaining mismatch

On a nonempty record let rho_H and b_H be its most recent recorded
residual row and drift. On the empty record choose once and for all
a fixed positive even structural row below the FRR14 floor, with
drift zero. Both choices are known given H.

For each fixed H, a common homogeneous translation generator with
that stored triplet has conditional Brier information current

    -D_H,
    D_H=E int |u_H(O+tau w)-u_H(O)|^2
                                      rho_H(w)nu(dw)>=0.

Its common drift contributes zero after conditioning on O,H.
Let T_mis be the full compensated current of the SIGNED triplet
difference between the actual FRR14 residual and this stored row,
using the same old posterior u_H. Explicitly it is FRR11 with
M_R replaced by (rho_current-rho_H)nu and b_R by
b_current-b_H, and with Lw=tau w.

Linearity in the incoming triplet gives exactly

    H_(B|H)=-D_H+T_mis.                               (CRS8)

The full actual natural tail and odd drift remain in T_mis; no even
row is silently assigned to the natural process. All finite-floor
integrals are legal by FRR2b and the uniform natural triplet bounds.

Consequently this causal candidate reduces the same native problem to

    d_tau S_L
      <=[-D_H+T_mis+(C_h0+kappa)S_L]d tau+dR_L^H.     (CRS9)

The constant clock kappa is legitimate when fixed structurally.
A bound on T_mis-D_H satisfying GAC's amplification/error hypotheses
would close using CRS3--4 and CRS7. It has not been proved.

Smoothness at one fixed classical approximation does not supply a
uniform bound: its row continuity modulus can depend on that
approximation, while increasing kappa costs exp(kappa L) in the
comparison. No rate connecting those two quantities is available.

A deterministic scalar test separates this issue from the target.
For k_n(t,w)=a0+b sin(nt) with fixed admissible a0,b, a last-snapshot
prediction of the scalar coefficient cannot approximate it uniformly
over n at any fixed rate kappa. In a stationary Poisson past, the
age A is Exp(kappa), and averaging over a time period gives exactly

    E_time,A |k_n(t)-k_n(t-A)|^2
                     =b^2 n^2/(kappa^2+n^2).         (CRS10)

Thus a generic uniform row-distance payment is unavailable.
These scalar rows themselves have a favorable common-channel
current; CRS10 is NOT a counterexample to a signed current bound.
It only rules out inferring uniform temporal predictability from
the displayed ellipticity bounds.

## CRS6. Critical snapshot clocks and the exact empty-record limitation

The same construction is valid on each positive floor for a
deterministic horizon-dependent snapshot rate. One tempting choice is

    kappa_L(c)=b/[(L-c)ell(L-c)],
    ell(tau)=log(C0/tau)>0,        b>0,              (CRS11)

where C0 is fixed and large. The clock has finite mass before every
positive floor, so the record is finite there and the exact same
ledger holds with kappa_L(L-tau) in place of kappa.

Since the snapshot schedule is independent of the ENTIRE original
physical path and its recent weight, the probability of no snapshot
before c=L-tau is exactly

    p_empty(tau)
       =exp[-int_0^(L-tau)kappa_L(c)dc]
       =[ell(L)/ell(tau)]^b.                         (CRS12)

The empty-record component of the native population is therefore
p_empty times the original population, including its live field,
source weight, observed birth, and exits. Its posterior is the
original u, and homogeneity gives

    S_empty(tau)=p_empty(tau)B_L(tau),
    H_empty(tau)=p_empty(tau)H_(B,L)(tau).            (CRS13)

This is a genuine same-law statement, not a frozen-prior diagnostic.

The Gronwall amplification created by the very same snapshot clock is

    G_snap(tau)=exp[int_tau^L kappa_L(L-r)dr]
                          =1/p_empty(tau).          (CRS14)

Hence the exact amplified empty-record current is

    G_snap(tau)H_empty(tau)=H_(B,L)(tau).             (CRS15)

Treating the empty-record current by its positive part as an added
error consequently yields no small factor:

    int G_snap(tau)(H_empty(tau))_+ d tau
                    =int (H_(B,L)(tau))_+ d tau.    (CRS16)

The same cancellation holds for any finite cumulative deterministic
snapshot schedule, not only CRS11. If one instead treats that
component as a current-to-risk ratio, H_empty/S_empty is again
the original H_B/B wherever the denominator is positive.

This does not refute every possible combined signed use of the
snapshot record. Nonempty-record negative squares might in principle
supply an additional native cancellation. It does rule out the
specific shortcut of making the unrecorded population rare and then
paying its entire adverse current as an amplified error. Its apparent
small mass is exactly canceled by the information-acquisition clock.

For completeness, under CRS11 the last-snapshot copy horizon r lies
in [tau,L] with density

    b ell(r)^(b-1)/[r ell(tau)^b] dr,

plus the empty mass CRS12. For b=1 this is logarithmic averaging of
all previous physical times. A fixed smooth row may approach its
current value through these records, but this formula by itself
gives no structural rate for arbitrary measurable rows. Taking an
infinite rate at original birth would also invalidate CRS4's coarse
trace and is not licensed.

## CRS7. Exact next obligation

The construction is a valid causal transfer of the posterior setup,
and its source/coarse/fine bookkeeping is explicit. It reduces the
question to the signed mismatch combined with the stored-row
negative square, on the original fixed-horizon law. The empty-record
identity says why a coarse absolute bound on that mismatch cannot
be repaired merely by increasing the snapshot intensity.

A productive next step would prove a field-dependent mismatch
estimate using the same classical PDE or a property of its folded
selector, with constants surviving the original classical limit.
Ordinary fixed-j continuity, a generic row-distance estimate, or
the dimension-free bound Q<=B does not supply that estimate.

Frozen sources checked:

- FRR v2, same-window notes/frozen_full_row_revelation_current_identity.md,
  fab9cccc36d5bf514b721e4ced50653d2ffd1ac1.
- LFB, research/2026-11-10-transport/notes/integrated_logarithmic_fine_budget_and_critical_clock.md,
  c70dd6a3dca90da8b3718f11048982872a779bbe.
- BRCI, research/2026-11-10-transport/notes/bounded_reference_exact_current_and_native_closing_interface.md,
  f2cdcb0798bb547a06b8761f67ddaaaa61b6386a.
- CGD, research/2026-11-10-transport/notes/regularized_color_gradient_defect_and_floor_independent_live_payment.md,
  339b9379c796492031a1436546be9062e866fc4d.
- TBC, research/2026-11-10-transport/notes/tempered_ballistic_copy_scores_and_conditional_native_ledger.md,
  f23d3bc7796fb18dc49b423d1a43ad40fd456cfc.
- GSR, research/2026-11-10-transport/notes/natural_ground_state_constant_reset_and_native_transfer.md,
  3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.
- BSC v2, research/2026-11-10-transport/notes/ballistic_recent_source_cancellation_and_full_mixture_current.md,
  88882729ae4723847f06e644d59d3a4c33dbae9e.
