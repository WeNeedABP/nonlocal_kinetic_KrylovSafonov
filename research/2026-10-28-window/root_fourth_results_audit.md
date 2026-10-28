# Fourth root reconstruction: scale-local regularity and the surviving trace gap

Date: 2026-10-28. Reviewer/author: `/root`.
Status: active-window milestone, not final resolution. The exact target is
unchanged and unresolved. Written agent reviews are not formal verification.

## R4A1. New audited proper-class Holder theorem

Read the complete SAH proof and its fixed-alpha failure quantifiers,
increment-mask geometry, essential-source passage and Liouville scaling.
Authored and checked SBA, frozen22b7bc61cd4a731a5086e0ad3d592c95e65228fe,
and FMA, frozen0555f5f3aedb0e39aa44a9bc5773610c102ce375. Reread the
complete inherited TVA proof and the relevant EDH theorem; JSR was read
in the preceding part of this same run. The separate reviewers additionally
read the full SNR source supporting its a.e. envelope step.

Read the complete generalized theorem SLW,
`entropy_approximation_sliding_log_square_holder.md`, frozen
cc3920fb418f52ba20d2aa992ec825100624fc97. Its exact additional premise is:
one deterministic even baseline a(w) and envelope e(w), independent of
ALL base variables, with |k(z,w)-a(w)|<=e(w), and a fixed square budget B
on EVERY logarithmic radial window of a sufficiently large structural
length L_*(d,sigma,lambda,Lambda,B). The total square budget may be infinite.

The root reconstruction checks these load-bearing steps:

1. Choose ONE positive alpha below the EDH exponent for global budget 2B.
   If every finite window fails the same-time alpha estimate, choose
   normalized failures with window lengths tending to infinity. This
   avoids taking alpha to zero inside Arzela compactness.
2. Kinetic rescaling preserves the sliding budget. Extract the deterministic
   triples (a_n,l_n,b_n) weak-star on compact increment annuli. Do not
   commute weak limits with max/min. Weak L2 lower semicontinuity gives
   the GLOBAL limit budget int[(a-l)^2+(b-a)^2]|w|^-d dw<=2B.
3. Original classical equations retain those restricted endpoints through
   STF. Small test increments cost epsilon^(2-sigma); compact-annulus
   endpoint pairings converge weak-star; receiving tails cost M^(alpha-sigma).
   The essential-source inequality is first extended using LARGE-radius
   truncated continuous operators, then patched at the contact. No outside-
   small-ball disposal at fixed sigma is used.
4. FMA supplies exact-source classical approximation INSIDE [l(w),b(w)].
   The additive baseline is L_l down to zero; only the nonlinear gap b-l
   is cut off. Its selector never leaves the interval. The masked Jensen
   identity, deterministic Levy convolution evolution, finite-remainder
   Picard comparison and derivative induction preserve this class.
5. EDH applies to the deterministic rank-one baseline a(w) plus the global
   square remainder. Its constants survive every dilation. After tail
   clipping, the same-time estimate is C R^(alpha-gamma), hence vanishes.
   Phase constancy contradicts the normalized terminal anchors.

Separate completed audits: `reset_trace_fixed_mask_restricted_tva_audit.md`
(139a3d9145b67c91823f2ddc3c2083b5e3c2f967),
`reset_trace_sliding_log_square_holder_audit.md`
(4b82a245415b0cf83b51fa29d803e0283b3aca65), and the narrower SAH/SBA audits
in `sparse_annulus_holder_independent_audit.md` and
`counterexample_probe_sparse_annulus_adversarial_audit.md`.
No new gap was found in these stated classes. The earlier unrestricted
TVA selector would NOT have preserved a radial support restriction; the
new constrained approximation is essential, not a cosmetic change.

SAH follows for infinitely many arbitrary rough radial bands of fixed
logarithmic width and sufficiently large uniform gaps. Its strict-class
example uses phase-coordinate Rademacher labels at each fixed time;
time-only labels would not defeat EDH's time-dependent Hilbert factors.
These examples lie beyond every finite bounded-Hilbert plus square-Dini
representation. Neither SAH nor SLW covers arbitrary full-amplitude
roughness at every increment scale.

## R4A2. Actual shell response and infinite-law identification

Read and reconstructed TSR1--6 and LAR1--6 in full. TSR gives the causal
free response of an actual source B(w,z)rho(z), with shell L2 gain
e_sigma(m)=m^-1/2 for sigma<=3/2 and m^(sigma-2) for sigma>=3/2.
The direct time-kernel proof removes the earlier critical logarithm.
Entropy truncation gives the actual spatial-time L1 response budget
C[T sqrt(e_sigma(m))+E_T/log m].

LAR compares TWO actual finite-head laws, retaining the changed OLD
sources in the Duhamel telescoping identity. Fixed-head entropy and
finite-cutoff uniqueness pay weak convergence and old-response compactness.
Thus new scales can be chosen recursively after their old Borel heads
to make spatial occupations Cauchy in L1. It is false to discard the old
response terms or claim a rate uniform over changing old heads. FCO's
fast-velocity-cell construction demonstrates that failure explicitly.

FTO was read and reconstructed: ONE fixed actual LlogL source has
absolutely summable small-shell responses; uniform tail control requires
uniform integrability of entropy densities, not merely total entropy
bounds E_N=O(N). SVI pays identification of the limiting prescribed
coefficient under arbitrary Borel time/space dependence and continuous
velocity blocks. Arbitrary Borel velocity identification remains open.
Separate full TSR/LAR and SVI audits are preserved in the index.

## R4A3. Temporal entropy improvements do not close their transport loss

Read and reconstructed the full-posterior Shannon identity FPS and
its logarithmic refinement FPL. The collision contribution is a
DIFFERENCE of reveal and mark-information divergences; potentially
infinite small-mark positive terms must be centered before estimation.
The refined bound pays microscopic loss by
C eta^-sigma R log(e/R)^(sigma/2) and transport by
C eta R log(e/R)/r. The velocity observation width eta is FIXED during
the physical-time derivative. Optimizing an integrated bound using
spatial-only risk gives a factor r^-sigma/(1+sigma), still too large
for the available logarithmic label trace. The all-order initial-time
sharpness example is a diagnostic, not an all-time spatial classifier.

Read and reconstructed LVE's inverse-variance identity and its exact
source/flux cancellation example. Positive quadratic production alone,
including short-window conditional production, does not bound the
cubic spatial entropy flux. Its finite-jump example lacks stable lower
noise and therefore is not a counterexample to the target.

## R4A4. CDF rank and strong-Markov conditional exclusions

Read the complete CBL proof, frozen44a364c240f9dde9970d5954ee3ab927af48729e,
and independently reconstructed both displayed commutators. In dimension
one, WHOLE mass and momentum densities rho,j in L2_loc give an absolutely
continuous actual CDF-rank path. An exact immutable spatial tag has a
time-independent binary rank partition. Tagged full support makes both
rank colors have positive measure in every interval. The Lusin-N property
of the rank path forces it to be constant; quantile reconstruction and
martingality then force constant velocity, contradicting stable production.
The separate full audit is
`label_rigidity_cdf_binary_label_exclusion_audit.md`, frozen
7ef8ad39edfa4a916430af1fc87459b64ccee22e.

The required whole-density integrability is NOT supplied by LSP or by
the target assumptions. Conditional moment, Fourier and averaged
covariance estimates cannot be silently substituted. The newer pair-
crossing probe warns that finite crossing count gives at most singular BV
rank motion in free examples; conditional crossing-time absolute continuity
or a suitable Lusin-N conclusion remains necessary.

Also read and reconstructed PSM: position itself being strong Markov in
the stated filtration would make both pre- and post-jump velocities equal
the same predictable b(t,X_t), and hence remove all jumps. Phase Markov
or an a.e. velocity graph does NOT imply this premise. Its exact stopped-
time argument and separate audit are retained; mimicking terminology
does not repair that missing implication.

## R4A5. Remaining unrestricted obligations

The unrestricted target still requires either an admissible counterexample
at ONE fixed parameter tuple defeating EVERY positive exponent, or a
uniform regularity/overlap argument with no added coefficient structure.
The concrete surviving routes are an all-time actual-label exclusion,
the changing-reset-law trace at the critical observation scale, or payment
of the original fixed-positive-horizon mixed reveal current. SLW closes
a new proper coefficient class, while CBL identifies a precise sufficient
integrability premise. Neither proves those unrestricted obligations.
