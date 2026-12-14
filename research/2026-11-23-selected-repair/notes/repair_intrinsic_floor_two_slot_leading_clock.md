# The intrinsic posterior floor retains the absolute small-power leading clock

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **IFG37**.
Status: proved frozen-height leading-current extension. The complete
shared receiving/copy comparison remains open.

## 1. Exact sources and declared functional

Read IFL37,
`potential_intrinsic_posterior_floor_source_and_actual_law.md`,
exact `e627cd588e8adbd65ec8c1671442d770280ae0ad`, and IPG37,
`repair_intermediate_power_two_slot_passive_clock.md`, exact
`fe04cee6ec0958b87c7891d4e7f4e89cbffe5197`.
Their exact original sources and matching audits are recorded there.

Retain the one actual source-feasible law, its disjoint cap features,
and its observer selected before the law. Put

    b=u_0^r+u_1^r, P=K(b mu), a_i=K(u_i^k mu),
    e=exp(-L_0/p), 0<p<=1/2,
    N_e=int sum_i P[(a_i/P+e)^p-e^p],
    U_r=int b dmu.

The intrinsic floor defines the positive source measures

    nu_0=b mu,       nu_(i,e)=(u_i^k+e b)mu,
    P_(i,e)=a_i+eP.

These are weighted versions of the SAME actual prior. Their frozen
source row is the same actual q(z,w) in [lambda,Lambda], with
lambda>0. In particular the floor is not an added source population.

## 2. Exact two-slot decomposition of the frozen current

Algebraically,

    N_e=N_tilde-2e^p U_r,
    N_tilde=sum_i int P^(1-p)P_(i,e)^p.                     (F1)

For each fixed mark, the passive frozen current of int P is zero:
integrating its shifted incoming densities over the output exactly
cancels its sending density, even when q depends on the source.
Therefore the complete observation-integrated frozen leading current
of N_e is EXACTLY the sum of the two IPG currents for the pairs
(nu_0,nu_(i,e)). This is also verified by differentiating F1: the
chain rule through P_(i,e)=a_i+eP gives precisely IFL's T_* and T_i.

Apply IPG G5 separately to these two pairs. Its constants depend
only on d,sigma,lambda,Lambda, not on the relative slot masses or
on p,e. The result is

    J_(e,frozen)>=-C p kappa^sigma N_tilde
       =-C p kappa^sigma[N_e+2e^p U_r].                    (F2)

Since a_i<=P and e<=1,

    N_tilde<=2(1+e)^p U_r<=2sqrt(2) M.                      (F3)

Thus F2 is an absolute Cp kappa^sigma M clock, uniform in the
floor parameter, without any separate inverse-slot estimate.

The added term 2e^p U_r=2exp(-L_0)U_r in F2 is explicit.
It is not silently removed to claim a Cp N_e bound. The exact
zero current of the linear term in F1 does not imply that its
mass may be subtracted from a nonlinear lower bound for N_tilde.

## 3. Full marks, covariance average, and allocation

As in IPG, F2 controls the negative part of the OBSERVATION-INTEGRATED
paired mark current. It is not a sourcewise selected-negative-mark
estimate. Keep the actual positive lower row after any other floor
allocation; applying IPG to a residual row that may vanish does not
give this uniform constant.

Finite annuli and positive Gaussian covariance justify every identity.
The IPG small/large mark bounds yield an integrable negative part
and the full stable lower bound. A separately divergent positive
frozen reserve is not subtracted or spent through infinity minus
infinity. The live fields have their original full receiving values;
F2 does not replace those values by passive carriers.

For the actual independent RTO observer, each geometric perspective
in N_tilde increases with covariance. The inverse clock decreases.
Poisson association consequently gives

    E J_(e,frozen)>=-C p E[kappa^sigma] E N_tilde.           (F4)

For IPS37's scaled-cap observer, exact
`c103119baed43cb1f5f2a570e81fc4090db1ed8b`,
E[kappa^sigma]<=C/(p^(sigma/2)tau). Hence

    E J_(e,frozen)>=-C p^(1-sigma/2)M/tau.                  (F5)

The literal covariance copy of N_e is also the copy of N_tilde,
because U_r does not depend on covariance. Its concave adaptation
is still counted exactly once. F5 alone does not show that any
remaining physical reserve pays that copy.

IFL I15 independently supplies the positive-gap frozen estimate

    J_(e,frozen)>=-C Lambda kappa^sigma Z_e,
    Z_e=N_e-U_e>=0.

One may take the better of this and F2, keeping their distinct
scope. Neither yields a Cp Z_e current or pays the complete live
shared-receiver and source terms. IFL's convex baseline and its
actual-law construction are unchanged by this extension.
