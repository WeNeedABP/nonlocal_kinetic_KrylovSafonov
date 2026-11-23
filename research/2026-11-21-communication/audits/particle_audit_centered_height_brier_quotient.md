# Independent audit of CHQ36 version 2

21 November 2026. Auditor: `/root/height_particles`.

Candidate read and reconstructed in full:
`../notes/current_centered_height_brier_quotient_and_selection.md`,
Git blob `25986189973e82d5045cd0e5f2feaf2037587c69`.
Its first version, `14637093cbb3389a1e8f0ab4b065f39c34da64da`, is
preserved in `../versions/`. The complete version difference was
checked: v2 makes the color-constant calibration a statement about the
actual height process INCLUDING its true receiving heights. This was
the one precision change requested during the audit; no identity changed.

**Verdict: NO_GAP_FOUND in the stated whole-space actual-cohort exact
identity, centered first variation, and signed selection formula.**
The audit supplies no favorable sign or normalized-current estimate for
the surviving selection term. Native geometry and source-age transfer
are not conclusions of CHQ.

## 1. Bounded height and its actual compensator

The cap U=RH/(R+H) is bounded, and HSP's actual optional inequality
makes U-At a class-D supermartingale on a finite interval. Doob--Meyer
therefore gives H1 with a predictable increasing C and a martingale N.
Taking expectations yields E C_T<=R+AT. This does not replace the
abstract singular activity by a state-local physical kernel.

The localized square formula is

    E[U]_T=E U_T^2-E U_0^2
                         -2A E integral U_- dt+2E integral U_- dC.

Bounded U, the nonnegative A term, and Fatou after localization give
H2, including physical/height jumps and continuous vertical quadratic
variation. The bound E[U]_T<=3R^2+2RAT is valid. It is a bound on the
actual cap path, not on a finite-stage original receiving mark.

## 2. First variations and centering

For w=(q_0p_1+q_1p_0)/(p_0+p_1), differentiation at color i gives

    partial_(q_i) w=e_i,
    partial_(p_i) w=e_i h_(1-i)-b_i e_i(h_0+h_1).

Thus adding height u along delta q_i=u delta p_i gives exactly H5.
The Brier derivative is e_i^2, giving H6. Summing H6 against the
actual source-output joint law cancels the u-h_i term; the remainder
is W-MD=0. This proves H7 without changing the prior or revealing the
original latent history. Also partial_u Phi_i=e_i in [0,1].

If U is constant on each entire color process and its actual receivers,
then h_i=u_i and M=u_0+u_1, and both currents vanish. If this holds only
for a single departure prior, the frozen selection vanishes but the
receiving cross product need not. Version 2 now distinguishes these
claims explicitly.

## 3. Exact backward-copy transport cancellation

I reread SFC at blob `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`,
including its two boundary atoms and its kernel equation

    partial_h K_h-v_noise.grad_x K_h=A_copy L_0 K_h.

For p_i=E[1_i K_h(y-X,z-V)], the physical transport part of partial_t
is -div_y E[1_i V K_h]. The copy-age transport is

    z.grad_y p_i-div_y E[1_i V K_h].

Subtracting therefore leaves -z.grad_y p_i. The same calculation holds
for q_i, with U included in both occurrences. Consequently the common
output transport cancels after integration in EVERY one-homogeneous
perspective functional of (p_0,p_1,q_0,q_1), including W and D.
This is the inherited transported-cutoff identity and does not posit
a finite first velocity moment or an actual phase density.

The remaining frozen-U physical generator has coefficient k-A_copy.
The physical source row is frozen at the original latent sender when
moving the convolution increment onto the output test. Increment
evenness permits pairing that test at plus and minus w, but does not
move the row to a shifted sender. This gives H8 exactly.

## 4. The full receiving cross term and the favorable measure

For the actual product U times a physical test, the additional jump
product is delta U times delta test. There is no continuous physical/U
covariation: X has finite variation and V has no continuous martingale
part. Disintegrating the actual joint physical/height compensator and
then moving the convolution shift onto e_i gives

    k(w)[e_i(o+(0,w))-e_i(o)](u'-U_-),

which is H9. Its row is the FULL original k. The independent copy has
no receiving-U increment, so subtracting A_copy here would be wrong.
Although k is even, u' need not have an even conditional kernel.

The actual height drift is (A dt-dC) tested by the departure coefficient
E_i=int K_h(o-Z_-)e_i(o)do. It lies in [0,1], so the observed C measure
is nonnegative and enters with a MINUS sign. Its source contribution
is exactly

    A sum_i integral p_i e_i do=2AD.

Possible predictable vertical jumps are retained. At deterministic
time atoms of their expected compensator, the physical p_i have no
corresponding fixed physical jump, while W is linear in q at fixed p.
Thus this measure formulation does not omit a nonlinear jump remainder.

Subtracting M times the D balance from the W balance proves H12 by
the quotient rule. Since the immutable-label SFC equation is
(partial_t-partial_h)D=-T, the selection term includes the necessary
plus M T. No derivative of M belongs inside the frozen generator test.

## 5. Limits on a positive copy-age strip

The inherited relative first/second vertical scores give uniform bounds
for derivatives of b_i and h_i=q_i/p_i when the age is bounded below;
q_i<=R p_i is sufficient even when a color density is very small.
The paired selection integral is bounded by CR/h times the cohort mass:
split marks at h^(1/sigma), use the second derivative on small marks,
and boundedness on the full large-mark tail.

For H9, use Cauchy--Schwarz on the ACTUAL joint compensator, the output
probability K_h do, and time. One factor is the expected physical-jump
part of sum(delta U)^2, paid by H2. The other is the finite jump square
of the smooth bounded e_i, paid by the same age-floor score bounds.
This proves time integrability of the full cross term and justifies
the small-mark limit. Large marks have finite rate and bounded factors.
The finite positive observed-C measure passes with its sign intact.

For two nonempty immutable colors and h>0 the positive full copy makes
D>0. On a compact positive-age strip the usual regularization and
transported cutoff limits therefore justify the quotient identity;
no h=0 division is asserted. Boundary cohorts or deaths require their
literal additional terms, as the candidate states.

## 6. Posterior reselection, births, and the remaining obligation

Conditioning the frozen-row expression at the unshifted output gives

    E[(k-A_copy)U |o,I=i]=a_i h_i+c_i.

Inserting this into the shifted and unshifted H6 yields H15 term by
term. In particular the covariance term is c_i(e_i'-e_i), and a_i,c_i
remain attached to the unshifted source posterior. Neither evenness
nor a common state-dependent physical coefficient removes it.

For continuous birth/exit measures, the correct first variation is the
signed Phi_i in H16. For an atom, the full finite secant is required,
as stated. A cohort that observes its birth time uses its own posterior;
hiding that time would be a different functional. The favorable sign
of the height drift does not extend to these source/exit terms.

The centered quotient is therefore a valid way to remove a constant
height baseline. What remains is an actual signed comparison involving
Sel_R, Cross_R, and the observed compensator on the SAME posterior.
An unweighted receiver first moment or a receiver bound for a different
observer does not establish that comparison. The candidate's final
research gate is accurate.

