# Independent audit of the qualitative fast-reset trace resolution criterion

Date: 2026-10-27. Reviewer: `/root/final_actual_law`.
Verdict: **NO_GAP_FOUND in the conditional assembly.** The TRACE premise
remains open; this verdict does not prove it or the unrestricted target.

Frozen candidate `fast_reset_trace_resolution_criterion_20261027a.md`,
8536 bytes, blob `6fa58fc0b599721af70d623cb091d6d065976a6b`, was read
completely, including its final critical-prefactor section FRTC3a. The
earlier 6630-byte candidate `42c4ef636d267cb7a15286d655cd481ff479a9c9`
was also independently accepted; it is retained in the repository history
and used only the weaker kappa<1 comparison. Its LSP and FGR interfaces
were checked against their complete
statements already reconstructed during this window. The initial-data
interface was additionally checked directly in LSP1, LSP4, LSP7 and DSC3.
FRF was authored here and independently reviewed by `/root/final_geometry`;
the full FMCa candidate was independently audited in
`fast_reset_cancellation_independent_audit_20261027a.md`.

## 1. Failure-law and initial-data interface

LSP7 starts from DSC3's two positions 0,x_*, where c_*<=|x_*|<=1, and the
same uniform receiving-velocity probability on one fixed bounded annulus.
The initial mixture retains a nontrivial immutable binary tag. MRP gives
actual predictable conservative laws, and the finite-channel removal in
LSP preserves their tagged initial laws. After subsequence extraction the
initial positions remain compact and the positive tag masses remain
positive. The initial velocity law in this application is compactly
supported; in particular it has the finite positive moment required by
FRF's initial-flight estimate.

The limiting original intensity has residual lower bound lambda/2 and
upper bound Lambda, zero symmetric drift, no continuous velocity
martingale, and exact kinetic transport. FRTC correctly calls these
positive structural stable bounds rather than silently restoring the
unsubtracted lower constant. LSP's exact spatial-label identity holds
dt times probability almost everywhere, which is exactly sufficient
when the observation time is independent uniform on [t0,T].

For each finite q, FGR adds the receiving law N(0,q Id) at deterministic
rate q by an equivalent change of law. Its likelihood has conditional
mean one given the initial sigma field, so the entire tagged initial
law is unchanged. Equivalence preserves the same Borel label identity.
The actual original component is retained and the reset compensator is
deterministic. No common Markov semigroup or uniqueness theorem is used.

## 2. Observation scales down to the microscopic flight scale

FRF's free random flight uses the SAME initial variables and SAME reset
clock/marks. At positive times its tagged position laws converge in L1
to the initial tagged position laws convolved with N(0,2t Id), with its
no-reset branch and initial velocity segment explicitly paid. Compact
initial positions and positive tag masses give a common positive density
floor on a fixed ball. The reference binary risk is therefore bounded
below by a constant c_*>0, uniformly for sufficiently large q and for
the added observation variances r^2<=1.

The final version uses the stronger FSD theorem,
`fast_reset_free_semigroup_duhamel_20261027a.md`, frozen
`f707303a6a8f89f3b3022b80274f23391c1a3e6b`, which was authored here and
independently reconstructed by both `/root/final_geometry` and `/root`.
Its actual tagged Gaussian-convolved L1 error is

    C_T[q^(-sigma)+q^(-1-sigma)r^(-sigma)].

The original predictable coefficient is retained on the actual law; the
free-reset semigroup is only a backward test. Its zero-reset and exactly
one-reset branches are explicitly paid. The multiple-reset covariance
bound uses all receiving flights, including the first one after a reset.
No raw velocity first moment is needed at sigma<=1 for this bounded-test
comparison. Only the separate reference initial-flight estimate uses a
finite positive initial moment.

For r_n=q_n^(-1-1/sigma)L_n and L_n->infinity, this error is bounded
by C_T(q_n^(-sigma)+L_n^(-sigma)), hence vanishes. Therefore the actual
risk has a positive liminf along every such sequence, including each
power kappa<1+1/sigma. FRTC does not infer unsmoothed common mass.

## 3. Quantifiers and predictor formulation

To contradict this lower bound, it suffices that the PARTICULAR limiting
failure law admit q_n->infinity and r_n->0 with
q_n^(1+1/sigma)r_n->infinity and R_(q_n)(r_n)->0. These sequences may
depend on that law. A single law-dependent power kappa<1+1/sigma is
a special sufficient choice. No structural uniform rate is needed after
the fixed-tuple contradiction sequence has produced a single limiting law.

The predictor formulation is equivalent: conditional expectation minimizes
squared error, and a Borel version of the conditional mean exists on the
standard Borel observation space [t0,T] times R^d. Clipping predictors
to [0,1] cannot increase the error for a binary tag. The physical time is
revealed exactly throughout, and predictors may depend on n; no claim
that evaluating chi itself at a noisy point is sufficient is made.

Excluding every law supplied by the fixed-tuple LSP reduction contradicts
failure of the structural estimate at that tuple. Applying the sufficient
criterion to each tuple would prove the requested theorem. This is a
valid sufficient conditional route, not a necessity claim for arbitrary
predictable laws.

FRTC3a correctly obtains an additional endpoint criterion. Let C include
the risk Lipschitz constant and take
L_*=max(1,(4C/c_*)^(1/sigma)). At any r_n>=L_*q_n^(-1-1/sigma), the
limsup comparison error is at most c_*/4. The reference error tends to
zero, so the actual risk has liminf at least c_*/2. Therefore a zero-risk
trace at one fixed sufficiently large prefactor L>=L_* also suffices.
The comparison error at this endpoint need not vanish; only its strict
smallness relative to the positive reference floor is used. A trace at
an unspecified smaller prefactor does not automatically suffice.

The candidate correctly leaves TRACE open. Individual fixed-q traces,
the fixed-reference logarithmic trace, equivalence without uniform
likelihood control, Frostman bounds, and strong path approximation do
not supply the required change in order of limits. The audited FET and
DFP examples establish those limitations without claiming the actual
stable and reset dynamics. A proof must still use that remaining
dynamical information to produce the asserted predictors or trace.
