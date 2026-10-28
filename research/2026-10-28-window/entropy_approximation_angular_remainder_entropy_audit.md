# Independent audit of angular-reference remainder entropy and communication

Date: 2026-10-28. Reviewer: `/root/mixed_current`, a separate worker from
the author. This is mathematical reconstruction, not formal verification.

CANDIDATE_VERSION: `entropy_approximation_angular_remainder_entropy.md`,
Git blob `80f27c89b8ba4381093aac254b18ec0273b12e6d`.

DEPENDENCIES_READ: the complete candidate; `angular_entropy.md`, blob
`afbb41377b07fb255b50a9f6ea2f25b41e82cfcc`, in particular AE4--AE5;
`entropy_approximation_square_dini.md`, blob
`c768eb6483a15983af4500de266b21f73296f129`, and its independent audit;
the complete `scalar_entropy.md`, fetched from the repository, blob
`b38f928464bd6784d3904bd2f47507a0cd29cb7c`; and RCE, including the
previously independently reconstructed conditional-restart argument.
The external score source was reopened independently below.

SCOPE: ARE1--ARE6, including predictable angular references, an arbitrary
bounded deterministic time/increment correction, the actual-law remainder
payment, and deterministic-restart communication under a uniform global
logarithmic row budget. The separate angular constrained-realization and
classical compactness arguments are not part of this audit. No assertion
for arbitrary unrestricted radial oscillations is made.

VERDICT: **NO_GAP_FOUND** in this scope.

## 1. One smoother and one actual prior suffice

At a fixed physical time let mu be the actual phase law, and use the
triangular convolution with exponent

    Phi_h = c int_0^h (1-s/h) psi_s ds,  c=lambda_0/2.

The exact scalar commutator is an identity for every bounded even
coefficient family k(z,w), not just coefficients independent of w:
the convolved flux at each w is S_h(k_w mu). Subtracting the constant
c leaves the positive auxiliary generator M_h. Thus the actual smoothed
forward equation has the same positive M_h term as SE9, while its
physical jump part uses B_w=S_h((k_w-c)mu)/p_h. Pointwise,

    lambda_0/2 <= B_w <= Lambda_0-c.

For each w, SE10 applies to B_w at the two observation endpoints. After
the symmetric physical jump integration it bounds the adverse term by
a fixed multiple of

    N_w = int min(p_h(z),p_h(z+(0,w))) |Delta B_w|^2 dz.

This is an exact full-kernel entropy calculation. It does not sum
separate entropy identities for a possibly nonpositive angular part or
remainder. The positivity needed by the scalar pair inequality belongs
to the full actual multiplier.

The identity B_w=B_theta^ang+d(t,w)+R_w is exact because d is constant
in the latent phase variable. Hence its conditional mean is d itself,
and its observation displacement vanishes identically. In particular,
neither increment regularity of d nor a derivative of d in physical
time enters. The elementary two-square bound now splits N_w into only
the angular and residual paired energies.

## 2. The angular payment is genuinely integrated across scales

For fixed theta and physical time, A(z,theta)-c is a single bounded
label for all radial increments. Adding one constant if necessary puts
it in a nonnegative bounded interval without changing any displacement.
The posterior second moment R_theta,h is nonincreasing in h.

I reconstructed the fragile long-jump part of AE4. For
r in [2^j h^(1/sigma),2^(j+1)h^(1/sigma)), put
ell=4*2^(j sigma)*h. The increment from S_h to S_ell contains the fixed
positive kinetic-stable density extracted on shear times
[ell/4,ell/2]. Its overlap with a vertical shift of length r has one
positive lower bound after kinetic scaling. The elementary common-
observation variance identity therefore bounds the paired displacement
by C(R_theta,h-R_theta,ell). The radial integral over the shell costs
C h^(-1)2^(-j sigma). Finally,

    int_epsilon^1 (R_h-R_(A h)) dh/h
       <= (sup R-inf R) log A.

The sum of 2^(-j sigma)(1+j) converges for every sigma>0. This proves
the integrated long-jump bound without an instantaneous directional
energy comparison. The short-jump comparison uses the local density
ratio and the scalar two-edge shear estimate; its integral is bounded
by the same posterior variance drop. Integrating over the finite
sphere yields the stated angular constant, independently of angular
regularity or the number of distinct angular labels.

## 3. The residual lemma applies to this triangular smoother

The source checked independently on this date is Hou--Zhang,
*Heat kernel estimates for nonlocal kinetic operators*,
https://arxiv.org/html/2410.18614v2 , Theorem 1.1, equations (1.13)--(1.14),
and Remark 1.3. For the constant isotropic kernel their matched density
and first-derivative profiles give the global vertical logarithmic score.
The triangular exponent contains

    (c/2) int_0^(h/2) psi_s ds.

This is a reflected constant kinetic-stable law. Fixed amplitude
rescaling and reflection preserve its vertical score bound, and
convolution with the remaining probability law preserves

    |grad_v g_h| <= C h^(-1/sigma) g_h.

No variable-base or time-dependent extension of the external theorem
is used. The source itself distinguishes that further extension.

For the actual fixed label r_w and posterior R_w, differentiation under
the additive observation gives a covariance with this bounded score.
Thus

    int p_h |grad_v R_w|^2
       <= C h^(-2/sigma) int |r_w|^2 dmu.

For a shift shorter than a fixed multiple of h^(1/sigma), the same
score bounds the density ratio all along the segment. The fundamental
theorem of calculus and Cauchy--Schwarz pay the paired displacement
by C|w|^2 h^(-2/sigma) times the original label second moment.
For every shift, Jensen gives the bound 4 int |r_w|^2 dmu. Combining
the two regimes gives ARE4.2 with a structural constant, including
the harmless intermediate cutoff interval when the score constant
is greater than one.

For 0<u<=1 the exact scale integral is

    int_0^1 min(1,u^2 h^(-2/sigma)) dh
      = u^sigma + sigma/(2-sigma) (u^sigma-u^2).

For u>=1 it is at most one. Tonelli therefore gives precisely E_R,
with its critical logarithmic weight near zero. It does not replace
that weight by the finite Levy weight. The label r_w remains fixed
while h is integrated, and the physical increment w is not replaced
by an independent auxiliary mark.

## 4. The entropy rectangle and weak-law passage

For each positive lower smoothing cutoff, the full convolved physical
generator belongs to L1 uniformly in physical time: centered small
increments use L1 second velocity derivatives, and large increments
use L1 mass. The full coefficient and all component labels are bounded.
The transport commutator and the characteristic L1 chain rule of SE3
therefore apply. The positive convex entropy
Psi(p)=(1+p)log(1+p) used in SE10--SE15 is particularly convenient:
its derivative is bounded on the range of each fixed smoothed density,
and its terminal physical-time edge is nonnegative.

Inserting the preceding coefficient payments gives an error bounded
by C(T+E_R), uniformly in the lower cutoff. The initial smoothing edge
is integrable because ||g_h||_infinity<=C h^(-d(1+2/sigma)); the h=1
edge is uniformly bounded. The auxiliary derivative satisfies
-partial_h H=E_B<=E_M. The exact SE15 rectangle therefore gives a
uniform bound for int_0^T H(p_epsilon(t))dt. This also bounds
int p_epsilon log_+p_epsilon, as asserted in ARE1.

The approximate-identity passage and local uniform integrability give
absolute continuity of the actual phase occupation and the stated
entropy bound. No replacement path law or factorization of the angular
baseline has been inserted. The candidate's finite initial moment
assumption is sufficient; the positive SE entropy route above does not
need a negative-entropy estimate.

## 5. Predictable averaging, dilation, and restart communication

An angular field can be conditionally averaged as a random variable in
the separable space L2 of the finite sphere. Its uniform pointwise bound
and antipodal symmetry are closed convex constraints, hence are retained
by conditional expectation. It stays independent of jump radius. Under
the pathwise global row bound, r is a bounded random variable in the
separable Hilbert space L2(|w|^(-d)dw); conditional Jensen preserves its
norm bound. For the weaker ARE1 integrated budget one instead uses
the corresponding weighted L2 space on the finite physical-time interval.
Joint versions give the same actual forward equation. None of these
averages asserts that the pathwise compensator has become Markovian.

Conditioning on a positive F_s event at a deterministic restart time
preserves the future characteristics and the pointwise row bound. Its
angular L-infinity and residual Hilbert bounds acquire no factor
1/P(E). Compact conditional initial support supplies the fixed normalized
integrability data. Under kinetic dilation w->r w, theta is unchanged,
d becomes the equally bounded deterministic d(s+r^sigma u,rw), and
the global logarithmic residual norm is invariant.

Consequently ARE supplies the uniform conditional occupation small-set
estimate needed in RCE3--RCE4. Those steps use only deterministic times:
choose the entropy threshold and bad-volume tolerance first, take a
kinetic density cylinder of the positive tag-one occupation set, and
use TFS to enter its quarter box with tag zero at its deterministic
left endpoint. Conditional confinement and small-set control force
positive tag-zero occupation in the tag-one set, contradicting exact
all-time spatial visibility.

For LSP removal, d(w)=-J(w)/nu_sigma(w) is bounded, even, and
deterministic. Its observation displacement is exactly zero, and no
global logarithmic square norm of this correction is charged. The
actual residual lower bound lambda/2, not positivity of a separate
summand, supplies the needed pair inequality, confinement, and TFS.

ISSUES: no material repair requested. The conclusion remains an explicit
angular-reference plus critical-remainder theorem. A row-window or
unrestricted classical Holder conclusion needs its separate realization
and compactness inputs; this audit does not infer them from ARE alone.
