# A direct full-directional-clock entropy balance in mild transport coordinates

Date: 2026-10-26. Author: `/root/alternative_analysis`.
Status: complete auxiliary candidate; author checked, separate review
requested. This is a whole-space identity on positive copied-horizon
rectangles. It removes the current-clock cutoff and the phase second-moment
assumption from FCE under explicit global classical color bounds. Actual
local stopping/exit terms and the retained coefficient/color current remain.

Inputs read: `finite_clock_colored_entropy_balance_20261026.md` (FCE),
`global_solution_color_clock_20261026.md` (GSC),
`amplitude_averaged_vertical_injection_20261026.md` (AVI),
`stable_clock_fixed_prior_variance_20261026.md` (FPV), HCF, and the new
DAC, DCF, SCM, RCI files named below. The comoving-coordinate cancellation
was also independently reconstructed by the child reviewer; no separate
integrability of its two original transport terms is asserted.

## DFB1. Actual law, color assumptions, and Gaussian convention

Fix d>=1, sigma=2alpha in (0,2). Use an EXISTING actual kinetic law with
Y'=V, increment-even kernel K_r(y,v,w) between lambda |w|^(-d-sigma)
and Lambda |w|^(-d-sigma), and exact full directional clock supplied by
`directional_actual_clock_lift_20261026b.md` (DAC). In particular this can
be any fixed original SCI stable-baseline plus finite-residual law, after
the sign change Y=-X. Initial phase law is any probability measure; no
phase first or second moment is assumed. No rough SDE is newly solved.

Let 0<=F(r,y,v)<=1 be globally classical on the whole phase space for
0<=r<=T and satisfy the ACTUAL equation

    partial_r F+v dot grad_y F+L_K F=-g.                  (DFB1.1)

For the construction in this note assume

    sup(|grad_v F|+|D_vv^2 F|+|g|)<infinity.             (DFB1.2)

These are individual classical bounds, not structural constants in the
energy estimates below. They imply a bounded L_K F by evenness, Taylor
expansion for |w|<=1 and boundedness for |w|>1. Consequently the derivative
of F along free transport is bounded. This explicit assumption prevents
using finite energy alone to assert integrability of |L_K F|. A local
version would require its actual stopping/exit calculation, not merely
deleting (DFB1.2).

Write m(dtheta)=dtheta/2 and nu(dq)=c_sigma q^(-1-alpha)dq, with exactly
the TAD/DAC normalization. Conditional on actual clock history through r,
let P_r be the physical phase distribution, Gaussian endpoint marks being
averaged out. At current theta,q the frozen map T_(r,z,theta) is odd,
l<=T'<=L and gives the SAME actual original kernel. Set

    J_(theta,q)(z)=E_G F(r,z+e_theta T_(r,z,theta)(sqrt(q)G))-F(r,z),
    e_theta=(0,theta).

Taylor expansion and symmetry give uniformly
|J_(theta,q)|<=C_F min(q,1), with C_F permitted to depend on (DFB1.2).
The exact identity int m(dtheta)nu(dq)J_(theta,q)=L_K F is therefore
absolutely integrable here. Also int E|F_post-F_pre|^2 m nu=Gamma_K(F).
No future actual clock is used when compensating physical arrivals.

For a hidden joint prior (Z,b), define

    R(P,b;D)=int [G_(2D)*(bP)]^2/[G_(2D)*P],

where G_(2D) has covariance 2D. A label need not be a function of current
location when used inside an interpolation. Write K_D=A_D^*A_D for the
posterior-predictor operator on the latent prior, with observation Z+G_(2D).

## DFB2. The copied covariance process and exact removal of transport

Put B=[[0,I_d],[0,0]], F_t=exp(tB), and B_-=-B. Independently of every
actual variable, use the covariance Markov process

    dC_h=(-B C_h-C_h B^T)dh
                         +int_S int q e_theta e_theta^T N(dh,dtheta,dq),
    C_0=0, intensity(N)=dh m(dtheta)nu(dq).              (DFB2.1)

Its SINGLE-h law is DCF/SCM's int_0^h q(-u theta,theta)(-u theta,theta)^T N,
by time reversal of the independent increments. The h-indexed processes
are not claimed identical. In particular C_h is positive definite for
h>0 and has all required inverse moments on h>=h_0>0.

Define the comoving actual prior and the pure-jump copied covariance

    Ptilde_r=F_(-r)#P_r,
    D_h=F_h C_h F_h^T
       =int_0^h int_S int q(F_u e_theta)(F_u e_theta)^T N(du,dtheta,dq).
                                                               (DFB2.2)

D_h is positive semidefinite increasing and has NO covariance drift. An
invertible linear change of observation coordinates gives, for every
prior without moments and with its label transported along that change,

    R(F_t#P,b;D)=R(P,b;F_(-t) D F_(-t)^T).               (DFB2.3)

The Jacobian cancels between the squared colored density, denominator
and observation integral. Equivalently the two observations generate
isomorphic sigma-fields, so the conditional-expectation norm is identical.

Consequently the physical entropy is EXACTLY

    R(P_r,F(r,.);a C_h)
      =R(Ptilde_r,F(r,F_r .);
                         a F_(-(r+h))D_h F_(-(r+h))^T). (DFB2.4)

Along partial_r-partial_h the parameter u=r+h is fixed. In these
coordinates an actual jump has direction F_(-r)e_theta, while a copied
increment at h has transformed direction F_(-u)F_h e_theta. They agree
when u=r+h. Thus transport cancels by an exact finite coordinate identity,
BEFORE any transport derivative or expectation is taken. In particular
no integrability of |V|, |Z|^2, or a condition-number-weighted transport
gradient is required.

## DFB3. Why the full-clock chain rule is legitimate on h>=h_0

This section supplies the analytic step rather than inferring it from
the formal cancellation. Fix u in a compact interval, h>=h_0>0, and use
the right side of (DFB2.4) with u temporarily held independent of r,h.

For a fixed positive Gaussian covariance and a fixed observation point,
the convolved state and colored measures are finite-variation functions
of physical r after the comoving change. Indeed a bounded C2 test phi
has conditional state-jump increment

    int Ptilde_(r-) E[phi(z+F_(-r)e_theta T(sqrt(q)G))-phi(z)],

whose absolute value is <=C_phi min(q,1), using zero mean and E T^2<=L^2q.
The colored test F(r,F_r z)phi(z) obeys the same estimate by (DFB1.2),
and its continuous derivative along r is bounded by |L_K F+g| times
|phi|. Conditional on the clock, sum_(q<=1)q is finite almost surely,
and the q>1 atoms are finite. Applying the original Ito formula and
conditional innovation from DAC proves the weak measure equations;
the Gaussian tests follow by their bounded derivatives. This does not
re-solve a truncated trajectory or presume finite total variation of the
UNSMOOTHED measures in total-variation norm.

The stronger L1 estimate needed to interchange this chain rule with the
observation integral is explicit. Let Sigma be the fixed positive Gaussian
covariance, xi=F_(-r)e_theta, and ell=xi^T Sigma^(-1)xi. For one clock
jump, Gaussian directional derivative norms satisfy
||partial_xi phi_Sigma||_1<=sqrt(ell) and
||partial_xixi phi_Sigma||_1<=sqrt(2)ell. Oddness gives E W=0 and
E W^2<=L^2 q for W=T(sqrt(q)G). Symmetric Taylor expansion, integrated
in the observation variable, yields for the state and colored densities

    ||delta p||_1<=C q ell,
    ||delta q||_1<=C_F q[1+sqrt(ell)+ell].               (DFB3.0)

For the second bound differentiate twice in the scalar displacement w
the product F(r,physical_z+e_theta w)phi_Sigma(o-z-xi w).
Its three second-derivative terms are bounded in L1 by the velocity
Hessian bound, twice the velocity-gradient bound times sqrt(ell), and
sqrt(2)ell, respectively. Translation of the Gaussian does not change
these norms. Average the Taylor remainder against the actual pre-prior
and W. For large q both density increments have L1 norm at most two.
The continuous colored drift has L1 norm at most sup|L_K F+g| dr.

On the cone |q|<=p, p>0, the perspective has derivatives
partial_p(q^2/p)=-(q/p)^2 and partial_q(q^2/p)=2q/p. The segment between
two such pairs stays in the same cone. Therefore POINTWISE

    |q_1^2/p_1-q_0^2/p_0|<=|p_1-p_0|+2|q_1-q_0|.

Equation (DFB3.0), the summable small-q clock mass, and the finite number
of large jumps give actual L1 bounded variation of the smoothed densities
and their quotient. Tonelli then supplies pointwise bounded variation for
almost every observation and permits the ordinary finite-variation quotient
chain rule, including its exact jump differences, to be integrated in
observation. This argument controls absolute pointwise variation; a bound
only on the absolute INTEGRATED entropy jump would not have sufficed.

For additional useful entropy bounds, an unchanged attached bounded label
and heat interpolation of one actual
state jump and the Gaussian score/adjoint bounds of HCF give

    |Delta R_state|<=C q ell, ell=xi^T Sigma^(-1)xi,      (DFB3.1)

with xi=F_(-r)e_theta and Sigma the positive observation covariance.
For the true terminal color, its heat martingale has coefficient bounded
by L sup|grad_v F|; its initial seam is at most C_F q. The same score
bounds give

    |Delta R_actual|
       <=min(2,C_F q[1+ell+sqrt(ell)]).                 (DFB3.2)

For detail, with constant external covariance, the interpolation derivative
consists of -2 int p E[kappa|O]|partial_xi m|^2,
2 int p Cov(kappa,zeta|O)partial_xixi m, and
2 int p E[A beta|O]partial_xi m. Their absolute bounds are respectively
C ell, C ell, and C_F sqrt(ell); integrate over the Brownian interval of
length q and add the bounded seam. The trivial bound 2 follows from
0<=R<=1 and also controls large q. Thus int |Delta R_actual|m nu is
finite. Continuous color drift contributes at most 2 sup|L_K F+g|.

The copied pure covariance jumps are monotone Gaussian garblings. Their
absolute increments are bounded by C log(1+q/A), with the appropriate
directional precision reciprocal A. On a positive h rectangle, Gaussian
inverse moments make the expectations of all these bounds finite. RCI
(`full_clock_rectangular_integrability_20261026b.md`) gives the sharper
C/h bound at the aligned directions and explicit current-q tails uniform
over the actual priors. These facts justify spatial cutoffs and summation
over infinitely many q intervals in the quotient chain rule.

For precision about the diagonal parameter in (DFB2.4), work first at
fixed u. On any compact r,h rectangle with h>=h_0, the expected entropy
has the integral evolution just proved separately in r and h. Its jump
integrands are continuous in the positive copied covariance by Gaussian
differentiation and dominated score bounds. The copied process is
stochastically continuous at deterministic h. More explicitly,
D_h>=D_(h_0) for h>=h_0, so the inverse norm of
F_(-u)D_h F_(-u)^T is bounded by C_u||D_(h_0)^(-1)|| throughout the
rectangle. SCM supplies every moment of this SINGLE random dominating
quantity; this proves uniform integrability rather than merely separate
pointwise moment bounds. Actual priors are continuous
in the corresponding weak, bounded-label Gaussian tests in mean: couple
the actual states across two close physical times and condition on the
extended clock, using independence of future clock increments from the
earlier state. Cadlag paths, the bounded color drift and energy, and the
Gaussian tests give this continuity. No prior moment is needed.

Now telescope along a partition of a line r+h=u: split every increment
into an r increment at fixed h and an h decrement at fixed r. The two
integral formulas and the just stated continuity, dominated by (DFB3.2)
and RCI, pass to the diagonal as the partition mesh tends to zero. This
proves the weak partial_r-partial_h identity, without differentiating u.
One can first restrict copied covariances to compact positive sets in
these continuity arguments; their complement tends to zero using inverse
moments and finiteness of the largest eigenvalue, while the integrated
current bounds remain uniformly integrable. This restriction is analytic
localization, not a new actual path law or an omitted entropy flux.

## DFB4. Exact complete identity with no current cutoff charge

Fix 0<a_0<a_1<l^2/2, W=log(a_1/a_0), and define

    Rbar(r,h)=E_actual_clock E_copy int_(a_0)^(a_1)
                                  R(P_r,F(r,.);a C_h)da/a.

At a current pre-prior P=P_(r-), theta,q, put rho=q-s and

    Z_s=z+e_theta P_rho T(B_s),
    zeta_s=E[F(r,z+e_theta T(B_q)) | z,B_s],
    kappa_s=(P_rho T'(B_s))^2/2,
    d zeta_s=beta_s dB_s,
    Sigma_s=2a(C_h+rho e_theta e_theta^T).

Let p_s,m_s be its Gaussian state density and posterior color. Define

    I_(theta,q)=int_0^q ds {
       -2 int p_s E[kappa_s-a|O]|partial_(e_theta)m_s|^2
       +2 int p_s Cov(kappa_s,zeta_s|O)partial_(e_theta,e_theta)m_s
       +2 int p_s E[(P_rho T')(B_s) beta_s|O]partial_(e_theta)m_s }.
                                                               (DFB4.1)

All expectations below retain the same actual pre-prior, copied covariance
and amplitude. The complete identity is

    (partial_r-partial_h)Rbar
                       =Ibar+Ebar_disc+Qbar_disc-Sbar_g, (DFB4.2)

in distributions on 0<r<T,h>0, where

    Ibar=E int da/a int_S m(dtheta)int nu(dq) I_(theta,q),

    Ebar_disc=2E int da/a int_S m(dtheta)int nu(dq)
        <J_(theta,q),[K_(a(C_h+q e_theta e_theta^T))-K_(a C_h)]F>_P,

    Qbar_disc=E int da/a int_S m(dtheta)int nu(dq)
        <J_(theta,q),K_(a(C_h+q e_theta e_theta^T))J_(theta,q)>_P >=0,

    Sbar_g=2E int da/a <K_(a C_h)F,g>_P.

Here the source symbol g is distinct from copied horizon h.

To verify the algebra, decompose each actual endpoint entropy jump in
exactly three steps: insert covariance aq e_theta e_theta^T at unchanged
start color F; change start color to F+J; run the actual heat interpolation
while reducing the residual covariance to zero. The first step is minus
the copied insertion loss. The second is
2<J,K_(a(C_h+q ee^T))F>+<J,K_(a(C_h+q ee^T))J>. The third is exactly
(DFB4.1), by the Gaussian quotient differentiation in HCF/SIC. Subtracting
the copied h generator cancels ALL the initial insertion losses, because
actual and copied theta,q intensities agree on the ENTIRE clock. The
common-covariance linear seam cancels the actual color drift -L_K F.
Only the displayed predictor mismatch, quadratic seam and source remain.
DFB3 justifies the full-clock operations on each positive-h rectangle.

There is no C_cut term. In particular this argument does not pass through
solutions of re-solved clock-cutoff dynamics or ask that their priors
converge. It uses the original full-clock law throughout. Full original
SCI cutoffs in PHYSICAL increment size, if present, remain fixed and are
part of the exact actual kernel K in this identity.

## DFB5. All-dimensional energy bounds for the paid terms

Let E=E_actual int_0^T Gamma_K(F)(r,Z_r)dr. On 0<h<H, the exact same
energy bounds as finite FCE hold in all dimensions:

    int |Ebar_disc| drdh<=C sqrt(H T E),
    int Qbar_disc drdh<=W H E,
    int |Sbar_g| drdh<=2 W H E_actual int_0^T |g(r,Z_r)|dr. (DFB5.1)

Here the first bound also holds for the integral of absolute latent
pairings before averaging. The quadratic bound follows from 0<=K<=I
and J^2<=E|F_post-F_pre|^2. The source bound uses |K F|<=1.

For completeness AVI's all-dimensional extension needed for the first
bound follows from SCM/DCF, without assuming it. At fixed prior and unit
theta, let V(D)=Var(E[b|Z+G_(2D)]). Since
q e_theta e_theta^T<=(q/A_h(theta))C_h, the log-amplitude telescope gives

    int_(a_0)^(a_1) da/a [V(a C_h)-V(a(C_h+q ee^T))]
      <=min(log(1+y),W)[V(a_0 C_h)-V(a_1(1+y)C_h)],
    y=q/A_h(theta).

Use the JOINT single-h scaling of (C_h,A_h(theta)), keeping the same C_1
inside the expectation, and denote the deterministic kinetic dilation by
S_h=diag(h I_d,I_d), distinct from the pure-jump covariance D_h in DFB2.
For fixed C_1 with eigenvalues m<=M, matrix
bracketing by diag(h^(2+1/alpha)I_d,h^(1/alpha)I_d) and its monotonicity
give the FPV logarithmic telescope

    int_0^infinity dh/h
       [V(a_0 h^(1/alpha)S_h C_1 S_h)
        -V(a_1(1+y)h^(1/alpha)S_h C_1 S_h)]
      <=alpha Var(b)log[(a_1/a_0)(1+y)M/m].             (DFB5.2)

Indeed the smaller homogeneity exponent is 1/alpha, so a dilation of h
by [(a_1/a_0)(1+y)M/m]^alpha dominates the larger comparison covariance;
the integral of a bounded monotone function minus its dilation is its
total decrement times the logarithm of that dilation. No dimension-one
step is used here.

The remaining y integral has weight y^(-1-alpha)min(log(1+y),W), hence
is finite at both zero and infinity even with log(1+y). SCM inverse
moments and the stable trace tail give uniformly in theta

    E[A_1(theta)^(-alpha)(1+log(M/m))]<infinity.

For the last statement, A_1(theta)>=m; inverse moments control log(1/m),
while M<=tr C_1 has finite positive moments of order beta<alpha. Apply
Cauchy--Schwarz with 2beta<alpha. Therefore the fixed-prior copied
insertion charge integrated over all h,q and da/a is <=C Var(b), uniformly
in theta. Integrating its finite angular measure preserves this bound.

Finally 0<=K_C-K_D<=I for D>=C, so
||(K_C-K_D)b||_2^2<=<b,(K_C-K_D)b>. Cauchy--Schwarz against J over
h,theta,q,a, followed by the original Gamma identity, proves the first
bound in (DFB5.1). At each physical time the prior remains FIXED during
this h,theta,q integration. It may vary arbitrarily at the next time.

The martingale-color current in (DFB4.1) is absorbed into half its negative
diffusion term with cost C H E by pointwise conditional Cauchy--Schwarz,
using kappa-a>=c>0, A<=L and the Brownian color energy identity. DCF
also replaces both true-color diffusion and Hessian currents by their
attached pre-jump-color versions with total error C sqrt(H T E), over
the full clock and all h>0. These are separate estimates, not a bound
on the surviving coefficient/prestate-color Hessian term.

## DFB6. Boundary formula and exact limitations

On [0,T] times [h_0,H] the left side integrates to

    int_(h_0)^H [Rbar(T,h)-Rbar(0,h)]dh
       -int_0^T [Rbar(r,H)-Rbar(r,h_0)]dr.              (DFB6.1)

The traces can equivalently be taken at almost every endpoint using the
integral evolution in DFB3. Every RHS term is absolutely integrable for
h_0>0 under the explicit hypotheses above. RCI bounds the general retained
current by C T log(H/h_0), while the paid terms in (DFB5.1) and DCF have
better bounds uniform as h_0 decreases. This does not prove absolute
integrability of the separate retained Hessian/diffusion currents at h=0.

No local exit current is included in this whole-space formula. To apply
it to the exact local target one must retain the actual stopping/exit
record and its triggering jump, or prove another valid localization.
Likewise (DFB1.2) is an explicitly stronger global regularity hypothesis
used to justify the chain rule; it is not extracted from the target's
energy bound. The mild coordinate cancellation itself is valid for every
prior and every bounded label without these derivative or moment bounds.

The completed gain is an actual all-dimensional FULL-current-clock
balance with no copied-clock omitted charge and no phase-moment premise,
on positive-h rectangles under the stated classical color assumptions.
The unresolved analytic term is the coefficient/attached-prestate-color
current, together with target localization and its spatial information
consequences. No complete Holder resolution is asserted.
