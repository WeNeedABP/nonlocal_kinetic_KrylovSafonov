# The exact defect of Fourier positivity and a robust paired-product obstruction

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Abbreviation: FMD27, version 1.
Status: complete auxiliary identity and conditional estimate; independent audit
requested. This retains the terms that disappear under PFM27's exact positive
Fourier-measure hypothesis. It does not assert their smallness for native laws.

## 1. General complex Fourier velocity measure

Use the SAME conservative natural forward law, scalar torus transport, and
bounded tests as PFM27 v1, frozen blob
`9fcdd85a97f805e670c945fbc02c61395c7ac308`. In particular

    r=e.v,  f_c=(r-c)/(1+(r-c)^2),  h_c=(r-c)f_c,
    |L_q^g f_c|<=Cf,
    integral h_c dmu_t^V>=kappa_a>0   at positive age t>=t0+a. (FMD1)

All original increment-even coefficients, canonical natural drift, and full
receiving tails are those of PFM; no new row is used.

Fix a spatial integer k>0 and a C2 real phase phi(t). Write

    c(t)=phi'(t)/k,
    exp[i phi(t)] integral exp(-ikx) mu_t(dx,dv)
                                    =alpha_t(dv)+i beta_t(dv), (FMD2)

where alpha_t and beta_t are finite REAL SIGNED measures. Their total
variations are each bounded by mu_t^V. No sign hypothesis is imposed.
For a bounded real velocity test F,

    integral cos(kx-phi) F dmu_t =integral F dalpha_t,
    integral sin(kx-phi) F dmu_t =-integral F dbeta_t.     (FMD3)

The convention in the second identity fixes the signs below.

## 2. Exact integrated sine identity with every defect retained

For real `zeta in C_c^1((t0,t1))`, test the actual forward equation against

    zeta(t) sin[kx-phi(t)] f_c(t)(v).

The time derivative of f_c is `-c'(t) partial_r f_c`. Compact velocity
cutoffs can be removed exactly as in PFM; on the compact support of zeta,
`r f_c=h_c+c f_c` is bounded and c,c' are finite. The resulting identity is

    k integral zeta(t) [integral h_c(t) dalpha_t]dt
       = integral zeta'(t) [integral f_c(t) dbeta_t]dt
         -integral zeta(t)c'(t)
                              [integral partial_r f_c(t) dbeta_t]dt
         -integral zeta(t) integral sin[kx-phi(t)]
                                      L_q^g f_c(t)(v) dmu_t dt. (FMD4)

To check the signs directly: the zeta' sine term is `-zeta' beta(f_c)`;
the derivative of the velocity test contributes `+zeta c' beta(f_c')`;
and phase motion plus spatial transport give `+k zeta alpha(h_c)`.
Moving the first, second, and collision terms to the other side yields FMD4.
No time derivative of beta has been presumed to be a finite measure.

If beta=0, both defect terms vanish exactly and FMD4 becomes PFM11 in
integrated form. In the general case one must retain them. The elementary
bounds `|f_c|<=1/2` and `|partial_r f_c|<=1` give, for zeta nonnegative,

    k integral zeta alpha_t(h_c)dt
       <=Cf integral zeta dt
         +(1/2) integral |zeta'| ||beta_t||_TV dt
         +integral zeta |c'| ||beta_t||_TV dt.             (FMD5)

A sharper last term is available without changing the identity:
`|partial_r f_c|<=1-h_c`, so it is bounded by
`integral zeta |c'| integral(1-h_c)d|beta_t| dt`.
This is a literal weighted defect, not an estimate of beta from the risk.
For constant carrier speed c, no acceleration defect occurs even when beta
is nonzero.

## 3. A quantitative test for a nearby positive-phase template

Let `nu_t` be an explicit probability template, not assumed to solve the
actual forward equation. Suppose its SAME Fourier mode and phase satisfy

    exp[i phi(t)] integral exp(-ikx) nu_t(dx,dv)=alpha_t^0(dv),
    alpha_t^0>=delta nu_t^V,       delta>0.                (FMD6)

Let

    epsilon(t)=||mu_t-nu_t||_TV,

where total variation means the mass of the absolute signed measure, or
equivalently the supremum over real tests of modulus at most one. Fourier
multiplication and marginal projection do not increase that norm. Thus

    ||beta_t||_TV<=epsilon(t),
    ||alpha_t-alpha_t^0||_TV<=epsilon(t),
    ||mu_t^V-nu_t^V||_TV<=epsilon(t).                    (FMD7)

Since `0<=h_c<=1`, FMD1 and FMD6--7 give at positive age

    alpha_t(h_c)
       >=delta kappa_a-(1+delta)epsilon(t).              (FMD8)

For any nonnegative zeta supported at positive age and normalized by
`integral zeta=1`, FMD5 therefore implies

    k[delta kappa_a-(1+delta)integral zeta epsilon]
       <=Cf +(1/2)integral |zeta'|epsilon
                            +integral zeta |c'|epsilon.  (FMD9)

Every error term is with respect to the ACTUAL same-time phase law or an
explicit total-variation difference. Weak convergence, path closeness, and
small noisy Brier risk do not provide epsilon(t) in this estimate.

If `epsilon(t)<=epsilon_*` on the support of zeta, rearranging gives the
necessary lower bound

    epsilon_* >= [k delta kappa_a-Cf]_+
           /[(1+delta)k+(1/2)||zeta'||_1
                                       +integral zeta|c'|dt]. (FMD10)

For fixed constant carrier speed and a fixed positive-age physical window,
the right side tends to `delta kappa_a/(1+delta)>0` as k increases. Thus an
actual law cannot be a small total-variation correction of a fixed-strength
positive-phase template at arbitrarily large spatial frequency. If the
carrier acceleration grows, FMD10 explicitly retains its exact remaining
cost; it is not silently bounded by the phase speed.

## 4. Literal paired products and what a correction must change

For PFM15's opposite-phase finite product, the highest mode has
`k=2k_N`, `phi=2phi_N`, and

    delta=b_N/[2(1+b_N)],       b_N=a_N^2/2,

by the exact positive velocity-measure comparison in PFM17. For a fixed
nonzero last amplitude and a constant carrier speed, FMD10 yields the
asymptotic lower limit

    liminf_(k_N->infinity) epsilon_*
                         >= b_N kappa_a/(2+3b_N)>0,       (FMD11)

provided that fixed amplitude and the common positive-age window are kept.
The statement concerns a family with those fixed constants; if b_N varies,
use the exact FMD10 instead of the displayed fixed-amplitude limit.

Therefore a stationary or constant-speed Galerkin correction that genuinely
repairs the full forward equation must change the phase law by an order-one
amount at each fixed-strength new protected mode. Merely verifying a small
algebraic row correction is not enough; its induced phase-law correction
must be accounted for. This does not exclude a completely different joint
law, a large correction, a velocity-dependent complex phase, or a fast
accelerating phase with its paid beta defect.

For the literal centered-eta opposite-pair ansatz, the phase density is also
even in r, so its first spatial flux vanishes. If it were an actual forward
law, its spatial marginal would consequently be constant in physical time.
That simpler observation already constrains some proposed phase motions.
FMD and PFM have the broader stated scope of arbitrary velocity measures
with the relevant Fourier structure; their proofs do not require this
reflection symmetry or a first velocity moment.

The unrestricted target still requires a native estimate for general
complex Fourier velocity measures, or a different coercive observable.
No such estimate is inferred from FMD4--11.
