# Independent audit of autonomous critical packets

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `direct_hps_autonomous_critical_ladder.md`, exact blob
`ddb340fd45ba2ddc389c3b5d2499fda9a780e2e7`.
Verdict: PASS for both the qualitative autonomous Rajchman result
and the compatible all-orders critical exponent-loss example.

For ACL1, cadlag V is bounded on each finite path interval, so
X is pathwise Lipschitz. The velocity Frostman estimate excludes
V_t=0 at each deterministic positive time, hence excludes zero
velocity for almost every path time by Fubini. The one-dimensional
area formula therefore makes each path's integrated spatial
occupation absolutely continuous. This is a measure statement,
not a separate exceptional event selected for each null set.
Its expectation has an L1 density. Autonomy makes the positive
majorant's frequency-survival probability nonincreasing in the
horizon, so T F(T,xi,0)<=integral_0^T F(s,xi,0)ds. The latter
is the Fourier transform of that L1 density and tends to zero.
This proves qualitative decay, not fixed-time absolute continuity
or a coefficient-uniform rate.

For ACL2--4, the narrow shells at powers of two and at three
times powers of two are disjoint. All three critical calibrations
hold with constants independent of the selected outer scale.
The finite-band construction has a summable velocity-C2 tail.
Every negative-cosine Fourier word is nonnegative.

At outer spatial frequency R=M^(1+sigma), the waiting window
of width 2delta_0/R lands exactly at (0,S_E+delta) after the
outer write (-R,-M). Its baseline attenuation is bounded and
its integrated accepted rate is at least c q/M. Removing the
selected binary inner scales in decreasing order always leaves
incoming velocity frequency between A_j-delta_0 and
2A_j+delta_0. The corresponding shell integral has a strictly
positive uniform lower bound after scaling. Each waiting window
of length A_j^(-sigma) therefore contributes at least c q.
The sum of their durations is uniformly small, independent of
the subset size. The final frequency is bounded, so its remaining
free reward is uniformly positive for T in [1,2].

Thus the constant in c_0 q M^(-1)(c_1 q)^|E| is independent
of the subset length. The binary first-window centers are distinct,
and the underlying marked histories belong to one actual fixed
coefficient. Summing these positive terms is legitimate and gives
the factor (1+c_1 q)^J. Choosing c_1 smaller if necessary leaves
a strictly positive exponent delta<1/(1+sigma).

For |xi-R|<=z_0, the same outer window with denominator xi
lands at Xi=xi-R. The extra transport accumulated over the
whole horizon is bounded by 2z_0; it does not grow with the
number of selected inner levels. Consequently all the previous
lower constants remain uniform. The disjoint fixed-width spatial
frequency intervals then force divergence of the occupation
Fourier H^b integral for b>=delta, including the endpoint.

This is not an L2 counterexample, since delta>0. It is also not
a counterexample to every contrast-dependent positive occupation
exponent. The proper conclusions are the loss of arbitrary spatial
Fourier powers in the autonomous critical class and the actual
compatibility of the repeated words causing that loss.
