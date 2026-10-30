# Independent audit: spatial stationarity alone excludes the tag

Date: 2026-10-30. Auditor: /root/sharp_current.
Source: `scalar_spatial_stationarity_tag_exclusion.md`, frozen Git blob
e7baf3a2c1aef98b9fd8e0e8624d68b7a621b5d4.
Outcome: **NO_GAP_FOUND** in SST1--6. I independently found the phase-
stationary zero-current simplification; the author/root strengthened it
to spatial stationarity alone, and I reconstructed that stronger proof.

The nonstationary bounded escape test has a uniformly bounded endpoint
observable and generator bounded below by |v| on a compact x interval
minus a constant. Stopped Ito and Fatou therefore supply local absolute
velocity flux without any initial moment or stationarity premise. The
OU correction terms are bounded for the sign-approximation test because
the velocity derivative has compact support and the spatial derivative
has compact support. This pays the locally finite signed current and
its tagged versions.

For every compact smooth phi, its bounded antiderivative is an admissible
ordinary path-chain test: its derivative is compactly supported, so the
just-paid local flux is integrable. Spatial stationarity makes its
expected increment zero on every subinterval. A countable determining
family then gives j_t=0 for almost every time as a locally finite measure.
This eliminates a possible nonzero constant spatial flux; using only
compact antiderivatives would not have done so.

Readability makes the tagged current equal to chi_i(t,x)j(dt,dx).
This is a legitimate multiplication of a locally finite measure because
the tag equality holds on the actual occupation and absolute local flux
is integrable. It is therefore zero. The tagged continuity equation
implies temporal constancy of every compact smooth spatial test average;
the path continuity of X makes each such average continuous, so it is
constant at every time, not just almost every time. No conditional
velocity stationarity is inferred or needed.

Conditioning on the initially retained bit preserves the actual stable
characteristics. Each conditional phase distribution at one interior
base time has positive mass in some finite compact box. The already
audited UTM1 applies on a positive interval from that base. Because
the corresponding tagged SPATIAL marginal is constant throughout the
interval, its time-erased lower bound becomes local domination of
Lebesgue measure by that fixed marginal. Both tags therefore dominate
Lebesgue measure locally, which is incompatible with a deterministic
binary spatial decoder at almost every common physical time.

The proof uses only the lower minorization, not an upper density theorem,
PSH, or PTC. It works with beta=kappa=0 as claimed. Its remaining premise
is actual spatial stationarity, which has not been obtained from the
ancient sharp family while retaining readability. A nonlinear quantile
normalization would require a new chain rule and transformed-process
argument. Neither is implicit in this source. No correction was needed.
