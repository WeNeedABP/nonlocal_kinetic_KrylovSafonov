# Freely sheared coarse observations need not converge in relative entropy

Date: 2026-10-30. Author: /root/fractional_flux.
Status: exact observation-level limit diagnostic. It does not construct
an actual kinetic occupation or a recent cohort.

The purpose is to distinguish a common approximate identity applied
AFTER a fixed coarse observation from a freely propagated coarse
velocity noise whose direction changes with the fine lag. The latter
has the correct kinetic current, but its entropy limit can reveal
information absent from the lag-zero coarse observation.

## SOL1. A bounded two-point prior and the observation

Fix p>1 and 0<delta<1. On one-dimensional phase space put

    mu=(1-delta) delta_(0,0)+delta delta_(0,1),
    nu=delta_(0,1).

Both masses equal one; nu<=mu/delta and all phase moments are finite.
Let Z have an everywhere positive density, independently of the latent
pair (X,V). It may be Gaussian or any of the polynomial observation
noises used in this window. For every tau>0 let (U_tau,W_tau) be further
independent noise, possibly correlated internally, satisfying

    U_tau/tau ->0 in probability,
    W_tau ->0 in probability.                                  (SOL1)

Define the changing observation

    Y_x=X-tau Z+U_tau,
    Y_v=V+Z+W_tau.                                              (SOL2)

A kinetic fine Gaussian with velocity radius R_tau->0 and position
radius tau R_tau satisfies SOL1. So does a fixed-shape kinetic noise
under the dilation (tau R_tau,R_tau). No Gaussian density estimate is
needed below.

Let m_tau,n_tau be the two output probability laws and write

    H_tau=integral (dn_tau/dm_tau)^p dm_tau.

The cap is preserved by every common observation, so

    H_tau<=delta^(-(p-1)).                                     (SOL3)

## SOL2. The observation recovers the latent velocity

Since X is zero under both populations,

    T_tau=Y_v+Y_x/tau
         =V+W_tau+U_tau/tau -> V in probability.                (SOL4)

Put A_tau={T_tau>1/2}. Then

    n_tau(A_tau)->1,
    m_tau(A_tau)->delta.                                       (SOL5)

Holder's inequality on this single event gives

    H_tau >= n_tau(A_tau)^p / m_tau(A_tau)^(p-1).

Together with SOL3 this proves the exact limit

    H_tau ->delta^(-(p-1)),        tau decreases to zero.        (SOL6)

Thus the small spatial coordinate, when divided by its known lag,
reveals the coarse velocity noise. Adding it to the velocity observation
recovers V. The fact that Y_x itself converges to zero does not prevent
this information recovery.

## SOL3. The lag-zero coarse observation has strictly smaller entropy

At tau zero the natural coarse observation is

    Y_0=(X,V+Z)=(0,V+Z).

If g is the density of Z, its relative power is

    H_0=integral g(y-1)^p
                 [(1-delta)g(y)+delta g(y-1)]^(1-p) dy.

Because g is everywhere positive, the rare-component posterior is
strictly between zero and one at almost every output. Equivalently,

    H_0=delta^(-(p-1)) E_rare[pi(Y_0)^(p-1)]
          <delta^(-(p-1)).                                    (SOL7)

Hence SOL6 is strictly larger than the relative power of the limiting
coarse observation. Even a fixed finite cap, compact latent support,
finite noise moments, and narrow convergence of the observed laws do
not justify identifying these entropy limits.

This is consistent with lower semicontinuity: relative entropy can be
lost under the weak limiting observation. The issue is the changing
information in the observation, not lack of a uniform cap.

## SOL4. The valid common-approximate-identity statement

There is a different situation in which a cap DOES justify entropy
convergence. Suppose m0,n0 are the already coarse-observed laws,
n0<=M m0, and a common approximate identity K_epsilon is applied to
both:

    m_epsilon=m0*K_epsilon,
    n_epsilon=n0*K_epsilon.

Data processing gives H_epsilon<=H0. Narrow convergence and the lower
semicontinuity of the convex perspective give
H0<=liminf H_epsilon. Therefore H_epsilon->H0.

For completeness the lower semicontinuity can be obtained from the
convex variational formula

    H(n|m)=sup_phi [p integral phi dn
                         -(p-1) integral phi^(p/(p-1)) dm],

with bounded nonnegative continuous phi. The cap guarantees finiteness
but is not needed for that lower-semicontinuity inequality.

SOL2 is not generally a common approximate identity of the already
coarse-observed pair: the spatial coordinate depends on the hidden
coarse noise Z itself. One cannot replace its limit by SOL4.

## SOL5. Consequences for the current rectangle route

The free shear is useful because it transports the coarse observation
with the kinetic flow. Its changing-information effect must then be
retained at the fine edge. A proof that needs only a uniform cap to
terminate a smaller-lag geometric recursion can still be valid: SOL3
is uniform in tau at each fixed age. Such a recursion does not need
the incorrect equality H_tau->H0.

This diagnostic leaves available the relative-power data-processing
contradiction at a genuinely fixed common velocity observation. It
only prevents silently identifying that fixed observation with a
freely sheared, vanishing-lag observation. It also does not address
the evolution of actual old/recent populations, the stable lower
bound, the shell-matrix telescope, or the separate Hardy remainder.

