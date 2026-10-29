# Independent audit of the bounded spatial Fourier-copy occupation theorem

Date: 2026-10-29. Reviewer: `/root`.
Status: **NO_GAP_FOUND in the stated d=1, finite Fourier-variation,
bounded spatial digit-cost actual-law scope.** This is not an audit
claim for the unrestricted target or for a yet-unproved classical
closure.

## BCA1. Exact version and the repaired Fourier sign

The entire BCS source was read and its proof reconstructed:

- `trace_bounded_copy_spectrum_uniform_occupation.md`,
  Git blob `9787c61555d466c8384379df896b0bb8ee569412`.
- Its SSL, CFU and GFD dependencies have the exact hashes listed in BCS.
  The SSL digit count, flight estimate and real-frequency integration
  were independently reconstructed in the prior root integration audit.
  GFD's positive structural exponent is an imported established input,
  not reproved in this audit.

An earlier draft used the negative frequency shift from the symmetric
cosine notation. For the general complex representation
`k=a0+integral exp(i(nx+mv)) Gamma` and the positive characteristic
convention, the exact shifted characteristic is
`f(s,xi+n,eta_s+m)`. The frozen version above has this correction
and states the same convention for its accepted jumps. Reflection
preserves the permitted support and every absolute estimate, so no
other conclusion changed.

## BCA2. The measurable actual law is supplied

The symmetric truncation in both marks and Fourier frequencies
preserves the variation budget and conjugate-reflection symmetry.
On the finite mark band, the deterministic baseline a0-epsilon
and the residual epsilon plus the real Fourier transform are
nonnegative; the residual is at most 2epsilon. Off that band the
baseline is a0. Thus ordinary finite-proposal interlacing constructs
a conservative actual law. Borel acceptance is sufficient: no
Lipschitz estimate for the acceptance map is needed in this
finite-activity construction.

For a compact smooth test, its centered difference is uniformly
bounded by C(1 wedge |w|^2). The coefficient error is bounded by
the omitted variation mass, so dominated convergence against
dt (1 wedge |w|^2)nu(dw) gives BCS3.1, uniformly over the phase base.
For each fixed t, the limiting generator applied to this test is
continuous in phase: each finite Fourier measure has a continuous
Fourier transform and the same mark domination applies. No
continuity in physical time is required.

The conditional beta-increment estimate in BCS3 follows by splitting
marks at h^(1/sigma). Small marks have maximal quadratic expectation
at most C h h^((2-sigma)/sigma); raising to beta/2 gives
C h^(beta/sigma). The beta sum of larger marks is at most
C h h^((beta-sigma)/sigma), with the same order. Evenness cancels
the truncation drift. These bounds give compact containment and
Aldous tightness for V, and continuity/tightness for X=integral V.
An arbitrary initial probability is handled by first discarding
a small initial tail; no positive moment of that probability
is used.

At a Skorokhod subsequence, phase convergence holds at almost every
time on almost every path. The limiting generator is continuous
in phase at each fixed time, bounded in phase/time, and the
uniform-in-base generator error tends to zero in time L1.
These facts pass the smooth-test martingale identity. The uniform
small-mark quadratic bound C delta^(2-sigma) rules out an added
continuous martingale covariance. The usual countable test
identification retains the full stated compensator and X'=V.

The free plane-wave identity is valid without a velocity mean:
localize the combined backward free test first, whose transport
terms cancel exactly. Its remaining collision term has a bounded
integrable envelope. Remove the stopping localization by bounded
convergence. The characteristic operator norm is epsilon/a0<1,
on the full real frequency space and the whole finite horizon.
It gives marginal uniqueness for every starting time/state.
Deterministic-past disintegration and iteration give path
uniqueness. Compactness with convergent initial states gives the
claimed weak continuity of transition laws; no general Borel
kinetic uniqueness theorem has been substituted.

## BCA3. Absolute words and dilation normalization

At a finite frequency state the total accepted intensity is at
most epsilon c_sigma |eta|^sigma and the total hazard is
a0 c_sigma |eta|^sigma. Thus the probability of r successive
accepted events is at most q^r. Infinite acceptance before the
initial time has probability zero even when the allowed new
velocity frequencies are unbounded. Complex unit phases and
Neumann signs have modulus one and require no positivity of the
Fourier coefficients.

Writing kappa=kappa0 B^a with 1<=kappa0<B is legitimate for every
kappa>0. Splitting each balanced expansion into nonnegative and
negative shifted exponents leaves a high integer part of digit
cost at most D and a residual of absolute value at most D.
After r shifts every prefix therefore lies within distance Dr
of kappa0 times an integer of cost at most Dr. This is an
enlargement of the reachable set, so it gives the required LOWER
bound on every intermediate spatial frequency, including repeated
moves and cancellations.

For a flight of length Delta, minimization over its starting eta
gives
`integral |eta+u xi|^sigma du >= c_sigma |xi|^sigma Delta^(1+sigma)`
also when sigma<1. Summing r+1 flights gives the denominator
(r+1)^sigma. Reserving (1-q)/2 of free damping leaves enough
hazard for all original accepted intensities, with geometric
ratio qbar=2q/(1+q)<1. This proves the word estimate BCS4.3
without any assumption on radial separation.

## BCA4. The envelope and uniform tails

The nearest-lattice-point exponential is bounded above by the
sum over all candidates. A candidate h enters only when
r>=ceil(ell_B(h)/D). Splitting qbar^r in half supplies exactly
`r_D^ell_B(h)`, where r_D=qbar^(1/(2D)).
For the remaining sum, r>=u/(2D) has an exponential geometric
tail in u. Below that threshold u-Dr>=u/2, so the prior SSL
stretched-exponential estimate applies. BCS5.1 and its full
real-frequency envelope follow.

The geometric mean of GFD's nonnegative time-integrated square
bound and the pointwise squared envelope is an upper bound for
the same time-integrated square. Integrating each translated
stretched exponential costs at most
C(1+|h|)^(-gamma/2), uniformly for 1<=kappa0<B.
The exact balanced-digit count at largest position j is
`(S_B(r_D)-1) S_B(r_D)^j`, while nonzero integers at that
position have absolute value at least B^j/2. Consequently the
stated strict inequality
`B^(gamma/2)>S_B(r_D)`
pays the complete series. BCS's stronger explicit choice using
`(1+r_D)/(1-r_D)` suffices.

Uniform frequency tails need an additional step beyond a uniform
norm. BCS supplies it correctly: first cut the summable lattice
series at |h|<=H; these finitely many centers all stay in
[-BH,BH], uniformly over kappa0. Their tails vanish uniformly
as the frequency cutoff grows. The remaining terms are bounded
by the tail of one summable series independently of kappa.
Plancherel and the time-space measure identity yield the
literal Euclidean spatial occupation density.

## BCA5. Scope for subsequent use

The constants are independent of the initial phase probability,
kappa, arbitrary velocity frequencies, and the measurable
time/mark Fourier data. They still depend on the fixed variation
budget, degree D and sufficiently large fixed odd B. A pointwise
bound on a trigonometric gate is not a variation bound.

Galilean translation changes Fourier phases and velocity
frequencies; kinetic dilation changes kappa and the mark
argument. Both preserve this class and its normalized constants.
A small-mark replacement by a0 simply sets Gamma to zero there
and also preserves it.

The classical implication must separately retain this original
coefficient in its finite-cutoff realization. A generic Pucci
selector or multiplication by an arbitrary spatial cutoff need
not retain the Fourier class. No such replacement is paid by
this audit. Nor is a uniform density bound for unrestricted
increment-even kernels inferred from this proper-class result.
