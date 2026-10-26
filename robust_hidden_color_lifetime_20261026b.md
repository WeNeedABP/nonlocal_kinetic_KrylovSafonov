# A robust kinetic lifetime bound for the hidden transported color

Date: 2026-10-26. Author:
`/root/clock_hessian/general_prior_passive`.
Status: auxiliary estimate proved below; independent audit requested.

Input: ATC `actual_time_cost_of_periodic_coding_20261026b.md`, frozen
hash `cc0a1f3164caed02c63269cd11d33bc0167f63cc`.
This extends ATC's physical-time energy lower bound beyond exactly
transported observables. It does not supply a general Holder estimate.

## HCL1. Uniform closeness preserves the original-energy lower bound

Keep ATC's smooth periodic g, fine amplitude epsilon=1/8, and highest
frequency M_H. Let F(r,y,v) be ANY bounded observable satisfying, for
all states at every age r in the interval under consideration,

    |F(r,y,v)-g(y-rv)|<=epsilon/4.                        (HCL1.1)

No transport equation or derivative bound is needed for the next estimate.
For every increment-even kernel with the same stable lower bound,

    Gamma_K(F)(r,y,v)>=c(r M_H)^sigma                    (HCL1.2)

at every state and r>0.

Indeed ATC2 supplies, for z=y-rv, a spatial interval I_z of length
at least 1/(8M_H), with |u|<=5/M_H, on which
|g(z+u)-g(z)|>=epsilon. Choose velocity increments w=-u/r. Then
(HCL1.1), at both the original and displaced velocity, gives

    |F(r,y,v+w)-F(r,y,v)|>=epsilon-2(epsilon/4)=epsilon/2.

Integrating these increments against lambda|w|^(-1-sigma)dw proves
(HCL1.2) after changing variables u=-rw. Thus the cost is stable under
fixed-size L-infinity perturbations of the transported fine pattern;
it is not an artifact of its exact derivatives or exact source formula.

For any actual stopped occupation while (HCL1.1) holds,

    E_original:=E integral_0^tau Gamma_K(F)(r,Z_r)dr
          >=c M_H^sigma E[tau^(1+sigma)],
    E tau<=C M_H^(-sigma/(1+sigma))
                           E_original^(1/(1+sigma)).     (HCL1.3)

These conclusions require only the original-kernel occupation and the
pointwise closeness condition, not a density assumption on the actual law.

## HCL2. Consequence for a true bounded backward observable

Suppose additionally 0<=F<=1 and it solves the backward-observable equation

    (partial_r+v partial_y+L_K)F=-h,   |h|<=M,             (HCL2.1)

along an actual full jump law dY=Vdr, velocity generator L_K. Assume the
usual stopped jump-Ito identity is valid for this classical observable;
for example take a global classical observable and first localize before
passing to the stated stopping time. This is the actual-law/interface
hypothesis, not a new existence theorem for a rough-coefficient process.

The square identity L_K(F^2)=2F L_KF+Gamma_K(F) gives

    E F(tau,Z_tau)^2-E F(0,Z_0)^2
        =E integral_0^tau [Gamma_K(F)-2Fh](r,Z_r)dr.

The required upper bound, also obtainable by localization and Fatou, is

    E_original<=1+2M E tau.                              (HCL2.2)

This uses the original collision energy, including all jump sizes. It is
not an entropy estimate for a copied Gaussian prior. Combining it with
(HCL1.3), for tau<=1, gives

    E tau<=C(1+M)^(1/(1+sigma))
                         M_H^(-sigma/(1+sigma)).         (HCL2.3)

Thus an actual bounded-source backward solution cannot remain uniformly
close to this transported hidden color over an occupation of uniformly
positive mean duration. Either closeness fails or the law exits/stops on
the kinetic time scale appearing in (HCL2.3).

For deterministic duration tau=T with no stopping, closeness throughout
[0,T] forces T to satisfy (HCL2.3). More generally, if survival to T has
probability at least p>0, then E tau>=pT, and the same statement gives
T<=C p^(-1)(1+M)^(1/(1+sigma)) M_H^(-sigma/(1+sigma)).
The constants do not depend on N or the large dyadic separation L.

The orientation in (HCL2.1) is the repository's genuine backward
observable convention. If f solves the target equation, the change
F(r,y,v)=f(t_*-r,-y,v), with the correspondingly transformed kernel/source,
gives exactly (HCL2.1). No forward/backward sign is being exchanged.

## HCL3. Current consequence and the unresolved persistence problem

FHP's prior-uniform all-h estimate on the N selected coding bands gives
an absolute current bound C N E tau for any bounded attached color.
Under (HCL1.1), this is at most

    C N M_H^(-sigma/(1+sigma))
                         E_original^(1/(1+sigma)),       (HCL3.1)

and under (HCL2.1) with tau<=1 it is at most
C N (1+M)^(1/(1+sigma)) M_H^(-sigma/(1+sigma)).
Since M_H=L^(N+1), L>=64, this factor decays exponentially in N apart
from the linear prefactor. Thus perturbing the transported color by a
small fixed L-infinity amount does not repair its short physical lifetime.

This leaves a precise remaining issue for any actual-time counterexample
attempt: it must retain the useful coefficient/color coding while leaving
the L-infinity neighborhood of the transported high/low plateaus, or find
an entirely different mechanism. The estimate does not prove that every
large passive current forces such plateaus, and it does not bound the
full all-q current for arbitrary solutions. Local exit control and the
repository's unrestricted Holder target remain unresolved.
