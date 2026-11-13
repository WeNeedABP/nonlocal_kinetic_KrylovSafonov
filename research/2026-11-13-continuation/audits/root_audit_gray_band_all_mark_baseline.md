# Independent audit: all-mark smoothing with a paid gray-band exit

Date: 2026-11-13 UTC. Reviewer: /root.
Review type: exact-source written mathematical audit; not formal verification.

## Frozen source and verdict

Reviewed source:

- `research/2026-11-13-continuation/notes/gray_band_exit_and_all_mark_smooth_baseline.md`,
  GSM version 2, immutable Git blob
  `56bc611c05c4d75045a0b37a1f0ff2e354fced1a`.
- Version 1 is separately preserved as
  `21af13fd6d1ea596326c8b9d18366dff678e5820).

**NO_GAP_FOUND in the stated auxiliary construction and its conditional
extension of the audited IRB interface.**

The construction removes MBA's original constant-core replacement error.
It pays a new actual gray-band stopping event, obtains a smooth even
all-mark baseline at each fixed classical index, constructs its law and
classical bounded backward values, and retains the IRB control-cutoff
limit on that unchanged baseline. All smoothing and stochastic-flow
regularity constants may depend on the individual index and sharp-family
parameter. This audit establishes no uniform source overlap, no native
current-closing inequality, and no target Holder estimate.

The argument is conditional on the exact CPB classical/prelimit data,
native range/exit estimates, and near-bit initialization stated in GSM.
Those assumptions are not consequences of smoothness alone. The review
uses the pointwise folded comparison of RRP v2
`af4902ae2fb3a7182a5275638cf8fa503bb8298c`, whose exact audit is
`2bc2ff726f8528f99720c5a74737627548100c76`, and the already reviewed
IRB source `cc549deae27a08acc7e6b4fc69692714527c0c41` with independent
audit `d73c2f526d2606b3cbe66543ca6dbd7d3484bb5a`.
The author does not silently replace the original tagged initial law
or assume that its color-conditioned phase laws coincide.

## 1. Uniform smoothing over every mark

On the support of chi(W), the sender is at distance at least 1/8
from the cusp W=1/2. Choosing r_j with ||grad_v W|| r_j<=1/16
therefore keeps both receivers on that sender's linear fold branch.
Writing s(W)=sign(1/2-W), oddness of psi gives exactly GSM4.
The product chi(W)s(W) is globally smooth as a scalar function of W,
because chi vanishes on a neighborhood of the cusp.

The Hessian integral GSM5 is the exact centered second-difference
identity; its triangular weight has integral one. Uniform continuity
of the joint fixed-index velocity Hessian yields one phase modulus
simultaneously over every small mark. For marks at least r_j the
denominator has a positive floor, and bounded first derivatives of W
and Lipschitz continuity of min(W,1-W) give the required common
phase modulus. Compact phase support on the finite time strip supplies
the stated global uniform continuity; no index-uniform modulus is used.

For |w-w'|<=zeta min(|w|,1), small-mark directions differ by O(zeta),
and their Hessian integral points differ uniformly by O(zeta).
This proves the relative-mark modulus at zero. Away from zero,
bounded velocity gradients, the positive denominator floor, and
continuity of min(|w|^2,1) give the same conclusion. A third derivative
of the raw W is not needed.

The receiving-mark mollifier is normalized in its integration variable.
Its radius is less than |w|/2, so its support avoids zero. Positivity
preserves the structural interval. Replacing w,y by -w,-y and using
the even mollifier proves evenness of the smoothed row. Differentiating
its variable-radius kernel gives the asserted powers
min(|w|,1)^(-|B|); phase convolution then gives every mixed phase/mark
derivative. Freezing time endpoint values before convolution preserves
the modulus needed for uniform approximation.

The two uniform approximation errors add to lambda/8.
On good senders q_pre=q, so GSM6 is a pointwise comparison with the
ORIGINAL folded row, not merely an averaged or truncated comparison.
All receiving marks remain in this statement.

## 2. Actual stopping and the gray-band probability

For each actually constructed controlled row q_s+b_c,
|b_c|<=lambda/8, its total deviation from the original folded selector
on good senders is at most lambda/4. This is the cumulative RRP
margin. It is not reset after each construction.

Before the minimum of that law's own box exit and first gray-band
entry, the original folded coercivity applies. A jump directly from
one good component to the other need not hit the gray band, but it
still appears in the original concavity remainder and raw jump work.
A jump landing in the gray band is included in the stopped formula,
with its actual receiver. These facts exclude a hidden small-jump
continuity assumption.

At a gray entry the terminal folded value is at least a=1/4.
At a box exit or other stopped endpoint, its possible negative value
is bounded by the original overshoot ledger. Thus the expectation
of the stopped fold identity gives, more precisely,

    E K_H + a P(tau_gray<=H, tau_gray<=tau_box)
       <= E H_W(0,Z0) + source/smoothing errors + overshoot error.

The near-bit input bounds the initial folded expectation from above
by the native error. Initial gray states are covered by the same
inequality and by their bit error at least a. Simultaneous box/gray
events cause no loss: the actual gray endpoint still has the stated
positive height. The original maximal-moment and overshoot estimates
apply because the new controlled row retains structural upper and
lower bounds. Their constants do not involve derivatives of q_s.

Consequently GSM9 has the stated O(alpha)+o_j(1) budget. The raw
clipping, bracket and variation arguments may be stopped at this
additional actual stopping time. After stopping, only bounded
clipped-field or decoder errors are extended globally; their extra
cost is at most the probability of a gray or original box exit.
The source makes no claim that unstopped raw curvature is paid
after a gray exit.

The integrated receiver argument uses the same decoder
theta0(t,x)=integral r(v)clip(W(t,x,v))dv for every controlled law.
The even Student product component still exists in the structural
row, and the same maximal beta moments remove its sender weight.
This yields exponent kappa=beta/(d+sigma+beta), with the unchanged
order first j->infinity at fixed alpha, then alpha->0.
There is no residual constant-core Hessian error.

## 3. Radial construction of the smooth small-jump law

Let c=q_s-lambda/4. It is even and bounded above and below by
positive constants. For each direction, Psi(R) decreases continuously
from infinity to zero. Thus GSM11 defines one R in (0,1) for every
auxiliary radius r>0.

Differentiating Psi(R(r))=r^(-sigma)/sigma gives

    c(R theta)R^(-1-sigma) dR = r^(-1-sigma) dr.

This is precisely the polar-coordinate pushforward of the full
auxiliary stable measure onto the physical residual restricted to
|y|<1. No additional angular Jacobian is missing: directions are
unchanged. Evenness gives R(-theta)=R(theta), hence F(-w)=-F(w).

Structural bounds give R comparable to r near zero and
1-R comparable to r^(-sigma) at infinity. The implicit derivative
estimates have the required endpoint powers. Near zero,
an R derivative of order m of Psi has size O(R^(-sigma-m));
each lower phase derivative of R supplies a factor O(R), and
division by |Psi_R| has size O(R^(1+sigma)). Induction therefore
returns O(R) at every phase derivative order. Near one, phase
derivatives of the undifferentiated radial integral are
O(1-R); every term involving differentiated R retains at least one
such factor, while Psi_R stays bounded away from zero. Induction
returns O(1-R) there. These bounds imply GSM12, including every
finite mixed phase/time derivative order.

In particular the square and all powers p>=2 of the derivative
envelope are integrable against the full auxiliary nu. Compensating
the entire auxiliary Poisson measure is legal: small marks have an
L2 integrand, while auxiliary large marks have finite intensity and
bounded amplitude. Its odd amplitude makes the symmetric drift
correction zero. The resulting generator is exactly the physical
small-mark operator, without requiring an absolutely convergent
small-mark first moment.

## 4. Smooth forward flow and classical backward values

The amplitude is globally L2-Lipschitz in phase, and the kinetic
drift is linear. Picard iteration and the compensated Poisson
maximal inequality therefore construct the small-jump strong law.
Its phase stability constants are uniform over initial phase;
moments of the path itself retain their ordinary initial-moment
dependence, as version 2 explicitly states.

For initial-state derivatives, differentiating the stochastic
integral produces GSM14 with no inverse-flow factor. For p>=2 the
Poisson estimates use both the L2 and Lp norms of D_z F, which
were proved finite. Higher derivative equations have a linear
highest-order part and products of already controlled lower
derivatives. Choosing sufficiently high moments for those factors
and applying induction closes each finite derivative order.
Taylor remainders with the next bounded phase derivative justify
difference-quotient convergence. No assertion that each jump map
is an invertible diffeomorphism is required or used.

Differentiating bounded smooth terminal tests under the expectation
then gives the C_b^k semigroup bounds. The physical large-mark
operator has finite total rate and bounded C_b^k norm, because its
phase derivatives are bounded and nu has finite mass outside one.
The Duhamel series therefore converges with the displayed factorial
bounds in each finite C_b^k space.

For the time equation, local phase differentiation suffices.
The small-jump flow has finite second moments of increments and
bounded test derivatives. Its localized jump formula yields the
backward generator identity. The finite large-mark terms are handled
in the bounded-operator series, so the construction never asks for
a first moment of the full stable tail. Local continuity of the
time derivative follows from the resulting equation and bounded
derivatives on compact phase sets.

The bounded local-martingale verification under the actual
interlaced full law identifies the Duhamel solution with its
terminal expectation and gives 0<=U<=1 at every phase point.
Localization is removed using nonexplosion and boundedness.
All full-tail receivers are retained.

## 5. Bellman extension and the coupling convention

The decomposition q_s+b_c=(q0+b_c)+c has q0=lambda/4 and
q0+b_c>=lambda/8. A control with a finite inner cutoff can be
implemented by common predictable proposals above that cutoff
and independent constant small noise below it. The residual c
uses the small-jump flow and finite large-jump proposals just
constructed. This supplies actual controlled laws for the
uniform reward-fidelity statement, not merely formal generators.

At fixed control cutoff and sign smoothing, the IRB nonlinear
Duhamel argument applies to this small-flow semigroup. Every
nonlinear mark integral has finite activity there; differentiating
it gives a linear highest-derivative term and controlled lower
products. The convex duality, penalty bound, verification and
unchanged-baseline Dynkin identity are unchanged.

For clarity, GSM17 is read exactly as its phrase "before the first
unmatched c large proposal": the difference is frozen at the
PRE-JUMP value at that mismatch, or equivalently the estimates
use the two paths only strictly before that event. Including the
unmatched heavy large jump in an L2 norm would be unjustified.
No such inclusion is needed.

With this convention, common q0+b_c noise cancels in the path
difference even when its individual large jumps have no second
moment. Matched c large jumps cancel as well. Only the c small
amplitude difference remains, with the proved L2-Lipschitz
bound. The Poisson inequality and linear kinetic drift give
GSM17 for the pre-mismatch difference. The integrated mismatch
intensity is at most C_j integral |Z-Z'|dt, hence its probability
is at most C_j|z-z'|. Before mismatch, the reward's fixed
Lipschitz norm controls the payoff difference; afterward,
boundedness of the total reward controls it. Copied predictable
controls have identical penalties.

Taking control suprema yields the fixed-j phase Lipschitz bound
uniform in the INNER control cutoff and sign smoothing.
Structural even-row maximal moments then yield the local time
modulus used by IRB. Monotonicity of the finite-cutoff values,
local uniform convergence, and Fatou on the SAME baseline
occupation measure times nu give GSM18. This does not replace
a changing-law limit by weak convergence of Borel decoders.

The resulting limit need not have a classical pointwise transport
derivative. The supported conclusions are the full integrated
absolute curvature budget, the pre-reward jump-energy and
near-bit bounds, and the bounded supermartingale statement
already specified in IRB.

## 6. Exact advance and remaining obligation

This construction removes the original constant-core cutoff
and its C_j rho^(2-sigma) error from the classical-adjoint and
same-baseline Bellman interface. The price is a paid O(alpha)
actual gray-band stop, not an unpaid commutator. This is a
material improvement over MBA for the sharp native family.

It does not remove the dependence of q_s regularity, flow
derivatives or phase moduli on the individual classical
regularization. A source-born spatial overlap estimate containing
only those C_j constants cannot yet close the target. The next
obligation is to obtain a communication/current estimate with
structural constants on these actual smooth all-mark laws,
or to pay their coefficient dependence from the native work
already proved. Neither this source nor this audit supplies
that estimate or a target counterexample.
