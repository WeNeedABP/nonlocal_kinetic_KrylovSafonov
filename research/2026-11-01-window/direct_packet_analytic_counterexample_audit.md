# Independent audit of the analytic summation counterexample

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `direct_packet_analytic_counterexample.md`, PAC1--PAC5 and PAC7.
Outcome: **NO GAP FOUND in the elementary planar construction.** The
optional one-dimensional primary-source application is outside this audit;
the planar example already refutes the stated abstract implication.

The uniform circle measure is singular and its stationary-phase split
does give the global |xi|^(-1/2) Fourier bound. Multiplying by a Gaussian
cutoff then gives uniform Fourier error O(epsilon^(1/2)) and exponential
Sobolev growth along geometric epsilon_n, exactly as used in PAC3--PAC5.
The compact support of the circle makes every Gaussian convolution a
strictly positive Schwartz probability density.

The telescoping series converges in uniform Fourier norm beyond w=1,
but for 0<=w<1 its Abel representation is a convex mixture of the smooth
probabilities. At w=1 it is exactly the singular limit. The sine-square
composition stays in [0,1] for every real parameter while mapping the
prescribed complex disk into |w|<=exp(pi R). Taking A twice that number
and the stated delta gives the uniform bound two. Hence the complex
radius can indeed be arbitrarily large and the coefficient Fourier
norms can obey any prescribed geometric q^r bound.

At the smooth basepoint, sine square has a zero of order two, so every
Taylor coefficient is a finite linear combination of the Schwartz
differences. The separate H^beta convergence disk near w=0 is positive
for every fixed beta; composition and Cauchy's estimate therefore give
exponential coefficient Sobolev bounds. This does not move that strong
norm's radius past the singular parameter.

The observed-space operator-power caveat is essential and correct:
a_1=0 but a_2!=0 excludes a_r=(-T)^r a_0 for a single linear T on that
space. Thus PAC rules out the proposed abstract analyticity/positivity
shortcut, but neither supplies a kinetic counterexample nor removes the
possibility that the actual Duhamel operator algebra closes the series.
