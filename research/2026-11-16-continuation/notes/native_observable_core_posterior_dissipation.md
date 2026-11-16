# A common observable collision core retains posterior velocity dissipation

Date: 2026-11-16 UTC. Author: `/root/native_current`.
Identifier: **OPD**, version 1.
Status: finite-rate auxiliary estimate; independent audit requested.
Scope: d=1, the exact OAH/LBE actual live ensemble. This is a uniform
energy bound, not a terminal-prior estimate or a target resolution.

## 1. Split the operator, without changing the law

Use the literal source/anchor ensemble, actual finite-cutoff physical
law and clipped perspective entropy of LBE v1. Write the ground as
g_* to distinguish it from the observed live density g=g_0+g_1.
At every original physical state the even multiplier satisfies

    lambda_* <= q(r,x,v,w) <= Lambda_*.

Fix a0=lambda_*/2 and make the algebraic decomposition

    q=a0+q_rem,   lambda_*/2 <= q_rem <= Lambda_*.
                                                               (OPD1)

Both pieces retain original mark evenness. This is only a split of
the collision current evaluated along the SAME full-q law. The
likelihood W, actual trajectories, source colors and true anchors
are unchanged.

For the observation Y=(y,z)=(X-(T-r)e,V+e), the a0 part has rate

    c0(Y,w)=a0 g_*(z+w)/g_*(z),   |w|>delta.        (OPD2)

It is observable: it depends on Y,w and not on the hidden original
state, source, e, T or color. Consequently this part acts on the
observed color densities by one common linear Markov generator.
The remainder is still frozen in e at fixed original path and
xi=(T-r)e. OAH13 applies to it with its own structural lower bound.
Although W was constructed from full q, its parameter derivative
bounds are unchanged; OAH does not require W to be a likelihood for
the frozen operator to which its adjoint inequality is applied.

## 2. Exact nonnegative Bregman term

Let p_i=g_i/g where g>0, with LBE's harmless convention on g=0.
For probability vectors u,p define

    B_eta(u | p)=sum_i u_i gamma_i(p)-Phi_eta(u).   (OPD3)

Here Phi_eta(u)=H(eta+(1-2eta)u_0)-H(eta) on the unit simplex,
and gamma_i are LBE3. Concavity gives B_eta>=0. Euler's identity
sum_i u_i gamma_i(u)=Phi_eta(u) gives the exact core contribution

    D_(eta,delta)(r)
      =int dY int_(|w|>delta) c0(Y,w) g(r,Y)
              B_eta(p(r,Y) | p(r,Y+(0,w))) nu(dw) >=0.          (OPD4)

Indeed the common generator contribution to the entropy chain is
the integral of

    c0(Y,w) sum_i g_i(Y)
       [gamma_i(p(Y+(0,w)))-gamma_i(p(Y))],

which equals the integrand of OPD4. All terms are absolutely
integrable at positive delta because the scores and natural total
rate are bounded and the live mass is finite. The zero-density
convention is valid for the same L1 chain-rule reason as in LBE:
each nonnegative density has zero time derivative almost everywhere
on its zero set. The chosen supergradient at the vertex supplies
the same algebraic identity for the separate finite terms.

The remainder's nonnegative score test and OAH13 give

    Collision_eta(r) >= D_(eta,delta)(r)-C R_eta(r).
                                                               (OPD5)

The constant is independent of eta, delta and individual native
coefficient derivatives. No reference row or changed path law has
been introduced.

## 3. A concrete quadratic velocity energy

On the scalar simplex coordinate p_0, the convex function -Phi_eta
has second derivative

    (1-2eta)^2 / [v_0(1-v_0)] >= 4(1-2eta)^2,
    v_0=eta+(1-2eta)p_0.

Therefore its Bregman divergence satisfies

    B_eta(u | p) >= 2(1-2eta)^2 (u_0-p_0)^2
                  >= (1/2)(u_0-p_0)^2             (OPD6)

for 0<eta<=1/4. The orientation of the divergence in OPD3 is exactly
the one used in this scalar convexity inequality. Thus OPD4 retains
the full outgoing weighted nonlocal velocity energy

    (a0/2) int dY int_(|w|>delta)
       g(r,Y) g_*(z+w)/g_*(z)
       |p_0(r,Y+(0,w))-p_0(r,Y)|^2 nu(dw).         (OPD7)

No lower bound on g(r,Y), no symmetry of the original source and
receiver rates, and no spatial derivative of the posterior is used.

## 4. Uniform integrated bound and its limitation

Let M_* be the total mass of all literal weighted source-to-anchor
cohorts. Each actual cutoff path has mass one and exits exactly
once at its true anchor. Hence integrated birth and exit masses
are both M_*, the live mass is at most M_*, and its time integral
is at most H M_*, where H is the total physical horizon. OAH4
bounds M_* by a fixed structural multiple of the original total
source mass, uniformly in the cutoff and native stage.

Integrate the exact LBE entropy chain between the empty endpoints
r=0 and r=B. BirthScore>=0; ExitScore<= (1-2eta)L_eta times the
exit mass; and R_eta<=log(2) times the live mass. OPD5 yields

    int_0^B D_(eta,delta)(r)dr
      <= [(1-2eta)L_eta+C H log(2)] M_*.           (OPD8)

This is finite uniformly in delta and the native stage at each
fixed eta. It does NOT tend to zero when the native own-bit budget
d tends to zero. The exact exit term is still the cross-entropy
against the LIVE posterior, with LBE11's terminal-prior defect.
OPD8 neither controls that defect nor supplies convergence of its
pairing with a possible singular exit limit.

The new retained energy may be useful in a future compactness or
trace argument. A full-activity posterior limit and any target-level
conclusion require their own proof; neither is inferred merely
from the nonnegative integrand in OPD4.

## Exact sources

OAH v1, `native_one_sided_anchor_hinge_and_actual_logarithmic_current.md`,
blob `eb2dc051f52601f84d0b8ad0976a5fc6f3d34f87`; LBE v1,
`native_live_bayes_entropy_collision_bound_and_terminal_prior_defect.md`,
blob `be9aeab9a924aa015c31f7709c6ef603f539b709`. Their audits are
`../audits/fourier_audit_integrated_anchor_and_one_sided_hinge.md`,
blob `d064b57dbfbea177e3cb63b68dd8547887d09671`, and
`../audits/fourier_audit_live_bayes_entropy_and_terminal_prior_defect.md`,
blob `c96ac291013811dfeb7076f14c4ac6759205a18e`.

The observable-core split, retained Bregman energy and uniform
integrated bound are proved here. Independent audit is requested.
