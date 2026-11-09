# An exact positive finite-activity receiving refit after velocity observation

Date: 2026-11-09 UTC. Author: `/root`.
Abbreviation: LAR.
Status: **constructive full-action representation in every dimension;
independent audit requested.** This is a receiving-row identity for
an observed collision action. It is not a replacement of the physical
source law, and it leaves the transport commutator intact.

## 1. The same observed population and the complete original action

Fix d>=1, 0<sigma<2 and nu(dw)=|w|^(-d-sigma)dw. Let mu_i be finite
nonnegative phase priors, i=0,1, with their actual history-attached
increment-even rows in [lambda,Lambda]. A conditional row given phase
and tag can be used in the formulas; this is only disintegration of
the actual incoming law, not a new physical Markov assumption.

Let g be a common nonnegative phase convolution kernel and let

    p_H(w)=c H^(-d)(1+|w|^2/H^2)^(-(d+sigma+2)/2),
    P_i=mu_i*g*_v p_H.                                  (LAR1)

Assume the ordinary densities are positive where the construction is
used, as they are at a positive joint kinetic-copy floor with positive
tag masses. Zero components can be omitted. All derivatives below
are in physical velocity, and g is kept unchanged. Only p_H's
relative derivative estimates and moderation under shifts <=H are
used. In particular no product structure of a kinetic copy is imposed.

Fix 0<a_0<lambda, and let F_i be the FULL original collision forward
action after the same observation. Fix a core radius 0<R<=H. Decompose

    F_i=a_0 L_nu P_i+div_v div_v J_i+L_(b_i^out)^*P_i,   (LAR2)
    b_i^out(z,w)=(bar k_i(z,w)-a_0)1_(|w|>R),
    P_i bar k_i(.,w)=(mu_i k_i(.,w))*g*_v p_H.

Here bar k_i is even and lies in [lambda,Lambda]. J_i is the EXACT
positive small-jump segment tensor for the excess original row
k_i-a_0, convolved with the SAME g and p_H. In test form its
unconvolved tensor is

    int M:dJ_i^raw
     =int mu_i(dz) int_(|w|<=R) int_0^1
       (1-theta) w^T M(z+(0,theta w))w
                           [k_i(z,w)-a_0]dtheta nu(dw).  (LAR3)

For a history-dependent row the right side is its actual history
expectation. Taylor's integral remainder gives LAR2 exactly, including
the full outer tail. It is JSF's same-population tensor identity.

The Student bounds imply, in matrix order and operator norm,

    c R^(2-sigma)P_i I <=J_i<=C R^(2-sigma)P_i I,
    |D_v^m J_i|<=C_m H^(-m)R^(2-sigma)P_i,
                    m=1,2.                             (LAR4)

Constants depend on d,sigma,lambda-a_0,Lambda and the fixed bound
R/H<=1. To check them, each segment shift has length <=R and hence
its p_H factor is comparable to the unshifted one. Integrating
w tensor w over the full stable ball gives a constant multiple of
R^(2-sigma)I. Each velocity derivative falls on p_H; its absolute
derivative is at most C_m H^(-m)p_H. No derivative of the original
row is taken.

## 2. A positive continuous angular decomposition of any positive tensor

For a symmetric positive definite d-by-d matrix J and e on the unit
sphere, define

    A_J(e)=c_d(det J)^(-1/2)
                    (e^T J^(-1)e)^(-(d+2)/2),
    c_d=Gamma(d/2+1)/pi^(d/2)=d/|S^(d-1)|.              (LAR5)

With ordinary surface measure dS(e),

    int_(S^(d-1)) A_J(e) e tensor e dS(e)=J.             (LAR6)

For d=1, the sphere consists of the two points with counting measure
and A_J(+1)=A_J(-1)=J/2. In every dimension, LAR6 follows by writing
the second moment of a centered Gaussian of covariance J in polar
coordinates. The radial integral is

    int_0^infinity r^(d+1) exp(-q r^2/2)dr
                           =2^(d/2)Gamma(d/2+1)q^(-(d+2)/2).

Thus the constant in LAR5 is exact. A_J is positive, even in e,
smooth on the positive matrix cone, and homogeneous of degree one.

Set a_i(z,e)=A_(J_i(z))(e). The normalized matrix
J_i/[R^(2-sigma)P_i] lies in a fixed compact subset of the positive
matrix cone. LAR4, the corresponding relative derivatives of P_i,
and the smooth homogeneous formula LAR5 give

    c R^(2-sigma)P_i<=a_i(z,e)<=C R^(2-sigma)P_i,
    |D_v^m a_i(z,e)|<=C_m H^(-m)a_i(z,e),
                           m=1,2, uniformly in e.      (LAR7)

This continuous angular representation avoids singular directional
rows. A finite sum of line-supported jump channels alone would not
be dominated by nu in dimension greater than one.

## 3. The directional Laplace resolvent turns the tensor into positive jumps

Let ell>0 satisfy C_2 ell^2/H^2<=1/2, with C_2 from LAR7. For each
unit e, let Gamma_ell^e be the probability law of S e, where S has
density exp(-|s|/ell)/(2ell). It satisfies on the velocity space

    (I-ell^2 D_e^2)Gamma_ell^e=delta_0.

Define the positive receiving intensity density

    Q_i(z,e)=a_i(z,e)/ell^2-D_e^2 a_i(z,e).               (LAR8)

Then

    a_i/(2ell^2)<=Q_i<=3a_i/(2ell^2),
    Gamma_ell^e*_v Q_i-Q_i=D_e^2 a_i.                   (LAR9)

The second identity follows by applying the resolvent to
(I-ell^2D_e^2)a_i/ell^2. Its terms are integrable by LAR7 and the
finite mass of P_i, so this is an ordinary distributional convolution
identity, without an arbitrary constant or a boundary condition at
infinity. Integrating over e and using LAR6 gives

    div_v div_v J_i
       =int_(S^(d-1))[Gamma_ell^e*Q_i-Q_i]dS(e).         (LAR10)

Because Q_i is even in e, the mixture of the line channels is the
absolutely continuous mark density

    j_i(z,w)=Q_i(z,w/|w|)
                      exp(-|w|/ell)/(ell |w|^(d-1)),
                        w!=0.                          (LAR11)

Indeed the positive and negative radial halves of the one-dimensional
Laplace law contribute equally; the Lebesgue polar Jacobian is
|w|^(d-1). No surface-area factor is missing: ordinary dS was already
used in LAR5--10.

Put b_i^lap(z,w)=j_i(z,w)/[P_i(z)nu(w)]. It is nonnegative and
increment-even. Its finite forward action is exactly LAR10. Therefore

    k_i^rec(z,w)=a_0+b_i^out(z,w)+b_i^lap(z,w),
    L_(k_i^rec)^*P_i=F_i.                               (LAR12)

This preserves each color's FULL forward action. In general the two
receiving rows differ; a common row is not claimed, consistently with
FQM's colored infeasibility result.

## 4. Structural and finite-activity bounds

The Laplace component obeys

    b_i^lap(z,w)
       <=C R^(2-sigma)ell^(-3)|w|^(1+sigma)exp(-|w|/ell),
    sup_(z,w)b_i^lap<=C(R/ell)^(2-sigma),
    int b_i^lap(z,w)nu(dw)
                           <=C R^(2-sigma)/ell^2.       (LAR13)

The original outer component is at most Lambda-a_0 and has total
rate at most C R^(-sigma). Hence the full nonconstant activity is

    sup_z int[k_i^rec(z,w)-a_0]nu(dw)
                  <=M_(R,ell):=C[R^(-sigma)+R^(2-sigma)/ell^2].
                                                               (LAR14)

Choose R=ell=epsilon H for one sufficiently small fixed structural
epsilon. Then

    a_0<=k_i^rec<=Lambda_rec,
    M_(R,ell)<=C H^(-sigma),                             (LAR15)

where Lambda_rec is structural and may exceed the original Lambda.
Near zero, the nonconstant row is O((|w|/ell)^(1+sigma)); the original
outer part vanishes there. It is not an EXACT constant inner core.
Thus this construction neither contradicts MCG's same-box guard nor
asserts a same-box representation.

There is also a finite quadratic row action. The polar integral gives

    sup_z int |k_i^rec-a_0|^2 nu(dw)
       <=C[R^(-sigma)+R^(4-2sigma)ell^(sigma-4)]
       <=C H^(-sigma)       when R=ell=epsilon H.        (LAR16)

Dividing by a_0 gives the corresponding action against the constant
reference row. This is a bound for these RECEIVING collision rows.
It is not a likelihood or an overlap estimate for the physical
kinetic law, whose transport after observation is different.

## 5. A normalized binary collision bound with the stable negative term retained

Let P=P_0+P_1 have mass one, b=P_1/P, and

    r_P=sum_i int P_i(i-b)^2.

If the copied equation subtracts an additive reference row A nu,
choose A<a_0<lambda. Its full observed collision current is

    T_H=int[2b(F_1-A L_nu P_1)-b^2(F_0+F_1-A L_nu P)].

The common row a_0-A contributes exactly

    -(a_0-A) int P(z)int[b(z+(0,w))-b(z)]^2nu(dw)dz.

For the nonnegative finite remainder, write its binary test as
Phi_i=2 i b-b^2=i^2-(i-b)^2. The receiving error is nonnegative, so

    sum_i int P_i int(b_i^out+b_i^lap)
                    [Phi_i(z+(0,w))-Phi_i(z)]nu(dw)dz
                  <=M_(R,ell) sum_i int P_i(i-b)^2.

Consequently

    T_H<=M_(R,ell)r_P
        -(a_0-A) int P int(Delta_w b)^2nu(dw),           (LAR17)
    (T_H)_+/r_P<=C H^(-sigma)
                     for R=ell=epsilon H and r_P>0.     (LAR18)

The inequality also has its undivided meaning at r_P=0. No positive
receiving error, original negative square, or large-mark part is
discarded from the identity; the receiving error is only dropped in
the indicated upper bound. The normalized bound is consistent with
STP's fixed-H estimate. Its contribution here is an exact positive
finite-activity receiving representation and a proof retaining a
common stable negative term, rather than a new birth-to-descendant
regularity assertion.

## 6. Transport, source fidelity and the remaining use-point

If g is the reflected kinetic copy and H is fixed, the actual observed
equation is still STP's equation with its spatial flux correction
div_x M_i, M_i=int w p_H(w)rho_i(x,v-w)dw. LAR12 replaces only its
COLLISION action. It neither cancels that flux nor makes the observed
process a standard kinetic process with physical transport v.

The receiving rows depend on the observed priors and can differ by
color. An equality of forward collision distributions does not give
the original conditional POSTfuture, true exit ledger, common Markov
selection or native pointwise profile inequality for a replacement
law. In particular LAR16 cannot be inserted into KAO as if its
reference overlap and physical-law premises had thereby been proved.

The construction works in every dimension and every stable order.
It uses the finite-core exact tensor from JSF, the explicit Student
observation from STP, and a positive angular Laplace resolvent. It is
distinct from SCS's ACTUAL incoming complementary source, which is
defined on the original history rather than on a receiving density.
The remaining task is to use this collision refit together with the
genuine signed transport term or the native spatial trace. The
unrestricted target remains unresolved.

Frozen inputs: JSF `e0188708ab2e323db9494e2faa0de5e1eea961cf`;
STP `4e9be74162b202664b30ab3cc0cda9405ffb64a2`;
FQM `adf32f4b731ff034355e5b2afb07989ad928c2c3`;
MCG `1ff7af8174a4b6f4a0dac77789d7b38c1969324b`.
