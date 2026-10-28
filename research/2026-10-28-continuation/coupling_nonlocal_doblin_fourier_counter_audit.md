# Independent actual-channel audit of nonlocal Doblin--Fourier contraction

Date: 2026-10-28. Reviewer: /root/counter_new.
Verdict: NO_GAP_FOUND in NDF's stated position-independent Markov class.
The complete source coupling_nonlocal_doblin_fourier.md was inspected,
at Git blob 0f184cb691962419934f90accfa723bed27e1a36.
This audit concerns the original NDF1--7 text, including
L0=1+pi, theta_*, and its explicit finite-channel construction.

## 1. Conditional estimates and the common receiver measure

The stopping-time velocity estimate follows from the actual compensator:
large-jump counts are O(Lambda h a^(-sigma)), and the small compensated
martingale has bracket O(Lambda h a^(2-sigma)). Symmetric annular drift
vanishes, including for sigma<=1. No global first moment is inserted.

For NDF3, every receiver increment from B_(2r)(z) to B_(r/4)(z) has
size at most 9r/4, so the constant receiver density is a genuine finite
subchannel. The pre-first-reset event has probability at least one half
by an ORIGINAL-law union bound. First-selected-jump compensation, then
the common strong Markov continuation from u, gives the displayed common
measure. Killing on the common velocity ball is retained throughout.
Neither a driftless channel-removed law nor a receiver endpoint density
is assumed. This is exactly where position independence is indispensable.

## 2. Controlled tubes and exact terminal-measure cancellation

The tube construction's margins reconstruct: before a reset the path is
within 3eta/8 of the block's starting center; receivers lie within eta/4
of that center; after the reset the path stays within 3eta/8 of the
moving center and ends within eta/4 of the final center. The first-half
reset time integral, pre-event probability one half, and post-event
probability one half give Qh/8. Conditional iteration over finitely many
blocks therefore gives a strictly positive uniform tube mass.

The second prescribed center has two ramps of area one half and a
plateau of length pi-1, so its integrated directional displacement
differs from the first by exactly pi. The two retained portions have
equal mass and sum below the original law. Position independence gives
the same terminal-velocity minorant after their short killed continuation.
Trimming by dTheta/dnu_i preserves domination and gives equal terminal
velocity marginals even if these measures are singular.

Each retained Fourier measure differs from its central phase times
Theta by at most epsilon Theta(total) in total variation. The two
central measures cancel; the positive remainder has mass
1-2Theta(total). This proves the strict TV contraction with the stated
delta. Every submeasure remains a submeasure of the actual process.

## 3. Scaling, composition and inversion

Kinetic scaling uses velocity r, time r^sigma and displacement
r^(1+sigma). A ballistic shift only inserts a unit complex factor.
The block length is therefore L|xi|^(-sigma/(1+sigma)). The common
Markov continuation gives the complex kernel composition identity, and
its TV norm is submultiplicative. Iterating full blocks and paying one
remainder gives the exponential bound uniformly in starting velocity.

To normalize lambda, divide velocity and displacement by lambda^(1/sigma)
without changing time. The transformed kernel has lower bound one and
upper bound Lambda/lambda. The transformed frequency is
lambda^(1/sigma)xi, producing lambda^(1/(1+sigma)) in the exponent.
Fourier integration gives the stated C-infinity spatial density and
derivative scaling in all dimensions. Mixtures of starting positions
insert unit Fourier factors and preserve the uniform estimate.

The finite-interlacing approximation belongs to the asserted consistent
strong Markov class. No uniqueness or Markov selection for a general
weak limit is needed merely to pass the uniform spatial Fourier bound
to its one-time marginals. The original classical-PDE/failure-family
interface is correctly left as a separate obligation.

## 4. A useful measure-valued interpretation

For fixed s,t,v, xi->Q^xi(v,.) is continuous in TV, since

    ||Q^xi-Q^eta||_TV
      <= E|exp(-i xi.Xincrement)-exp(-i eta.Xincrement)| ->0.

Together with NDF's integrable exponential bound, this licenses Bochner
Fourier inversion in the Banach space of finite terminal-velocity
measures. The joint law consequently has a spatial C-infinity density
valued in those measures, with the same derivative TV bounds. Positivity
follows by testing against nonnegative continuous terminal-velocity
functions and uniqueness of Fourier transforms. This interpretation
still supplies no Lebesgue density in terminal velocity and imposes no
phase-AC premise.

The proof does not extend to general x-dependent kernels: both the
common continuation after equal velocity receivers and the complex
composition on velocity alone would then be unavailable.
