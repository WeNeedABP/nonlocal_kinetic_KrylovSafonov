# The stronger spatial projection of the source-paid kinetic estimate

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: auxiliary actual-law corollary candidate; independent audit
requested. The observation is physical `(t,X_t)`, with the original
velocity retained inside the exact source kernel. No terminal density
or native colour contradiction is inferred.

## 1. Exact input

Use K1--K4 of
`duality_source_paid_finite_activity_krylov_estimate.md`, blob
`8496f62ba3df9bcec168bef774eea1199727b2ae` (FA).
Thus mu_t is one actual finite population of initial mass M,

    A_H=E int_0^H int |q-u|nu(dw)dt<infinity,

and its exact forward equation has the finite signed PHASE source
xi from FA K2, satisfying `||xi||_TV<=2 A_H`. The velocity row may
depend predictably on the whole past. No velocity moment, product
factorization, or density of the initial population is required.

## 2. The exact spatial kinetic kernel

For the constant-u isotropic stable reference,

    X_t=x+t v+int_0^t L_s ds.

The centered spatial component is isotropic sigma-stable, because
its characteristic function is

    exp[-c_u |xi|^sigma int_0^t(t-s)^sigma ds]
       =exp[-c_u t^(1+sigma)|xi|^sigma/(1+sigma)].      (P1)

Let k_t be its probability density and set

    Q_X=d(1+1/sigma),           p_X=1+1/Q_X.

Stable scaling and the fixed time-one density bounds give

    ||k_t||_1=1, ||k_t||_infinity<=C t^(-Q_X),
    ||D_x k_t||_1<=C t^(-1-1/sigma).                 (P2)

For completeness, the needed finite time-one infinity norm follows
by Fourier integrability of exp(-c|xi|^sigma), and the derivative L1
bound follows by Gaussian subordination and its finite negative
moments, as in FA K5 and historical FDM.

Projecting the ACTUAL Duhamel identity gives

    rho_X(t,x)
      =int k_t(x-x0-t v0)mu_0(dx0,dv0)
       +int_(0,t) int k_(t-s)(x-xs-(t-s)vs)xi(ds,dxs,dvs)
                                                        (P3)

for almost every (t,x). The signed source in the second line is
still a phase measure. In particular its velocity vs remains in
the ballistic shift. It has NOT been replaced by a spatial measure
times an independently selected velocity density.

## 3. Improved weak endpoint and spatial Krylov estimate

The actual spatial occupation has a density rho_X and for every
measurable E subset (0,H) times R^d of finite Lebesgue measure,

    int_E rho_X(t,x)dt dx
                 <=C(M+2 A_H)|E|^(1/(Q_X+1)).        (P4)

Equivalently rho_X has weak L^(p_X) norm at most C(M+2 A_H).
This is a strictly stronger exponent for spatial tests than the
full phase estimate with Q=d+2d/sigma.

Here is a direct proof that also verifies the carrier in P3. Put
G_X(t,x)=1_(0<t<H)k_t(x). By P2,

    |{G_X>lambda}|<=lambda^(-1)
                         min(H,(C/lambda)^(1/Q_X))
                    <=C lambda^(-p_X).

The layer-cake/set-integral argument gives
`int_E G_X<=C |E|^(1-1/p_X)`. For EVERY fixed source point
(s,xs,vs), the map

    (t,x)->(t-s,x-xs-(t-s)vs)

has Jacobian one. Its arbitrarily large vs therefore causes no
loss in this set-integral estimate. Integrating the positive
kernel against `delta_0 mu_0+|xi|` proves P4 and absolute continuity.
There is no initial first-moment assumption hidden in that shear.

For every 1<=p<p_X one also has

    ||rho_X||_Lp <=C_p(M+2 A_H)
                            H^([1-Q_X(p-1)]/p).      (P5)

Consequently, if r>Q_X+1 and f>=0 belongs to L^r in physical
time and position,

    E int_0^H f(t,X_t)dt
       <=C_r(M+2 A_H)H^(1-(Q_X+1)/r)||f||_Lr.        (P6)

P4 is the indicator-test endpoint. Strong L^(p_X) at the endpoint
is not claimed.

## 4. Actual spatial translation modulus and source payment

The same original density satisfies

    int_0^H ||rho_X(t,x+a)-rho_X(t,x)||_L1x dt
       <=C(M+2 A_H)min(H,|a|^(sigma/(1+sigma))).      (P7)

Indeed integrate `C min(1,|a|tau^(-1-1/sigma))` over the actual
age tau=t-s in P3, and then use the source variation. The full
physical mark source is not reindexed by that age.

For the one-sided semiconcave law, FA K12--K14 supply

    A_H<=Delta/(c_R e_min)[
       log F(0,z0)-E log F(H,Z_H)+int_0^H(a0+ae)],

and at its own exact birth, H<T,

    A_H<=Delta/(c_R e_min)[
              beta log(T/(T-H))+int_0^H(a0+ae)].      (P8)

Inserting P8 in P4--P7 yields the source-paid spatial Krylov and
translation estimates with LINEAR dependence on the activity.
These are estimates on the same preterminal law used to pay the
native original-contact reserve. They do not require a replacement
reference population or a terminal trace.

All assertions also apply to a fixed tagged subpopulation, retaining
its mass M_tag and its OWN activity A_tag. For an unnormalized
past-event cohort no inverse event probability enters. A normalized
conditional probability law must use its conditional activity,
not the unconditioned bound divided without accounting for mass.

## 5. Antecedents and exact limits of the corollary

Historical FDM, blob `b06744e5986987ff357ace4336dd3eba2ce296b6`,
already gives finite-uniform-rate kinetic Duhamel moduli. DPF26,
blob `1edf8332b697796585f76f4aadda2016e786e186`, gives a different
and sharper Fourier gain for literal product forcing. Both were
read completely when proving FA. P3 uses arbitrary actual signed
phase forcing, so it does not invoke or assert DPF's product premise.

The new useful interface is the expected SAME-history activity
payment P8 and the spatial dimension Q_X in the resulting potential
estimate. A separately proved finite signed true-exit or birth
source is allowed by adding its literal total variation to M+2 A_H.

The conclusion is space-TIME absolute continuity and quantitative
integrability. It does not assert an X-density at every selected
terminal time, remove the preterminal activity dependence, or turn
a positive-error centre decoder into an exact immutable spatial tag.
Those are distinct obligations in the unrestricted target problem.
