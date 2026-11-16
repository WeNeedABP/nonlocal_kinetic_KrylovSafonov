# Independent audit of rounded Mellin modes from a fixed smooth product

Date: 2026-11-16 UTC. Reviewer: /root.

CANDIDATE_VERSION: RPF26 v1,
notes/fourier_rounded_mellin_modes_and_smooth_product_column_obstruction.md,
Git blob dcc6037fe0d6a71ba4f88943ce7ebf8d87286e87.

REVIEW_MODE: separate-worker written reconstruction of the complete
candidate. The author reported the planned mechanism before the proof
was read. MCL26 v2 and the precise FMP representation and actual-law
interface had already been independently reconstructed in this run.
This is not formal verification, a blinded review, or expert certification.

VERDICT: NO_GAP_FOUND in the stated uniform-family GLOBAL spatial L2
obstruction. All ellipticity parameters and the smooth product initial
law are fixed. The general timewise Fourier class, growing spatial
truncation box, and uniform-family rather than one-row conclusion
are essential parts of the audited statement.

## 1. Three powers and the actual positive frequency chain

The measure (1-cos(e.w))nu(dw) has mass one in the declared normalized
stable convention. Thus R_b is log-convex with R_0=1. The strict
inequalities on either side of beta_* follow from convexity of log R:
its value at beta_- is below the chord to beta_*, while its value at
beta_+ is above the extrapolation of that chord. Since R_(beta_*)>1,
these give the displayed factors strictly below and above one after
multiplication by epsilon. No monotonicity assumption on R_b is needed.

The odd nearest-integer rounding gives an even real cosine row.
The symmetric pair of complex-frequency atoms meets FMP's exact
representation condition. Marks with j(w)=0 have coefficient lambda;
they are kept and merely give self-transitions in the frequency chain.

The actual physical Fourier generator has baseline diagonal -|n|^sigma
and the positive shifted terms with OUTPUT symbol 1-cos(n.w). Its
Duhamel series equals the auxiliary killed chain expansion. At each
nonzero transition there is killing probability 1-epsilon, so the
number of transitions before absorption or killing is almost surely
finite despite unbounded holding rates. This proves the representation
without an unproved nonexplosion assertion for a conservative chain.
Zero is correctly treated as absorbing with no clock. The resulting
actual coefficients are real, nonnegative, and increasing in time.

The exponentially timed column has denominator |n|^sigma+1, and its
row mass is at most epsilon. Every nonzero n can jump to zero with
positive probability: the rounding cell near w=c n/|n|^2 has positive
volume, and n.w is near the fixed small nonzero c. Thus G is positive
on every finite frequency set, which is exactly the input needed for
the lower barrier comparison.

## 2. Rounded-label asymptotics and comparison directions

After w=z/|n|, the rounding error divided by |n| is uniformly O(1/|n|).
Away from zero, infinity, and the cancellation points, ordinary
uniform convergence applies. Near zero, the large inverse label
gives a bound C|z|^b on the power ratio and the physical symbol gives
|z|^2. Their stable integral is uniformly finite. At infinity the
ratio is bounded for all sufficiently large |n| and the tail is finite.

Near each cancellation point, inversion is a smooth local
coordinate change with uniformly bounded Jacobian as the direction
of n varies. Outside a C/|n| core the ratio is at most C|u|^(-b);
inside it is at most C|n|^b. The integral over radius delta is
therefore at most C delta^(d-b), also when |n|delta is small.
This checks uniform integrability across the actual rounding cells,
not merely a pointwise limit outside them. The denominator correction
for a fixed s tends to one. Hence RPF7 is uniform in direction.

The upper comparison uses a superharmonic slow power and
F-Cf<=T_0(F-Cf) outside the finite ball. The lower comparison uses
cf-G<=T_1(cf-G) with a subharmonic fast power. Both positive suprema
are impossible because the respective row norms are at most epsilon<1.
The finite ball includes zero and is paid by F<=1 and G>0. These are
the correct comparison directions.

For deterministic time extraction,

    G<=Phi_T+e^(-T)F

follows from monotonicity before T and the bound F after T. The stated
T_N makes the tail term at most half the lower G power simultaneously
for all |n|<=N. It grows as a fixed constant plus log N. Thus the
Laplace-time lower bound is legitimately converted to the actual
fixed-time column bound.

## 3. The source is fixed, smooth, and genuinely a product

Convolution of the uniform fundamental-box density with a fixed
compact smooth probability density is smooth, bounded, and compactly
supported. Its integer Fourier coefficients vanish away from zero;
its periodization is Haar. For every integer M its multiplication
modulo 2pi remains Haar. Independent addition of M V0 therefore
preserves Haar conditionally on V0 for the phase M(X0+V0).
The single fixed smooth Student receiver has the required p moment.
Neither its width nor the spatial initial density depends on N.

For Y_t=M_N[X_t+(1-t)V_t], the kinetic drift cancels exactly and a
physical jump w becomes M_N(1-t)w. Substitution into q_N gives the
same rounded periodic row q_per(Y,u) and clock rate
M_N^sigma(1-t)^sigma. The pointwise even two-atom Fourier
representation lies in FMP's general timewise class. Its actual
unique law identifies the projected torus evolution. The endpoint
clock is at least T_N by the integer choice of M_N, giving RPF12.
No product preservation after launch is used.

## 4. Physical time and real-space tails are paid

The original velocity upper activity and fixed p-th initial moment
give a uniform moment of sup|V| for p<sigma. Integration of velocity
and the compact initial spatial support give the same for sup|X|.
The fractional exponential estimate then proves RPF14 with no
velocity first moment. Choosing delta_N as in the note makes its
error smaller than half the endpoint coefficient on the entire
frequency annulus. The count of those lattice frequencies is cN^d.

The growing cutoff R_N=C1 N^(beta_+/p) pays the actual spatial tail
at the required coefficient scale N^(-beta_+). Thus the restricted
real measure retains the lower Fourier coefficients. If the space-time
real law is L2, its almost-every-time densities may be periodized only
after this restriction. At each torus point there are at most
C(1+R_N)^d nonzero translates. Cauchy--Schwarz and Parseval then give
RPF16. The sampled frequencies M_N n are a subset of the integer
lattice because M_N is an integer. The torus-to-real loss is therefore
exactly included, not assumed absent.

The resulting time integral has power

    d-1-2beta_+-(d+1)beta_+/p
       =2-1-1/16-3/4=3/16.

Since M_N is bounded above by C(log(eN))^4 for sigma=1/4, the squared
L2 norm is at least cN^(3/16)/(log(eN))^4. If no such L2 density exists
for a particular N, the inequality is understood as infinite and the
uniform bound is already excluded.

## 5. Exact limits of the result

This rules out a structural UNIFORM GLOBAL L2 spatial occupation
bound for the full general timewise Fourier-measure family at every
strict reserve, even with the same fixed smooth product source.
It does not assert failure on a fixed bounded spatial box: R_N grows,
and that loss is part of the proof. It does not identify one smooth-source
row with infinite L2 norm, disprove smaller Lp or absolute continuity,
or provide solution-colored native fidelity. Timewise label variation
is essential; the fixed outgoing-label problem remains separate.

The author's possible finite-head approximation or further
sigma-finite invariance statements are not included in this audit.
The exact original classical Holder target is untouched.
