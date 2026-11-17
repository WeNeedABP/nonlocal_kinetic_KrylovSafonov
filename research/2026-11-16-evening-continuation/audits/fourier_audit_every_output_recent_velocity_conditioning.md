# Audit of every-output recent velocity conditioning and its exact source

Date: 2026-11-17 UTC. Auditor: /root/fourier_contrast.
Identifier: **RPO26-A**.
Verdict: **NO_GAP_FOUND in the stated recent-population/noisy-output scope.**

## Target, provenance and independence

Target: `notes/challenge_every_output_recent_conditional_velocity_moments.md`,
RPO26 version 2, blob
`ec9cdb5a1be2e221940719be5f2ab638778a3212`.
The complete version-1 proof,
`2bb5c7dcc323d7a73abdb505adb256a5e744c528`, was independently
read and reconstructed before the version-2 addition.

The complete inherited RMP,
`b5a7e59c1b45c1d6a4823c1963eb80493646a8b4`, and NML v2,
`4e3c82f3e99140dcb5623cce6f500514d923e758`, were also read.
The stronger path moment and seeded-source inputs are inherited.
The new compact-block corollary in Section 5a was proposed by THIS
auditor during the version-1 review and incorporated by the author.
Its elementary algebra is checked below, but that addition is a
co-derived consequence rather than a fresh independent discovery.

## 1. Exact seed, color mass and phase moments

RPO1 is the same seeded recent population as RMP1. The seed is an
actual continuation of the original genuine product birth, and
every later leg starts from the LITERAL ordinary spatial/color
parent tensor eta. The weights sum to one. This does not change
the physical reset rate to h^(-1).

Conditioning on an original color does not lose a constant: the
first positions remain in a fixed compact set, while its receiver
remains eta. NML's path moment constants are uniform in that
initial position and time. Later parent X moments follow from
X'=V. Conditioning on a later product birth at x then gives the
joint phase moment estimate at any k+r<d+2sigma, with the
factor 1+|x|^r retained and paid by the actual parent.

All statements are homogeneous in the original color mass M_i(S).
There is no division of an aggregate error by a rare-color mass.
The seed at c=0 and zero-color fibers are correctly treated.

## 2. Every-output floor and young-leg comparison

The two Student inequalities in RPO5--6 are valid at the stated
scale. Uniform phase moments put a fixed fraction of each
normalized spatial law in one fixed compact set. Restricting
the positive kernel integral to that set gives

    m_i(S,y)>=c M_i(S)epsilon^(r-d)<y>^(-r).

The upper weighted output uses the mixed moment
int<x>^r<v>^k, exactly where the extra r powers are spent.
These are noisy-output estimates and do not assert a density for
the actual unsmoothed spatial law.

On one genuine product leg, Z_a=int_0^a V_l dl has the conditional
moment E|Z_a|^p<=C a^p. A small structural c_0 makes
P(|Z_a|<=epsilon)>=1/2 whenever a<=c_0 epsilon.
The reverse Student shift ratio therefore gives the pointwise
lower comparison to the birth kernel.

For the upper weighted comparison, the factor
<V_a>^k<Z_a/epsilon>^r is paid by the SAME path moment at order
k+r. The future path is averaged; it is not conditioned upon and
then treated as independent of its velocity. This verifies RPO9--10
without freezing the state feedback.

## 3. Old-age posterior amplification and moment range

The combined old seed and old recent-age weights are exactly
exp(-a_0/h) when c>=a_0, and zero otherwise. Their weighted output
is bounded using the global tail upper estimate, then divided by
the FULL lower output bound. The resulting amplification is
epsilon^(-r), not one. Thus RPO11 is exact at its stated constant.

The young numerator is bounded by its own young output mass.
Adding the old contribution proves RPO12. The condition
d<r<d+2sigma-k is feasible precisely for k<2sigma.
The displayed h<=c_0 epsilon/[(r+1)log(1/epsilon)] pays the old
factor. All bounds hold at every output of a nonzero color fiber,
with no exceptional posterior set.

## 4. Bounded features and compact-block lower covariance

For fixed bounded C_b^2 beta, the full natural L_Q beta and
Gamma_Q beta are bounded. The martingale decomposition gives
E|beta(V_a)-beta(V_0)|^2<=C a. The first term of the kernel/
feature decomposition is estimated with Holder exponents
p/r and p/(p-r). Because r<p<2r, the second exponent is at
least two; boundedness of beta upgrades the L2 increment to
that exponent and gives the power alpha=1-r/p exactly.

The kernel-difference term is paid by the theta relative shift
bound and a path moment at order r+theta<p. Hence its power is
(a/epsilon)^theta. Dividing by the same young-leg lower bound
proves RPO14.

At a_0=(r+b)h log(1/epsilon), the old output error is exactly
bounded by C epsilon^b. The stated xi_beta and RPO16 follow.
Applying this to the finite component list of beta and
beta tensor beta gives the covariance/Gram convergence. Any
nonzero reversed-color Brier-loss population is a convex
mixture of the two conditional colors, so its lower covariance
inherits their lower floor.

For the version-2 corollary, choose compact smooth chi>=0 that is
positive on a ball. The eta Gram of (1,V) with weight chi is
strictly positive because no nonzero affine polynomial vanishes
on that ball. Apply RPO16 to the FINITE bounded C_b^2 list
chi, chi v_j, chi v_jv_k. Entrywise convergence gives a uniform
positive lower bound for the whole weighted block matrix.

Testing that block on (-a dot b,a) proves RPO17b at every center
b and every vector a. Since chi<=1, the unweighted quadratic
integral is larger. When d+2sigma>2, the global second moment
and bounded output kernel ensure finite conditional second
moment at EVERY positive output, so b may be the actual mean.
This proves the covariance floor RPO17c without a covariance
exceptional set.

The latter is a LOWER floor only. It does not provide uniform
upper moments or convergence of the unweighted covariance to
C_eta. If the second moment is infinite, the extended quadratic
statement is the one retained. A fixed-dimensional target lift
requires rebuilding the full natural law; it does not identify
two projected posteriors.

## 5. Unbounded mean and covariance closeness

For K_epsilon(y-X_a)V_a, the full actual generator consists of
a transport term bounded by C epsilon^(-1)K<V>^2 and the
collision term K L_QV, with |L_QV|<=C<V>. The young-leg
Student ratio therefore spends r+2 moments. Dynkin from the
centered eta birth gives the claimed O(a/epsilon) numerator.

The same argument for V tensor V-C_eta spends r+3 moments:
transport has cubic growth and the complete velocity generator
has quadratic growth. All receiving marks are retained.
The old ages are again paid by the exact exponential/floor
calculation, using the appropriate k.

Thus RPO18 needs sigma>1 for this proof, and RPO19's uniform
second-moment CLOSENESS needs sigma>3/2. The bounded compact-block
lower floor is a distinct weaker conclusion and is available
under its stated finite-second-moment qualification.

## 6. Linear-risk consequences and heat sign

Per-color conditional second moments are uniformly bounded when
the k=2 instance of RPO12 is available. The mixed mean is then
also bounded. Multiplying the two color conditional bounds by
u(1-u)^2 and (1-u)u^2 gives exactly a constant times u(1-u).
After output integration this is RPO20.

For bounded-feature ridge prediction, its coefficient square is
bounded by a fixed ridge constant times the binary variance.
Bounded features and the same per-color V^2 bound therefore pay
the additional residual pressure term. This does not give the
unbounded affine predictor's fourth-moment pressure estimate.

The live-label transfer in RPO21 is a same-prior seminorm
triangle inequality. Conditional centering is linear; Holder
with the actual p>2 moment pays its weighted error with power
1-2/p. The ordinary quadratic projection contraction converts
r_X(I) to r_X(U) with the displayed native error. The ACTUAL
recent fidelity, including seed and literal birth contributions,
is required.

For the immutable bit,

    Cov(I,V|Y)=u(1-u)(vbar_1-vbar_0),

while the relative Student scores give
|grad u|<=C epsilon^(-1)u(1-u).
The every-color mean estimate thus gives RPO22, including its
linear factor r_X(I). The two remaining rates are
h log(1/epsilon)/epsilon^2 and epsilon^(b-1).
A vanishing clock requires the exact scale relation stated.

A Gaussian covariance a<=C_0 epsilon^2 preserves comparison and
relative derivatives with the Student kernel. The scalar heat
identity and Cauchy--Schwarz yield the last sector in Section 7.
No favorable sign for an unspecified physical Gaussian schedule
is implied.

## 7. Literal source and exact comparison with inherited RMP

The raw spatial observation of the true source B_c has precisely
the ordinary parent's copied color densities R_i. At the current
recent posterior u, its source squared loss is

    B(R)+int R|u-v|^2,       v=R_1/(R_0+R_1).

The reverse renewal contribution is therefore exactly RPO23.
The old parent is not the recent population, and its conditional
velocity moments have not been replaced by those just proved
for the recent law.

RMP4 pays copied mass/moment differences by O(h/epsilon).
Dividing the genuine source difference by h leaves the stated
O(1/epsilon) absolute source scale. The new every-output recent
floor and relative-risk transport do not eliminate it.

Inherited RMP supplies the seeded formula, integrated moment
comparison, good-set pressure and additive transport. RPO's
scoped refinement is the every-output conditioning obtained by
a color-homogeneous Student floor and the retained exponentially
small old ages. Its stronger pointwise conclusion has the exact
additional tail/order/scale restrictions checked above.

## Outcome

The complete recent conditioning and its relative-risk
consequences are valid at the stated scopes. The version-2
compact-block covariance lower floor is also valid, with the
co-derivation disclosed. None of these estimates gives an
ordinary-parent covariance floor or pays the old-parent source.
The original communication/Hölder target remains unresolved.

Storage: GitHub blob only; parent owns tree and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
