# Regular anchored factorization on an actual extreme replacement law

Date: 2026-11-02. Author: /root/signed_current.
Status: corollary of the independently audited ABR--EOS--ECI assembly.
This updates the application scope of MAF without changing its original
conditional proof. No Borel-right phase family is now required for the
replacement-law conclusion below. The exact target remains unresolved.

## EAF1. Replace the law once, then rebuild its actual sources

Assume a whole-graph actual law in ABR's scalar bounded-jump, even-row,
small-mark-lower-floor, H6 auxiliary class. ABR, EOS and ECI give another
actual law P with the SAME Borel velocity graph and initial phase law,
and the same averaged deterministic Borel feedback row. Its subsequent
marginal curve may differ. All row bounds and moment hypotheses remain.
FTC/PTC reprove the needed nonatomicity for P; this is not inferred
merely from nonatomicity of a barycenter.

From now on, every marginal mu_t, independent partner, rank, pressure
measure and source label refers to THIS one law. Attach its genuine
constant even annular category by ABR's jump-time marking. Form ASP's
unit-birth label or any specified bounded/cohort version using those
actual jumps and their actual continuations. Previous hidden histories
are not transferred from the law before replacement.

## EAF2. The actual source-Palm independence has a phase-state meaning

EOS proves the following for every actual stopping time tau, including
an annular source time and independent inverse-clock randomizations.
For bounded F of the entire FUTURE PHASE SEGMENT and bounded H in the
full history at tau,

 E[H F; tau<=T]
    =E[H K_(tau,Z_tau)F; tau<=T].                 (EAF1)

The kernel is a regular conditional kernel for this stopping rule.
EOS's mixture comparison identifies it across stopping rules on the
overlap of their phase birth measures. No universal right-process
kernel at arbitrary states is asserted.

At a genuine source, Z_tau is the POSTJUMP phase (X_tau,V_(tau-)+w).
Equation EAF1 says that older source history and the selected mark
affect the future phase only through that postjump state. It does not
replace this state by (X_tau,u(tau,X_tau)). The postjump phase birth
measure is generally singular to ordinary phase occupation even though
its BASE projection is proportional to the old base law. This
distinction survives the replacement and is essential below.

## EAF3. Regular anchored clocks now have their actual dt density

Write the rank pressure as Pi=Pi_ac+Pi_s, Pi_ac=p(t,r)dt dr, and use
PPA's regular carrier after removing its singular and ordinary
exceptional sets. For the averaged independent-partner meeting clock,
restrict to meetings where the FIRST endpoint has velocity u(t,R_t).
PPA says there is exactly one such endpoint at each regular transverse
pair. Its expected phase measure is p(t,R_t)dt mu_t, with factor one.

AES/WCP give an intrinsic continuous L2 clock. ECI therefore proves

                       dA_*=p(t,R_t)dt.          (EAF2)

For a bounded nonnegative entire-partner-path mark Phi, averaging Phi
first against that one deterministic partner path law preserves first-
segment locality and gives 0<=A_(Phi,*)<=||Phi||A_*. Apply ECI again.
Only after the resulting pathwise equality may arbitrary first full-
path marks be inserted. The marked partner law need not be Markov.

Orient the regular pair with its anchored endpoint first. MAF's
monotone-class proof now gives

 Lambda^or(dt,dr,domega_a,domega_o)
   =Pi_ac(dt,dr) P^bridge_(t,r)(domega_a)
                                  Q^off_(t,r)(domega_o).     (EAF3)

P^bridge is the ordinary full-path conditional law of P at the anchored
phase. Q^off is the other pressure endpoint's full-path law. These two
conditional laws are not being equated.

## EAF4. The regular geometric corrections are source-paid

For any nonnegative actual tag T with the stated pressure integrability,
put a=E[T|ordinary base], b=E_(Q^off)T and let sigma be the regular
pair density in the old chart. Then

 integral T_a dlambda=a sigma,
 sigma_T=(sigma/2)(a+b),
 |sigma_T-a sigma|<=sigma_T,
                       a sigma<=2 sigma_T.        (EAF4)

For actual age labels, SCP consequently pays both the centered affine
component and these regular geometry corrections at O(h^(eta-1))
for exponential age, or O(h^(eta-1)/log(1/h)) for logarithmic age.
All are o(1/h), with SCP's true birth window and endpoint qualifications.

For MDF's bounded count-only terminal martingales, the regular mixed
Monge--Ampere polynomial also keeps the exact factors

 MA[U+epsilon U_g]|reg
       =(1+epsilon a_g)(1+epsilon b_g)MA[U]|reg.    (EAF5)

MDF justifies the actual tilted-law pressure identity; EAF3 is proved
under the selected ORIGINAL law. The count-tilted law is not assumed
to have the same deterministic feedback or an extreme-flow property.

## EAF5. The residual signed current remains explicit

For every positive velocity-gap cutoff delta, the regular signed tag
secant has the exact form

 integral_(|v_o-u|>=delta) (T_o-T_a)/(v_o-u)dlambda
   =sigma integral_(|v_o-u|>=delta)
                    (T_o-a)/(v_o-u)Q^off(domega_o).          (EAF6)

Its absolute cutoff bound is 2 sigma_T/delta. The combined quantity

 [T_o eta(v_o)-T_a eta(u)]/(v_o-u)
       -eta(u)(T_o-T_a)/(v_o-u)
       =T_o[eta(v_o)-eta(u)]/(v_o-u)              (EAF7)

is bounded by Lip(eta)T_o, hence by the positive source pressure after
integration. This is a combined expression, not a subtraction of two
separately integrable zero-gap fluxes.

The remaining obligations are the zero-gap limit of EAF6, the rough
receiving derivative in integral j_T partial_r log(1+a), the center-
shift terms when a particular physical observation is used, and the
singular-pressure component. EAF7 does not authorize differentiation
of the Borel coefficient eta(u). EAF1 does not authorize replacing a
postbirth phase by an ordinary graph phase. The replacement theorem
removes the former right-process gate, not these current obligations.

## Exact supporting versions

- ABR: `rank_averaged_borel_feedback_realization.md`,
  4d4f9291a57051fc464e5a233690f50d94c014b7.
- EOS: `rank_extreme_occupation_sourced_uniqueness.md`,
  fe96093eb5ff81840b0ddfdd509d852e04a2dad4.
- ECI: `root_extremal_flow_clock_identification.md`, proof frozen
  bc7829c9deadb76485462f9df39aed3e180bc43a before status annotation.
- Root assembly: `root_extreme_replacement_assembly_audit.md`.
- MAF: `current_markov_marked_anchor_factorization.md`,
  b8e3385b0ca602483780fbd86bb7b566e862fe02; its algebra and marking
  conventions are preserved, with ECI replacing MAC's extra premise.
- SCP: `current_source_centered_interpolant_payment.md`,
  507d70d01b002bb832f9f45a7a96231c0801fc68.
