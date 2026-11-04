# Independent audit of the stopped prelimit receiver interface

Date: 2026-11-04. Auditor: `/root/defect`.
Verdict: **NO_GAP_FOUND** in the stated stopped classical scope.

Exact candidate read in full:
`counter_localized_finite_core_receiver_bridge.md`,
Git blob `167e7076eb9b05147b2ee713e3628cba74e33df1`.

I also reread the COMPLETE MRP2--3 realization and actual-exit input
in `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
frozen `24bf43568433987c8b6f000bae1ca60d227d8b25`. FCS, FSR and
OJC are the other exact frozen inputs listed in the candidate.

## 1. The realization and the new law are not conflated

MRP2 supplies one globally smooth bounded W_n approximating the SAME
ancient field on the expanding source cylinder, one admissible kernel,
and a true residual of order `L_n^(alpha-sigma)` there. Its global
bound is `C(1+L_n)^alpha`. The changed far receiving tail has already
been included in that source estimate. LFR neither assumes a sharp
Holder modulus for W_n nor differentiates the continuous limiting
MRP field.

The new finite-core row is constructed from W_n itself, with a constant
l baseline and a bounded finite-rate remainder above r. Extending
the row by l outside the source cylinder gives a conservative literal
law with the fixed upper stable bound. Source formulas are used only
before the actual first exit. No regularity or martingale property of
the precursor law is transferred by assertion.

If a version of the classical realization states its source equality
only almost everywhere in phase, the finite-core law pays that minor
interface as well: for every deterministic t>0 its phase law is
absolutely continuous. One can use the additive baseline density and
the finite bounded-operator Duhamel expansion; the finite perturbation
preserves absolute continuity of each integrated term. Equivalently,
condition on the last potential proposal before t and the positive-age
additive interval after it. Thus dt occupation does not charge a
Lebesgue-null source exception. This does not extend to an arbitrary
rough infinite-activity law without the finite-core construction.

## 2. True exit values and the increasing-clock bootstrap

At a jump exit the profile value is the ACTUAL post-jump W_n value.
The source cylinder's incoming point is not substituted for it.
Upper stable maximal moments give exit probability `C L_n^(-beta)`
under the new law. Its global bound consequently pays an exit
overshoot contribution `C L_n^(alpha-beta)`. Before exit the compact
approximation and the original AHB range pay `C alpha+2/n`.

The candidate's UI statement is justified by the same before-exit
envelope and the squared exit contribution
`C L_n^(2alpha-beta)->0`. The classical drift identity can therefore
be localized and then unlocalized with the true endpoint retained.

Placing only the positive core/source response into the increasing
adverse clock, and the negative core response plus coarse sign action
into the decreasing clock, yields the stated own-law stopped fidelity
and coarse absolute-curvature bounds. Finiteness of the decreasing
clock is bootstrapped from the endpoint range and the positive work;
it is not assumed in order to prove itself.

## 3. Alive receiving integrals retain the complete exterior values

The paired receiving identity is integrated only at alive actual
sources. Coarse curvature is paid on that SAME population. On the
finite core hole, the receiver density contributes its genuine volume
factor `r^d R^(-d-sigma)`, not a singular stable mass.

For the distant receivers, the split `|V|<=L_n/2`, `|w|<=L_n/2`
keeps the receiver in the approximation cylinder. On its complement,
the global W_n bound gives exactly the two terms

\[
 C R^{-\sigma}L_n^{\alpha-\beta}
                     +C L_n^{\alpha-\sigma}.
\]

The first uses the actual phase moment; the second uses the full
finite receiver tail. The original U_alpha receiver part has the
separately retained growing-scale overshoot
`C alpha R^(alpha-sigma)(1+log(2+R))`. After normalization it is
absorbed into `C alpha R^sigma` for small alpha. This verifies LFR5,
including the error E_(n,R), without a favorable exterior extension.

## 4. The incoming exit loss is paid before the rare component

At the beginning of the last quiet interval, each tag has compact
current phase with probability at least 3/4. Subtracting its old exit
probability BEFORE running the selected one-jump experiment leaves
an alive compact prefix of mass at least 1/2 for large n. This is
the correct order; an exit error of ordinary size is not subtracted
afterward from a much smaller rare-event mass.

The final interval has no POTENTIAL proposals. Its additive baseline
and selected channel are independent of that event. The whole-path
remainder bound and the bounded selected mark give `|V|<=C/s_r`
and `|X|<=C` throughout the successful interval. Once L_n exceeds
these fixed-r bounds, every selected component path remains alive.
The two tagwise rows can differ, because no accepted feedback acts
on this event.

The retained speed bound makes the growing velocity weight positive
on the component. Its spatial projection is common to both tags;
no full-phase overlap is claimed. The lower bound is valid at every
terminal time in a fixed interval and is then integrated, matching
the actual time-integrated curvature estimate.

## 5. Choice order and conclusion

For fixed alpha and r, set `s_r comparable to r^sigma` and
`R_r comparable to r^(-sigma)` FIRST. Choose n afterward so the
source cylinder contains the entire component and all true source,
exit and receiving-tail errors are small. The remaining core-hole
term is absorbed when d>sigma, giving the displayed exponent
`sigma+2sigma^2`, with the explicit vanishing prelimit errors.

This removes an otherwise unverified classicality assertion about
the continuous limiting profile. It leaves the positive core work
on the NEW stopped sign laws as a precise unpaid obligation. No
uniform estimate of that work is proved, and the original TSC/ MRP
budgets cannot be inserted in its place. The unrestricted target
remains unresolved.
