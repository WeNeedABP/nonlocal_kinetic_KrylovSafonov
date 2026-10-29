# Independent audit of continuous actual-law focal packets

Date: 2026-10-29. Reviewer: `/root`.
Status: **NO_GAP_FOUND in CPG's unrestricted actual-law Fourier estimate.**
No density or classical Holder conclusion is inferred.

Frozen source read fully:
`trace_continuous_packet_spacetime_fourier_gain.md`,
`5933342a3db130864381b9b01d020f9b7f76faea`.
The exact PTC projection source
`../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
`b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`, was read in full;
the source's original-law rather than relative-process constants govern.

## 1. The arbitrary-weight packet bound

Conditioning C exp(iA) on U is an L2 contraction, with no independence
premise. The kernel of the real-frequency interval transform has
absolute value at most min(L,2/|u-u'|), independently of the interval
center. PTC's uniform ball concentration at radius 1/L controls the
diagonal region by C L^(1-beta). The dyadic annular contributions
sum geometrically because beta<1. In the repaired frozen source,
the last annulus crossing radius one is included with the far
region, at distance at least 1/2. Its total contribution is bounded
by four. The same estimates apply in either kernel variable.
Schur's inequality proves the asserted operator norm exactly.

This works for unbounded square-integrable C as stated. For C=J k_s(w),
the coefficient is bounded by Lambda and all its correlations with
history, velocity and position are retained. No Fourier representation
of k, Markov assumption, initial density or velocity moment is used.

## 2. Full mark integration and exact observation time

On a packet within [-M,M], the multiplier is bounded by
C min(M^2|w|^2,1). Its stable radial integral is C M^sigma in every
dimension, so Minkowski pays the complete small/large mark range.
There is no summation over coefficient frequency packets.

The test exp(i[N e.x+N(T-s)e.v]) has exact kinetic transport
cancellation before expectation. Its compensated stable drift is
bounded by C |N(T-s)|^sigma. Localization followed by bounded
convergence therefore gives the free-characteristic identity without
requiring E|V_s|. Increment evenness cancels the odd first-order part;
source-receiver symmetry is not used. Initially measurable J stays
in the original filtration.

The terminal target T is retained throughout. At the common starting
time s0=t0-tau, its velocity-frequency interval has length L. At each
later s the mask T>=s restricts it to an interval of length at most L
inside [0,2L]; enlargement to length L is harmless. The factor
N^(-1/2) in the L2 bound follows from dT=deta/N. Integration over
a physical time range of length 2tau pays the drift because
tau L^sigma=1. Thus the local squared endpoint norm is
C N^(-1)L^(1-beta)=C tau L^(-beta).

Fubini is legitimate on the bounded two-time region because the
generator bound there is finite. No replacement of a moving
frequency slice by a fixed one occurs.

## 3. Buffered global estimate and precise scope

For large N the preceding tau buffer lies in [a/2,T]. There are
at most (b-a)/tau+1 target intervals. A shorter final interval can
use the same proof with its frequency interval enlarged, so it need
not evaluate the physical law beyond its original horizon.
For bounded N, |E[J exp(iN e.X_t)]|<=1 pays the conclusion.

Consequently the nonnegative time-integrated squared characteristic
decays as N^(-beta/(1+sigma)), uniformly over all original actual
laws and initial probabilities. Constants use the PTC exponent of
the ORIGINAL stable bounds. The comparison with GFD is stated
correctly: for a common admissible exponent the denominator
improves, but differently chosen nonoptimal exponents are not
ordered without justification.

Since beta/(1+sigma)<1, this bound alone is not integrable over
spatial frequency even in dimension one. It does not prove spatial
occupation density, crossing-time absolute continuity, positive-age
coefficient-current smallness, or the unrestricted classical estimate.
The subsequent future-weight extension, if established, requires its
own martingale product/mark-energy argument and is not covered by
this audit.
