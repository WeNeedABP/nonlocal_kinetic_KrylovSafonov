# Whole audit of transport-record contact coverage

Reviewer: `/root/backward_coupling`, 2026-10-25.

Reviewed source: `transport_record_contact_coverage_20261025.md`, frozen
Git blob `e699c91406c82d2861eac1bdeca0e1c0ea5837e6`.

Verdict: **NO_GAP_FOUND for TRC1–TRC4 in their stated finite-scale
scope**. This is not a verdict on uniform projected occupation, an ABP
estimate, or the target Holder estimate. The source retains its dependence
on the obstacle's Lipschitz constants and on the size of the high set.

## 1. Scope and provenance

I read the entire frozen candidate and reconstructed its collision bound,
record barrier, actual-path comparison, running-maximum identity, and
projected integration. I had already reviewed the author's specialized
rate-limited tent result, so this is an independent reconstruction within
the shared project, not a blind review. No outside theorem about a
controlled value's regularity or measurability is used.

The original frozen version `5b7d0c6c24d399190d2326386950c5f3cea2493b`
needed two minor quantifier clarifications: the example cancelling
`|V|` now explicitly assumes `0<|V|<infinity`, and an optional restriction
of the spatial integral now uses a measurable set containing the sweep.
The reviewed version incorporates both changes. Neither changes the
main identity or barrier.

## 2. Collision bound and deterministic barrier

For a function in `[0,M]` with velocity Lipschitz constant `L`, its first
jump difference is bounded by `min(L|w|,M)`. Radial integration at
`M/L` gives exactly

\[
 \Lambda |S^{d-1}| M^{1-\sigma}L^\sigma
 \left((1-\sigma)^{-1}+\sigma^{-1}\right).
\]

This is absolute integrability, not a principal-value cancellation, and
is valid for arbitrary base dependence when `0<sigma<1`. The case `L=0`
is genuinely zero. Symmetric increment truncations only reduce this
upper estimate.

The free-transport record is continuous (locally Lipschitz under the
bounded-derivative convention), is uniformly velocity Lipschitz with
constant `Lv+T Lx`, and lies above `u`. Retaining waiting times at least
`h` proves the dynamic inequality with the stated sign. Along each
backward straight characteristic, the clipped record is nonincreasing,
and decreases at rate at least `G` whenever it is below `M`. At `B=M`
the collision operator is nonpositive because that is a global velocity
maximum. Thus the cap creates no adverse term.

The explicit record criterion gives `R=u`, hence `B=u`, and therefore
`Gamma=u` once the comparison is established. Its set is Borel: by
continuity it is enough to test the waiting-time inequality on a
countable dense subset, with the endpoint handled by continuity.

## 3. Actual-path comparison, including infinite activity

The a.e. spacetime differential inequality alone would not justify
evaluation on a possibly singular path law. The deterministic
transport inequality supplies the stronger pathwise justification.
For a finite-jump velocity path, sum its straight-segment decreases
and its velocity jump increments to obtain

\[
 B(q)\le B(0)+\sum_{s\le q}\Delta_v B(s)
       -G\int_0^q\mathbf1_{\{B(s)<M\}}\,ds.
\]

For a full admissible jump path, the small-jump total variation is
finite a.s. and has finite expectation on finite horizons because
`sigma<1`. Jumps larger than one are finite in number a.s. The stated
zero symmetric drift ensures no additional continuous velocity drift.
Truncating the path's small jumps gives uniform convergence of velocity
and integrated position on a localized finite path image. The spatial
and velocity Lipschitz bounds on `B` then give uniform convergence of
its values. The sum of absolute jump differences is bounded by
`sum min(L|Delta V|,M)`, whose compensator is at most `GT`.
Finite-jump approximation therefore passes the jump term to the full
path. Fatou's lemma passes the negative below-cap decrease: strict
inequality `B<M` persists under uniform approximation at every such
time. This proves the same pathwise inequality for the full law.

Compensating the jumps now yields a nonpositive drift: below the cap
`LB<=G` cancels the charged decrease, while at the cap `LB<=0`.
Localization and boundedness of `B` give optional stopping for every
bounded stopping time. No finite first velocity moment is needed for
large jumps. Consequently `E u(stop)<=B(start)` for every law in the
specified family. Taking the supremum proves `u<=Gamma<=B` without
requiring a measurable supremum over all controlled laws.

## 4. Record identity and projection

For an absolutely continuous scalar function `f=a-Gt`, its running
maximum `m` is absolutely continuous. Off the record set it is locally
constant. On the record set, `f-m=0`, so its derivative vanishes a.e.;
there `f'=m'>=0`. These facts give precisely
`m'=1_{f=m}(a'-G)_+` a.e. The integrated identity and the positive
endpoint lower bound follow, including when the final point itself
is not a record.

Since `M+u<=G`, replacing `(Tu-G)_+` by the positive original Pucci
source increases the record integral. Integrating over characteristic
labels uses a shear of determinant one. Bounding the velocity-section
measure by `|V|` proves TRC4.1 by Tonelli. The repaired positive-measure
assumption permits cancellation in TRC4.2. Unbounded finite-measure
velocity sets or high sets can be handled by bounded truncations if
needed; the main finite-label assertion already suffices.

The quantity `GT` contains `(Lv+T Lx)^sigma T`, and a high value at one
point does not provide a uniform spatial measure for `Ex`. These are
real, explicitly retained losses. The proof establishes exactly a
finite-scale contact-coverage theorem and does not remove the current
uniform-regularity bottleneck.
