# Independent audit of the matched annular descendant Borel trace

Date: 2026-11-17 UTC. Reviewer: /root/receiving_exit.
Candidate: notes/material_matched_annular_descendant_borel_trace.md.
Frozen v2 Git blob: 5ead463de47b3f9f38b014dc4ed4f5be2684eadc.
Verdict: **NO_GAP_FOUND at the stated fixed-law unscaled trace scope**.
This is a written mathematical audit, not a formal verification or
a solution of the target.

## Sources and assumptions checked

I read MAT28 v1 in full and checked the exact v2 extension, RCD27 at
634b1630e799b271a25884eb21637f2e7f4821bb, PTC at
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, RMG at
5188621b5668cbe3586ba082c7e684e6802cf3b1, and AVS at
5f78f1e140f75db3cb166590e10f0c04935012a6.

MAT's main trace proof uses the actual full-row conditional maximal
estimate and elementary counting/Lusin arguments. AVS's phase-singular
law is an inherited substantive input with HPS/SSP dependencies; this
audit checks its stated application to the literal annular receiver,
rather than re-proving the entire older singular-law construction.
The law, its finite ordinary occupation m, and the tested Borel
function are FIXED as r tends to zero.

## Exact source and endpoint normalization

Marking each genuine annular jump with probability lambda/q_t(w)
on an independently marked extension leaves all physical paths and
future rows unchanged. The marked compensator is deterministic
lambda 1_(A_r)nu(dw)dt. The selected count is therefore Poisson in
the enlarged filtration, with independent increments relative to
its past, by its exponential counting martingale. Initial-bit
conditioning preserves this property. No independence from the
future residual dynamics is claimed or needed.

Predictable compensation applied to the literal path sum MAT3 gives
the pre-source marginal w_h(s)m(ds,dz) and the post-source marginal
with receiving velocity v+w and exact mark probability pi_r.
No color probability, future survival probability or source total
mass is divided out. At deterministic times the actual jump
compensator has no time atoms, so replacing Z_(s-) by Z_s inside
the ds marginal is legitimate.

Reversing the age integral counts, at endpoint t, exactly the selected
events in ((t-h)_+,t]. Thus D_r=k_r m with
k_r=E[N_t-N_(t-h)_+ | t,Z_t]/(a_r h).
Events after the selected birth remain in the count and in the future
path. There is no last-reset substitution or phase-only kernel when
history dependence is present.

The common mass is

    (1/h)int_0^H min(h,H-s)ds=H-h/2.

With a_r h=c, conditional Jensen gives

    int k_r^p dm<=H c^(-p)E[Poisson(c)^p],

which is uniformly bounded in r for each fixed c>0 and p>1.
Neither the post-source phase marginal nor an arbitrary receiver
measure is claimed dominated by m.

## Closeness of the coupled coordinates

Each selected event time is a stopping time in the marked filtration.
The full-row conditional maximal estimate applies after its actual
post-event history, with no Markov assumption and no first moment of
the large jumps. Its conditional failure probability is
C h epsilon^(-sigma). Summing over births contributes a_r H and
the normalization 1/(a_r h), leaving C H h epsilon^(-sigma).
The selected jump itself is at most 2r, so MAT8 follows.

For position, on |V_pre|<=K and future velocity change at most one,
the true displacement is at most h(K+2r+1). The pre-source marginal
is bounded by the fixed finite measure m, so its velocity tails tend
to zero as K increases. No moment is needed. First fix K, then send
r to zero. The initial bit does not change. This proves the exact
varying-coupling convergence in probability MAT9.

## Fixed Borel functions and spatial receivers

Continuous compactly supported bounded functions are dense in
L^(p')(m), since m is finite Radon on the stated finite-dimensional
Polish space. The source approximation error is bounded by the L1(m)
error. The endpoint error is bounded by the uniform Lp(m) norm of
k_r times the L^(p')(m) error. For the fixed continuous approximation,
uniform continuity and MAT9 give convergence. These limits occur
in the correct order, so MAT10 follows without an unproved rate.

Physical jumps leave X and I unchanged. Therefore the spatial test
has exactly the same value at the pre- and post-jump source, giving
MAT11 for bounded Borel f(t,x,I). The carrier and bounded-normal
consequences MAT12--13 are immediate applications to fixed Borel
tests. Their scale is o(1), and no o(r) claim is inferred.

## Actual failure of a post-jump phase trace

In AVS, the independent smooth initial position density h gives the
actual annular receiving density

    E[h(x-A_s) pi_r(u-V_(s-))]

in full phase at each source time, even though pi_r need not be smooth.
Consequently this post-source marginal avoids the fixed
dt-dv-null carrier E of the ordinary velocity occupation. The ordinary
endpoint remains on E because its descendant measure is dominated by
m. Restricting source times to a compact positive strip and keeping
endpoints in a slightly larger positive strip preserves a fixed
positive source mass. Hence the post-source and endpoint indicator
values differ by one almost everywhere in that retained family.

This is a valid failure in the actual full stable class and is
compatible with the pre-source trace and the spatial trace. It is
not a counterexample to spatial communication or the target estimate.

## Growing-count extension MAT6a checked in version 2

Version 2 adds c_r tending to infinity with h_r=c_r/a_r tending
to zero. On t>=h_r, conditional Jensen and Poisson variance give
int |k_r-1|^2 dm<=H/c_r. On the initial strip a crude first-moment
bound gives L1 cost at most 3h_r/2. Thus

    ||D_r-m||_TV<=H/sqrt(c_r)+3h_r/2 ->0.

The pre-source TV difference is exactly h_r/2. Uniform Lp bounds
remain for c_r>=1, so the fixed-F coupling trace still holds.
This does not give a uniform absolute coupling-difference estimate
for varying Borel F_r: closeness of marginal measures is weaker
than such a statement. The future velocity scale is now
h_r^(1/sigma), comparable to r c_r^(1/sigma), so this extension
does not supply the scaled normal trace either.

## Remaining obligation

The singular normal hyperplane test needs a comparison at the size of
the receiving velocity perturbation, with its actual velocity weights
and residual future noise. MAT28 proves an unscaled fixed Borel trace;
it does not price that scaled term, transfer post-jump phase Borel
values, or establish a uniform Lusin modulus over a varying native
family. Those limitations are correctly stated.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.

Version record: the exact v1 audit is preserved at
../versions/receiving_audit_matched_annular_borel_trace_v1.md,
blob 0287534d583f3bcacabc802cd0478472301c6112.
