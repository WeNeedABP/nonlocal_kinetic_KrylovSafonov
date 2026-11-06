# Audit of the actual-time cost of the smooth periodic coding family

Date: 2026-10-26. Auditor: /root/clock_hessian.
Audited ATC: actual_time_cost_of_periodic_coding_20261026b.md,
cc0a1f3164caed02c63269cd11d33bc0167f63cc.
Verdict: NO_GAP_FOUND in its smooth frozen preservation, transported
classical observable, pointwise energy, source and stopped-duration scopes.

The finest hidden sign has frequency M_H=L^(N+1). Mollification at
width theta/M_H leaves exact high/low plateaus. Its correlation with the
original sign is at least 1-8theta, so the positive frozen coding
coefficient stays positive. Low-color smoothing affects measure O(1/L).
For fixed copy covariance, heat smoothing makes this error tend to zero;
boundedness permits copied-clock averaging. Thus the smooth colors do
retain the previously proved frozen mechanism.

The pointwise energy proof works even at an arbitrary basepoint or a
coarse boundary. Choose the direction with at least half a low-color
cell remaining. For L>=64 there are at least 16/M_H units of available
length. Between distances 1/M_H and 5/M_H lie several complete fine
periods, with high and low intervals of length at least 1/(8M_H) untouched
by convolution. Their values differ by 2epsilon; at least one differs
from the base color by epsilon. This yields the claimed lower bound at
EVERY basepoint. The derivative bound and boundedness give the matching
upper bound after splitting the stable energy at 1/M_H.

For F(r,y,v)=g(y-rv), the free transport derivative is zero and the
original velocity energy rescales exactly through u=rw. Ellipticity
gives Gamma_K(F) comparable to (r M_H)^sigma pointwise, without any
occupation-density premise. Integrating to an arbitrary stopping time
gives the stated comparison with M_H^sigma E[tau^(1+sigma)] and Jensen
gives the mean-duration bound. This uses the original full kernel energy.

Evenness makes the principal value source well defined by the centered
second difference. At a global maximum plateau every jump difference
has the same nonpositive sign, while a nearby low plateau supplies a
strict loss. A positive-measure tube of maximum-plateau phase points and
times near T proves the ESSENTIAL source lower bound. This remains valid
for measurable kernels and on an interior spatial/velocity region.

Finally FHP bounds each normalized selected current band by a constant
per alive unit of physical time, for any prior. Homogeneity handles the
alive subprobability law. Summing N bands and inserting the duration
bound yields exactly ATC5, with exponentially decaying coefficient in N.
It is a family-specific obstruction to turning the frozen construction
into a bounded-energy/source physical example. It does not address
arbitrary homogeneous solutions or all-current-size physical budgets.
