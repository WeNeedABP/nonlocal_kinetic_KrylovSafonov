# Full-kernel posterior energy on one existing SCI Markov law

Date: 2026-10-26. Author: `/root/alternative_analysis`.
Status: complete auxiliary candidate; author checked, separate review
requested. The conclusion is an integrated DISSIPATION INEQUALITY, not an
assertion of an unproved full-rate equality or a target Holder theorem.

The actual law and posterior remain fixed while finite clock annuli are
exhausted. There is no weak limit of different rough forward laws or their
ratios. This supplies the infinite-activity interface needed by RV3/RV6
for each existing original SCI approximation.

Complete sources read: `relative_variance.md` (RV1--RV8),
`steering_classical_interface_20261026.md` (SCI), DAC, SCM, LUC, and ILE.
RV1 already contains the Markov/Pythagoras identity. RV2 proves the energy
identity for finite activity and leaves its full-activity extension
conditional. The new content below is the one-sided full-kernel energy
constraint on the concrete SCI law, including its posterior version issue.

## OPE1. Statement and the fixed actual law

Fix an original physical increment cutoff epsilon>0. Globally extend the
admitted even coefficient k into [lambda,Lambda], with no dependence on
the initial color or a dead flag, and use SCI's single kernel

    K_r(z,w)=[lambda+(k_r(z,w)-lambda)1_(|w|>=epsilon)]
                                                   |w|^(-d-sigma),
    sigma in (0,2), z=(y,v), Y'=V.                       (OPE1.1)

Run this ONE globally defined SCI law through all geometric exits and
re-entries. It is the full additive lambda-stable process interlaced with
finitely many residual proposals on each bounded time interval. Only an
auxiliary solution-color flag, if used elsewhere, is stopped. The phase
kernel itself is independent of that flag and of the initial label.

Let I in [0,1] be any bounded initial label, and let P_t be the actual
phase law and Q_t(E)=E[I 1_(Z_t in E)] its colored submeasure. For every
t>0 these have Lebesgue densities p_t>0 almost everywhere and 0<=q_t<=p_t,
as proved in OPE2. Define a joint Borel version

    eta_t(z)=q_t(z)/p_t(z),
    R(t)=int p_t eta_t^2=E[(E[I|Z_t])^2].                (OPE1.2)

Then for every 0<s<t,

    int_s^t dr int dy dv p_r(y,v)
          int dw K_r(y,v,w)|eta_r(y,v+w)-eta_r(y,v)|^2
                                      <=R(s)-R(t).      (OPE1.3)

The inequality also holds from s=0 with the right side R(0)-R(t), where
R(0)=E[(E[I|Z_0])^2], even if the initial laws are singular. No smoothness
of eta and no original backward equation for eta are assumed. Equality
is not established by this argument; an additional nonnegative entropy
loss is not excluded.

The constant is exactly one. Although several construction bounds below
depend on the fixed epsilon, no such constant enters (OPE1.3). The kernel
in its left side is the SAME full-baseline SCI kernel (OPE1.1), including
all small increments. No law is re-solved when the posterior energy
annulus is enlarged.

## OPE2. Positive phase densities and L1 continuity

The additive kinetic stable endpoint has a strictly positive density.
One elementary proof uses the directional Gaussian clock with intensity
lambda m(dtheta)nu(dq). Given its clock, the centered endpoint is Gaussian
with finite covariance int_0^t q(u theta,theta)(u theta,theta)^T N.
Reflection of the spatial coordinates identifies SCM's positive covariance;
it is positive definite almost surely and has every inverse eigenvalue
moment. Its conditional density is positive everywhere, and averaging gives
a finite positive density g_t. Finiteness follows from the determinant
inverse moment. This proves positivity without a phase moment assumption.

Let mu_epsilon be SCI's finite rate of residual PROPOSALS. The event of
no such proposals up to t has probability exp(-mu_epsilon t), independent
of the additive noise and the initial law. On it the law is exactly the
additive kinetic evolution of the initial law. Thus the actual phase law
dominates a strictly positive density

    exp(-mu_epsilon t) int g_t(z-F_t z_0)P_0(dz_0),
    F_t(y,v)=(y+t v,v).                                 (OPE2.1)

All remaining parts are absolutely continuous as in SCI2: condition on
the entire finite PROPOSED-jump schedule; after its last proposed time
there is a positive additive interval independent of the past. Rejected
proposals must be included. Therefore P_t is fully absolutely continuous,
not merely partly so; q_t has a density because Q_t<=P_t. Their canonical
ratio is consequently specified Lebesgue almost everywhere for t>0.

The SCI transition operators preserve L1 densities and are strongly
continuous there, uniformly over starting times for one fixed input and
small elapsed times. Indeed the additive kinetic semigroup is strongly
continuous on L1, by its affine volume-preserving flow and stable
approximate identity. The probability of any residual proposal on an
interval of length d is <=mu_epsilon d. Coupling with the additive path
on the complement gives, in L1 operator norm,

    ||S_(r,r+d)^*-S_d^(0)*||<=2 mu_epsilon d.            (OPE2.2)

Thus the required continuity uses no time continuity of k. The equivalent
bounded strongly measurable L1 perturbation/Dyson expansion of SCI also
gives strong continuity of p_r,q_r on every positive time interval and a
jointly measurable density version.

Since p_r>0 almost everywhere, eta has a unique Lebesgue-a.e. class.
Different Borel choices on null sets give the same outgoing energy in
(OPE1.3): source integration is against p_r dy dv, and receiving integration
is against the velocity density K_r(y,v,w)dw. Fubini in (r,y,v,v') away
from the diagonal, followed by monotone convergence, removes the version
ambiguity specifically identified in RV3/RV8. No statement about a uniform
positive lower density as epsilon varies is made or used.

## OPE3. Suppress one finite current annulus, on the same actual law

Use the exact canonical directional marking of DAC for the fixed SCI
kernel. Fix 0<a<b<infinity and let A=[a,b] be a clock-q annulus, with all
directions retained. Its deterministic rate is

    lambda_A=m(S^(d-1)) int_A nu(dq)<infinity.

Let N_A count these actual marked jumps. Its predictable intensity is the
constant lambda_A in the full enlarged causal physical filtration. The
canonical maps depend on the current phase and absolute time only. Thus
the marked phase family is Markov. For completeness its stopping-time
property here comes from the explicit SCI construction: the jointly
driving additive Levy noise and finite proposal PRM, enlarged by independent
marks at their own atoms, have fresh increments after stopping times;
the finite measurable proposal recursion reconstructs the future from
the current phase and absolute time. This is not an inference of strong
Markovity from an arbitrary weak Markov family.

Define the normalized no-A transition by

    Q_(r,s)phi(z)=exp(lambda_A(s-r))
            E_(r,z)[1_(N_A(r,s]=0) phi(Z_s)].            (OPE3.1)

The Poisson no-event probability is exp(-lambda_A(s-r)) independently of
the starting history, so Q is a probability transition. Multiplicativity
of the no-event indicator and the marked Markov property give its
Chapman--Kolmogorov identity. It is a legitimate background evolution,
constructed from the SAME actual law by a bounded-window likelihood.
In particular RV1's information contraction applies to Q.

Its positive kernel is dominated by exp(lambda_A(s-r))S_(r,s), so it
preserves L1 densities. Splitting the original law by whether an A event
occurs gives

    ||Q_(r,r+d)^*-S_(r,r+d)^*||_(L1->L1)
        <=2(1-exp(-lambda_A d))<=2lambda_A d.            (OPE3.2)

Together with (OPE2.2), this proves the small-time L1 continuity of Q,
uniformly in starting times for every fixed L1 input.

Let M_r be the normalized endpoint channel of one A event:

    M_r phi(z)=lambda_A^(-1)int_S m(dtheta)int_A nu(dq)
                           E phi(z+e_theta T_(r,z,theta)(sqrt(q)G)).

It has a measurable velocity density K_A(r,z,w)/lambda_A, with
0<=K_A<=K and int K_A dw=lambda_A. Angular integration is essential for
the full velocity density; the position coordinate is retained. Therefore
M_r^* is a contraction on L1 phase densities. It is strongly measurable
in r, by the joint Borel kernel and separability of L1. No spatial or
velocity regularity of its coefficients is required.

## OPE4. The exact zero/one-event expansion

Fix a positive time r and initial density pair (p,q)=(p_r,q_r).
Over [r,r+d], the zero-A-event contribution is exp(-lambda_A d) times
the pair

    (p_0^d,q_0^d)=(Q_(r,r+d)^*p,Q_(r,r+d)^*q).

Conditioning on exactly one A event gives its normalized pair

    (p_1^d,q_1^d)=(1/d)int_r^(r+d)
       Q_(u,r+d)^* M_u^* Q_(r,u)^*(p,q)du.              (OPE4.1)

This is the actual marked-process interlacing at its unique event,
including the independent current Gaussian endpoint and no further A
event. The strong stopping-time reconstruction in OPE3, or the first-event
compensator/Duhamel identity, justifies this formula. Its probability is
lambda_A d exp(-lambda_A d). Two or more events have total probability
O(lambda_A^2 d^2). All component pairs remain in the cone 0<=q_j<=p_j.

At a common full-measure set of times r,

    (p_0^d,q_0^d)->(p,q),
    (p_1^d,q_1^d)->(M_r^*p,M_r^*q) in L1 as d->0.     (OPE4.2)

Here is the measurable-time detail. Choose a countable dense set of L1
inputs. For every input in that set, the Bochner function u->M_u^*g
has norm-Lebesgue points almost everywhere. Intersect these countably many
full-measure sets. Contraction extends the same averaged continuity to
EVERY fixed L1 input at each remaining r, hence to its actual p_r,q_r.
The two Q factors in (OPE4.1) converge to the identity uniformly in their
short intervals for fixed inputs by (OPE3.2). For the varying middle input,
insert M_r^*p and use contraction plus its averaged Lebesgue-point bound.
This proves (OPE4.2), without selecting a time-continuous kernel version.

## OPE5. A moving-base mixture derivative lemma

Write Phi(p,q)=int q^2/p, with 0<=q<=p, and let p>0 almost everywhere.
Suppose pairs (p_0^d,q_0^d)->(p,q) and
(p_1^d,q_1^d)->(p_1,q_1) in L1, with each p_j^d a probability density.
For beta_d->0+, form their mixture with weights 1-beta_d,beta_d. Then

    [Phi(mixture)-Phi(p_0^d,q_0^d)]/beta_d
       ->int [2eta(q_1-q)-eta^2(p_1-p)], eta=q/p.       (OPE5.1)

This does not require a uniform lower bound for p. To prove it set
m_0^d=q_0^d/p_0^d, arbitrarily zero where p_0^d=0. The exact perspective
expansion gives the finite-mixture first variation plus a nonnegative
remainder. Dividing the latter by beta_d bounds it pointwise by p_1^d:

    beta_d (q_1^d-m_0^d p_1^d)^2
          /[(1-beta_d)p_0^d+beta_d p_1^d] <=p_1^d.      (OPE5.2)

Along any sequence, take a further subsequence with almost-everywhere
convergence of the four L1 densities. Since p>0 a.e., the expression in
(OPE5.2) tends to zero a.e. The family p_1^d is uniformly integrable by
its L1 convergence, including tightness on the infinite Lebesgue space,
so the integrated remainder tends to zero. Equivalently, dominate the
minimum of the remainder and p_1 by p_1 and add ||p_1^d-p_1||_1. The same
subsequence has m_0^d->eta a.e.; boundedness of this ratio and convergence
of the density factors pass the linear first variation to the displayed
limit. Subsequence uniqueness proves (OPE5.1) for the full limit.

## OPE6. Annular dissipation from the undisclosed mixture

Normalize the sum of the zero- and one-event components in OPE4. Its
mixture parameter is beta_d=lambda_A d/(1+lambda_A d). The discarded
two-or-more-event component has mass O(d^2). The global perspective L1
Lipschitz estimate bounds its effect on entropy by O(d^2).

The background Q contracts Phi by RV1. Therefore (OPE4.2)--(OPE5.1)
give, at almost every r>0,

    limsup_(d down to0) [R(r+d)-R(r)]/d
       <=lambda_A int[2eta_r(M_r^*q_r-q_r)
                                -eta_r^2(M_r^*p_r-p_r)]. (OPE6.1)

It is essential that the finite Poisson event is NOT revealed to the
entropy observer. Its infinitesimal derivative is the first variation,
not the finite event entropy change; the difference is precisely the
favorable mixture defect already identified in UCE/UCF.

Because p_r>0 a.e. and M_r preserves Lebesgue densities, the same Borel
version eta_r is admissible both before and after the channel. Adjoint
pairing and the elementary square identity give exactly

    lambda_A int[2eta_r(M_r^*q_r-q_r)
                                -eta_r^2(M_r^*p_r-p_r)]
      =-int p_r(z)int K_A(r,z,w)
                           |eta_r(z+(0,w))-eta_r(z)|^2dw dz. (OPE6.2)

All annular terms are absolutely integrable, since K_A has total rate
lambda_A and the label is bounded. No detailed balance or pair symmetry
is used.

RV1 makes R nonincreasing, hence BV. It is continuous on positive times
by the L1 density continuity and the perspective Lipschitz bound. Its
derivative exists almost everywhere; (OPE6.1)--(OPE6.2) bound the absolutely
continuous part from above by minus the annular energy. Any remaining
singular part of dR is nonpositive. Integrating therefore gives

    int_s^t int p_r K_A |eta_r'-eta_r|^2<=R(s)-R(t).     (OPE6.3)

This argument does not assume that R is absolutely continuous or that
its entire loss is already represented by the annular energy.

## OPE7. Exhaust the clock on the SAME posterior, and apply RV

Take nested annuli A_n=[1/n,n], n>=2. Their exact nonnegative marginal kernels
increase to K under the directional Gaussian representation. Crucially
p_r,q_r,eta_r and R all remain the original actual full-clock objects;
only the finite channel tested in (OPE6.3) changes. Monotone convergence
therefore proves (OPE1.3). Sending s down to zero and using R(s)<=R(0)
gives the initial-time version for singular starts.

For equiprobable distinct point starts, R(0)=1/2. In the near-extremal
configuration, ILE's common alive-core predictor gives

    1/2-R(T)<=delta+P(rho<=T).

Consequently the ACTUAL full posterior energy obeys

    int_0^T int p_r Gamma_K(eta_r)
                              <=delta+P(rho<=T).        (OPE7.1)

The exit probability is a separate structural O(T) quantity, not O(delta).
The original solution is used only for this last upper bound on posterior
uncertainty; eta is not claimed to solve its backward PDE.

RV3's density-independent velocity-fiber estimate and RV8's pure-velocity
smoothing bound now apply to this canonical posterior for each fixed SCI
law, with their actual full-kernel energy paid by (OPE1.3). RV6 requires
only the inequality int energy<=R(0)-R(T), so its spatial-overlap reduction
also becomes valid at this fixed infinite-activity law. Its still-unproved
uniform spatial-overlap premise is not supplied here.

The proved gain is a concrete resolution of RV2's full-activity analytic
interface for the original approximating laws, at the inequality level.
It does not construct a limiting rough law, assert a full-rate equality,
give a cutoff-uniform phase density, control Gaussian-coarse information
monotonically, or settle the kinetic spatial observability obligation.
