# Independent audit of the buffered-time pair trace bound

Date: 2026-11-01. Auditor: `/root/carrier_packing`.
Source: `direct_pair_crossing_time_frostman.md`, Git blob
`1e3b5282850cf65851d96ae2fa94847ead2c6984`, PTF1--PTF5 read in full.
Verdict: no gap found.

The transformed martingale has bounded bracket rate, not merely a
bounded expected terminal square. The upcrossing argument correctly
includes the last endpoint-censored unfinished holding interval before
applying martingale isometry. All resulting intervals are stopping-time
intervals and are disjoint, so the sum of their martingale-increment
squares has expectation at most C h. No future completion indicator is
placed inside that identity. Squared drift increments sum to at most
the square of its total variation, bounded by C h^2. This proves the
short-interval estimate C(h+h^2)/c^2 with no velocity moment assumption.

The first-crossing probability inclusion is also correct. Outside the
O(h) velocity-maximal exceptional event, a crossing with both velocities
bounded by B implies initial velocities bounded by 2B, and hence all
velocities in the interval are bounded by 3B. The initial relative
position must then lie within 6Bh of the crossed level. Independence
of the copies and the buffered one-copy projection estimate yield the
uniform O(h^beta) probability. This step needs the positive-time buffer;
an initial common-position fan would not satisfy it at time zero.

The pathwise count of repeated crossings uses the original sign of
relative velocity, preserved by the strictly increasing transform. Its
combination with the minimum of the global O(1/c) and local O(h/c^2)
upcrossing bounds gives the stated dyadic sums. In particular, at p=3
the h log(e/h) term is absorbed by h^beta because beta<1, so the final
exponent min(beta,p-2) is valid at that case as well.

Uniform level bounds pass through coarea and averaging over every
spatial tube. The weak-limit interval bounds follow from Portmanteau
on open intervals and enlargement of closed intervals. Their standard
covering and dyadic consequences are exactly absence of atoms,
annihilation of H^theta-null time sets, and finite q-energy for
q<theta. No stronger time absolute continuity follows from this.

A complementary range is now available from PCT4a: when sigma<1,
the pure-jump q-variation argument controls all crossings after the
first by O(h) for any p>1+sigma. Combining it with the same audited
first-crossing probability gives O(h^beta) for that range. This is a
direct corollary, not a change required to validate the source's
all-orders p>2 statement.

The source correctly leaves arbitrary-source occupation domination
unproved. A time Frostman bound does not control crossing weights on
general Borel subsets of time-phase space with small ordinary
occupation.

