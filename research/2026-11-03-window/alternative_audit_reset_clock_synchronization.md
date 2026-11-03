# Independent audit: the clock lost by the reset coarea minorant

Date: 2026-11-03. Auditor: `/root/alternative_mechanism`.
Verdict: **NO_GAP_FOUND** in the exact short-window calibration.

Audited in full:
`communication_reset_clock_synchronization_calibration.md`, blob
`486a170e7eb8e0252f20f7be450ac31178f346df` (RCT), against RTC,
`alternative_reset_time_coarea_minorant.md`, blob
`02c6a364cb7de2cd241869dbb33a5e6c15329d2e`, and RSC's genuine
constant-rate completed reset convention.

Both colors use one and the same additive full stable field and the
same initial velocity. The source marking is position independent,
has the same positive constant rate, and resets the true POSTvelocity
to g_0 on the retained precone. Its completion outside that cone keeps
the rate constant and the source genuine; the full physical row is
unchanged and even. Thus translation of initial position by c_* h
translates the retained endpoint position only. In particular both
retained masses and their full arrival-time marginals agree exactly.

First-source compensation gives the mass lower bound from
P(N_t=0, precone through t)>=exp(-lambda0 t)-P(cone exit by t).
The last probability is O(t) by the original stable maximal bound.
For sufficiently small structural h, this gives mass at least
lambda0 h/2. No independence between the source marking and the
physical velocity is needed.

RTC with a=b=1 gives the displayed density on each interval
[x_i+h/4,x_i+h/2]. Their intersection has length at least h/8 because
c_*<=1/8. Erasing the source time therefore gives common phase mass
at least c lambda0 h, and a structural normalized common fraction.

For the opposite estimate, the two spacetime bands have centers
x_i+t and radius c_* h/4, so are disjoint at each common time.
The inclusion

    {|int_0^t L_s ds|>r} subset {sup_(s<=t)|L_s|>r/t}

and the actual stable maximal bound give
P(bad at t)<=C t^(1+sigma)r^(-sigma). The position is continuous at
the reset. Compensation of the actual first-source count therefore
integrates this deterministic-time bound against lambda0 dt,
including the precone and first-source flags only as factors at most
one. The result is C lambda0 h^2 for r=c_* h/4. A common submeasure
of two laws supported up to these errors on disjoint bands has mass
at most the sum of the two errors. Normalization uses the independently
proved lower bound for retained mass. This establishes RCT10.

The true POSTdensity g_0 factors from the retained (color,time,position)
law because all retaining flags are PREsource flags. The binary Bayes
error is one half the common-part mass. The lower binary entropy bound
h_2(p)>=2(log 2) min(p,1-p), and Jensen's upper bound by h_2 of the
Bayes error, prove the two entropy bounds and hence the conditional
clock-information lower bound. The time marginal is identical under
both colors, so unconditional I(color;E)=0 is consistent with that
strictly positive conditional information.

The result excludes a scale-uniform lifting of a fixed fraction of
RTC's erased minorant. It does not prove zero joint overlap at any
fixed h, does not satisfy the normalized sharp two-anchor profile
premises by itself, and does not refute a sufficiently small fixed
macroscopic communication block. Those restrictions are explicit in
RCT and are essential.
