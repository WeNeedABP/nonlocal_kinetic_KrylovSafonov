# Uniform full-clock current integrability away from zero copied horizon

Date: 2026-10-26. Author: `/root/alternative_analysis`.
Status: auxiliary estimates with complete proof; separate review requested.
This quantifies the legitimate order of current-clock cutoff removal on
rectangles h_0<=h<=H. It does not justify passing h_0 to zero in an
unpaid current or derive a full-clock entropy balance from a finite one.

Inputs: Gaussian score/adjoint bounds in
`full_clock_hessian_color_freezing_20261026b.md` (HCF); exact all-dimensional
directional covariance and leverage in
`all_dimensional_hessian_color_freezing_20261026b.md` (DCF).

## RCI1. Uniform retained-current bound at one positive horizon

Use d>=1, alpha in (0,1), the full directional clock m(dtheta)nu(dq),
and copied covariance C_h of DCF. Let |b|<=1 be ANY label attached to the
actual current hidden state, and let l^2/2<=kappa<=L^2/2. In particular
b may be the frozen pre-jump solution color, with an arbitrary prior.
Use observation covariance 2a(C_h+rho e_theta e_theta^T), a in a fixed
compact positive interval. HCF's individual estimates imply

    |2 int p Cov(kappa,b|O) partial_(e_theta,e_theta)m_b|
      +|2 int p E[kappa-a|O]|partial_(e_theta)m_b|^2|
                                 <=C/(rho+A_h(theta)).  (RCI1.1)

For the Hessian term use HCF1.4 with a=b, ||b||_2<=1. For the quadratic
term the posterior first derivative is bounded by twice the conditional
absolute first Gaussian score, whose squared integral is at most four
times the directional precision. All constants are uniform over priors,
state-dependent maps, and bounded labels.

For every A>0, Tonelli and scaling give

    int_0^infinity log(1+q/A)nu(dq)
      =c_sigma A^(-alpha)
                     int_0^infinity log(1+z)z^(-1-alpha)dz
      =c_sigma A^(-alpha) pi/[alpha sin(pi alpha)].       (RCI1.2)

The last identity follows by integration by parts and the beta integral;
only its finite positive value is needed. DCF gives
sup_theta E A_h(theta)^(-alpha)<=C/h. Thus integrating (RCI1.1) in the
full current Brownian interval, all directions and current sizes yields

    E_copy int_S m(dtheta)int nu(dq)int_0^q
                   (|H_s(b)|+|D_s(b)|)ds <=C/h.         (RCI1.3)

Therefore on h_0<=h<=H and physical horizon T the full absolute current
is bounded by C T log(H/h_0). Unlike the energy-paid DIFFERENCE estimate
in DCF, this bound is not integrable uniformly down to h=0.

## RCI2. The copied insertion charge has the same bounds

For an arbitrary probability prior P and |b|<=1 define

    R(P,b;D)=int [G_(2D)*(bP)]^2/[G_(2D)*P].

At fixed h,theta and q let

    Delta_(theta,q)=R(P,b;a C_h)
                    -R(P,b;a(C_h+q e_theta e_theta^T))>=0.

Gaussian differentiation with respect to added directional variance gives

    Delta_(theta,q)
      =2a int_0^q int p_rho |partial_(e_theta)m_rho|^2 d rho
      <=C log(1+q/A_h(theta)).                           (RCI2.1)

This follows first with rho in a compact positive interval by the heat
equation and integration by parts; C_h is positive definite so the same
argument holds at rho=0. Gaussian score integrability removes spatial
cutoffs without any prior moments. Conditional expectation also directly
proves the nonnegative sign. Consequently the entire copied insertion
charge at fixed h is at most C/h after expectation and integration over
theta,q, and its rectangle integral is at most C T log(H/h_0).

## RCI3. Explicit uniform removal of small and large current sizes

Since log(1+q/A)<=q/A and E A_h(theta)^(-1)<=C h^(-1/alpha),

    E_copy int_S m(dtheta)int_0^epsilon
                    log(1+q/A_h(theta))nu(dq)
      <=C epsilon^(1-alpha)h^(-1/alpha).                 (RCI3.1)

Thus the small-current contribution of either (RCI1.3) or (RCI2.1),
integrated over the rectangle and physical time, is at most

    C T epsilon^(1-alpha) h_0^(1-1/alpha).               (RCI3.2)

For the large-current tail, integration by parts gives

    int_Q^infinity log(1+q/A)q^(-1-alpha)dq
      =Q^(-alpha)log(1+Q/A)/alpha
              +(1/alpha)int_Q^infinity q^(-alpha)/(A+q)dq
      <=C Q^(-alpha)[1+log(1+Q/A)].                     (RCI3.3)

Jensen and the inverse first moment then give the rectangle bound

    C T H Q^(-alpha)[1+log(1+C Q h_0^(-1/alpha))].        (RCI3.4)

These estimates are uniform over arbitrary varying actual priors and
bounded attached colors. At fixed h_0>0 one may remove both current-size
cutoffs uniformly, for the retained absolute currents and copied insertion
charge. The latter therefore tends to zero uniformly on such a rectangle
when restricted to q outside [epsilon,Q], even if the actual prior depends
on epsilon,Q. This strengthens a merely fixed-prior dominated-convergence
statement; it uses an explicit positive lower copied horizon.

The order is material. Neither (RCI3.2) nor (RCI3.4) is uniform under an
unrestricted simultaneous h_0->0. The full-h energy-paid COLOR DIFFERENCE
estimate C sqrt(H T E) is a different bound and remains valid at h_0=0.

## RCI4. What is and is not established for the entropy balance

DAC constructs the full directional clock on existing SCI laws. The
estimates above show that all retained current and copied-insertion terms
are well-defined and absolutely integrable on positive-h rectangles,
uniformly in the current cutoffs. This does not by itself identify the
distributional derivative of the entropy potential with their sum.

In particular finite FCE used finite phase second moments when justifying
its transport terms. A full stable original law need not have those
unconditional moments. An extension should either justify the exact
free-flow/covariance cancellation BEFORE averaging and localization, or
give a separate integrability argument. There is no substitution here of
the finite-clock moment hypothesis by an unproved full-clock analogue.
The local problem also retains its actual exit/stopping entropy.

The remaining singular scale is now explicit: the general attached-color
current has the structural upper bound C/h, while the true-to-prestate
color difference has the better integrable bound in DCF. Removing the
lower copied horizon for the former still requires new cancellation or
coercivity, and no full target conclusion follows from this note.
