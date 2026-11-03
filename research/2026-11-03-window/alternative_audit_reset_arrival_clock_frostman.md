# Independent audit: conditional reset-arrival clock regularity

Date: 2026-11-03. Auditor: `/root/alternative_mechanism`.
Verdict: **NO_GAP_FOUND** in RAF's stated actual-law scope.

Read in full:
`communication_reset_arrival_clock_frostman.md`, blob
`c83be7ea2a293b1db5e9fe4c6289d1276388df97`, against the complete RTC
coarea/no-source construction and the inherited exact conditional PTC
projection estimate. This is an audit of the clock statement, not
a new independent proof of PTC.

On the stopped precone path the spatial coordinate is strictly
increasing and bi-Lipschitz in time, with derivative in [a/2,2b].
The inverse change of variables therefore gives the displayed
weighted hitting-time kernel, including exp(-lambda0 tau_y) and
the reciprocal velocity. For each path the exceptional coarea
positions have zero Lebesgue measure; Fubini gives the required
almost-everywhere disintegration convention. Countably many velocity
jump images do not contribute to that coarea measure. This does
not discard the true physical reset POSTmark, which already factors
as g_0(z)dz through source compensation.

For y in the RTC minorant interval, its distance from every permitted
initial position is at least a h/4. The upper speed 2b gives the
deterministic lower arrival-time buffer a h/(8b). If an interval
[t,t+delta] of length less than half that buffer meets the possible
arrival times, its left endpoint is at least half the buffer.
On a retained hit within this interval, the path remains in the
cone until that hit and hence X_(s+t) belongs to [y-2b delta,y].

Only this last event is passed to the no-source prefix likelihood.
It is measurable at the deterministic left endpoint t. The
likelihood is at most exp(lambda0 t) relative to the ORIGINAL
conditional law, so the original spatial PTC estimate applies with
elapsed time comparable to h. There is no application of an even-row
PTC theorem to the non-even residual/no-source dynamics. This gives
the unnormalized hitting-time estimate with radius 2b delta and
natural spatial noise scale h^(1+1/sigma).

The coarea weight is bounded above by 2lambda0/a, and RTC bounds its
normalizing density below by lambda0 exp(-lambda0 h)/(4b). Division
therefore gives the stated structural conditional Frostman estimate.
For intervals at least half the arrival buffer, mass at most one
supplies the missing regime because h<=1. Intervals disjoint from
the possible arrivals have zero mass. The countable rational-interval
construction, followed by monotone approximation, yields a single
full-measure set of y on which all interval estimates hold.

The rectangular bound follows by integrating this kernel against
the upper bound for the position density and the independent true
POSTtarget g_0. Mixtures over RTC's common initial-position box keep
both the lower arrival buffer and the density constants, so the
mixture statement is valid without choosing position-dependent
exceptional versions for different histories.

RAF consequently supplies non-atomic conditional clock laws and a
uniform Frostman modulus for almost every observed source position.
It supplies neither a time density nor a common part of two clock
laws. Its compatibility with RCT's O(h) normalized joint-overlap
upper bound is correctly stated. No fixed-scale synchronization or
original-profile favorable current sign has been inferred.
