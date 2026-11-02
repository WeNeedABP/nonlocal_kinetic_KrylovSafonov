# Independent audit of the reverse source-tag projection

Date: 2026-11-02. Auditor: /root/rank_source.
Source: `root_reverse_tag_projection_time_regularity.md`, frozen
eb034712ae07d5481443c6a227457cfae2921c55.
Verdict: NO_GAP_FOUND in RTP1--4 and its stated dt-version scope.
The additional continuous-clock temporal-trace argument suggested by
/root is reconstructed separately below; it is not inserted into the
frozen source's claims.

## RTA1. Projection and the local translation estimate

EOS makes the future phase conditionally independent of the past
source tag given the deterministic-time phase. The still unrevealed
annular thinning coins retain their independent law, as checked in
SCF. Hence the conditional mean with respect to the decreasing marked
future filtration is the ordinary phase conditional mean at ordinary
times. The affine count evolution gives RTP2 with the stated factors.

Subtracting this representation at s and s+delta gives exactly RTP4.
For the reverse martingale, orthogonal conditional-expectation
increments give E|M_s-M_t|^2=f(s)-f(t), with f decreasing in physical
time. The integral of f(s)-f(s+delta) is at most
delta[f(a)-f(b)]. On a 2h window the deterministic exponential is
bounded by exp(2). The count increment has second moment
lambda delta+lambda^2 delta^2. These facts give every term in RTP6;
in particular delta^2/h<=delta when delta<=h.

The spacing-h cover by windows of length at most 2h covers every
relevant pair once up to a fixed overlap. It gives the displayed
factor 1+T/h and does not introduce exp(T/h). Null deterministic-time
exceptions in the jointly Borel mean remain null after any fixed
time translation.

For RTP8, cap the TRUE selected root-clock density before linearizing.
Its marked measure is then bounded by K dt. A single Gaussian envelope
controls all slopes in the compact nonzero-gap interval. Fubini and
RTP7 give the O(epsilon) contribution from |s-t|<=h; the L2 marginal
bound pays the remaining Gaussian tail and buffered endpoints. This
proves only the linearized root-freezing rate, as the source explicitly
states. Neither actual-tube linearization nor posterior recovery has
acquired an unproved quantitative rate.

## RTA2. A finite-h reverse path version and its integrability

On each 2h window the reverse conditional martingale admits the usual
right-continuous reverse version, after reverse-filtration completion.
If a raw filtration needs regularization, its right-limit conditional
expectations differ at most at the countably many deterministic times
where their L2 norm has a jump; the required dt version is unaffected.
Thus the displayed representation gives a forward caglad path version
of the ordinary conditional mean. Its local supremum has finite L2:
Doob's inequality pays M, and
e^2(N_b-N_a)/h pays the explicit finite-variation count term. The bound
is C(lambda/h+lambda^2) on a 2h window. Overlapping window versions
agree dt-almost everywhere and hence at their continuity points, so
they can be patched on the interior finite horizon.

This version, denoted a^rev, has at most countably many pathwise jumps.
It has not yet been assigned the value of an arbitrary Borel ordinary
mean at a singular random time.

## RTA3. The proposed continuous-clock temporal trace is justified

Let A be a continuous intrinsic L2 clock. At ordinary deterministic t,
the increment A_(t+epsilon)-A_t is a future phase functional. EOS
therefore gives

 E[T_h(t)(A_(t+epsilon)-A_t)]
             =E[a_h(t,Z_t)(A_(t+epsilon)-A_t)].

Integrate dt/epsilon on a buffered interval and interchange time with
dA. The resulting integrands are LEFT time averages of T_h and a^rev.
At dA-almost every time both paths are continuous, because their jump
sets are countable and A has no atoms. The averages therefore converge
to their values. Local supremum L2 bounds and A_T in L2 pay dominated
expectation. This proves the continuous-clock integral identity.

Bounded BOREL state tests are allowed without freezing the test along
paths: replace the integrator by A^f=integral f(t,Z_t)dA_t for bounded
nonnegative f. This remains a continuous intrinsic clock. The same
argument freezes only T_h and a^rev, and signed tests follow by
linearity.

Finally sample a typical A level by an independent uniform inverse
clock. At almost every such stop, left and right time averages of the
deterministic ordinary field a_h(s,Z_s) have the same finite value,
namely a^rev. The left version is past measurable and the right version
is a future PHASE functional. Apply EOS conditional independence to
bounded truncations of this common variable: its conditional variance
given (t,Z_t) is zero. The level-mixture construction in SCF supplies
one Borel phase coefficient on the clock's phase support.

The preceding state-tested integral identity identifies that
coefficient with E[T_h(t)|the A-clock phase], which is exactly GCD's
clock-bridge tag mean. Applying the argument to dt+A gives a common
extension on ordinary occupation plus this clock. It is a canonical
TEMPORAL trace along the actual phase trajectories. At an off-graph
phase it need not equal an arbitrarily chosen ordinary Borel value,
and two velocities at the same (t,x) can still have different traces.
No velocity modulus or nonlinear receiving spatial derivative estimate
follows from this argument alone.
