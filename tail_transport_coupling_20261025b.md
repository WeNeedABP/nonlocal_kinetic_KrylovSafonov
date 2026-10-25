# Tail transport and Gaussian subordination give arbitrary inverse-spread powers

Date: 2026-10-25. Author: `/root/rank_spread`.
Status: complete auxiliary candidate, author checked; separate review requested.
Scalar physical velocity d=1, stable order 0<sigma<2. This constructs a
simultaneous-jump coupling with prescribed scalar marginals. It does not
preserve unconditional independence, prove projected occupation, or resolve
the original Holder estimate.

## TTC1. Exact scalar tail maps, with dimension-free constants

At any fixed state let K_i(w), i=1,...,N, be measurable even kernels with

    lambda |w|^(-1-sigma)<=K_i(w)<=Lambda |w|^(-1-sigma).

The kernels may depend predictably on the full joint state and history.
For r>0 define the increasing map T_i(r)>0 by

    integral_(T_i(r))^infinity K_i(w)dw = r^(-sigma)/sigma,

extend it oddly to the line, and set T_i(0)=0. The tail is continuous and
strictly decreasing onto (0,infinity), so this definition is unambiguous
and measurable in any measurable state parameters. Tail comparison gives

    lambda^(1/sigma) r<=T_i(r)<=Lambda^(1/sigma) r.  (TTC1.1)

The map and its inverse are locally absolutely continuous away from zero.
Differentiating the tail identity almost everywhere gives

    T_i'(r)=r^(-1-sigma)/K_i(T_i(r)),
    l<=T_i'<=L,
    l=lambda^((1+sigma)/sigma)/Lambda,
    L=Lambda^((1+sigma)/sigma)/lambda.               (TTC1.2)

The bounds extend to global bi-Lipschitz estimates through zero. In
particular T_i is odd, increasing, Lipschitz, and has zero mean under every
centered Gaussian. The pushforward of |r|^(-1-sigma)dr by T_i is exactly
K_i(w)dw. No smoothness of K_i is used.

Let G be a standard normal variable and put

    c_sigma=sqrt(pi)/(2^(sigma/2) Gamma((1+sigma)/2)).

Direct substitution u=w^2/(2q) proves

    c_sigma integral_0^infinity
       (2 pi q)^(-1/2) exp(-w^2/(2q)) q^(-1-sigma/2)dq
       =|w|^(-1-sigma).                            (TTC1.3)

Thus the scalar kernel is represented exactly by jumps
T_i(sqrt(q)G) mixed against c_sigma q^(-1-sigma/2)dq.

## TTC2. A genuine finite-rate coupled process and its marginal cutoff

Fix a>0. Use a common Poisson clock of intensity

    c_sigma 1_(q>=a) q^(-1-sigma/2)dq dt

with independent standard Gaussian marks G_1,...,G_N at every event. At
that event update every velocity simultaneously by

    V_i -> V_i+T_i(sqrt(q)G_i),

with each map frozen at the pre-jump state. Between events let X_i'=V_i.
The total event rate is 2c_sigma a^(-sigma/2)/sigma, independent of the
current state. Consequently this is an explicit nonexplosive finite-event
construction on each bounded time interval for arbitrary Borel state rules.
Every individual mark is finite almost surely, although moments may fail.

For a bounded test phi of only V_i, its generator is

    L_i^a phi(v)=c_sigma integral_a^infinity
       E[phi(v+T_i(sqrt(q)G))-phi(v)]q^(-1-sigma/2)dq.

Its marginal jump kernel K_i^a is even and satisfies 0<=K_i^a<=K_i. More
precisely, if j_a(r) is the Gaussian mixture in TTC1.3 restricted to q>=a
and j(r)=|r|^(-1-sigma), then, almost everywhere,

    K_i^a(w)=K_i(w) j_a(T_i^(-1)(w))/j(T_i^(-1)(w)). (TTC2.1)

This is a soft cutoff defined in the auxiliary clock q; it is not a hard
velocity-increment cutoff. For a globally bounded C2 test with bounded
second derivative, evenness and TTC1.2 yield

    |(L_i-L_i^a)phi|
       <=C_sigma L^2 a^(1-sigma/2) ||phi''||_infinity. (TTC2.2)

Indeed the centered second difference is at most
||phi''||_infinity L^2 q G^2, and integral_0^a q^(-sigma/2)dq is finite.
For a test C2 only on a compact velocity neighborhood, split at the distance
to its boundary. The Gaussian tail and |T_i(z)|<=L|z| give the same
vanishing local error, with the bounded exterior norm included. Thus smooth
classical test consistency does not require regularity of the state rule.

Oddness makes the first moment of each bounded symmetric truncation zero.
No compensating deterministic velocity drift is introduced. At finite a
the ordinary finite-rate jump generator is enough; no infinite-activity
martingale problem is silently constructed in this section.

## TTC3. Heat-martingale interpolation of one simultaneous jump

Freeze the pre-jump state and q. Let B_1,...,B_N be independent standard
Brownian motions on [0,1]. For 0<=s<=1 set

    M_i(s)=E[T_i(sqrt(q)B_i(1)) | B_i(s)].

Then M_i(0)=0 and M_i(1)=T_i(sqrt(q)G_i). The heat equation and the
Lipschitz derivative bounds give, for s<1,

    dM_i(s)=a_i(s,B_i(s))dB_i(s),
    l sqrt(q)<=a_i<=L sqrt(q).                     (TTC3.1)

One can first apply Ito below s=1, where the heat convolution is smooth,
and then pass to s=1 by L2 convergence. This is an auxiliary interpolation
of a single frozen jump, not physical evolution during which K_i is
re-evaluated. It avoids estimating an N-dimensional pushforward density
by a Jacobian ratio exponential in N.

Let P=I-N^(-1)11^T remove the mean, U=PV, and

    R_epsilon(V)=(epsilon^2+|PV|^2)^(1/2),
    Y_gamma(V)=R_epsilon(V)^(-gamma),  gamma>0.

With D=diag(a_1^2,...,a_N^2), Ito's formula gives the drift bound

    (1/2)tr(PDP D2 Y_gamma)
       <=-(gamma/2) q kappa_gamma R_epsilon^(-gamma-2),
    kappa_gamma=l^2(N-1)-(gamma+2)L^2.              (TTC3.2)

Here tr(PD)>=l^2 q(N-1), U^TDU<=L^2 q|U|^2, and |U|<=R_epsilon.
Therefore every scale-q averaged jump decreases Y_gamma whenever
kappa_gamma>0. The statement holds for every frozen collection of maps,
including maps depending on the entire pre-jump configuration.

## TTC4. Quantitative inverse-spread dissipation at every power

Fix beta>0 and take N so that

    l^2(N-1)>=2(beta+2)L^2.                        (TTC4.1)

For the interpolation in TTC3,

    E R_epsilon(V+M(s))^2
       <=R_epsilon(V)^2+NL^2 q s.

Jensen for z -> z^(-(beta+2)/2), integrated in TTC3.2, implies

    E Y_beta(V+J(q))-Y_beta(V)
       <=-(beta kappa_beta/2)q
          [R_epsilon(V)^2+NL^2 q]^(-(beta+2)/2).    (TTC4.2)

All scale-q contributions have the favorable sign. Integrate only over
q in [R_epsilon^2/N,2R_epsilon^2/N]. Since kappa_beta>=l^2(N-1)/2,
this proves, with c_beta>0 independent of N and epsilon,

    L_joint^a Y_beta
       <=-c_beta N^(sigma/2) R_epsilon^(-beta-sigma)
       if epsilon^2>=Na.                          (TTC4.3)

The constant depends on beta,sigma,l,L; for example the elementary factors
(1+2L^2)^(-(beta+2)/2), beta l^2, c_sigma, and
integral_1^2 z^(-sigma/2)dz give an explicit positive lower bound after
using (N-1)/N>=1/2. The displayed dependence is not claimed uniform in
beta. N needs to grow only linearly with beta at fixed l,L for the sign.

The condition epsilon^2>=Na ensures that the entire selected q annulus is
retained by the cutoff. In the uncut formal generator a=0 the pointwise
statement holds for every epsilon>0. If an actual full marked process with
the bounded-test Dynkin formula exists, the same assertion applies to it;
existence/identification for arbitrary measurable state rules is not inferred
from this sentence.

For the explicit finite-a process, bounded-test Dynkin and Jensen yield

    d/dt E Y_beta(V_t)
       <=-c_beta N^(sigma/2) (E Y_beta(V_t))^(1+sigma/beta).

Consequently, uniformly over the initial joint law and allowed predictable
state dependence,

    E (Na+|PV_t|^2)^(-beta/2)
       <=[c_beta N^(sigma/2)(sigma/beta)t]^(-beta/sigma),
       t>0.                                        (TTC4.4)

This is an arbitrary inverse-power estimate for the new simultaneous-jump
coupling. It does not contradict the beta<1 restriction for independent
single-coordinate jump laws: those are different joint generators.
At fixed a the process has a positive no-jump atom; epsilon must not be sent
to zero before a. Equation TTC4.4 keeps the required Na regularization.

## TTC5. High-power rank-crossing storage for the new coupling

Take N large enough for TTC4.1 at exponent beta+2, namely

    l^2(N-1)>=2(beta+4)L^2.                        (TTC5.1)

For any centered linear form ell of norm at most B, let

    h(V)=ell(PV)/R_epsilon^(beta+1).

The full simultaneous generator, not the individual-coordinate generator,
satisfies

    |L_joint^a h|
       <=C_beta B N^(sigma/2) R_epsilon^(-beta-sigma). (TTC5.2)

Proof. Direct differentiation gives |D2 h|<=C_beta B R_epsilon^(-beta-2).
For q<=R_epsilon(V)^2/N, apply Ito along TTC3 and use that
R_epsilon^(-beta-2) is an interpolation supermartingale by TTC5.1. This
bounds the absolute averaged increment by
C_beta B N L^2 q R_epsilon(V)^(-beta-2). For larger q use
|h|<=B R_epsilon^(-beta) and the inverse-beta supermartingale property to
bound it by 2B R_epsilon(V)^(-beta). Integrating these two bounds against
c_sigma q^(-1-sigma/2)dq proves TTC5.2. Restriction to q>=a only improves
the absolute integral bound. No singular-line radial majorant is used.

Let eta_delta be a nonnegative smooth even probability density and let
S_delta'=2eta_delta, |S_delta|<=1, as in FRS. For physical scalar positions
set

    H= -sum_(i<j) S_delta(X_i-X_j)(V_i-V_j)
                                             /R_epsilon^(beta+1),
    F=A R_epsilon^(-beta)+H.

The numerator's linear-form norm is at most B_N=(N-1)sqrt(N). Choose A
large enough that A>=2B_N and A c_beta>=2C_beta B_N. Then F>=0 and

    (transport+L_joint^a)F
       <=-2 sum_(i<j) eta_delta(X_i-X_j)
                      |V_i-V_j|^2/R_epsilon^(beta+1)
          -(A c_beta/2)N^(sigma/2)R_epsilon^(-beta-sigma). (TTC5.3)

For epsilon^2=Na, positive deterministic t_*, and any common bounded
stopping tau>=t_*, the nonnegative-storage Dynkin argument gives

    E integral_(t_*)^tau sum_(i<j) eta_delta(X_i-X_j)
                      |V_i-V_j|^2/(Na+|PV|^2)^((beta+1)/2)dt
       <=C_(beta,N) t_*^(-beta/sigma).              (TTC5.4)

This is valid for every beta>0 after choosing N. Localization and optional
stopping use nonnegative terminal storage; no terminal stopping-time inverse
moment or velocity moment is assumed. At finite a, epsilon remains positive.
For beta=1 this gives the critical denominator Na+|PV|^2 without the
independent-auxiliary-copy hypothesis of NMR. It is a theorem about the newly
constructed joint law, not about the old independent product law.

## TTC6. Conditional iid and the exact Jensen consequence

Now impose extra structure: all coordinates use the same deterministic
kernel rule K(t,x_i,v_i,w), each map uses only its own coordinate state, and
the initial states are iid, independent of the common Poisson clock. At
finite a, condition on all clock times and scales q. The Gaussian marks
remain independent between coordinates and events, and every coordinate
follows the same deterministic update rule. Thus the coordinate paths are
conditionally iid. Denote their conditional spatial law at time t by
mu_t^S and the unconditional marginal by mu_t=E mu_t^S.

For a nonnegative spatial mollifier rho_delta, write

    m_delta^S(t,x)=integral rho_delta(x-y)mu_t^S(dy),
    m_delta(t,x)=E m_delta^S(t,x).

Conditional independence and Jensen give the exact inequality

    integral m_delta(t,x)^N dx
       <=E integral m_delta^S(t,x)^N dx
       =E integral product_(i=1)^N rho_delta(x-X_i(t))dx. (TTC6.1)

Tonelli permits time integration. The same statement holds with any fixed
nonnegative time-space weight. Likewise for one fixed Borel receiving set B
at one time, P(all X_i(t) in B)=E[mu_t^S(B)^N]>=mu_t(B)^N.

These Jensen statements require the own-state construction. They are not
asserted for arbitrary full-configuration maps from TTC1--5, and arbitrary
common stopping may destroy conditional iid. The unstopped finite-a law is
the clean scope. Individual coordinate killing by the same own-path rule
can instead be encoded by a cemetery state and retains conditional iid.

## TTC7. Remaining mathematical obligations

TTC4--5 provide high inverse-spread powers for a law whose cluster moments
have the useful Jensen orientation TTC6. This differs materially from
ordinary dependent-copy estimates that have no relation to the marginal
density. However TTC5's pair crossing trace still leaves the other particles'
positions unlocalized. Neither TTC4 nor TTC6 alone supplies a bound for the
right side of TTC6.1 at the spatial-density scaling delta^(N-1).

The needed next result is a quantitative all-particle spatial-cluster or
same-kernel overlap estimate exploiting the simultaneous-jump geometry, with
constants uniform in a and enough spatial exponent. Merely applying a
symmetric kinetic-radius energy gives only a dimension-type estimate and
does not automatically reach projected uniform integrability. An arbitrary
measurable infinite-activity marked construction and identification are also
not asserted here; the finite-a model and classical-test error TTC2.2 are the
proved approximation interface.
