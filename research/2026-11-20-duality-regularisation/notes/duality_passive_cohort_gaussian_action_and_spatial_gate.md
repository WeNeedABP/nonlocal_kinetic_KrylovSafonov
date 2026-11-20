# Passive cohort affinity: an exact original-state Gaussian action and the spatial gate

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **PCA34**, version 2.
Status: finite-stage common-Markov theorem and native scalar consequences.
No spatial occupation lower bound or target resolution is claimed.

Exact inputs read in full are ODP32,
`research/2026-11-19-morning-continuation/notes/alternative_original_drift_preserving_feedback_history.md`,
blob **9edd85a43b8cd33bbb186cfeefc1c6de509875ac**, and ZDH32,
`native_zero_birth_drift_preserving_exponential_history.md`, blob
**5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78**. ZDH16 already proves
an upper bound for the common part of original-position occupations
and explicitly leaves their communication lower bound open. This note
does not rename that open gate a solution. Its additional statements
are a passive-label approximation and an all-scale Gaussian Hellinger
action on the actual physical Markov law, with no observer frame.

## 1. Precisely where the common Markov premise is available

At a fixed classical ODP stage, its renewal construction produces a
deterministic self-consistent marginal flow M. FREEZE that entire flow.
The accepted row q_M(t,z,w) is then a Borel function of the current
time, phase and mark. The actual process consists of the full additive
constant-ell kinetic stable baseline and finitely many independent
proposals, accepted by `(q_M-ell)/Lambda` on the fixed annulus. The
immutable entrance label I is not used in acceptance.

Starting from any current phase at any deterministic time, the same
already-frozen Borel acceptance rule and the future independent drivers
define a common time-inhomogeneous Markov transition family. This is
the usual interlacing construction: between the finitely many proposals
the additive kinetic baseline has independent increments, and each
proposal uses only its current state and independent mark. In
particular BOTH original entrance cohorts use the same transitions.
One does not solve a new feedback fixed point after changing the initial
state or after conditioning on I.

The same statement is not automatic for a common predictable row with
arbitrary history dependence, or for an unspecified limiting martingale
problem. This note asserts no Markov selection theorem for such a law.
All native estimates below are obtained from the genuine finite-stage
families and a scalar j-first passage.

The constant baseline contains a structural common Gaussian-subordinator
component. Write its generator as

    L_t=L_t^rest+c_G int_0^infty (P_Q^v-I)nu_a(dQ),
    nu_a(dQ)=c_a Q^(-1-a)dQ,   a=sigma/2,
    P_Q^v=convolution in v with gamma_(kappa Q),     (PCA1)

where all covariances in this note are ACTUAL covariances and c_G,
kappa>0 are fixed structural constants. The rest is still a positive
Markov generator. One can take a strict fraction of the constant
baseline, leaving a positive baseline in the rest. This is a physical
row decomposition; no Gaussian observation and no clock revelation is
being added to the state.

Removing one finite Q-band B from PCA1 leaves the same frozen finite
proposal acceptance rule and another additive baseline, hence an actual
residual Markov propagator R_(s,t). Removing the band does not prompt
a new posterior feedback or a new source law.

## 2. Native features approximate the passive entrance labels

Let

    nu_i(t)=Law(Z_t; I=i),
    mu_t=nu_0(t)+nu_1(t),
    h(t)=H(nu_0(t),nu_1(t)),
    H(a,b)=int sqrt((da/dlambda)(db/dlambda))dlambda. (PCA2)

The affinity is independent of the dominating measure lambda and is
well defined for singular measures. The nu_i are passive subprobability
cohorts under the SAME original conservative Markov continuation.

Use the actual capped native features

    g_i(t,z)=[1+tau rho_M(H_i(t,z))]^(-p),
    epsilon=[1+tau rho_M(s_alpha/alpha)]^(-p).

Before the honest source exit the native same-state barrier gives

    g_0+g_1<=1+epsilon,
    sqrt(g_0 g_1)<=sqrt(epsilon).                   (PCA3)

Let f_i(t,dz)=g_i(t,z) Law(Z_t in dz, t<tau_j) be the LIVE feature
measure, and let e_j=P(tau_j<=T). Own-height Dynkin/Jensen gives,
uniformly for 0<=t<=T,

    E[1-g_I(t wedge tau_j,Z_(t wedge tau_j))]
       <=1-[1+tau(m_j^0+A_j t)]^(-p)
       <=p log[1+tau(m_j^0+A_j T)],                 (PCA4)

where m_j^0 tends to zero at fixed alpha. At a live point,
`|g_0-1_(I=0)|+|g_1-1_(I=1)|`
is at most `2(1-g_I)+epsilon`; at an exited point the removed passive
mass is at most one. Therefore, with the total-variation norm denoting
the integral absolute measure rather than half of it,

    sum_i ||nu_i(t)-f_i(t)||_TV
       <=delta_j:=2p log[1+tau(m_j^0+A_j T)]
                                      +epsilon+e_j. (PCA5)

This comparison uses the true stopped own height, not a zero receiving
value. It is equally valid after applying any common probability
observation to the two compared measures.

For subprobabilities, the elementary square-root inequality gives

    |H(a_0,a_1)-H(b_0,b_1)|
       <=sqrt(||a_0-b_0||_TV)+sqrt(||a_1-b_1||_TV).

Since H(f_0,f_1)<=sqrt(epsilon), PCA5 proves

    sup_(0<=t<=T) h(t)<=sqrt(epsilon)+sqrt(2delta_j). (PCA6)

In every diagonal with p->0, p log(1/alpha)->infinity and cap M above
the native scale, this bound tends to zero after j tends to infinity.
The slower VSB diagonal is one option, but is not needed for PCA6.
The source boxes and true exits disappear first at each fixed native
parameter. No convergence of the path laws is invoked.

For the literal native fields there is a faster direct estimate that
does not use the inverse-power feature at all. Choose the actual
physical-state classifier `Ihat(t,z)=1_(W_j(t,z)>=1/2)`. The exact
identity

    alpha H_i=i+(1-2i)W_j+G_i+E_j,
    G_i>=-c0 alpha,       E_j>=0

shows that a LIVE wrong decision forces

    H_I(t,Z_t)>=(1/2-c0 alpha)/alpha=:L_alpha^bad.

The honest own-height mean therefore bounds its total error e(t) by

    e(t)<= [m_j^0+A_j t]/L_alpha^bad+e_j.           (PCA6a)

For any classifier with error components
`e0=nu_0({Ihat=1})` and `e1=nu_1({Ihat=0})`, Cauchy--Schwarz on
the two decision sets gives

    h(t)<=sqrt(e0 nu_1({Ihat=1}))
                    +sqrt(e1 nu_0({Ihat=0}))
         <=sqrt(e(t)[1-e(t)])<=sqrt(e(t)).           (PCA6b)

Thus, for every fixed T and small alpha,

    limsup_j sup_(0<=t<=T) h(t)<=C sqrt(alpha A T). (PCA6c)

The original ODP/ZDH fidelity is already a saved resource; the new
use below is its ALL-SCALE passive Gaussian-action consequence. The
conservative continuation after exit is still included in nu_i, and
its entire probability is explicitly charged in PCA6a. No source
validity outside the actual box is assumed.

## 3. Last-jump Duhamel retains a positive physical Gaussian action

Fix a finite band B with `0<nu_a(B)<infinity` and let

    lambda_B=c_G nu_a(B),
    P_B=(1/nu_a(B))int_B P_Q^v nu_a(dQ).

The B-branch is a constant-rate compound Poisson component independent
of the other driving noises. The genuine last-B-jump decomposition is

    nu_i(t)=exp[-lambda_B(t-s)] R_(s,t)nu_i(s)
       +int_s^t exp[-lambda_B(t-u)]
                         R_(u,t)[lambda_B P_B nu_i(u)]du. (PCA7)

This is an identity of finite measures. The deterministic row remains
the same frozen q_M. Future no-B evolution is exactly the residual
Markov propagator R; no conditional Gaussian density of the original
phase law is asserted.

Affinity is homogeneous and concave in a pair of measures, and every
common Markov kernel increases it by Cauchy--Schwarz. Applying those
two facts to PCA7 yields, for every s<t,

    h(t)>=exp[-lambda_B(t-s)]h(s)
       +int_s^t exp[-lambda_B(t-u)]lambda_B
                                    H(P_B nu_0(u),P_B nu_1(u))du.

Equivalently, `exp(lambda_B t)h(t)` minus the displayed primitive is
nondecreasing. Thus, as a distributional measure inequality,

    dh(t)>=c_G int_B
         [H(P_Q^v nu_0(t),P_Q^v nu_1(t))-h(t)]nu_a(dQ)dt. (PCA8)

The last step uses concavity once more inside P_B. Separately, the
full original Markov family shows h(t) is nondecreasing. No derivative
of a singular physical density is needed.

The integrand in PCA8 is nonnegative for every Q by Markov data
processing. Increasing finite bands to (0,infinity) and using monotone
convergence gives the exact ALL-SCALE estimate

    c_G int_0^T int_0^infty
       [H(P_Q^v nu_0(t),P_Q^v nu_1(t))-h(t)]nu_a(dQ)dt
                           <=h(T)-h(0).             (PCA9)

For the two distinct native birth anchors h(0)=0. Combining PCA6 and
PCA9 shows that the complete physical Gaussian velocity heat gain
tends to zero on the SAME actual finite-stage family. This is an
action of passive cohort measures. It is not FCH's action of the
arithmetic-height/clock observer and is not substituted into that
rectangle without a further comparison.

For the literal native family PCA6c strengthens this conclusion to
an `O(sqrt(alpha A T))` bound after the classical limit, independently
of the power/cap diagonal.

## 4. A quantitative original-position consequence

Fix a velocity core |v|<=V and define spatial submeasures

    rho_i^V(t,dx)=nu_i(t,dx x {|v|<=V}).

Choose a fixed Q0 comparable to `1+V^2/kappa` and restrict Q to
`[Q0,2Q0]`. For every |v|<=V, the Gaussian kernel
`gamma_(kappa Q)(y-v)` dominates a structural positive multiple of
one common centered Gaussian density. Disintegrating the two core
measures over their spatial marginals therefore gives

    H(P_Q^v nu_0(t),P_Q^v nu_1(t))
                          >=c_d H(rho_0^V(t),rho_1^V(t)) (PCA10)

uniformly on that band. For example compare the kernel with covariance
`(kappa Q0/2)I`: the elementary Gaussian ratio lower bound is uniform
because Q/Q0 is bounded and |v|^2/(kappa Q0) is bounded.

Let lambda_0=c_G nu_a([Q0,2Q0]). PCA8--10 imply

    int_0^T H(rho_0^V(t),rho_1^V(t))dt
       <=[h(T)-h(0)+lambda_0 int_0^T h(t)dt]
                                             /(c_d lambda_0). (PCA11)

Thus the actual time-retaining original-position occupations have
vanishing Hellinger common mass on every fixed velocity core. Both
occupations retain positive total mass for V sufficiently large by
the original upper-row moment bound and the positive anchor weights.
Positive masses alone do not contradict PCA11.

## 5. Exact remaining kinetic obligation

The needed new input is a positive, structural lower bound for the
left side of PCA11 on these SAME finite-stage original laws, or an
equivalent kinetic no-segregation statement using their actual source
and transport. ZDH16 left the corresponding original-position common-
part gate open. PCA9 strengthens the available upper information to a
complete passive Gaussian velocity action but does not prove the lower
bound.

In particular one may not infer the lower bound from phase tightness,
from a common spatial support, from positivity after an unrelated
phase Gaussian observer, or from weak convergence of the occupations.
Affinity is upper semicontinuous under weak convergence; disjoint
fine-scale populations can converge to a common measure. A genuine
spatial regularisation/transport estimate is still required.

The next concrete test is to combine PCA9 with the original kinetic
transport identity in a source-relative averaging or duality estimate.
Any such estimate must keep the actual physical carrier and the fixed-
stage Markov construction above. This is a precise surviving route,
not an asserted density of a merely measurable limiting generator.

Version 1, exact blob bf9c38ce90c06044bf4856179254c2be683aad0d, is
preserved under `../versions/duality_passive_cohort_gaussian_action_and_spatial_gate_bf9c38c.md`.
Version 2 adds only the literal native classifier estimate PCA6a--c.
