# Posterior energy moments and a growing controlled reset rate

Date: 2026-10-26. Author: `/root`.
Status: auxiliary derivation, independent review requested. The original
target and the same-time spatial-overlap lower bound remain open.

Provenance: PFG `stopped_posterior_factorial_reset_budget_20261026b.md`
provides the stopped Markov predictor and its actual-jump representative.
CPR `concave_power_reset_energy_20261026b.md` already transfers original
energy to finite added-reset laws by a concave-power calculation. Earlier
finite-reset and likelihood notes also establish finite-control transfer.
The calculation here is a general bounded-martingale moment formulation
and an explicit growing-rate consequence, not a new finite-control
principle or a new overlap theorem. PFG/FPE already allow comparable
numbers of factorial generations; those are different population measures.

## PEM1. A small first energy moment controls every finite moment

Let I be an initially known binary label and let

    M_r=E[phi(W_T)|F_r],       0<=phi<=1,
    F_r=I+(1-2I)M_r=|I-M_r|,  E F_0=epsilon.

The filtration includes I. The process W has the one common original
stopped Markov continuation used by PFG, so M is the bounded martingale
given by its potential h_r(W_r). Let

    A_t=int_0^t 1_(live) int_(u in B_R)
        K_r(X_r,V_r,u-V_r)|h_r(X_r,u)-h_r(X_r,V_r)|^2 du dr.

PFG's jump representative and compensation apply to all physical annuli
of this SAME law. Thus A is a continuous increasing adapted process,
and for every stopping time tau<=T,

    E[A_T-A_tau | F_tau]
       <=E[(phi(W_T)-M_tau)^2 | F_tau]
       <=M_tau(1-M_tau)<=min(1/4,F_tau).              (PEM1.1)

The first inequality keeps only interior jump variation; other variation,
including that at the exit record, is nonnegative. Consequently EA_T<=
epsilon. No density estimate or regularity of the Borel potential h is
used here. The annular approximation is removed by monotone convergence.

More generally, if a continuous increasing process A satisfies a uniform
conditional future bound C and EA_T<=epsilon, then for every integer n>=1,

    E A_T^n <= n! C^(n-1) epsilon.                  (PEM1.2)

For completeness, the conditional version follows by induction. The
pathwise identity

    (A_T-A_tau)^n
       =n int_tau^T (A_T-A_t)^(n-1) dA_t

and conditional projection of the integrand give at most

    n! C^(n-1) E[A_T-A_tau | F_tau].

At the induction step the conditional (n-1)-st moment is bounded by
(n-1)! C^(n-2) times its conditional first moment, which is <=C.
For the present absolutely continuous A, projection is ordinary
conditional Fubini against its nonnegative predictable time density;
localization and monotone convergence cover unbounded densities.
Use C=1/4 in (PEM1.2). In particular, for 0<=theta<4,

    E(exp(theta A_T)-1)
             <= theta epsilon/(1-theta/4).          (PEM1.3)

For noninteger p>1, let n=ceil(p). The elementary bound
x^p<=x+x^n yields

    E A_T^p <= C_p epsilon,
    C_p=1+n! 4^(1-n).                              (PEM1.4)

This is a linear epsilon factor, not epsilon^p. Also
C_p^(1/p)=O(p) as p tends to infinity.

## PEM2. Transfer to any admitted law with a likelihood moment

Let Q be a probability on the same path space with terminal density L
relative to the original P. It may depend on the initial label. For b>1
and p=b/(b-1), Holder's inequality gives

    E_Q A_T <= C_p^(1/p) ||L||_(L^b(P)) epsilon^(1/p).
                                                               (PEM2.1)

Here A is the ORIGINAL-kernel interior energy evaluated on the Q path.
It is not asserted to be the quadratic variation of h under Q. Likewise,
because 0<=F_T<=1 and E_P F_T=epsilon,

    E_Q F_T <= ||L||_(L^b(P)) epsilon^(1/p).          (PEM2.2)

The same bounded-error estimate applies at any stopping time, using
the terminal likelihood and optional sampling under P. Integrating
deterministic times also pays occupation prediction error by T times
the right side of (PEM2.2). There is no original exit-probability error.
The exit record remains part of W throughout.

This proof requires a genuine absolutely continuous law and a likelihood
moment. A relative-entropy bound alone does not supply the displayed
L^b bound, and is not silently used to transfer an unbounded energy.

## PEM3. Finite predictable controls on an original reset channel

Reserve an actual original channel q H_r(du) on live states, where q>0
is fixed and H_r is a predictable probability density supported inside
B_R. Its implementation is the one in PFG/CPR: it is a subchannel of
the original full kernel, and all other original jumps are retained.
Add a predictable channel j_r(du)=q theta_r(u) H_r(du), with

    0<=theta_r(u)<=r_*,
    gamma=q r_*,   mu=qT.

This is an auxiliary controlled law. Its total kernel need not be
increment-even. It must not be called another original admissible kernel.
On the enlarged space carrying the marked original channel, its finite
point-process likelihood is

    L=exp(int log(1+theta) dN-int q theta H_r(du)dr).

Use zero added rate after death. Ghost original proposals may be retained
there. Bounded predictable theta makes this a true density; equivalently
one uses the existing finite-channel interlacing and likelihood argument.
For every b>1, the exponential-martingale identity and

    (1+theta)^b-1-b theta
        <=(1+r_*)^b-1-b r_*

give

    E_P L^b <= exp(mu[(1+r_*)^b-1-b r_*]).           (PEM3.1)

This bound allows arbitrary causal state dependence in the added mark
density and rate. Projecting away the marking cannot increase its moment.
Combining (PEM2.1) and (PEM3.1) gives the explicit original-energy bound

    E_Q A_T <= C_p^(1/p) epsilon^((b-1)/b)
       exp{(mu/b)[(1+r_*)^b-1-b r_*]}.              (PEM3.2)

Unlike a comparison of unbounded Gamma by terminal error alone, the
bounded-martingale moment estimate proves the energy transfer itself.
CPR gives a related analytic bound with a different explicit constant.

## PEM4. Rates of order log(1/epsilon)/loglog(1/epsilon)

Fix mu=qT>0 and 0<a<1. Write L_0=log(1/epsilon) and suppose

    gamma T=a L_0/log L_0.

Choose b=1+c/log L_0, where c>0 is fixed. Then p=1+log L_0/c,
and direct expansion of (PEM3.2) gives

    log(E_Q A_T)
       <=[a(e^c-1)-c+o(1)] L_0/log L_0.             (PEM4.1)

The factor C_p^(1/p)=O(p) contributes only O(loglog L_0) to this
logarithm. To check the main expansion, r_*=a L_0/(mu log L_0),
log(1+r_*)/log L_0 tends to 1, and

    (mu/b)[(1+r_*)^b-1-b r_*]
          =[a(e^c-1)+o(1)] L_0/log L_0.

Choosing c=log(1/a) yields

    E_Q A_T
       <=exp[-(a-1-log a+o(1)) L_0/log L_0] -> 0,   (PEM4.2)

since a-1-log a>0. The same conclusion holds for terminal and
time-integrated prediction error, without the moment prefactor.
Uniform smaller rates are covered by monotonicity of the exponent.

In the original stopped-posterior application one may take epsilon=2D
and D<=delta. Thus an actual process with this growing predictable
added-reset rate still has vanishing original interior posterior energy
and prediction error. This is a consequence of bounded-predictor energy
moments and the finite-channel likelihood, consistent with the factorial
generation scale in PFG/FPE. It does not assert that the modified laws
have positive spatial overlap, a uniform density, or total-variation
convergence to a fast-reset limit.

## Exact remaining use

To turn PEM into a contradiction, one still needs a specific admitted
controlled law (or pair of laws with the same observable h) whose
time-visible position occupations have a structural common submeasure.
Weak proximity or a limiting Gaussian shape cannot be substituted for
this measure comparison. The original microscopic kernel, physical
clock, and killed exit record have all been retained in the estimates.
