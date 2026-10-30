# Positive-source equivalence and normal currents alone do not exclude a singular base

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: explicit auxiliary countermodel. It includes a bounded velocity
drift and finite Gaussian resets, so it is NOT in the original zero-drift
full-stable class. Its purpose is to distinguish what follows from source
equivalence and normal-current structure alone from what still needs the
actual stable dynamics in EBS.

## SNC1. A completely specified bounded-control kinetic process

Start (X_0,V_0)=(0,0), and let X'=V. At the points of an independent
Poisson clock of rate q>0, replace V by an independent standard Gaussian.
Between those points use the bounded acceleration

    b(x,v)=-sign(x+v|v|/2)         if x+v|v|/2 is nonzero,
    b(x,v)=-sign(v)               on x+v|v|/2=0, v nonzero,
    b(0,0)=0.                                             (SNC1.1)

The deterministic trajectory can be defined explicitly by its successive
constant-acceleration pieces, so no discontinuous-SDE existence theorem
is needed. Off the switching parabola use the first line until reaching
it; on that parabola brake the velocity to zero and then remain at the
origin. Every starting phase reaches the origin in finite time. For
example, after a Gaussian reset at the origin to v>0, acceleration is
-1 until time v(1+1/sqrt(2)), and then +1 for time v/sqrt(2).
The terminal phase is exactly (0,0). For v<0 reflect both coordinates.
Thus the return duration from (0,v) is

    tau_return(v)=(1+sqrt(2))|v|.                    (SNC1.2)

To check the feedback, put s=x+v|v|/2. When v>0, s'=v(1+b);
when v<0, s'=v(1-b). The selected acceleration either brings the
velocity toward zero while preserving the appropriate sign of s,
or makes s move toward zero. On s=0, b=-sign(v) keeps s=0 until
the origin is reached. There are at most two constant-acceleration
pieces between successive Poisson points. A finite number of resets
on every finite horizon therefore gives a conservative actual process
with |b|<=1 and continuous X.

Its phase generator is the one common deterministic state operator

    G phi=v partial_x phi+b(x,v)partial_v phi
                  +q[int gamma(u)phi(x,u)du-phi(x,v)]. (SNC1.3)

All bounded smooth velocity tests with bounded derivatives have bounded
generator. Hence the bounded weighted moment matrix used in PSH has
finite row divergence for this law and all the weighted laws below.

## SNC2. The born population is equivalent to the original population

Let N count all Gaussian resets, W=2^(-N), and put

    rho(t)=law(X_t,V_t),
    beta(t)=E[(1-W_t)delta_(X_t,V_t)],
    nu(dt,dx)=E[W_t delta_(X_t)(dx)]dt.              (SNC2.1)

At every t>0, the event N_t=0 has positive probability and leaves the
phase at the origin. There is also positive probability of being at
the origin AFTER at least one reset: require a first reset before t/3,
its Gaussian velocity to satisfy

    |v|<t/[3(1+sqrt(2))],

and no later reset before t. By (SNC1.2), that path returns to the
origin before 2t/3 and remains there until t. Every condition has
strictly positive probability. Consequently

    beta(t)({(0,0)})>0.                              (SNC2.2)

Any path whose phase at t is not the origin must have N_t>=1, because
the unreset initial path never moves. On that event 1-W_t>=1/2.
Thus, for every Borel set away from the origin,

    beta(t)(A)>=rho(t)(A)/2.

Together with (SNC2.2), this proves beta(t) is equivalent to rho(t)
for EVERY t>0. The same holds for occupation. Strict positivity of W
then proves nu is equivalent to the spatial projection m of beta.
In particular this example verifies the stronger EBS-style equivalence
beta~rho, rather than relying only on domination beta<=rho.

## SNC3. Zero initial data and a positive full-velocity source

The same selected-jump product formula as in GRS gives

    (partial_t-G^*)beta=(q/2)nu(dt,dx)gamma(v)dv,
    beta(0)=0.                                      (SNC3.1)

The source is finite, positive, and has a strictly positive receiving
velocity density. Its base nu is equivalent to the born spatial
occupation m. The common operator is exactly (SNC1.3), not a different
operator selected for each population. The equation is justified on
the explicitly constructed process.

Nevertheless m has a nonzero singular part relative to dt dx:

    m(dt,{0})>=beta(t)({(0,0)})dt>0

on every positive time interval. On this singular line the conditional
velocity is exactly zero, and the weighted moment matrix has rank one,
with direction (1,0). All its row divergences are finite, including the
finite birth source in (SNC3.1). Thus the normal-current structure,
zero born initial data, full-velocity positive source, and equivalence
of that source base with the born occupation are mutually compatible
with a singular spatial base.

The source injects nonzero velocities at the singular line. Those curves
leave the line and can return to it under the bounded control, after
which they spend positive time there. Birth directions therefore do
not become occupation tangent directions at their birth base merely
from equivalence of the two base measures.

## SNC4. What the countermodel does and does not settle

This model does NOT have zero symmetric-truncation velocity drift, and
its velocity noise has only finite activity. It therefore neither
refutes EBS's desired stable-law trace theorem nor gives a counterexample
to the repository's authoritative Holder problem. Its velocity atom
also violates PTC, as expected.

It proves that a trace argument based only on positive source,
source-base equivalence, zero born initial data, and measure-valued
normal-current divergence cannot suffice. Any successful EBS proof
must use a further consequence of the full even stable jump law and
its zero-drift convention, such as a genuine recent-age trace estimate
or exclusion of returns to an arbitrary monokinetic singular carrier.
Those extra properties have not been established by this example.
