# Separate cone drifts do not give a uniform common occupation measure

Date: 2026-11-19 UTC. Author: `/root/native_law`.
Identifier: **ICG32**, version 1.
Status: explicit auxiliary countercalibration. This is NOT a native
field construction and NOT a counterexample to the target, BPM32,
or a theorem for one genuinely common physical drift.

The positive mode system in BPM32 suggests controlled transport with
speeds in fixed separated velocity balls. This note checks a tempting
but false next statement: two arbitrary choices of such cone drifts,
with identical finite mode-jump rates, need not have a uniformly
positive common spatial occupation component. Common-kernel and
original-source information cannot be discarded at that step.

## 1. Fixed modes and two different bounded drift selections

Work in spatial dimension one. Fix finitely many distinct real mode
centers a_k and a radius r>0. They may be as well separated as desired;
for example a_1=-2, a_2=2, r=1/4. Let K_t be a continuous-time Markov
chain on these modes, with fixed constant rates a_kl and maximal total
rate Gamma. Its law and rates are identical for both experiments.

For a mesh delta>0, choose offsets theta_0=0 and theta_1=1/2. Define
the fixed grids

    G_i^delta=delta(Z+theta_i),  i=0,1,

and a Borel nearest-grid projection pi_i, resolving midpoint ties
to the left. During a mode-k interval set

    z=X-a_k t,
    dX/dt=a_k-r sign(z-pi_i(z)),                     (ICG1)

with sign(0)=0. Thus the physical speed is always in
[a_k-r,a_k+r]. The drift is a deterministic Borel function of
(t,x,k). It does not use a future switch time or an individual
path history beyond the current state. The two experiments use
DIFFERENT such functions, indexed by i.

This equation has an explicit selected semiflow. If the current
mode interval starts at time tau with z_tau=X_tau-a_k tau, then

    z_t=pi_i(z_tau)
       +sign(z_tau-pi_i(z_tau))
          (|z_tau-pi_i(z_tau)|-r(t-tau))_+.          (ICG2)

The nearest grid point remains the same until it is reached.
The trajectory then stays there in the moving coordinate z.
The stated tie convention also gives this formula at a midpoint.
Interlacing ICG2 with the finite mode clocks constructs a genuine
continuous-position process for every initial position and mode.

After each mode switch the moving coordinate is recomputed using
the new a_k. Its distance to its new target grid is at most delta/2.
Therefore it reaches that mode's moving grid in at most

                         d_delta=delta/(2r).         (ICG3)

No bound on a_k or on the previous switch position is needed for
this elementary settling time.

## 2. Almost all occupation lies on disjoint moving-grid supports

Let N_T be the number of mode switches by T. The total time spent
before settling, summed over all mode intervals including the first,
is at most d_delta(N_T+1). Since E N_T<=Gamma T,

    E[transient time in [0,T]]
                    <=delta(1+Gamma T)/(2r).         (ICG4)

Define the finite occupation measure on time, original position
and mode by

    mu_i(A)=E integral_0^T 1_A(t,X_t,K_t)dt.

Its total mass is T. Outside the transient part, it is supported on

    S_i={(t,x,k): x-a_k t belongs to G_i^delta}.      (ICG5)

The two sets S_0 and S_1 are disjoint, since at a fixed mode their
grid offsets differ by delta/2. Consequently, writing mu_0 wedge
mu_1 for the greatest common submeasure,

    ||mu_0 wedge mu_1||
          <=mu_0(S_0^c)+mu_1(S_1^c)
          <=delta(1+Gamma T)/r.                     (ICG6)

This tends to zero as delta decreases, while the mode centers,
cone radius, switching rates and horizon remain fixed.

The same conclusion holds after forgetting the mode. In that
projection, an intersection between a mode-k line of color zero
and a mode-l line of color one can occur only when

    (a_k-a_l)t=delta(n+theta_0-m-theta_1).

For k=l there is no solution; for k!=l these times form a countable
set. Occupation integrates ordinary dt, so these projected-support
intersections have zero occupation mass. The bound by the two
transient masses is unchanged.

The initial positions may be prescribed independently of delta,
including the same position for both experiments. Any initial
failure to lie on the appropriate grid is already charged in the
first d_delta interval. Thus an initial atom does not restore a
uniform positive lower bound in ICG6.

## 3. Exact scope of the obstruction

The construction disproves a uniform common-occupation estimate
depending only on fixed cone centers/radii, a common finite mode
rate matrix, horizon and compact initial geometry when the two
physical drift selections may differ. Nonzero speeds and spanning
directions alone do not fix this: the example already uses two
opposite speed cones in one dimension.

It does not say that either fixed experiment has zero common mass
with the other at every delta. The displayed quantity is an upper
bound tending to zero. It also does not require or assert an
endpoint-density theorem; it concerns the full time occupation.

Most importantly, this is NOT one common drift field with two
different initial tags. The grids in ICG1 depend on i. Making both
offset grids invariant under one mode-dependent field is a different
problem, especially when switching modes moves their relative phases.
No such common-kernel counterexample is supplied here.

Nor are these drifts claimed to be the true minimizing velocities
of a pair of native fields obeying their complete original source.
The BPM/BPU curvature, full receiving gaps, sharp native separation
and source-paid mode-color changes are additional restrictions.
They may prevent this concentration mechanism and are precisely
what a genuine continuation argument must use.

The next useful occupation theorem should therefore retain either
one actual common physical kernel, or an explicit additional
source/geometric constraint. Replacing that requirement by two
arbitrary bounded cone drift selections would meet ICG6.
