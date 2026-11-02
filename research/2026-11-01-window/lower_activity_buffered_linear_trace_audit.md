# Independent audit of the buffered linear trace and actual BV ranks

Date: 2026-11-02. Auditor: `/root/lower_activity`.
Source: `carrier_packing_buffered_linear_trace_bv_rank.md`, blob
`b91e44d532abe19ae1dca6b20c1ab88af6299cbf`.
Verdict: **NO_GAP_FOUND** in BLT1--6, including the local-floor tail
payment and the original full-tail rank conclusion at every stable order.

The essential cancellation is exact. With M_q=M_*/q, the even
kinetic profile is B_q=E|Y+sgn(D)r(1+G)|^q. Subtracting M_*/q from
the WHOLE potential commutes with both probability mollifiers and
annihilates in every jump second difference. It therefore cancels
between Ito endpoints before any q-uniform estimate is made.

For each a>0, (a^q-1)/q>=log a, whereas its positive part is bounded
by C(1+a^q') uniformly for q<=q'/2. The Gaussian logarithm satisfies
E log|z+G|=log(1+|z|)+O(1) uniformly in z. These facts prove BLT3--4
with the stated fixed q'<sigma. In particular the only negative
endpoint singularity needed is log^-(|D|), even though the sharper
log^-(|Y|+r) bound also holds.

Spatial PTC gives, uniformly over every mollifier shift c,

    E log^-(|D_t-c|)
      =integral_0^infinity P(|D_t-c|<exp(-a)) da
      <=integral_0^infinity min(1,C exp(-beta a)) da<infinity.

Independence of the two actual copies justifies this application to
their difference. Buffered initial time is essential; a deterministic
joint-origin source does not have this bound.

The local-floor extension also checks. Apply BLT4 to the renormalized
potential at Y+w,Y-w,Y. The subtracted constant has already canceled,
so the second difference is bounded uniformly in q by a constant times

    1+|Y|^q'+|w|^q'+|D|^(q'/(1+sigma))+log^-(|D|).

The large-w integral is finite exactly because q'<sigma. Its time
expectation, including after both mollifiers, is bounded by the same
ordinary buffered PTC and upper maximal moment estimates. This is an
averaged error bound and does not assert a pointwise bound near D=0.

Smooth Ito is applied at fixed q and fixed smoothing parameters. The
centered velocity commutator is removed by sending its width to zero
first, at fixed q and D width. Only afterward is q->0 used. The
uniform renormalized endpoint bounds and averaged tail estimate then
give BLT7 with constant independent of q, and nonnegative Fatou gives
the linear tube. The outgoing-visit argument yields unit crossing
weights; no negative or first velocity moment is used there.

For the original full-tail law at sigma<=1, differentiating the
independent-copy smooth rank does not require E|V|<infinity: the
newly proved linear tube itself makes
integral eta_delta(D)|Y| dt dP dP' finite. Pairwise pathwise chain
rules and this Fubini bound give absolute continuity of each smooth
rank. Their uniformly bounded expected total variations and uniform
PTC approximation give the actual rank BV bound by lower
semicontinuity and Fatou.

Finally the expected unweighted rank current is a finite signed
measure. Its zero action on smooth tests therefore extends to bounded
Borel tests. This is a real strengthening over the earlier Young-only
interface. It still gives no equality V=u(t,R) on d|R| dP: that graph
identity is known only in ordinary dt dP occupation. BLT correctly
retains this separate trace obligation and the finite-moment scope
of the velocity-weighted pressure identity.
