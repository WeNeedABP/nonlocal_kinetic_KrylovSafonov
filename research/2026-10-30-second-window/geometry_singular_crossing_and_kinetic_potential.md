# Singular crossing tests and a focal kinetic potential

Date: 2026-10-30. Author: `/root/clock_replica_regularization`.
Status: precise obstruction for the stated singular-current/corrector
combination, and a positive focal-generator potential. These do not
establish arbitrary-set or source-relative uniform integrability.

Inputs: GTC, KRE, FSC and WSC in this directory. The direct focal
small-ball consequence below is consistent with, and weaker than in
conditional scope, the independently established OBC endpoint bounds
in `clock_operational_bridge_and_endpoint_bounds.md`. It is recorded
to identify exactly what the pointwise replica generator can supply.

## SKP1. Why the more singular radial crossing current has a bad configuration

Let p>1 and, for eta>0, define a radial function by

    grad psi_(p,eta)(Y)=Y(eta^2+|Y|^2)^(-p/2).

For p=2 the primitive is logarithmic; otherwise it is
`(eta^2+|Y|^2)^(1-p/2)/(2-p)`. Its Hessian is

    D^2 psi=(eta^2+|Y|^2)^(-p/2)
                    [I-p YY^T/(eta^2+|Y|^2)].            (SKP1)

Consider the weighted crossing current

    H=-U.grad psi_(p,eta)(Y)/R_epsilon(U)^(beta+1).

At `Y=rho e`, `U=u e`, with a fixed unit e, fixed u>0, and
eta/rho tending to zero, its physical transport derivative is

    U.grad_Y H
       =(p-1+o(1)) u^2/R_epsilon(u)^(beta+1) rho^(-p)>0.
                                                               (SKP2)

At each fixed Y, WSC's jump estimate gives only

    |L_joint H|
       <=C |grad psi_(p,eta)(Y)|R_epsilon(u)^(-beta-sigma)
       =O(rho^(1-p)).                                    (SKP3)

The positive transport term is larger by one inverse power of rho.
In the scale-invariant form, their ratio is of order
`u^(1+sigma)/rho` when epsilon is small relative to u.

Both the velocity-only corrector `R_epsilon(U)^(-gamma)` and the KRE
kinetic corrector

    [epsilon^(2k)+|U|^(2k)+a|Y|^2]^(-gamma/(2k)),
    k=1+sigma,

have bounded full-generator values as rho decreases to zero at this
fixed nonzero u. Their transport derivatives are bounded as well.
Any fixed finite linear combination of these correctors therefore
cannot absorb SKP2 uniformly in rho. This is a concrete configuration
obstruction, not an appeal to an unproved conditional-direction bound.

It does not exclude a more singular angular corrector or a kinetic
Green function whose own singular set includes aligned nonzero
velocities. Such a function would need a new endpoint estimate; the
existing KRE bound is nonsingular on the configuration just exhibited.

## SKP2. Exact focal replica estimate

Fix a physical terminal time T and set

    Z_t=Y_t+(T-t)U_t,       0<=t<=T.

Since `Y'=U`, the physical transport cancels exactly. At a common
clock mark q, Z has the projected GTC increment multiplied by T-t.
For beta satisfying GTC's dimension condition

    n l^2>=2(beta+2)L^2,

the same radial bridge calculation, now with covariance
`(T-t)^2 q`, gives

    L_t (epsilon^2+|Z|^2)^(-beta/2)
       <=-c_beta n^(sigma/2)(T-t)^sigma
                        (epsilon^2+|Z|^2)^(-(beta+sigma)/2).
                                                               (SKP4)

For a finite clock cutoff q>=delta, its selected negative band is
retained for all t in [0,T] whenever

    epsilon^2>=n delta T^2.                              (SKP5)

Indeed that band starts at
`(epsilon^2+|Z|^2)/(n(T-t)^2)`. The endpoint t=T has zero jump
coefficient and causes no additional term.

Bounded-test time-dependent Dynkin and Jensen yield

    E(epsilon^2+|Y_T|^2)^(-beta/2)
      <=[c_beta n^(sigma/2)(sigma/beta)
                         T^(sigma+1)/(sigma+1)]^(-beta/sigma).
                                                               (SKP6)

The initial favorable term was discarded. At a weak endpoint limit,
keep epsilon fixed while removing the cutoff, and then decrease
epsilon. Under an already justified actual SLC construction, use the
actual joint kernel directly. This proves spatial small-ball powers
beta that grow linearly with replica dimension n.

OBC supplies stronger clock-conditioned individual endpoint estimates
and the corresponding conditional spatial Frostman statement. SKP6
is a direct generator reconstruction with an explicit finite-cutoff
condition; it is not an additional density theorem.

## SKP3. A positive kinetic resolvent potential

Let `f_epsilon(y)=(epsilon^2+|y|^2)^(-beta/2)` and define

    B_epsilon(Y,U)=integral_0^infinity
                                exp(-h) f_epsilon(Y+hU)dh.

At fixed epsilon this is a bounded smooth test with the derivatives
needed by the generator. For each h>0 its velocity-jump expectation
is nonincreasing: GTC's radial superharmonicity applies at the center
Y+hU with bridge covariance h^2 q. Thus

    L_joint B_epsilon<=0.                               (SKP7)

The physical transport is computed by integration by parts in h:

    U.grad_Y B_epsilon
       =integral_0^infinity exp(-h) partial_h
                                      f_epsilon(Y+hU)dh
       =B_epsilon-f_epsilon(Y).

Consequently

    (U.grad_Y+L_joint)B_epsilon
                          <=B_epsilon-f_epsilon(Y).     (SKP8)

This favorable pointwise potential avoids the bad radial transport
configuration from SKP1, because its own singular set after epsilon
removal includes future straight-line crossings. Its endpoint bounds
can be paid using the focal estimate for `Y_t+hU_t`: the covariance
integral from physical time zero to t is

    integral_0^t (t+h-s)^sigma ds
                         >=t^(sigma+1)/(sigma+1).

Thus the expected B_epsilon at any fixed positive physical time is
uniformly bounded, independently of epsilon. The resulting occupation
inverse-power estimate agrees with the already available terminal
focal estimate; it does not improve its admissible exponent.

The construction also permits a positive finite mixture of spatial
centers: replace f_epsilon by
`integral f_epsilon(Y-a)zeta(da)`. Positivity and bounded-epsilon
Fubini preserve SKP7--8. This yields a family of Riesz-potential or
capacity estimates. It does not bound occupation on every set by a
positive power of that set's Lebesgue volume.

## SKP4. Remaining quantitative gap

The improved spatial-ball exponent is proportional to n. After the
conditional-iid conversion to a single conditional spatial law, its
exponent is divided by N-1, leaving a structural exponent generally
strictly below d. Such an estimate permits singular spatial measures.

The singular-current shortcut fails for the explicit aligned
configuration in SKP1. The positive focal/Green potential succeeds
but supplies the same class of small-ball/capacity estimates as OBC.
An arbitrary-spacetime-set estimate, a source-relative estimate, or a
determinant/current mechanism is still needed for the exact target.
