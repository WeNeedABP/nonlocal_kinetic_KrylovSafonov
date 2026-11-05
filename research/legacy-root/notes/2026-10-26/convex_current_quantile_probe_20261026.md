# Quantile tests retain a nonzero singular-current interaction defect

Date: 2026-10-26. Author: `/root/clock_variance`.
Status: exact auxiliary identities and counterexample, author checked.
This tests a proposed way to close CCR4 using the convex physical potential.
It does not refute CCR4 or the target.

## CQP1. The Hamiltonian test and its exact remainder

For a one-dimensional completed law as in CCR, suppose mass, momentum and
second moment satisfy

    partial_t m+partial_x j=0,
    partial_t j+partial_x q=0.

Let phi_epsilon be an even positive smooth spatial mollifier,
m_epsilon=phi_epsilon*m, j_epsilon=phi_epsilon*j, and set

    M_epsilon(t,x)=integral_(-infinity)^x m_epsilon(t,y)dy.

Then partial_t M_epsilon=-j_epsilon. For every smooth eta with bounded
derivatives on the attained mass interval, integration by parts gives

    d/dt integral eta(M_epsilon) dj
      =integral eta'(M_epsilon)(m_epsilon dq-j_epsilon dj). (CQP1.1)

Spatial cutoff limits are paid by the finite first and second moments.
Time regularization can first justify the displayed product rule and
then be removed in distributions.

If the law is monokinetic, j=u m and q=u^2 m, the right side is

    integral eta'(M_epsilon(t,x))u(t,x)
           [u(t,x)m_epsilon(t,x)-j_epsilon(t,x)]m(t,dx).

For eta(a)=a, symmetry of phi_epsilon makes it exactly

    (1/2) integral integral phi_epsilon(x-y)
          [u(t,x)-u(t,y)]^2 m(t,dx)m(t,dy) >=0.       (CQP1.2)

Thus passing to mass/quantile coordinates has not removed the neighboring
velocity interaction. Monokineticity identifies velocities at the SAME
base point; it does not make CQP1.2 vanish at neighboring points as the
mollifier shrinks.

More generally, for a bounded velocity score phi and its completed
moments m_phi,j_phi with source g_phi, the same calculation gives

    d/dt integral eta(M_epsilon) dm_phi
      =integral eta(M_epsilon) dg_phi
       +integral eta'(M_epsilon)
                    (m_epsilon dj_phi-j_epsilon dm_phi).

In the monokinetic case and eta(a)=a the last term symmetrizes to

    (1/2) integral integral phi_epsilon(x-y)
      [phi(u(t,x))-phi(u(t,y))][u(t,x)-u(t,y)]
                                  m(t,dx)m(t,dy).    (CQP1.3)

It is nonnegative for nondecreasing phi. This is an exact signed
interaction, not an estimate establishing its disappearance.

## CQP2. A singular monokinetic free law with a surviving quantile defect

On the time interval (-1,1), choose with equal probability the two free
trajectories

    (X_t,V_t)=(t,1) or (-t,-1).

The spatial spacetime law is wholly singular and monokinetic except at
t=0, a time slice of zero occupation measure. It satisfies every
source-free velocity-score transport equation. Its physical potential is
jointly convex, being the average of |t-x| and |-t-x|.

For this law CQP1.2 equals exactly phi_epsilon(2t). Therefore, as measures
on (-1,1),

    phi_epsilon(2t)dt -> (1/2)delta_0.                (CQP2.1)

The positive quantile defect persists even though the law is singular and
monokinetic almost everywhere and all microscopic paths have constant
velocity. This is a crossing/reordering effect, not positive collision
production. In particular it does not contradict a correct renormalized
score identity; it shows why the proposed shortcut of discarding the
quantile remainder is invalid.

## CQP3. Primary-source check and exact missing hypothesis

Inspected Gusev, `On the one-dimensional continuity equation with a nearly
incompressible vector field`, arXiv:1610.08848, PDF retrieved 26 October
2026: https://arxiv.org/pdf/1610.08848 .

Theorems 2.4 and 2.5 concern positive Lebesgue densities, respectively
locally bounded or locally integrable, with complementary integrability
of the transported unknown. In the proof of Theorem 2.4, Step 4,
equations (2.6)--(2.9), the Hamiltonian test passes to the limit using
Lebesgue dominated convergence for
-(rho b)_epsilon+b rho_epsilon. Theorem 2.5 instead uses L1 convergence.
A singular projected measure is outside those hypotheses. The paper
does not license the CCR product rule with singular density.

For CCR, extending that argument would require controlling the
measure-weighted interaction displayed in CQP1, or another valid
renormalization theorem applicable to the actual singular current.
Joint convexity and the monokinetic Hessian statement do not by
themselves justify this particular limiting step.
