# Scoped audit of the rare-source spatial birth and refit estimates

Date: 2026-11-09 UTC. Reviewer: `/root/coefficient_potential`.
Source: `../notes/ballistic_transfer_revisit_with_native_source_trace.md`.
Frozen source blob: `79ce327941117bc4ad881ad4c76b4b9ef5045ffb`.
Scope: **BTR4--10 and the law/prior distinctions needed for them**.
Verdict: **NO_GAP_FOUND in this stated scope**.

I independently reconstructed the new rare-source estimates from the
full lower row, fixed-radius OPRT/ASR decoder, first-event compensation,
and selected terminal comparison. This review does not independently
reaudit the inherited semiconcave QBT/QOC theorem or its parameter
optimization in BTR1--3.

## 1. Genuine large-receiver source and its mass premise

For bounded incoming `|v|<=R0` and a receiver in an annulus of size
`R>=2R0+1`, the physical increment has size comparable to `R`.
The full lower row therefore dominates
`c R^(-sigma)r_R(v')dv'` when `||r_R||_infinity<=C R^(-d)` and
`c` is sufficiently small in terms of the fixed constants. This is
an actual finite source subkernel. It does not need to be increment
even separately, because the full original law is retained.

The statement `p_R asymp kappa_R` requires the supplied bounded
incoming-velocity and per-tag first-source mass hypotheses. BTR5
explicitly retains them; it does not infer a lower source mass from
an upper intensity bound alone.

## 2. The spatial birth error gains the rare-rate factor

The classifier radius `R_*` is fixed by the bounded INCOMING source
velocity. Position is unchanged by the jump. Predictable compensation
of the selected first event is dominated by

    kappa_R dt mu_t(dz,di)1_(|v|<=R0).

The ASR5 threshold estimate therefore gives

    error at spatial birth
       <=C kappa_R[T rho(T)+R_*^sigma E_phys].

The factor `kappa_R` is legitimate in this incoming bound. No
large receiving-velocity value of the old posterior was substituted
for the spatial classifier. Dividing by the genuine mass comparison
in BTR5 proves the normalized `O(D)` error independently of `R`.
The product receiver makes the true birth posterior spatial, including
the first-source survival flag in its spatial prior.

## 3. The receiving refit has a different normalization

For the full history-selected birth measure, projection gives

    int B_R|beta_R-b^tr|^2
       <=E[1_(E_R)|I-b^tr_receive|^2].

Splitting through the ordinary incoming posterior yields two terms.
The incoming term is compensated as above and is at most
`kappa_R int_0^T rho(t)dt`. The jump term is bounded by the selected
actual-row posterior energy, hence by the full OPRT energy. The
selection flag is bounded by one in each nonnegative comparison.
This proves BTR8 with its two displayed factors of two.

The second term has no proved extra `kappa_R` factor. A rare source
can carry a substantial portion of the total physical jump energy.
The exact birth Pythagoras identity then gives BTR9. Its normalization
still contains `D/kappa_R`, even though the separate spatial birth
classification error has the better `O(D)` normalized bound.

This check also confirms why the incoming error must remain for a
first-event history selection. The ordinary unselected source-Palm
posterior cannot be substituted for that selected birth posterior.

## 4. Selected terminal risk

The original ordinary terminal posterior is a permissible estimator
on the selected true-terminal record. Thus

    Risk(selected terminal)
       <=E[1_(E_R)(I-b(T,Z_T))^2]<=rho(T).

This proves BTR10 as an absolute finite-mass estimate. It supplies
no factor of the selected probability. The note's simple branch
example is consistent: an event of mass `p` can select the only
branch on which a common channel erases a fair bit, giving both
full and selected risks `p/4`.

The immutable spatial relabeling adds only its fixed mismatch
`O(p_R D)`, but does not remove the selected terminal risk. Its own
normalized descendant energy therefore still has the displayed
`D/p_R` contribution under the proved bounds.

## 5. Supported conclusion

The new gain concerns the true SPATIAL birth label on the common
CPB/FPR law. It does not supply semiconcavity of that Borel label,
an actual-to-ballistic comparison, or a source-rate-sensitive bound
for the old receiving field and later selected descendants.

The note preserves these distinctions. Combining a common-law
posterior estimate with an own-field estimate from two different
envelope rows would require an additional theorem. No such theorem
is supplied or assumed in BTR4--10.
