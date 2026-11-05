# Positive-horizon current audit and exact mild transport cancellation

Date: 2026-10-26. Auditor: `/root/alternative_analysis/flatness_independent`.
Status: RCI audit **NO_GAP_FOUND**; exact algebraic transport identity
proved below. A full infinite-clock entropy balance is NOT proved here.

Audited source: `full_clock_rectangular_integrability_20261026b.md`
(RCI), hash `3b9cdfb5cf04369e3b80fd7aeaffe8ab4d038c30`.
Also inspected complete `finite_clock_colored_entropy_balance_20261026.md`
(FCE), local hash `6324804107741b20ad211f395837513d2dfe55ba`.
The auditor previously authored the covariance input SCM, as disclosed in
`all_dimensional_clock_and_hessian_independent_audit_20261026b.md`.
No RCI or FCE candidate was edited.

## RMA1. The RCI bounds check with the stated positive-horizon scope

Throughout, Gaussian observation covariance is 2D in the notation
R(P,b;D); b is a bounded hidden label, |b|<=1. HCF's directional score
and adjoint estimates give each retained quadratic or Hessian current
an absolute bound C/(rho+A_h(theta)), uniformly over its hidden prior.
Integration in the current interpolation age gives log(1+q/A_h).

For A>0, integration by parts and q=Az give

    int_0^infinity log(1+q/A)nu(dq)
         = c_sigma A^(-alpha) pi/[alpha sin(pi alpha)].

Uniform E A_h(theta)^(-alpha)<=C/h and finite sphere mass therefore
give the retained absolute current bound C/h. For the copied insertion
charge, directional heat differentiation gives exactly

    R(P,b;aC_h)-R(P,b;a(C_h+q ee^T))
       = 2a int_0^q int p_rho |partial_e m_rho|^2 d rho.

Its sign is nonnegative also by conditional-expectation contraction.
Because C_h is positive definite, derivative arguments can include
rho=0. Gaussian score bounds justify compact-cutoff removal for arbitrary
priors, without phase moments. This charge has the same logarithmic
upper bound and hence the same C/h estimate.

At h_0<=h<=H, the retained absolute currents and copied charge thus have
integrated bounds C T log(H/h_0). The small-current estimate follows from
log(1+q/A)<=q/A, giving

    C epsilon^(1-alpha) h^(-1/alpha)

at fixed h, and at most C T epsilon^(1-alpha) h_0^(1-1/alpha) on the
rectangle. Here alpha<1 makes int_(h_0)^H h^(-1/alpha)dh finite and
bounded by a constant times h_0^(1-1/alpha).

For the large-current tail, integration by parts gives

    int_Q^infinity log(1+q/A)q^(-1-alpha)dq
       <= C Q^(-alpha)[1+log(1+Q/A)].

Jensen with the first inverse moment and h>=h_0 gives the RCI bound

    C T H Q^(-alpha)[1+log(1+C Q h_0^(-1/alpha))].

All these estimates are uniform over varying priors and bounded colors.
They therefore justify removal of current-size cutoffs in THESE terms
on positive-horizon rectangles, even for cutoff-dependent priors. They
do not give uniform integrability as h_0 decreases to zero. They also do
not identify any entropy distributional derivative merely because its
candidate right side is integrable.

## RMA2. Exact free-flow identity for any prior, without moments

Let P be any probability law on R^(2d), let Q be a signed measure with
|Q|<=P representing its bounded label, and define

    R(P,Q;D)=int [G_(2D)*Q]^2/[G_(2D)*P],

where G_(2D) is centered Gaussian with covariance 2D and D is positive
definite. If F is ANY invertible linear map, change of variables in the
Gaussian convolution gives

    R(F#P,F#Q;D)=R(P,Q;F^(-1) D F^(-T)).            (RMA2.1)

Indeed the convolved densities on the left, evaluated at Fz, equal
|det F|^(-1) times the corresponding densities on the right. One factor
of this determinant survives in the density quotient and is canceled
by the output integration Jacobian. Neither P nor Q requires moments
or a density. The integral is always finite because |Q|<=P and R<=1.

For FCE's y'=v convention put

    B=[[0,I_d],[0,0]], F_r=exp(rB),
    Ptilde_r=F_r^(-1)#P_r, Qtilde_r=F_r^(-1)#Q_r.

The copied covariance process has deterministic drift -B C-C B^T;
write Ctilde_h=F_h C_h F_h^T. Then Ctilde has no continuous drift and
its copied jump at age h in velocity direction theta is

    q (F_h e_theta)(F_h e_theta)^T,
    e_theta=(0,theta).

Applying (RMA2.1) gives the exact pointwise identity

    R(P_r,Q_r;aC_h)
       = R(Ptilde_r,Qtilde_r;
                 a F_(r+h)^(-1) Ctilde_h F_(r+h)^(-T)). (RMA2.2)

Along the vector field partial_r-partial_h, s=r+h is constant. Hence
the deterministic covariance transformation on the right has no
derivative along that vector field. The actual comoving jump direction
is F_r^(-1)e_theta. The copied jump direction after its fixed-s pullback
is exactly

    F_s^(-1) F_h e_theta = F_r^(-1)e_theta,

so the two insertion directions still match. This is a direct finite
identity; it never forms either separate transport entropy pairing and
does not require prior phase second moments. Averaging over independent
random priors and copied clocks preserves the identity because R<=1.
It remains valid with opposite kinetic sign after consistently changing B.

## RMA3. What the mild identity resolves and what still needs proof

RMA2 removes the phase-moment requirement for the deterministic transport
cancellation itself. In coordinates (r,s=r+h), the desired combined
derivative would be a pure jump/color evolution of the two variables in
RMA2.2 at fixed s. The positive-horizon current bounds in RMA1 are
compatible with that route.

However, the existence and identification of this full infinite-clock
distributional derivative still require a stochastic/weak chain-rule
argument for the actual clock-conditioned prior and color. The mild
identity alone is not such an argument. In particular, original energy
controls int |Delta F|^2 K but need not, by itself, imply integrability
of |L_K F| under an arbitrary unbounded prior. One should not separate
the PDE drift -L_K F from the linear disclosure seam int J_q nu(dq)
and then average two possibly nonintegrable terms.

A possible rigorous formulation uses the ORIGINAL solution-color
semimartingale and product tests before optional projection. For a smooth
bounded phase test phi in the comoving coordinates, the product F phi
has drift

    -h_source phi + F L phi + Gamma(F,phi),

where Gamma(F,phi)=int Delta F Delta phi K. No separate L F appears.
For bounded derivatives of phi, its state generator is integrable under
the stable bounds after the usual small-jump compensation, and the cross
term is controlled by Cauchy--Schwarz using original color energy and
the corresponding test-function jump energy. This can support an
optional-projection and compensated-clock chain rule. That chain rule,
including passage through the nonlinear posterior quotient, must still
be supplied; it is not claimed in this note.

Alternatively, one may impose/localize sufficient classical derivative
bounds, cancel seams at a finite stage, and then use verified bounds to
remove only the needed cutoffs. Such localization must retain its actual
stopping and exit entropy. Truncating and re-solving the original
measurable law is not automatically an equivalent operation.

Thus RCI is approved in its stated scope, and exact mild transport
cancellation is available without phase moments. A full-clock balance,
its actual exit record, and the singular h_0->0 limit of the retained
attached-color current remain separate obligations.
