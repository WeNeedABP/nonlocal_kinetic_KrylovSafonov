# Independent reconstruction of a full-activity posterior-energy inequality

Date: 2026-10-26. Author/reconstructor:
`/root/alternative_analysis/flatness_independent`.
Status: auxiliary proof route reconstructed before the parent's candidate;
author checked, not yet an audit of a frozen candidate. The construction
and finite-annulus suppression route were supplied by
`/root/alternative_analysis`; the present note checks its moving-prior,
version, time-measurability, and background-law steps independently.

Complete source read: `relative_variance.md` RV1--8, local hash
`aef85ca0a5a0e1198420e3e0424600902d99b70e`. Also used are the explicit
SCI construction, phase-Markov continuation PMI, and exact marking DAC.
This resolves only an infinitesimal-energy interface on EXISTING fixed
SCI laws, not kinetic observability or the target estimate.

## PER1. Fixed actual law and a canonical posterior version

Fix a global phase-Markov SCI law with full additive stable baseline
and finite residual proposal rate mu. Its kernel K is the ACTUAL fixed
SCI kernel, not the raw measurable limit. Let I be a bounded initial
label, 0<=I<=1, and let p_t,q_t be the unconditional phase density and
I-colored density at t>0. Put eta_t=q_t/p_t and

    R(t)=int p_t eta_t^2.

SCI's last-PROPOSED-jump argument gives absolute continuity from every
initial phase. Moreover the event of NO residual proposals contributes
e^(-mu t) times the additive kinetic stable law. Its density is strictly
positive: condition on its stable Gaussian-mixture covariance, which
is positive definite almost surely by SCM, and average strictly positive
Gaussian densities. The inverse covariance moments also give a finite
density. Convolving any initial probability with this positive kernel
shows p_t>0 Lebesgue almost everywhere for every t>0.

Choose jointly measurable density versions and eta_t=q_t/p_t wherever
p_t>0, extended arbitrarily on the null remainder. No uniform positive
lower bound on p_t is asserted. Markov data processing makes R bounded
and nonincreasing. It may have a negative singular BV derivative.

## PER2. Suppressing one finite canonical channel

Let A=[a,b], 0<a<b<infinity, be a finite q-annulus including all sphere
directions. Its canonical clock has constant rate

    lambda_A=m(S)int_A nu(dq).

Let M_t^A be its normalized actual endpoint Markov channel, obtained by
averaging theta,q in the annulus and the fresh Gaussian endpoint mark.
Its receiving velocity law has a Lebesgue density, and its total mass
is one at every prestate. Thus its forward action contracts L1.

Define the no-annulus-event transition

    Q_(s,t)(z,B)=e^(lambda_A(t-s))
         P_z[Z_t in B, N_A((s,t])=0].

The deterministic-rate Poisson clock makes Q a probability kernel. The
marked phase construction gives its Chapman--Kolmogorov identity.
Q is the background with that finite channel suppressed; no alternative
raw rough process is being solved. Domination
Q_(s,t)<=e^(lambda_A(t-s))P_(s,t) preserves density laws, and

    ||Q_(s,t)-P_(s,t)||_(L1->L1)<=2lambda_A(t-s).

The actual SCI transition differs in the same norm from its additive
kinetic baseline by at most 2mu(t-s): use the NO PROPOSAL event, not a
last-accepted-event assertion. The additive kinetic semigroup is strongly
continuous on L1. Consequently Q has diagonal strong L1 continuity,
uniformly in the absolute starting time for each fixed L1 input. The
same is true of P.

The exact-one-event decomposition uses the marked law at a random
annulus arrival. This is justified here by the actual driving
Lévy/Poisson strong Markov property and the unique measurable finite
proposal recursion: fresh drivers after that stopping time determine
the future from the current phase and absolute time. Equivalently one
can derive the bounded-channel Duhamel decomposition. Deterministic-time
Markovity of a completely unspecified process would not alone be the
construction-level justification being used.

## PER3. One-event densities converge at common good times

For a fixed physical time r and interval length d>0, let

    p_(0,d)=p_r Q_(r,r+d),
    p_(1,d)=(1/d)int_r^(r+d)
                    p_r Q_(r,u) M_u^A Q_(u,r+d) du,

and define q_(0,d),q_(1,d) identically from q_r. They are the conditional
zero-event and exactly-one-event state/color densities. Their weights
in the actual interval law are e^(-lambda_A d) and
lambda_A d e^(-lambda_A d); the remaining probability is O(d^2).

The map u->M_u^A f is strongly measurable and bounded in L1 for every
fixed f: its kernel is jointly Borel and L1 is separable. Select a
countable dense family of L1 inputs and take common right-sided Bochner
Lebesgue points. L1 contraction extends the resulting property to EVERY
L1 input at the same good time r. In particular it applies to p_r,q_r,
even though those inputs depend on r.

At such an r, the uniform diagonal strong continuity of Q and the
Lebesgue-point property give

    (p_(0,d),q_(0,d))->(p_r,q_r),
    (p_(1,d),q_(1,d))->(p_r M_r^A,q_r M_r^A)

in L1 as d decreases to zero. To check the second statement, first
remove Q_(r,u) by contraction, replace M_u^A p_r by M_r^A p_r in its
averaged L1 norm, and then remove Q_(u,r+d) on this fixed limiting
input. This needs no pointwise temporal continuity of the coefficients.

## PER4. Moving-base mixture derivative

Suppose (p_(0,d),q_(0,d))->(p,q) and
(p_(1,d),q_(1,d))->(p_1,q_1) in L1, with 0<=q_j<=p_j and p>0 a.e.
For beta_d->0 form the two-component mixture. With m_j=q_j/p_j,
the exact perspective expansion has remainder

    beta_d^2 int p_(1,d)^2(m_(1,d)-m_(0,d))^2
                       /[(1-beta_d)p_(0,d)+beta_d p_(1,d)].

After division by beta_d this is bounded pointwise by p_(1,d), because
both posteriors lie in [0,1]. Every sequence has a subsequence along
which all densities converge almost everywhere. Since the limiting p
is positive, the divided remainder tends to zero pointwise on that
subsequence. L1 convergence of p_(1,d) supplies uniform integrability,
so its integral tends to zero. This proves the full limit by the
subsequence criterion.

The first variation also converges: m_(0,d)->q/p a.e along the same
subsequences, bounded by one; post-densities converge in L1 and therefore
their weighted posterior pairings converge. The pre-entropy converges
by the perspective L1 Lipschitz inequality. Thus the limiting derivative
is the ordinary first variation at the POSITIVE limiting prior, not at
an arbitrarily frozen approximate ratio.

## PER5. Differential inequality and full same-law exhaustion

Apply PER4 with beta_d=lambda_A d/(1+lambda_A d). The at-least-two-event
part changes the entropy by O(d^2), since its mass is O(d^2) and the
perspective is L1 Lipschitz. The background contracts R by RV1. Hence

    limsup_(d down to0) [R(r+d)-R(r)]/d
       <=lambda_A T(p_r,q_r;M_r^A).

Putting the adjoint channel back onto the bounded posterior test gives
the exact finite-rate cancellation

    lambda_A T=-int p_r(z)K_A(r,z,dz')
                                   |eta_r(z')-eta_r(z)|^2.

Its receiving measure p_r K_A is absolutely continuous in phase: the
position marginal is already Lebesgue absolutely continuous and the
channel has a velocity density. Thus all posterior versions differing
on a Lebesgue-null set give the SAME energy. This is the version issue
left conditional in RV2/RV3 for general singular laws.

At almost every time where the monotone R is differentiable and PER3
holds, R'(r)<=-E_A(r). Its singular BV derivative is nonpositive.
Therefore for 0<s<t,

    int_s^t E_A(r)dr<=R(s)-R(t).

Take a nested countable family of canonical annuli exhausting q>0.
The actual p_r and eta_r NEVER change in this passage; only the proof's
suppressed finite channel changes. Exact DAC disintegration and monotone
convergence then yield

    int_s^t dr int p_r(z)int K(r,z,dz')
                      |eta_r(z')-eta_r(z)|^2
                                         <=R(s)-R(t). (PER5.1)

The outgoing null-set issue is likewise removed by this countable
annulus exhaustion. Letting s decrease to zero gives an inequality
with R(0)-R(t), using positivity of the energy and R(s)<=R(0); no
density at the initial singular law is required.

This is an INEQUALITY on one existing full-activity fixed SCI law. It
claims neither equality of the derivative, absence of a singular
dissipation part, convergence of re-solved laws, nor a raw measurable
martingale problem. It makes RV3/RV8 available with the specified actual
posterior version. The quantitative kinetic spatial-observability step
remains unproved.
