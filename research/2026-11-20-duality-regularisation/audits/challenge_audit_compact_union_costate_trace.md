# Independent audit of the compact actual-source union costate trace

Date: 20 November 2026. Auditor: `/root/native_challenge`.

Candidate: `notes/mollification_costate_compact_source_trace_from_phase_modulus.md`,
exact Git blob **4342c8cd243cf1c2dd6b3fac1056c0e0a9a1689c** (CTR34).
The complete candidate and the complete TDM34 source
**43afa6091f14aae41fa36271ed6ea1facb5b59d5** were read. The complete GOC,
UCO, UVC, CHR and CAT inputs had already been read in this run. This is
an audit of CTR's theorem conditional on TDM's precisely stated modulus;
it does not replace the separate independent TDM audit.

**Verdict: NO_GAP_FOUND in the stated fixed-alpha, fixed-positive-age,
compact-source and interior-time scope.**

## Distributional sign and fixed-alpha rigidity

Increasing the finite upper row/annulus increases the value for the SAME
reward, multiplier, native field and source box. The two-sided subcritical
growth bound dominates the full receiving tail when passing the baseline
supersolution to this union. The positive finite-control penalty may be
dropped; it has not been set to zero.

The union midpoint comparison yields local velocity concavity. Each fixed
source/mark compact eventually lies in the expanding box. Thus weak limits
are globally velocity concave with two-sided growth exponent beta<1, and
hence velocity independent. The distributional baseline inequality then
forces spatial independence by testing velocity bumps with means +/-R e
and dividing by R; beta<1 makes the running-source term vanish in this
calculation. The fixed alpha does not obstruct this argument because the
same sublinear ceiling beta is retained and beta<sigma pays the tails.

## The new strong-time step

For a nonnegative compact phase test phi, integration by parts gives

    (int psi_j phi)' <= int psi_j v.grad_x phi
                            -int psi_j L_ell phi-int g_j phi.

All three terms are uniformly bounded. In particular L_ell phi has its
real |v|^(-d-sigma) tail at the same x, and the prescribed full exterior
value is controlled by beta<sigma. There is no missing nonlocal boundary
term. Subtracting C_phi t gives a nonincreasing representative; its
uniform boundedness gives the displayed two-sided total-variation bound.
Consequently compactness is strong in L1 time. Weak space-time rigidity
identifies every selected limit of these averages with the same a_alpha.

## Finite-net passage and actual source measures

At a fixed phase radius D, the TDM comparison is uniform over compact
starts and physical time, with its original-source O(tau_j) floor kept.
Its remainder tends to zero j-first; no estimate uniform as D tends to
zero is used. Comparing finitely many net points to smooth compact
averages, then using the same modulus to cover the compact, proves C8.
Only after this fixed-D limit is D sent to zero at fixed alpha and e.
The surviving O(tau_alpha) term is therefore real and correctly retained.

The resulting time integral of the compact supremum directly dominates
integration against any actual source measure with time-slice mass at
most one. This proves C10 without a density, a time regularity estimate
for the measure, or a change to a Lebesgue source carrier.

## Scope limits remain necessary

No point trace at time zero follows from a one-sided BV estimate; a thin
initial layer remains possible. The constants apply to fixed compact
sources, and growing-allowance tails require a separate price. The trace
does not make the common time level vanish, and it does not identify a
union value with the costate of a different attained finite optimizer.
The candidate expressly retains both the UCO value-gap obligation and
the nonnegative limiting Bellman defect.
