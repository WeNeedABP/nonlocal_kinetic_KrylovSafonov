# Actual dynamics of the smoothed rank derivative

Date: 2026-10-28. Author: `/root/label_rigidity`.
Status: exact actual-law identity and an explicit unpaid nonlinear drift.
It supplies no new uniform-integrability estimate or target conclusion.

Use the one-dimensional bounded-jump actual law after the authorized
large-jump suppression, with compact initial data. Its velocity is an
L2 martingale, and all required moments are finite. Let rho,j,P denote
the spatial mass, momentum, and second-moment measures. Their exact
unweighted equations are

    partial_t rho+partial_x j=0,
    partial_t j+partial_x P=0.

Take an even Gaussian phi_r and write p_r=phi_r*rho, j_r=phi_r*j,
P_r=phi_r*P. These fields have the spatial derivatives and time
regularity needed below by the two weak equations and the moment bounds.
All calculations can alternatively be made after a time mollification
and passed on compact interior time intervals.

## RDM1. The exact equation

The smoothed rank M_r(t)=F_(t,r)(X_t) obeys

    dM_r=q_r dt,
    q_r=p_r(t,X_t)V_t-j_r(t,X_t).

Define the nonnegative conditional pair energy

    a_r(t,x,v)=P_r(t,x)-2v j_r(t,x)+v^2 p_r(t,x)
             =E'[phi_r(x-X'_t)(v-V'_t)^2].

Since X has finite variation, the product rule has no continuous or
jump cross term between p_r(t,X_t) and V_t. Substituting the two moment
equations gives exactly

    dq_r=p_r(t,X_t)dV_t
                     +partial_x a_r(t,X_t,V_t)dt.        (RDM1.1)

The derivative in the second term holds v fixed. In particular it is
P_(r,x)-2V_t j_(r,x)+V_t^2 p_(r,x), with the coefficient TWO fixed by
the mass and momentum equations.

If a_2(t,omega)=int w^2 K_t(omega,dw), then the martingale part N_r of
q_r has

    d<N_r>_t=p_r(t,X_t)^2 a_2(t,omega)dt,                (RDM1.2)
    0<c<=a_2<=C.

Both inequalities follow from the stable bounds on the retained jump
ball. This displays genuine fresh quadratic production in the rank
derivative, beyond the spatial concentration estimate alone.

## RDM2. What the existing pair estimate pays

For the relative actual pair Y=X-X', W=V-V', let
G_s(t)=E[(|.|*phi_s)(Y_t)]. The martingale identity applied to
(|.|*phi_s)'(Y_t)W_t gives

    G_s''(t)=2E[phi_s(Y_t)W_t^2]>=0.

Because the first derivative of |.|*phi_s is bounded by one, the
integral of this nonnegative collision expression on a compact time
interval J is uniformly bounded by endpoint first velocity moments.
The Gaussian derivative bound

    |phi_r'(y)|<=C r^(-1) phi_(sqrt(2)r)(y)

therefore yields only

    E int_J |partial_x a_r(t,X_t,V_t)|dt<=C_J/r.         (RDM2.1)

The exact SIGNED expectation of this drift is zero: swapping the two
independent copies changes the sign of phi_r'(Y) and leaves W^2
unchanged. Likewise E q_r(t)=0 for every t. These linear cancellations
are consistent with the fixed uniform mean rank; they do not control
absolute values or nonlinear functions of q_r.

## RDM3. The precise nonlinear debt

For a smooth convex function Phi with bounded derivatives, the actual
jump formula reads

    d E Phi(q_r)/dt
      =E[Phi'(q_r) partial_x a_r]
       +E int [Phi(q_r+p_r w)-Phi(q_r)
                             -p_r w Phi'(q_r)] K_t(dw). (RDM3.1)

The second term is nonnegative and contains the actual stable source.
The first term has no established sign or scale-uniform bound. The
unweighted odd-pair cancellation does not survive its Phi'(q_r) factor.
Using (RDM2.1) absolutely gives a C/r loss, which cannot prove the
product-space uniform integrability required by CPT1/RTB.

Thus a viable new argument would need a source-sensitive cancellation
or capacity estimate for this nonlinear transport term, or a different
estimate for the conditional crossing current. The currently audited
negative-Sobolev and fractional rank bounds do not supply that step.
The complementary-digit example in CPT has zero quadratic production
and shows why even a uniformly bounded averaged Rice density is an
insufficient replacement for such an estimate.
