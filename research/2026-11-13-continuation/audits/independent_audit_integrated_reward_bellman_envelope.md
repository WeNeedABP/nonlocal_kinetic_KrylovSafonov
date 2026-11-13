# Independent audit: integrated-reward Bellman envelope on an unchanged baseline

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
CANDIDATE_VERSION: IRB v1,
notes/integrated_reward_bellman_envelope_on_unchanged_baseline.md,
exact Git blob cc549deae27a08acc7e6b4fc69692714527c0c41.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent full written
reconstruction from the immutable Git blob; exact MBA input was
also reconstructed earlier. This is not formal verification.
VERDICT: **NO_GAP_FOUND in the stated auxiliary scope.**

## 1. Scope checked and not checked

Checked the fixed-cutoff nonlinear classical construction, exact
convex duality and control verification, range, hidden-tag restriction,
initialization, unchanged-baseline occupation identity, all curvature
and bracket factors, copied-policy coupling, local time equicontinuity,
monotone local-uniform convergence, full-mark Fatou and limiting
supermartingale statement.

The audit does not supply uniformity in the original classical
index j or baseline core rho, identify a classical transport derivative
of the limiting Bellman envelope, prove spatial overlap, or establish
the authoritative Hölder estimate. The source retains all these
limitations.

## 2. Native input is uniform over the actual constructed controls

The baseline is qhat=q0+c with q0=lambda/2 and c>=0 supported on
|w|>=rho. At each fixed j, c has finite mark mass and bounded
phase/time derivatives. A control b of size at most eta=lambda/8
and zero below delta produces a positive even row qhat+b.

For marks >=rho, MBA's baseline mollification and b together remain
within the one original folded margin. On marks <rho, MBA's exact
raw-field identity and Hessian-controlled error apply uniformly
over b. Thus the native W estimate used in IRB2 is a fresh
pointwise calculation on each constructed law, not an occupation
transfer. The original exit and full-tail errors belong in D_W.

At fixed delta the common-noise small-jump construction and finite
proposal clock explicitly realize predictable controls, including
those depending on observed noise and initial state. Evenness
preserves zero symmetric-truncation drift and the structural
maximal moments. The rule must be common to the two initial
colors. The optimal feedback later used has this property.

The integrated decoder theta0 is the same function for all those
laws. Its fixed-j time and spatial Lipschitz bounds follow from
the bounded corresponding derivatives of W_j and the Lipschitz
clipping map. A positive space-time mollifier preserves [0,1]
and can approximate uniformly. Multiplying the actual integrated
fidelity by the fixed bounded reward density a proves IRB3.
For I in {0,1}, the time-averaged absolute error is exactly the
absolute error of the averaged reward.

## 3. Fixed-cutoff classical construction

For fixed delta,epsilon>0, the mark domain has finite nu mass and
epsilon r0(w) has a strictly positive lower bound there.
The scalar map sqrt(d^2+c^2)-c is globally Lipschitz in d,
with first derivative of modulus at most one. Consequently J is
globally Lipschitz in the supremum norm.

The constant kinetic semigroup has bounded C_b^k operator norms
on a finite strip. Picard iteration of IRB6 therefore converges
on short time strips, and the global supremum Lipschitz bound
extends the bounded solution to the whole finite horizon.

For each derivative order k, differentiation of J has a highest
term with bounded scalar coefficient times delta_w^2 partial^k V.
Every other term involves only lower derivatives of V. At fixed
delta,epsilon all scalar higher derivatives are bounded; finite
mark integration preserves the resulting estimates. Induction
therefore gives linear Gronwall bounds at each highest derivative
once lower orders are controlled. B_t is treated by its ordinary
product rule. This supplies the stated individual bounded phase
derivatives, without claiming they are uniform in delta.

No global C0-semigroup premise is hidden here. The iterates and
their derivatives are continuous locally in time and phase;
uniform bounds allow differentiation under the finite integrals
and passage to the limits. The local generator differentiation
from MBA uses the stable integrated-flight p-moment with
p>sigma/(1+sigma), so its contribution is o(h). It yields the
pointwise nonlinear PDE with a locally continuous time derivative.
No first stable velocity moment is required.

## 4. Verification, sign, penalty and range

For d in R and c0>0, maximizing

    b d-c0[eta-sqrt(eta^2-b^2)],  |b|<=eta,

gives b=eta d/sqrt(d^2+c0^2), and the value is exactly
eta[sqrt(d^2+c0^2)-c0]. This verifies IRB7--9, including the
paired-generator factor 1/2.

The penalty is nonnegative and bounded by
(eta epsilon/2)int r0 nu, uniformly in delta. For any controlled
row, L_b V-pen<=J V; hence

    (T+L_(qhat+b))V <= -a theta+pen.

Stopped verification gives V at least every admissible expected
reward minus penalty, with equality under the displayed feedback.
The fixed-delta bounded classical test and bounded resulting
generator drift justify removing phase localization. The optimizer
is even in marks, phase continuous, and contains no hidden tag.

The zero control has zero penalty and nonnegative reward, whereas
all controlled rewards are at most the remaining mass A(t).
This proves 0<=V<=A(t)<=1 at every phase and every receiver.

Under the common optimizer, conditional on the observed initial
state, future dynamics are independent of I. Thus conditional
Jensen applies to its reward-minus-penalty representation. IRB3
and the uniform penalty bound give IRB12. It would be incorrect
to optimize separately using I; the source does not do this.

## 5. Payment on one unchanged law

Under the fixed qhat baseline, the exact drift of V is
-J V-a theta. Since V(H)=0,

    E_0 int_0^H J V = E V(0,Z0)-E_0 Y0.

Both initial V and baseline reward are within D+O(epsilon) and D,
respectively, of the same initial bit in L1. The upper bound
2D+C epsilon follows, and nonnegativity of J gives its sign.
The equality uses the unchanged baseline for every delta,epsilon.

The elementary inequality sqrt(d^2+c0^2)-c0>=|d|-c0
then pays truncated absolute centered curvature with a constant
depending on eta and an O(epsilon) error. The integral of r0 nu
is finite at both zero and infinity.

Before the reward support, V(t,Zt) has decreasing drift
B_t=-int_0^t J V. Binary affinity bounds its near-bit error by
the initial error plus E int J. The square identity gives, for
example,

    E[M^V]_t
      <= E[V(0)(1-V(0))]+E int_0^t (2V-1)J V
      <= E|V(0)-I|+E int_0^t J V.

This is even slightly sharper than the stated harmless constant.
The complete actual jump bracket has compensator
int |V(t,x,v+w)-V(t,x,v)|^2 qhat nu dt. Large jumps and true
receiving values are retained. No original-box stop is required
for this globally bounded test.

## 6. The fixed-j continuity argument is uniform in the control cutoff

The subtle admissibility point is the copied policy. In comparing
two deterministic initial states, use one predictable control
b_t(w) driven by a common enlarged noise filtration and copy that
same process to the second path. It can be generated using the
first path as an observed auxiliary state. It remains predictable
and is not permitted to use I. Verification is valid for this
class of actually constructed controls, not just Markov feedbacks.

The shared row q0+b_t(w) is positive, even and independent of
which of the two actual phase states is inserted. Its entire
noise can therefore be shared. Couple the finite residual c
with common dominating proposals and uniforms. Before its first
unmatched acceptance, the phase difference is exactly ballistic:

    Delta v_s=Delta v,
    Delta x_s=Delta x+(s-t)Delta v.

Its mismatch intensity integrates |c(z_s,w)-c(z'_s,w)| over
|w|>=rho, bounded by the finite integrated phase derivative of
c times this deterministic difference. Thus the probability of
a mismatch before H is at most C_j|z-z'|.

Before mismatch, the smooth spatial rewards differ by their
Lipschitz constant times the phase difference; afterward their
total difference is at most one. The copied controls have
IDENTICAL penalties on both paths, since the penalty depends
on b and w, not separately on the phase. This establishes the
global phase Lipschitz bound independent of delta,epsilon.
Its dependence on rho, theta and the fixed-j coefficients remains.

For the time modulus, dynamic programming follows from the same
verification and optimizer. The reward and penalty over a short
interval cost O(h). To check the uniform velocity estimate, split
marks at a=h^(1/sigma). The compensated small part has second
maximal moment at most C h a^(2-sigma)=C h^(2/sigma);
its p-moment is therefore C h^(p/sigma). The large part has
expected sum of p-powers at most
C h int_(|w|>a)|w|^p nu=C h^(p/sigma), for p<min(1,sigma).
Evenness removes the truncation drift. Position displacement is
bounded by h times the velocity maximum, together with the
initial ballistic term. On compact phase sets these bounds,
boundedness of V and its phase Lipschitz estimate give uniform
local time equicontinuity. No full first moment was used.

## 7. Limit, full marks and supermartingale scope

When delta decreases, the control class enlarges by extending
older controls by zero. When epsilon decreases, each nonnegative
penalty decreases. Thus the verified values increase pointwise.
The uniform range and local equicontinuity identify a continuous
locally uniform limit on the closed time strip. Its phase
Lipschitz constant can remain j dependent.

The measure dt Law_qhat(Zt)(dz) nu(dw) is identical for every
approximant. For every fixed nonzero mark, centered differences
converge and the cutoff indicator is eventually one. Ordinary
Fatou therefore proves the full centered-curvature estimate.
The same argument with the fixed qhat jump weight proves the
full jump-energy bound from the finite-cutoff brackets.
There is no cutoff-dependent occupation measure in either passage.

Conditional supermartingale inequalities on the pre-reward strip
pass by bounded convergence at deterministic pairs of times.
Continuity of the limiting function composed with the cadlag
phase path gives the right-continuous version. Boundedness gives
class D and permits the usual completed-filtration Doob--Meyer
decomposition. Near-bit error passes by bounded convergence.

These facts do not identify a pointwise classical transport
derivative of the limiting function. The source correctly avoids
that assertion and does not conceal a uniform Hessian estimate
in its Fatou argument.

## 8. Conclusion

IRB's change is substantive: a full-mark Bellman curvature and
jump-energy budget survives on one unchanged baseline after the
control cutoff is removed. The previously individual classical
derivatives are needed only at finite cutoffs.

Its remaining limitation is the ORIGINAL baseline, whose rho and
phase regularity still depend on j. This audit supplies no uniform
receiving overlap, occupation estimate, full heterogeneous-current
bound, or target Hölder estimate. The frozen source needs no
mathematical correction within its expressly stated scope.
