# The standard unrevealed future kinetic copy gives the exact directed balance

Date: 2026-10-27. Author: `/root/fresh_noise`.
Status: complete auxiliary candidate, self-checked; independent review requested.
This is a simplifying specialization of OSC. The covariance/clock of the
stable copy is UNREVEALED; it is not the earlier Gaussian-clock observation.

Inputs: OSC, ISS, OVP, and NCA,
`actual_near_constant_absolute_copy_budget_20261027a.md`,
`9ad3e8ca6406686e03367ddf2c7b5ca5667bca45`. The formulas below also directly verify
all generator identities, so no limiting assertion about smooth cutoffs
is required.

## SFC1. The step profile and its two boundary atoms

Let nu_sigma(dw)=|w|^(-d-sigma)dw, choose 0<A<=lambda/2, and put
D_r w=(r w,w). Define the reflected stable phase copy by Levy measure

    N_h^-=A integral_0^h (D_(-r))_#nu_sigma dr.

Its characteristic exponent is

    Psi_h^-(xi,eta)=A c_(d,sigma) integral_0^h
                                            |eta-r xi|^sigma dr.

Thus it is exactly a spatial reflection of a free kinetic stable
increment with additive velocity intensity A. Its full probability
law k_h is used as an observation density; no Gaussian covariance or
subordinator path is included in the observation.

The auxiliary derivative is the positive oblique measure

    S_h=partial_h N_h^-=A (D_(-h))_#nu_sigma.

Differentiating the slope integral in distributions gives

    (partial_h+v.dot.grad_x)N_h^-
                       =2 S_h-A(D_0)_#nu_sigma.          (SFC1.1)

For a direct check, test transport against a smooth compactly supported
function. Since `v.dot.grad_x Phi(-r w,w)=-partial_r Phi(-r w,w)`,
integration by parts gives the endpoint at r=h minus the endpoint at
r=0. Adding partial_h supplies a second r=h endpoint. The normalization
and signs are therefore exact in every dimension.

Fourier differentiation now yields

    partial_h k_h+v.dot.grad_x k_h
                          =2 L_(S_h)k_h-A L_0 k_h,
    partial_h k_h=L_(S_h)k_h.                            (SFC1.2)

Their difference is the usual backward-transport kernel equation
`partial_h k_h-v.dot.grad_x k_h=A L_0 k_h`.

## SFC2. Pointwise scores and current estimates already have verified inputs

The full copy is the additive kinetic kernel covered directly by the
primary theorem checked in ISS1. Its dyadic band has Levy measure

    N_h^--N_(h/2)^-=A integral_(h/2)^h (D_(-r))_#nu_sigma dr,

which is an invertible shear/dilation of another free kinetic increment.
ISS3 therefore supplies the full-copy and band score bounds, all relative
first/second derivatives used in OVP, and the polynomial vertical
translation comparison with M=2(d+sigma). No remainder extraction is
necessary in this special case.

The copy is monotone in h, has the same kinetic scaling, and has all
required sub-sigma moments. Consequently OVP's positive-current bound
and NCA's finite-horizon risk argument hold unchanged, with

    gamma=sigma/(2d+3sigma+2).

This includes the positive part before the Gaussian-current and direction
integrals when the residual retains a positive lower bound, and the
direct physical-current formulation otherwise. Compactness is needed
only for the all-horizon coarse tail, as stated in OVP; finite-horizon
positive bounds need none.

## SFC3. Exact actual balance and all four rectangle edges

Use an existing whole-space actual process and live bounded color F,
with `(partial_t+v.dot.grad_x+L_K)F=g`, as in NCA. Define

    p=k_h*mu_t, q=k_h*(F mu_t), m=q/p,
    E_u(t,h)=integral q^2/p.

Let T_res be the genuine old-posterior passive current of
`K_res=K-A|w|^(-d-sigma)`. Let C_K and S_g be exactly NCA4's full-original-
kernel live cross term and source term. Then the two identities in
SFC1.2 and the perspective product rule give

    (partial_t-partial_h) E_u
                              =T_res+2 C_K+2 S_g.         (SFC3.1)

Indeed the (partial_t+partial_h) equation contributes T_K-2D_S+A D_0,
and partial_h E_u=-D_S. Subtracting the auxiliary derivative twice
leaves T_K+A D_0=T_res. The negative additive passive current is
`T_A=-A D_0`, so the cancellation uses the exact original normalization.

On 0<=t<=T and h_0<=h<=H, integration of the left side gives

    integral_(h_0)^H [E_u(T,h)-E_u(0,h)]dh
       +integral_0^T [E_u(t,h_0)-E_u(t,H)]dt.           (SFC3.2)

All four edges are retained. For a continuous single-valued color,
E_u(t,0)=E F(t,Z_t)^2, and the second edge tends to its posterior
risk at H. The mixed/source costs on 0<h<H are the integrable
`C sqrt(H T A_F)+2 H G` bounds of NCA5. They use the full original
jump energy A_F, not an energy of the copied generator.

Thus NCA's near-constant absolute-current theorem also holds for this
standard copy. Its proof is even shorter: the positive reference
remainder is exactly D_S rather than a comparable quantity.
The near-binary microscopic mixed-current result uses the same exact
balance and has no additional reference-sign obligation.

## SFC4. Preserved distinction from a solution

A conserved initial branch label and a live solution color have different
product rules; the live cross/source terms above have not been suppressed.
A mixture of near-zero and near-one populations has order-one variance.
Neither this exact identity nor its branchwise applications pay the
macroscopic initial-label reveal defect. Local stopping/exit contributions
also require their own bounds. The unrestricted target remains unresolved.
