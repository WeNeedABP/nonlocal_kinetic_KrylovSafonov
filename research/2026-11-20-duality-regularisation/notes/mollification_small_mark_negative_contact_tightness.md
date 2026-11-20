# Small-mark negative contact tightness on the fixed-height experiment

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **NCT34**.
Status: a uniform-fine-age lower bound for the literal full-height
multiplier, and a quantitative negative-curvature tail estimate.
This is a hard fixed-height-core statement. It does not import
uniform height-tail integrability into an occupation-only experiment.

Complete inputs read: FHC34
**4e89321a2d1c99c9826a5cf43dd8fa05b2bf1a82**,
TDP34 **301a78ee51cf9631920dd14fe1927989dab99e2d**, FUC34,
FHK34, and the exact FCM/ABD fixed-band support-function calculations.

## 1. A pointwise negative second-difference estimate

Keep FHC's notation. In particular F_i>=0 globally, the live
cohort-i sources have F_i<M0, chi=T_*-t>=Delta>0 on the wedge,
and the actual observed quadratic tests are

    phi_i,h=K_h^*T_i,       0<=T_i<=1.

TDP's relative first and second derivatives of the triangular
kernel imply the same derivative bounds for every nonzero phi_i,h.
Consequently

    D_v^2 log phi_i,h>=-C h^(-2/sigma)I.

The case phi identically zero follows by approximation. Integrate
this lower logarithmic Hessian bound along both receiving signs and
use the arithmetic mean of their exponentials. The linear gradients
cancel into a cosh factor. Thus

    (delta_w^2 phi_i,h)_-
        <=C phi_i,h min(1,|w|^2 h^(-2/sigma)).       (N1)

This is a negative-part estimate, not an absolute second-difference
bound. Positive receiving mass at small ages can still be large.

## 2. Integrating the full-age coefficient near mark zero

The actual objective coefficient is

    c(t,z,w)=int_e^(H-zeta t)
                 sum_i r_i(t,z)delta_w^2 phi_i,h(t,z)dh.

Use `(int f)_-<=int f_-`, r_i>=0, and the exact Euler pairing
`sum_i int phi_i,h dmu_i=M_obs(t,h)`. N1 gives

    int dt int mu int_(|w|<rho)c_- nu(dw)
       <=C int dt int_e^(H_t) M_obs(t,h)/h
                  min(1,(rho/h^(1/sigma))^(2-sigma))dh. (N2)

At hard fixed-height sources FHK/FHC give, uniformly in U and e,

    M_obs(t,h)<=C_M0[h+h^(1+sigma)]<=C_M0' h
                                              for 0<h<=H<=1.

Split the h integral at h=rho^sigma. For sufficiently small fixed
rho, direct integration proves

    int dt int mu int_(|w|<rho)c_- nu
                         <=C_M0 Omega_sigma(rho),       (N3)

where one may take

    Omega_sigma(rho)=rho^sigma,              0<sigma<1;
                      rho[1+|log rho|],      sigma=1;
                      rho^(2-sigma),        1<sigma<2.

For example above rho^sigma the integral is
`rho^(2-sigma) int_(rho^sigma)^H h^(1-2/sigma)dh`.
This explains both the order change and the logarithm. Constants
depend on the fixed sigma, native core, observer and horizon, but
not on e, U or the actual source flow.

## 3. A negative full-age dual cannot have a vanishing multiplier

Fix the actual FHC flow and its full-height dual with allowance
margin d-C_ref>=d/2. Test its interval support with the row equal to
k on the controlled marks |w|<rho and equal to ell on the remaining
controlled marks, and use zero control outside the objective horizon.
Outside the annulus the baseline is already ell. This is a test of
the support function, not a claim that the test row is source-feasible.

The constant ell current is nonnegative after FHC's reserved branch
is subtracted. The only potentially negative objective correction is
bounded by the small-mark c_- term in N3. For the source correction,
full receiving nonnegativity gives at every live source

    delta_w^2 F_i>=-2M0.

Hence its large-mark negative part is at most C M0 rho^(-sigma).
The allowance term is nonnegative and can be dropped only after
its sign is recorded. The exact support-function test therefore gives

    D_e(tau)>=-C_M0 Omega_sigma(rho)
                         -C tau M0 rho^(-sigma).          (N4)

No W-only barrier remainder is needed here: FHC uses the literal
FULL nonnegative height as its source. Its already stated exterior
reference debt remains inside the positive allowance margin.

Choosing rho as a function of small tau yields

    D_e(tau)>=-C_M0 sqrt(tau),                 sigma<1;
    D_e(tau)>=-C_M0 sqrt(tau)[1+|log tau|],     sigma=1;
    D_e(tau)>=-C_M0 tau^(1-sigma/2),            sigma>1.   (N5)

At tau=0 take rho down to zero. Therefore the fixed negative current
gate in FHC forces

    tau>=tau_min>0,                                     (N6)

uniformly in its fine age e and enlarged finite upper row U, after
the actual finite-stage debts. Together with FHC's allowance upper
bound, the literal full-height multiplier remains in a fixed
positive compact interval. This is stronger than importing the
fixed-positive-age FCM envelope, whose constant can depend on h0.

## 4. Negative height-curvature is uniformly tight at small marks

On a live source of colour I the residual is

    R=c-tau chi delta_w^2F_I.

The scalar inequality

    tau chi (delta_w^2 F_I)_- <=R_+ +c_-             (N7)

is exact. FHC's support estimate controls the actual integral of
R_+ on its annulus by C/(U-Lambda). Use N3, N6 and chi>=Delta to get

    int_(objective time) int mu
        int_(A intersect {|w|<rho})(delta_w^2 F_I)_- nu
         <=C[1/(U-Lambda)+Omega_sigma(rho)].         (N8)

For the complete mark statement retain the corresponding negative
exterior curvature debt and then remove it using the fixed-classical
compact-source estimates. The normalization is that of FHC's
literal heights; no factor alpha is missing from N7--8.

Thus the high-control one-sided limit has a genuine tightness
estimate for its negative velocity curvature near mark zero. It
does not control the positive curvature, receiving-centre defects,
or the temporal variation of the posterior tests. DMC34's one-centre
counterdiagnostic remains compatible with N8.

## Scope restriction for an occupation-only law

Without hard fixed-height killing, a mean-height occupation bound
alone gives an HLC critical bulk bound but need not make the
small-age part of that bulk uniformly integrable. N2 still holds,
but the uniform rate N3 cannot simply be inferred from that total
bound. The estimates above are therefore not transplanted to a
conservative/full-age experiment unless its required height-tail
or small-age tightness is separately proved on the same law.
