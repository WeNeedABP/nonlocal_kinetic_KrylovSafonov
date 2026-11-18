# Independent audit of ordinary physical-time fibers and mixed energy

Date: 2026-11-18 UTC. Reviewer: `/root/communication`.
Source: OTF31 v1,
`notes/alternative_ordinary_time_fibers_and_mixed_energy.md`,
Git blob `d7e33fc1a00bcf907c78071eaec998b9e0753311`.

**Verdict: NO_GAP_FOUND in the stated actual-law auxiliary results.**
The result retains physical time as an unnormalized measure at almost
every exact scalar spatial level. Its time fibers can remain singular;
no joint Lebesgue density is inferred.

## 1. Inherited inputs and conditional reset accounting

OST was previously read completely in this run and its full-small-jump
refresh argument was independently reconstructed in the SOP and SCV
audits. I reread BCP30 Section 2, including its complete barrier proof
and exact forecast estimate (5), at this use point. A fixed warm gap
below each time in the declared strip gives OTF5 uniformly in the
initial phase and every predictable even row. The full SCV31 v3 source
and its interval-dependent tube estimate were independently audited
at blob `0ba8c16d1bab6d95ce97c156c8d8a0efb0d0d6bb`.
FCT31's earlier one-crossing bound is not needed as a black box for
the new ordinary-occupation proof.

The partition begins anew at the deterministic left endpoint of each
interval. Conditional orthogonality of the small-martingale increments
across disjoint stopped blocks bounds the expected number of exits;
the actual larger-mark compensator bounds the other resets. Truncation
after finitely many resets and monotone passage prove OTF6 without
assuming the clock finite in advance. All true velocity receivers are
retained when restarting.

On a block that meets the positive speed band, the full live position
path is strictly increasing. Its band-restricted coarea density is at
most `1/m`: only the velocity at the restricted receiving time enters
that bound. Each spatial level is visited at most once in the block.
Endpoint values do not contribute ordinary time measure. This proves
the pathwise density upper bound in OTF7.

If a band crossing occurs and the velocity oscillation relative to
the interval's initial velocity is at most one, the initial velocity
has absolute value at most `M+1`, and every intervening velocity has
absolute value at most `M+2`. The actual flight then places the initial
position in the displayed interval around the crossed level. Thus the
event inclusion OTF8 is valid without a bounded prehistory assumption.

The first event is known at the left endpoint, so its expected reset
count is paid conditionally by OTF6. For the future oscillation event,
the elementary bound `N 1_B<=1_B+R` pays its first block by the stable
maximal inequality and all additional blocks by the unconditional
expected reset count. This is the decisive accounting step: no
independence, second count moment, or Cauchy loss is needed.

## 2. One common spatial version and bounded weights

Average the pathwise coarea densities using nonnegative Fubini. Their
expectation is a version of the density of the interval-restricted
spatial marginal, and uniqueness of disintegration identifies it with
`nu_x(I)` for almost every `x`. Apply the estimate to a countable
rational-endpoint interval family, including the fixed strip endpoints,
and discard its common null set. Outer approximation by that family
then proves OTF4 for every interval on this one spatial full-measure
set. Finite mass of the kernels follows from the inherited uniform
band-density bound. In particular the absence of time atoms is also
simultaneous in the time center, for almost every spatial level.

A bounded signed or complex actual path weight produces a measure
whose total variation is dominated by the corresponding multiple of
the original positive occupation. Disintegration preserves this
domination on a common a.e. spatial version. All positive kernel
estimates therefore survive by absolute values. This uses no generator
for a weighted or future-conditioned path law.

## 3. Time energy, the summed Fourier norm, and convolution

At every admissible spatial level, OTF4 bounds the potential of the
time kernel uniformly for every exponent below `kappa_t`. Integrating
against the same kernel, and then over `x`, gives OTF11; large distances
are paid by the uniform kernel mass and finite total occupation.

For each temporal frequency, the conditional Fourier transform of
`nu_x` is an `L2_x` function, since its absolute value is at most the
uniformly bounded integrable kernel mass. The positive time Riesz
identity and Plancherel in `x` then give OTF12. Equivalently, the
positive regularization argument in the source justifies the same
identity distributionally. The norm is genuinely integrated over all
spatial frequencies, not an estimate separately for each frequency.
For signed or complex measures, absolute kernel domination makes the
Riesz bilinear form finite and the same Fourier identity applies.

The time-mollifier autocorrelation has size `C/epsilon` and support in
a time difference of size `C epsilon`. OTF4 bounds its double integral
by `C epsilon^(kappa_t-1)` times the total occupation mass. This proves
OTF13 with no spatial convolution and with the stated warm-strip
zero extension.

## 4. Joint time--velocity fibers, not only marginal energies

For each fixed interval, applying SCV's rational-center selection to
the unnormalized restricted kernel gives OTF14. Its total-mass bound
is `h`, and its tube bound is
`C r^kappa_v h^(1-kappa_v/sigma)`; taking their minimum is legitimate.

A deterministic cover by `O(H/h)` intervals of length at most `3h`
covers every pair of times at distance at most `h`. Within one interval,
integrate the receiving velocity ball first. Its supremum is multiplied
by the same spatial level's interval mass `nu_x(I)`, bounded uniformly
by `C h^kappa_t`. OTF14, followed by summation of the cover, gives

`P(h,r)<=C h^kappa_t min(1,(r/h^(1/sigma))^kappa_v)`.

This is a bound on the joint pair rectangle. Splitting the velocity
layer-cake integral at `r=h^(1/sigma)` yields
`C h^(kappa_t-b/sigma)` for `b<kappa_v`. Its remaining time integral
converges precisely under the sufficient strict condition
`a+b/sigma<kappa_t`. The far-distance pieces are paid by the separate
time energy, SCV's velocity energy multiplied by the bounded spatial
mass, and total mass. This reconstructs OTF17 rather than inferring it
from two unrelated marginal bounds.

The product of the positive time and velocity Riesz kernels gives the
product Fourier weights in OTF18. Both exponents are strictly below
their ambient dimensions; scalar `kappa_v<1` ensures this directly.
Spatial Plancherel is justified as above, now for the joint conditional
time--velocity transform. Absolute domination also pays bounded
complex source coefficients for each specified mark channel. Nothing
in this argument supplies a count-independent sum of different mark
weights, and the source correctly leaves that additional operator
step open.

## 5. Projections and limitations

Scalar projection and a fixed Galilean shift preserve the predictable
even stable bounds. The same warm concentration and monotone-block
proof apply on a nonzero projected-speed band. Retaining vector
velocity uses SCV's vector-ball estimate and replaces the velocity
Riesz Fourier factor by `|eta|^(b-d)`, without changing the single
retained spatial coordinate. Negative speed bands are obtained by
reflection.

The exact source scope remains ordinary occupation with a positive
warm time and one fixed nonzero speed band. The unnormalized physical-
time kernels may be singular continuous. TCS31 concerns a particular
first-crossing trace, which need not equal the a.e. spatial version
here, and does not contradict these bounds. No native color overlap,
joint spacetime density, signed coefficient-current estimate, or
unrestricted Hölder theorem is contained in this audit verdict.
