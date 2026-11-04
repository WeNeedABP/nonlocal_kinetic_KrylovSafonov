# Independent audit of the native Brownian-center envelope law

Date: 2026-11-04. Reviewer: /root.
Candidate: `core_native_brownian_center_envelope_law.md`, Git blob
`15ac751466206b6d6582058b09d1e3eaa28de537`.
Verdict: **NO_GAP_FOUND in the stated selected-law construction.**

NSE retains the exact confined native potential and its original equation
before taking any limit. At each active velocity the two bounds on the
centered difference give the same fractional positive-curvature estimate
as NET. The original equation then pays negative curvature on any fixed
receiving radius. Its essential-source passage chooses the larger
classical radius on each localization before passing to native limits.

The Gaussian-center step is an exact competitor inequality. Its linear
term has zero conditional mean because the post-flight maximizing
competitor is selected before the independent Gaussian increment.
There is no need to identify this competitor with the velocity used
for the preceding spatial flight. The loss is precisely B times the
increment's second moment, namely 2dBh.

For a fixed native field and source localization, the flight Taylor
remainders are uniform and vanish after summing as the mesh tends to
zero. At a stopped grid endpoint one includes the last full Gaussian
increment and then freezes the height; the alive-step indicator is
predictable. This preserves the conditional estimate even if that
increment causes the center exit. The global maximum increment at the
stopping index is bounded by the deterministic SCL bound. Enlarged
source compacts handle vanishing spatial mesh overshoots.

After division by alpha, B=b alpha cancels the apparent fractional
loss in B^(sigma/2)D^(1-sigma/2). Jensen and Bihari therefore give a
uniform expected height and integrated curvature budget of O(alpha).
This estimate is on the newly constructed split-step law, and does
not borrow an occupation estimate from an earlier jump process.

The height bound gives an actual L2 bound for the winning velocity
relative to the Brownian center. Brownian maximal moments then bound
the spatial path maximum and its W^(1,2) seminorm in probability. These
are sufficient for compact localization and continuous-path tightness;
a uniform supremum bound for every winning velocity is not required.
At each fixed compact, n is taken sufficiently large before using the
native equation, and the common coercive envelope keeps all winners in
a finite velocity compact. Increasing these localizations after the
mesh/native passages is justified by their O(R^(-2)) exit bound.

The retained velocity occupation measures have uniformly integrable
first moments. Their limits preserve X'=int v dmu and the closed
active graph. Testing Brownian identities against retained past
cylinders preserves the Brownian center in the joint filtration; no
new Markov representation is inferred. For the curvature budget,
finite annuli pass by local uniform convergence, and nonnegativity
then permits the inner and outer radius limits. No convergence of a
singular pointwise generator is asserted.

The common receiver decoder is paid correctly. For bounded winners,
even pairing on a common receiving ball controls its un-clipped
deficit by height plus negative curvature. Integrating the bounded
winner subset multiplies the same position-only decoder error by its
mass. On the remaining subset that clipped error is at most one, so
the L2 winner bound pays C/R^2. This yields C_R alpha+C/R^2 for each
label, with the same decoder. The sequential limit alpha to zero,
then R to infinity, is valid.

The resulting transport is an actual relaxed active-winner velocity,
not the Brownian center. NSE gives a new native-law fidelity interface,
but ordinary kinetic diffusion estimates require X'=C and cannot be
used here. Monotonicity of the center graph and a finite displacement
action alone also do not supply overlap. The complementary native
potential, its global source, and this selected construction are all
retained premises of the remaining geometric problem.
