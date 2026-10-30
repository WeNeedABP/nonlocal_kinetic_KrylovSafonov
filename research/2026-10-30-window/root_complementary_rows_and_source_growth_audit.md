# Independent audit of complementary rows and the soft-source obstruction

Date: 2026-10-30. Reviewer: `/root`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent reconstruction of the two
written arguments and their algebraic, probabilistic and limiting interfaces;
not formal verification.
VERDICT: NO_GAP_FOUND at the exact scopes below.

## Frozen sources and scope

CER: `scalar_regularized_extremal_actual_rows.md`, blob
3497bb3ca7f7c3adcc7d184638f8b8622dd57f94. RSG:
`scalar_regularization_source_growth_countertest.md`, blob
4dfc09955a61637c5adbc544c73ec9dbacc07f91. Both files were read completely.
The previously read and checked TSC/MRP/OLU interfaces retain their original
sharp-family hypotheses. CER is an actual auxiliary realization, not an
additive closure theorem. RSG is a one-anchor finite-horizon countertest,
not a counterexample to the authoritative classical estimate.

## CER: regularization does identify the prescribed state rows

Writing x=|D| and B=(Lambda-lambda)/2=a-lambda/2, the worst row error is
Bx-a*x*min(x/delta,1). Adding (lambda/2)x leaves zero for x>=delta and
a*x*(1-x/delta)<=a*delta/4 otherwise. The even-pairing factor one half
therefore gives exactly the displayed source constant and lambda/4
curvature margin. The lower row bound is m-a=lambda/2 and the upper
bound is m+a=Lambda+lambda/2. Oddness of H gives the complementary identity
only at the same base and mark.

Finite-annulus likelihoods change only a finite predictable jump intensity;
their ratios are bounded and positive. The original field martingale's
covariation with this likelihood uses its actual jump values. A possible
continuous martingale part contributes no cross term. The deterministic
range envelope is evaluated under each new law, whose stable constants
remain fixed. This is why the O(alpha) estimates do not inherit a likelihood
norm. For the second moment, apply integration by parts to A times
Y-C_src*alpha*t: its maximal overshoot has L2 norm O(alpha), and Young's
inequality absorbs E[A*overshoot] into one part of E A^2. The remaining
term is controlled by E A=O(alpha).

For fixed alpha, continuity of U makes q_i continuous in the base for
every nonzero mark. The compact smooth test integrand is dominated by
C*min(1,|w|^2), integrable against the stable measure. Thus the prescribed
test generator is continuous, and the finite-annulus error tends uniformly
to zero. The limit really has the displayed q_I; there is no hidden selector
on D_w U=0. Fixed-annulus continuous curvature functionals, common moment
bounds and then monotone convergence retain the increasing-compensator
inequality. The predictable compensator has no jumps because the field
is continuous on the quasi-left-continuous actual phase path. An additional
nonnegative continuous compensator is explicitly allowed. The inherited
clipping, bracket and fixed-scale spatial-classifier arguments only require
the stated O(alpha) variation and range budgets, which CER preserves.

None of this cancels E[q_0|I=0] with E[q_1|I=1]. Their occupied bases differ.
The remaining tagged generator covariance is correctly left open.

## RSG: the multiscale source lower bound is an actual-law obstruction

For B>=5, a signed sum of four powers can vanish only by opposite pairs:
a unique largest power exceeds the sum of three smaller powers, and the
remaining repeated-largest cases reduce to pairs. This gives
E S_N^4=3N^2/4-3N/8. Interpolation with E S_N^2=N/2 yields the stated
L1 lower bound. The smooth sign approximation has
sum ghat_N(n_j)=E[g_N S_N]>=sqrt(N)/(4sqrt(6)). Because B is odd,
S_N(v+pi)=-S_N(v), so g_N(v+pi)=1-g_N(v); in particular its mean is
exactly 1/2, as used by the hard-sign construction.

The natural frequency bands I_j are disjoint by B^sigma>2. A single
Fourier coefficient lower-bounds each L1 norm. Integrating on its own
band pays at least e^(-2)|ghat_N(n_j)|/b, so the sum grows as sqrt(N).
No assumption that all the selected coefficients are positive is needed.

The original field is the conditional expectation of bounded terminal
data and lies in [0,alpha] globally. Its exact martingale and bracket
claims follow. Its same-time alpha-Holder estimate follows by interpolating
the oscillation alpha with its velocity Lipschitz bound; the chosen alpha_N
can always pay the individual finite derivative norm.

For fixed N and sufficiently large L, H is linear at every mark and base.
The new coefficient converges uniformly to m and remains within the
original strict ellipticity interval. Continuous compact-test generators
identify actual finite-proposal limits. Scalar-reference characteristic
comparison, or the additive martingale problem, identifies their limit.
Every bounded continuous periodic time-velocity test passes by uniform
trigonometric approximation. This includes the source and curvature tests,
whose small-mark majorants are fixed multiples of min(1,w^2) at fixed N.

The exact new drift is alpha*(m-b)*L0*g minus
a*alpha/(2L) times the integral of (Dg)^2/m0. The latter is bounded at
fixed N and vanishes with L. Haar invariance of the scalar velocity marginal
therefore gives the claimed source-variation lower bound. Taking L_N after
N and then alpha_N is legitimate; the source ratio is independent of alpha.
The same order of choices preserves the exact scalar energy identity
(m/b)*alpha^2*(||g||_2^2-||P_T^b g||_2^2), up to alpha^2. Thus a tiny
quadratic bracket does not control total source variation here.

Finally the hard-sign construction applies to the same globally bounded
smooth field under its original law. Its nonnegative supermartingale
deficit pays the O(alpha) curvature clock under that other actual law.
There is no invalid transfer of that clock to the near-scalar law.

## What the audit does not establish

RSG lacks an ancient extension, a second unit-height anchor and a nontrivial
spatial tag. It rules out an alpha-uniform soft-source estimate from the
listed weaker inputs alone. It does not rule out an estimate using the
complete sharp-family geometry, a sublogarithmic threshold loss, or a
signed cancellation sufficient for the classifier. Neither CER nor RSG
resolves the unrestricted mathematical target.
