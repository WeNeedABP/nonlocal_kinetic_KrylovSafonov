# Continue the same phase law after stopping only the native reservoir

Date: 2026-11-18 UTC. Author: /root/receiving_exit.
Identifier: **DCS28**, version 2.
Version 2 states the necessary 0<=r<=p coarse-face condition and
records deterministic-time integrability of the fixed signed test.
Status: exact true-receiver/full-terminal-population interface and
conditional fixed-test estimate. The signed propagation current and
its small-power clock are not proved.

## 1. Declare the single continued law before starting

Let Z_t, 0<=t<=T, be ONE globally defined classical kinetic jump law
with its prescribed positive increment-even row q(t,z,h), and let I
be the unchanged initial color. The row is independent of any later
death flag or reservoir label. If the native argument is valid only
inside a classical kinetic box, choose its common global extension
before constructing the process. No original W fidelity or equation
is claimed after that box exit.

Let u_t in [0,1] be the correct bounded native coordinate before a
true stopping time tau. Tau is first actual entry into d=1-u>=eta,
possibly combined with true box exit. At every declared box receiver
assume u_tau=0, or explicitly impose another condition guaranteeing
d_tau>=eta. Include initially bad points at tau=0.

The stopping theorem is applied to the actual receiver. Keep the
coordinate's native compensator stopped there,

    K^tau_t=K_(t wedge tau),

but CONTINUE Z_t and I on the same globally declared law after tau.
Define the stopped path label

    J_t=[d_(t wedge tau)/eta]^theta, 0<theta<1.       (DCS1)

After tau, J is frozen at its true receiving value. It is not reset
to zero, one, a sender value, or a new posterior label. In particular,

    J_t>=1 on {tau<=t},
    0<=J_t<=eta^(-theta).                            (DCS2)

This is a stopped reservoir attached to continued descendants.
It is different from stopping the phase itself.

## 2. One common current observation and exact finite removal

Use one positive current Gaussian covariance Gamma(t), common to
all current phases, including the continued descendants. Define

    P_i(t,y)=E[1_{I=i} g_(Gamma(t))(y-Z_t)],
    N_i(t,y)=E[1_{I=i} J_t g_(Gamma(t))(y-Z_t)],
    P_i^alive(t,y)=E[1_{I=i,tau>t}g_(Gamma(t))(y-Z_t)].

Then P_i are the ordinary ORIGINAL-color populations of the one
continued law. The dead submeasure is the actual descendant
population

    P_i^dead=P_i-P_i^alive.

By DCS2,

    P_i^dead<=N_i<=eta^(-theta) P_i.                 (DCS3)

For the degree-one binary power

    R(P)=P_sum^(1-2p)(P_0P_1)^p, 0<p<=1/2,
    beta_i(P)=partial_(P_i) R(P),

SER28's finite full-gradient secant gives pointwise

    S(t,y):=R(P(t,y))-(1/p)sum_i beta_i(P(t,y))N_i(t,y)
                                      <=R(P^alive(t,y)). (DCS4)

All densities use the same CURRENT covariance. The true receiving
event is represented by the path event tau<=t and the actual frozen
J_tau; its descendants are not substituted for receivers in a
jump formula. They are simply the actual population at time t.

DCS3 and Euler homogeneity also give the absolute bound

    0<=sum_i beta_i(P)N_i<=eta^(-theta)R(P).          (DCS5)

Thus the signed terminal expression is integrable whenever R is.
Its value may be negative. No positive part is inserted.

There is no additional resetting source at tau. At a triggering
jump, J takes the actual new value J_tau as part of the genuine
joint phase/label jump. At a continuous trigger it stops
continuously. Subsequent phase jumps keep J fixed.

## 3. Native moments are stopped, phase tests need not be stopped

The stopped reservoir remains a nonnegative supermartingale, and

    E J_0<=(E d_0/eta)^theta.

Before tau the current correct coordinate satisfies u>=1-eta.
Conditional optional stopping therefore gives the actual continuous
predictable compensator budget

    E[K^tau_T-K^tau_s | F_s]<=eta
                                                       (DCS6)

at every bounded stopping time, with zero future increments after
tau. Its actual mean epsilon=E K^tau_T is retained.

Now take a fixed nonnegative output test phi_i and define its
Gaussian phase continuation

    G_i(s,z)=int phi_i(y)g_(Gamma(s))(y-z)dy.

Suppose the actual PKC pointwise inequality on the globally
continued row has deterministic clock c_s>=0,

    (T+L_q)G_i>=-c_s G_i.

Put C_s=int_0^s c_r dr. Then

    X_s=exp(C_s)G_I(s,Z_s)

is a nonnegative submartingale on the FULL phase filtration, subject
to the usual positive-floor localization. It is not stopped at tau.
Only the increasing measure dK^tau is stopped. NTE therefore gives

    E int_0^T exp(C_s)G_I(s,Z_s) dK^tau_s
       <=2 eta m Ent(X_T/m)+2m epsilon,             (DCS7)

where m=E X_T. This does not evaluate a final live-only test on
omitted stopped receivers. The terminal test sees the full ordinary
continued color population.

The global continuation and genuine clock premise are substantive.
One cannot use DCS7 if only a stopped phase law has been constructed
and no common continuation has been declared.

## 4. A final Euler test has the exact full terminal mass

Choose

    phi_i(y)=beta_i(P(T,y)),
    E_T=int R(P(T,y))dy>0.

The terminal Gaussian backprojection has mean

    E G_I(T,Z_T)=sum_i int beta_i(P(T,y))P_i(T,y)dy=E_T.
                                                               (DCS8)

There is no surviving-mass normalization and no receiver remainder.

To compare entropies, augment the terminal probability space with
its independent Gaussian observation Y_T. EGE28 applies to
beta_I(P(T,Y_T)). Conditional expectation onto (I,Z_T) is exactly
G_I(T,Z_T). Convexity of x log x therefore implies

    Ent(G_I(T,Z_T)/E_T)<=log(4^(-p)/E_T).             (DCS9)

Multiplying by the deterministic exp(C_T) changes the mean, not
this normalized entropy. Combining DCS7--9 yields

    E int_0^T exp(C_s-C_T)G_I(s,Z_s)dK^tau_s
       <=2 eta E_T log(4^(-p)/E_T)+2E_T epsilon.     (DCS10)

The discount exp(C_s-C_T) is the actual PKC future clock. It must
not be replaced by the small-p GFC current clock without a proof.

For an unbounded terminal Euler gradient, first use
phi_i^n=min(beta_i,n), n>=1. Its terminal mean E_n increases to E_T.
Since x log x increases on [1,infinity), truncating only there
decreases its entropy numerator. EGE's pointwise integrated
upper bound consequently implies

    Ent(phi_I^n/E_n)<=log(4^(-p)/E_n).

Conditional Jensen gives the same bound for its Gaussian
backprojection. The positive fixed-test inequality applies to
each truncation; monotone convergence proves DCS10, provided
the declared PKC construction is valid for these bounded tests.
This is also a full-tail legality procedure: arbitrary intermediate
shifted kernels are not assumed to have finite unregularized
Euler integrals before the continuation bound is established.

## 5. Fixed dual faces and the remaining current

One may freeze the same terminal dual gradient beta^* and consider

    L(s)=sum_i int beta_i^*(y)
                    [P_i(s,y)-N_i(s,y)/p]dy.        (DCS11)

At T, DCS4 gives L(T)<=int R(P^alive(T)).
If at time zero N_i(0)<=r P_i(0) pointwise with 0<=r<=p,
concavity and Euler homogeneity give

    L(0)>=(1-r/p)sum_i int beta_i^*P_i(0)
         >=(1-r/p)int R(P(0)).                       (DCS12)

The coarse factor is positive when r<p. Its sign is necessary for
the second inequality in DCS12.

The same positive PKC continuation, applied first to truncated
terminal gradients, gives at each deterministic s

    sum_i int beta_i^*(y)P_i(s,y)dy
                                <=exp(C_T-C_s) E_T.

Together with DCS3 this makes the fixed signed L(s) absolutely
integrable. Generator/current interchanges still need their own
localization or integrability argument; endpoint integrability
does not supply one automatically.

These are genuine faces of one fixed signed test. They do not
prove its propagation: the coefficient 1-J/p is negative on
dead descendants, and multiplying a lower phase-kernel bound
by that coefficient reverses its direction. The live J drift,
the phase/J cross term, and the post-stop signed carrier all
remain in the complete current.

Likewise DCS10 is a relative weighted-compensator estimate with
the actual linear PKC clock. It does not assert that the
time-dependent Euler test of the optimized current is a future
submartingale, nor identify its clock with GFC's small-p clock.

The repair proved here is precise: actual dead descendants can
remain in the same full ordinary law and the same terminal Euler
normalization, while the true stopped reservoir pays their
removal from the live fine face. The missing signed dynamic
estimate is a separate mathematical obligation.

## Sources and provenance

SER28 v1, notes/material_signed_euler_reservoir_and_true_receivers.md,
blob 45f9b6d416c4bb2c961f6db35cb2b7f3188280c6, supplies the finite
secant and native power-deficit reservoir.
NTE28 v1, blob 2e852ea208ba6e584b5c29e85033314994668c4b, supplies
the conditional compensator payment.
EGE28 v1, blob 32b8f595131a6c3a2f670c681406d44cdedff045, supplies
the actual full-population Euler entropy.
PKC28 v2, blob 1a2f08e4b985937f2b112bac7dd6f3323ccc9841, supplies
only its declared fixed positive phase-test clock.

The reservoir-only stopping and same-law continued-phase interface
is derived here. /root/material_time independently confirmed the
convention before freezing this note. The target remains unresolved.

Fixed active deadline: 2026-11-18 04:39:15 UTC.
