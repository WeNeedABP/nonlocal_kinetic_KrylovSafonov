# A product Student background pays a Gaussian amplitude edge by mass

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: exact auxiliary observation estimate; independent audit requested.
It does not supply the physical time/amplitude rectangle or a spatial
current estimate. The spatial and velocity Student noises below are
INDEPENDENT; no shared mixing temperature is revealed.

## PSG1. A bounded-score background gives a mass Fisher bound

Let mu,nu be finite nonnegative phase measures with nu<=K mu and
N=mass(nu). Observe through the independent product noise

    B_(S,R)(x,v)=p_S^(d)(x) p_R^(d)(v),
    S,R>0,  D=diag(S^2 I_d,R^2 I_d),

where each Student factor has degree three. Any further common Gaussian
convolution G_C, C>=0, is allowed. Write m,n for the resulting pair,
r=n/m, and F=H_psi(m,n). The background kernel has

    |D^(1/2) grad log B_(S,R)|<=C_d.

Differentiating the background before the other convolutions passes
this same vector score bound to m and n (or to m+n when n vanishes).
Consequently |D^(1/2)grad r|<=2C_d r and the relative Fisher matrix
satisfies, as quadratic forms,

    J_psi=int m/(1+r) grad r tensor grad r
                         <=C_d N D^(-1).           (PSG1)

Indeed m r^2/(1+r)<=n. The estimate contains no relative entropy
and no ratio-cap factor. The finite cap is used to guarantee finite
entropy and straightforward differentiation, not in the displayed
constant.

If C1<=C2 are arbitrary Gaussian covariances, de Bruijn along
C1+t(C2-C1), with the background fixed, gives

    0<=F(C1)-F(C2)
         <=C_d N tr[D^(-1)(C2-C1)].                (PSG2)

The factor 1/2 from the Gaussian generator is included in C_d. The
bounded background scores, finite masses and cap justify integration
by parts with spatial cutoffs; alternatively the convex-truncation
argument of CLA applies. Semidefinite covariances are allowed because
the background already has a positive smooth full-phase density.

For CNP's normalized power p=1+b in (1,2), the same argument gives

    J_p<=C_d p(1+K)^b N D^(-1),
    0<=F_p(C1)-F_p(C2)
       <=C_d p(1+K)^b N tr[D^(-1)(C2-C1)].          (PSG3)

Here phi_p''(r)=p(1+r)^(b-1) and
m r^2(1+r)^(b-1)<=n(1+K)^b. Thus the capped near-log regime has
the same additive mass edge, with no 1/b or entropy multiplier.

## PSG2. The exact scale for the retained kinetic Gram

Let alpha=sigma/2 and use the lower-active clock with ages 0<a<ell,
intensity c da dq/q^(1+alpha), cutoff Q=Q0 ell^(2/sigma), and a finite
angular measure on unit directions. Its covariance is

    Sigma_ell=tau sum q (-a theta,theta)^tensor2.

Direct Campbell expectation gives

    E tr(D^(-1)Sigma_ell)
       <=C tau Q^(1-alpha)[ell^3/S^2+ell/R^2]
       =C tau[ell^(2+2/sigma)/S^2+ell^(2/sigma)/R^2]. (PSG4)

For S=ell^(1+1/sigma), a fixed Gaussian amplitude change
theta1->theta2>=theta1 therefore costs, by PSG2,

    E[F(theta1 Sigma_ell)-F(theta2 Sigma_ell)]
       <=C N (theta2-theta1)tau
                              [1+ell^(2/sigma)/R^2]. (PSG5)

If priors depend on the retained clock, PSG1--3 apply on each fiber
provided the SAME prior is used at both amplitudes. A uniform bound
N_C<=N_* then replaces N on the right of PSG5. In particular the
future-only terminal-Doob family has a bounded conditional recent
mass from its bounded accepted source rate and independence of the
future clock from the current past. No prior derivative in amplitude
is taken. For near-log powers multiply the bound by p(1+K)^b.

This is an ADDITIVE comparison of fine and coarse Gaussian amplitude
edges in the presence of the displayed product background. It is not
the false unrestricted relative-power Gaussian comparison without
that background. It also does not reveal either Student temperature.

## PSG3. Independent-noise entropy diagonal and exact limitation

For fixed h and fixed R, start from the physical pair already observed
by p_R in velocity. The extra independent spatial Student p_S and
the independent future Gaussian observation form a common Markov
observation. If S->0 and the future Gram tends to zero in probability,
data processing and measure-level lower semicontinuity give convergence
of the physical entropy to the fixed-rational-velocity entropy, even
for singular spatial priors. The cap provides the finite domination
needed to average over time and the future clock. The bounded terminal
Doob perturbations are then handled exactly as in FCL.

In particular S=ell^(1+1/sigma) has this correct entropy diagonal.
Independence of the x and v Student factors is material: a single
full-phase Student with a shared temperature does not follow by this
argument, because a vanishing x coordinate can still disclose its
temperature. Only the independent product is used here.

At a fixed lag, S is a fixed positive observation parameter. If a
future rectangle varies its auxiliary lag, it must either hold this
background fixed throughout that calculation (for example choose S
from its bottom lag before starting), or retain its explicit changing-
background derivative. PSG5 does not silently differentiate S(ell).
Nor does it replace the rectangle's coefficient potentials by entropy.

The physical rational spatial current still contains grad_x log(1+r).
The present background bounds that score by C/S at each positive S,
which diverges as ell->0. No signed current estimate uniform in that
limit, scale-difference telescope, or complete physical rectangle has
been proved by PSG1--5.

## PSG4. A fixed upper-q clock also has a mass edge

The scale-truncated choice is not necessary for this alternative
observation family. Keep ANY FIXED selected upper-q clock with
c1=int q nu_B(dq)<infinity. Then

    E tr(D^(-1)Sigma_ell)
              <=C tau c1[ell^3/S^2+ell/R^2].

Choose instead S=ell^(3/2). The Gaussian amplitude edge is uniformly
bounded by C tau c1 N(theta2-theta1)[1+ell/R^2], for every stable
order in the target. This spatial Student noise is larger than the
typical stable spatial scale when sigma<2, but still tends to zero
and has the same independent-noise entropy diagonal from PSG3.
The parameter S is again held fixed during each fixed-lag derivative.
No current estimate is asserted by this choice.
