# Triangular stable observation preserves the relative dyadic estimates

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **TDP34**.
Status: an exact extension of the independent-observer derivative,
translation and dyadic estimates to the already established triangular
observer. No new transport-commutator theorem or original rough-row
kernel estimate is claimed.

Complete sources read: TAF32,
`../../2026-11-19-morning-continuation/notes/receiving_triangular_stable_auxiliary_flow.md`,
**88b7ad126f2be716c60122ff614419979e816454**, and its full matching audit;
SKR28 v2,
`../../2026-11-17-evening-continuation/notes/product_stable_kernel_relative_derivatives_and_cell_current.md`,
**d6d1362764f835a282ded962c6af64925e17fe31**; SDP34 v2,
**43a0b940e5202ef055057cb3d4a0ec0ec0901d2a**; and DPW34,
**e9ccd673002837de9caf36ebe45a80c6c05b9b62**.

The sole primary kernel input is Hou--Zhang, *Heat kernel estimates for
nonlocal kinetic operators*, <https://arxiv.org/html/2410.18614v2>,
Theorem 1.1, (1.13)--(1.14), in its autonomous isotropic case. SKR
checks the reflection, fixed-order derivatives and polynomial shifts
used here. None is asserted for the original measurable coefficient.

## 1. The fixed observer and its dyadic increment

Write `sigma in (0,2)` and

    nu(dw)=|w|^(-d-sigma)dw,
    D_r w=(-r w,w),
    S_r phi=(1/2)int delta_(D_r w)^2 phi nu(dw),
    psi_r(xi,eta)=c_(d,sigma)|eta-r xi|^sigma.

Fix a structural amplitude `b>0`. The case `m=1` of TAF is enough:

    Khat_h=exp[-b int_0^h (1-r/h)psi_r dr].          (T1)

The weight `g_h(r)=b(1-r/h)_+` is increasing in `h` for every `r>=0`.
Thus for `h_2>h_1` its difference is a positive Levy measure and

    K_(h_2)=K_(h_1)*L_(h_1,h_2)

for a genuine probability convolution. In particular let `L_h` be
the increment between `h/2` and `h`. Its slope weight is exactly

    g_h(r)-g_(h/2)(r)
       =b r/h              on 0<=r<=h/2,
       =b(1-r/h)           on h/2<=r<=h,
       =0                  otherwise.             (T2)

On the fixed inner interval `I_h=[h/2,3h/4]`, BOTH the weight in T1
and that in T2 are at least `b/4`. Therefore BOTH kernels factor as

    K_h=F_h*P_h,       L_h=F_h*Q_h,                 (T3)

where `P_h,Q_h` are probability laws and

    Fhat_h=exp[-(b/4) int_(h/2)^(3h/4)psi_r dr].    (T4)

There is no regularity assumption on the residual laws in T3. The
positive common factor already supplies the required smooth density.

## 2. Relative derivatives and all receiving translations

Put `ell=h/4` and `r_0=h/2`. In the integral defining T4 substitute
`r=r_0+s`. Then `F_h` is the autonomous reflected kinetic stable
density at time `ell`, with amplitude `b/4`, after the shear

    (X,V) -> (X-r_0 V,V).                           (T5)

The determinant is one. Its normalized shear is uniformly bounded
under the kinetic scaling

    S_h=diag(h^(1+1/sigma) I,h^(1/sigma) I).

For example, an original velocity derivative becomes
`D_v+r_0 D_x` in the unsheared coordinates, whose two terms both have
size `h^(-1/sigma)`. Every fixed mixed derivative therefore satisfies

    |D_x^alpha D_v^beta F_h(z)|
       <=C_(alpha,beta) h^[-(1+1/sigma)|alpha|-|beta|/sigma] F_h(z).
                                                            (T6)

Here and below a derivative bound means any fixed directional tensor
component, equivalently a fixed finite-dimensional tensor norm.
Constants depend on the fixed derivative order, `d,sigma,b`, not on
`h,z` or any original source law. No all-orders growth control is used.

SKR's profile translation calculation, transported through T5, gives

    F_h(z-zeta)<=C(1+|S_h^(-1)zeta|)^M F_h(z),
    M=2(d+sigma).                                  (T7)

Consequently, for `G_h` equal to EITHER `K_h` or `L_h`, convolution
with its residual law in T3 yields the same bounds:

    |D_x^alpha D_v^beta G_h(z)|
      <=C_(alpha,beta) h^[-(1+1/sigma)|alpha|-|beta|/sigma] G_h(z),

    G_h(z-zeta)<=C(1+|S_h^(-1)zeta|)^M G_h(z).       (T8)

Combining the two gives shifted derivative domination with the same
polynomial factor. In particular all fixed products of directions
`D_(theta h) e=(-theta h e,e)`, for theta in a fixed bounded interval,
have scale `h^(-1/sigma)` per derivative. For true velocity shifts
`zeta=(0,w)`, the factor is `(1+h^(-1/sigma)|w|)^M`.

These are pointwise bounds for EVERY receiver, including the full
tails. The proof does not truncate a receiver or assume a velocity
moment of the original law.

## 3. Exact dyadic conditional estimates for finite measures

Let `mu` be any finite positive phase measure and let `b_0` be a
bounded scalar, vector or matrix tag on this SAME prior. Set

    f_h=K_h*mu,
    g_h=K_h*(b_0 mu),       beta_h=g_h/f_h,
    P(h)=int |g_h|^2/f_h.

Use the actual conditional law obtained by first sampling the
intermediate measure `f_(h/2)(y)dy`, then adding independent `L_h`.
The identity is exact:

    P(h/2)-P(h)
       =int f_h(z) Var(beta_(h/2)(Y)|Z=z)dz.        (T9)

For the gradient,

    D_v beta_h
      =E[(beta_(h/2)-beta_h)(D_v L_h/L_h)(Z-Y)|Z].

For the Hessian,

    D_v^2 beta_h
      =E[(beta_(h/2)-beta_h)(D_v^2 L_h/L_h)(Z-Y)|Z]
       -2 sym(D_v log f_h tensor D_v beta_h).       (T10)

T8 gives `|D_v log f_h|<=C h^(-1/sigma)`, as well as the relative
increment derivative bounds. Conditional Cauchy--Schwarz proves

    int f_h |D_v^j beta_h|^2
       <=C_j h^(-2j/sigma)[P(h/2)-P(h)], j=1,2.    (T11)

The same conditional calculation yields the spatial and mixed
versions with their kinetic scaling. No density of `mu`, posterior
Poincare inequality, or original transition kernel is needed.

For `0<=b_0<=1`, put `M(h)=int f_h beta_h(1-beta_h)`. Then
`P(h)=int b_0 dmu-M(h)` and T9 equals `M(h)-M(h/2)`.
The exact finite-age DPW identity and its overlap-relative bound apply
unchanged:

    int_e^H (H/h)^delta [M(h)-M(h/2)]dh/h
       <=log(2)[M(H)+delta int_e^H (H/h)^delta M(h)dh/h].
                                                            (T12)

The negative fine strip is the one retained in DPW3. This does not
assert finite zero-age bulk when the unsmoothed colour overlap is
positive.

## 4. Consequences for the current finite-flux estimates

The proofs of SDP D10--18 require only the relative derivative and
shift estimates for `K_h`, T11 for `L_h`, positivity, and ordinary
age convolution ordering. All have now been verified for T1. Hence
the high-soft-cutoff comparison at `R=kappa h^(1/sigma)` remains

    |Psi_R *_v K_h-K_h|<=C kappa^2 K_h,             (T13)

with the same moment requirement `L_cut>d+sigma/2+2` and a structural
small upper bound on `kappa`. The original common stable action and
its coefficient allocation are unchanged. In particular DPW's two
finite-flux inner-error estimates apply to this triangular observer.

Likewise NCC34's fixed-prior noisy coefficient channel and RCP34's
moving ORIGINAL-source covariance tag use the same conditional
derivatives and therefore retain their stated scopes. A moving tag
still has its real profile source. The factor proof does not remove
that source or identify a receiving potential with physical mass.

## 5. L1 interpretation of the inherited transport identity

For clarity, TAF's operator identity can be used for every
`sigma in (0,2)` without a first velocity moment. If `0<=r<=h`, T8
and symmetric second differences give

    ||delta_(D_r w)^2 K_h||_1
       <=C min(1,h^(-2/sigma)|w|^2),
    ||S_r K_h||_1<=C/h.                            (T14)

The same holds for its convolution with a finite prior, with the
factor `mass(mu)`. Thus all the constant generators below have
honest L1 representatives at positive age. In distributions, TAF
gives

    (T-partial_h)(K_h*mu)
       =K_h*(Tmu)-b S_0(K_h*mu)+(1/h) Mcal_h(K_h*mu),
    Mcal_h=b int_0^h(1-r/h)S_r dr.                 (T15)

The commutator is justified either in Fourier distributions or first
on compact smooth tests and then by T14. One must NOT replace that
argument by an unproved integral of `|v||grad_x K_h|`. The signed
physical generator and any physical spatial boundary/source still
require their own exact limiting argument. T15 is the PREVIOUS TAF11
at `m=1`, included for the use-point and attribution, not a new result.

Finally the observer has the standard marginal stable tails:

    P(|V_noise|>r)<=C min(1,b h r^(-sigma)),
    P(|X_noise|>r)<=C min(1,b h^(1+sigma) r^(-sigma)). (T16)

Indeed setting respectively `xi=0` and `eta=0` in T1 gives isotropic
stable exponents with those exact scaling orders. A union bound is
available for phase separation. These are tails of the independent
observer only and import no moment of the physical law.

## 6. Scope of the combination

TDP supplies the previously needed link from the autonomous kernel
derivative input and SDP/DPW to the prior triangular transport
observer. It does not pay the positive physical tail at rate
`R(h)^(-sigma)`, establish the same-mark coefficient energy, or
complete the physical fine/coarse/source/exits rectangle. It cannot
imply a generic full-phase adjoint Lq estimate under the target
hypotheses. Its derivative and dyadic conclusions are valid for
arbitrary finite original measures precisely because they concern a
declared independent observation of those measures.
