# Full-baseline feedback coupling: exact model and finite-duration diagnostics

Date: 2026-10-25. Author: `/root/uniform_switching`.

**Auxiliary coupling identity plus numerical diagnostics. No target theorem,
counterexample, or zero-cap process is asserted.** This probe separates the
feedback cap from a fixed residual cutoff. The common stable noise is retained
at every scale; it is not truncated at the residual cutoff. This corrects the
scope limitation of the earlier `feedback_renewal_numerics_20261025.md` probe.

## FB1. The actual paired marginals and closed difference process

Work in dimension one, with `0<sigma<2`, and write
`nu(w)=|w|^(-1-sigma)`. The first velocity marginal has Levy measure
`lambda nu(w)dw`. The second has Levy measure

    [lambda+B 1_{|w|>=delta}] nu(w)dw,    B>=0, delta>0.

These are two constant even kernels between lambda and lambda+B. They are a
diagnostic pair for a uniform coupling mechanism, not two initial conditions
of one single kernel and hence not a direct test of the target estimate.
Take differences `X=X_2-X_1`, `V=V_2-V_1`, put

    p=1/(1+sigma),  q=V+b sign(X)|X|^p,  b>0,

and fix a separate feedback cap `eta>0`. When `|q|>=eta`, replace part of the
common baseline by the two joint jump channels

    (w,w+q), density (lambda/2) min(nu(w),nu(w+q)),
    (w,w-q), density (lambda/2) min(nu(w),nu(w-q)).

The remaining joint jumps are synchronous `(w,w)` with density

    lambda nu(w) -(lambda/2)min(nu(w),nu(w+q))
                 -(lambda/2)min(nu(w),nu(w-q)) >=0.

Both marginal baseline densities are exactly `lambda nu`: the first is
immediate; in the second, change variables `z=w+q` and `z=w-q` in the
respective off-diagonal channels, which gives exactly the two densities
subtracted from the synchronous channel. The whole paired measure is even
under `(w_1,w_2)->(-w_1,-w_2)`, so there is no hidden compensation drift for
sigma>=1. Add independent residual jumps `(0,w)` with density
`B 1_{|w|>=delta}nu(w)`. When `|q|<eta`, keep the entire common baseline
synchronous.

Splitting the overlap integral at `-q/2` gives

    int min(nu(w),nu(w+q))dw = 2^(1+sigma)|q|^(-sigma)/sigma.

Therefore the exact difference process has deterministic motion `Xdot=V`
and the following finite-rate jumps:

    V -> V-q and V -> V+q, each at
    kappa |q|^(-sigma)1_{|q|>=eta},  kappa=lambda 2^sigma/sigma;

    V -> V+w, at density B 1_{|w|>=delta}|w|^(-1-sigma)dw.

The total rate is bounded by `2 kappa eta^(-sigma)+2B delta^(-sigma)/sigma`.
Ordinary interlacing thus constructs this process globally on each bounded
time interval. Its joint lift can be obtained by predictable thinning of the
full common stable Poisson noise and finitely many modifications per bounded
time interval. No existence claim at eta=0 is used. In particular, simply
omitting the common jumps from the difference simulation does not omit their
effect on either marginal: these increments cancel exactly in X,V.

## FB2. Event algorithm, stopping, and reproducibility

The script is `full_baseline_feedback_probe.py`. Between events, q is monotone
with derivative sign equal to sign(V). The exact inverse of its flight is

    X(q_target)=sign(q_target-V)|(q_target-V)/b|^(1+sigma).

The code partitions a flight into multiplicative q-bands. On an outward band
from q to 2q the reset-plus-doubling rate is at most `2kappa|q|^(-sigma)`;
on an inward band it is bounded using its lower endpoint
`max(eta,|q|/2)`. Inside the cap it is zero. This gives ordinary rejection
thinning against an exact exponential proposal, competing with the residual
exponential clock, the exact band-crossing time, and the time horizon.
Residual magnitudes are `delta U^(-1/sigma)` with independent uniform signs.
No Euler time step and no small-noise approximation are used.

Floating point arithmetic remains an approximation. The code treats a relative
`1e-11` strip at an outward cap boundary as outside for proposal generation,
but the true acceptance rate still enforces `|q|>=eta`. This prevents a
roundoff-induced repeated boundary crossing observed in the first slow-infall
run. Flights are bounded below numerically by `1e-15`; an acceptance bound and
an iteration guard reject overt failures. The `_v2` files below use the repaired
boundary handling. The old incomplete pure-slow file is superseded. Numerical
results are not interval-arithmetic certificates or limit proofs.

The radius is `r=|V|+|X|^p`. Continuous-flight entries into each receiving ball
are located exactly, and jump entries/overshoots are included. Capture means
entry before exit from radius4 and before the stated horizon. The default
infall initial state has radius1:

    X_0=(1+b)^(-1-sigma), V_0=-b/(1+b), q_0=0.

The horizon is twice its straight-flight crossing time,
`T=2(1+b)^(-sigma)/b`, unless specified otherwise. The stopped runs stop at the
smallest receiving ball, exit4, or T, and retain the true jump overshoot cost.
The implementation can simulate one event beyond a continuous-flight stop;
the saved first capture/exit and stopped cost are the exact preceding stop.
Thus event counts and minimum-radius diagnostics may include that extra work;
they must not be interpreted as counts or minima of the exactly stopped path.

Each JSON records arguments, seed, UTC endpoints, measured monotonic duration,
capture counts, moments, and event diagnostics. Bernoulli standard errors are
reported, but zero observed successes do not mean zero true probability.
Moments use ordinary sample standard errors, which are not rigorous tail bounds.

## FB3. Fixed residual cutoff followed by decreasing feedback cap

Here lambda=B=1 and delta=.04 are held fixed. Each row has 30,000 paths.
The last columns are capture probabilities at the two smallest listed radii.

| sigma | b | T | eta | E r_T^.05 | capture .025 | capture .0125 |
|---|---|---|---|---|---|---|
|1.5|4|.04472136|.002|.998162|.000367|.000100|
|1.5|4|.04472136|.0004|.998107|.000567|.000067|
|1.5|4|.04472136|.00008|.997973|.000233|0/30000|
|.5|4|.22360680|.002|1.079697|.008333|.003733|
|.5|4|.22360680|.0004|1.081766|.009600|.003700|
|.5|4|.22360680|.00008|1.083092|.009233|.003867|

Files: `full_baseline_feedback_sigma15_nested_v2.json` and
`full_baseline_feedback_sigma05_nested_v2.json`. Standard errors of the
sigma1.5 moment are approximately .00017; those for sigma.5 are .0008.
Thus the fast sigma1.5 infall state has a small local moment improvement, but
the receiving-ball probabilities fall sharply as their radius decreases and
do not improve visibly when eta is reduced. The sigma.5 terminal moment expands.
These observations concern this policy and these initial states only.

The position-dominant initial state `(X,V)=(1,0)`, b4, sigma1.5, T=.05,
delta.04 was tested separately with 20,000 paths at each of eta.0004,.00008.
Its moments E r_T^.05 were 1.016776 and 1.016867; no path hit radius.1.
File: `full_baseline_feedback_sigma15_generic.json`. Consequently the favorable
fast-infall row cannot be applied to every angular initial configuration.

## FB4. A pure-baseline control and the residual effect

For sigma1.5, slow infall b=.25, T=5.724334, the **pure** common-baseline
control B=0 behaves very differently from B=1. The following rows each have
20,000 paths and stop at radius.0125, exit4, or T.

| B | eta | capture .1 | capture .0125 | E stopped-radius^.05 |
|---|---|---|---|---|
|0|.002|.86645|.83255|.837129|
|0|.0004|.86275|.82425|.839028|
|0|.00008|.85335|.81425|.841702|
|1|.002|.00495|.00010|1.083937|
|1|.0004|.00475|.00020|1.084045|
|1|.00008|.00460|.00030|1.083678|

Files: `full_baseline_feedback_sigma15_pure_slow_stopped_v2.json` and
`full_baseline_feedback_sigma15_slow_stopped_v2.json`. The pure-control moment
standard errors are about .0006, and the residual-case errors about .00016.
The latter cases exit radius4 with probability about .999. The residual rate
is `2*.04^(-1.5)/1.5=166.666...`, and is held fixed during the cap refinement.

A deeper pure control, with 5,000 paths each, retained capture probabilities
.8190 at eta.0004 and .8040 at eta.00008 for radius .0015625
(`full_baseline_feedback_sigma15_pure_deeper_stopped.json`). This is a useful
positive check that the implementation can register small full-state capture;
it supplies no proof of a nonzero limiting probability as both parameters
vanish, and no control of the unmatched residual.

Earlier additional diagnostics, retained as intermediate evidence, are in
`full_baseline_feedback_sigma15_residual_refinement.json` and
`full_baseline_feedback_sigma15_long.json`. They vary delta at fixed cap and
increase the horizon. The long horizon .5 at b4 makes E r_T^.05 about1.05,
so extending the short favorable horizon does not preserve its moment gain.
Those files precede the roundoff-strip repair and are not the primary table.

## FB5. What remains unproved

The exact algebra in FB1 supplies genuine marginals for every finite cap and
cutoff. The experiment does not supply a fixed-budget, uniform-probability
full-state capture over decreasing receiving radii and all residual cutoffs.
That is the hypothesis needed by `finite_cutoff_endpoint_transfer_20261025.md`.
The pure control does not remove the residual cost; conditioning on no residual
jump over T costs exp[-2B delta^(-sigma)T/sigma], which vanishes as delta goes
to zero. The short fast-infall moment gain lacks an entrance mechanism and a
restart estimate. No implication for all admissible measurable kernels follows.

The original boundary-stalled pure run is not used. The repaired pure run
completed its three configurations in approximately1.9,8.3,45.0 measured
seconds, and the deepest control in2.8 and12.3 seconds. These are actual local
execution durations; no background continuation beyond the recorded runs is
claimed.
