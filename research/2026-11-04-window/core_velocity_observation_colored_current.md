# Paying the coefficient–color current in faithful velocity observations

Date: 2026-11-04. Author: /root/core_response.
Abbreviation: VCC. Status: proved auxiliary estimate; independent audit
requested. This note does not pay the horizontal information current.

Inputs: VOF, regularization_velocity_observation_horizontal_flux.md
(frozen blob 1604c8c4a3612bb53d0aa69b42ff5ad29a15a338), and its independent
challenge audit. The actual probability law, its initial tag, and every
predictable jump row are exactly those in VOF. No observation is identified
with another process at stopping times.

## VCC1. The decoder remains fixed on every velocity chord

Use the bounded-jump setting of VOF1, and retain any spatial convolution
q_eta. It may have been chosen after the actual field and law, as in VOF4.
Choose q positive, smooth, with bounded logarithmic derivatives through
the required orders. Take

    p_delta(y)=c_m delta^(-d)(1+|y/delta|^2)^(-m),
    m>(d+2)/2,             delta>=epsilon.

More generally, the argument uses |D^j p_delta|<=C_j delta^(-j)p_delta
for j<=2 and a bounded logarithmic gradient. Denote the observed total
density by rho=rho_0+rho_1 and the tag-one density by q_1=rho_1. Put

    pi=q_1/rho,            G=G_0+G_1,
    R=G_1-pi G.

The symbol q_1 is distinct from the spatial convolution kernel q_eta.
For any measurable common decoder b(t,x) in [0,1], define

    h(t,x,v)
      =E[|I-b(t,x)| q_eta(x-X_t)p_delta(v-V_t)],
    D(t)=int h(t,x,v) dx dv,       D=int_a^b D(t)dt.          (VCC1)

An arbitrary time interval [a,b] is used here; its endpoints do not denote
the decoder. In the VOF application, D is at most twice the paid spatial
decoder error. Crucially, b(t,x) is independent of the observed v and
does not change when the Taylor segment translates v by theta w.

All formulas can instead be read fiberwise over the actual X marginal
when eta=0. For the information identity below, retain eta>0 first.
No bound uniform in eta on x derivatives will be asserted.

## VCC2. Colored derivative estimates

For multi-indices beta of order j<=2, bounded logarithmic derivatives give

    |D_v^beta rho|<=C delta^(-j)rho,
    |D_v^beta(q_1-b rho)|<=C delta^(-j)h.                    (VCC2)

Let H=G_1-bG. The exact positive segment formula in VOF2 and covariance
bound imply

    |D_v^beta G|<=C Lambda_0 delta^(-j)rho,
    |D_v^beta H|<=C Lambda_0 delta^(-j)h.                   (VCC3)

Here and below a matrix norm can be the Frobenius norm. To verify VCC3
without moving the decoder to a new source, keep the factor
I-b(t,x) INSIDE the actual expectation. For every |w|<=epsilon and
theta in [0,1],

    |D^beta p_delta(v-V-theta w)|
      <=C delta^(-j)p_delta(v-V),

because epsilon/delta<=1. Integrate |w|^2 against the actual predictable
compensator, use int |w|^2 n_t(dw)<=2d Lambda_0, and retain
|I-b(t,x)|. This proves the claimed bound by the same h as VCC1.
No regularity of the predictable row, no receiver symmetry, and no
source-law replacement are used.

Write e=pi-b=(q_1-b rho)/rho. The quotient rule and VCC2 give

    |D_v^beta e|<=C delta^(-j)h/rho,             j=0,1,2.   (VCC4)

In particular h<=rho, and for j>=1 the left side is |D_v^beta pi|.
Since R=H-eG, VCC3--4 and the product rule prove

    |D_v^beta R|<=C Lambda_0 delta^(-j)h,        j=0,1,2.   (VCC5)

This proves both signed-current compactness and a weighted square bound:

    int_a^b int |D_v^beta R| <= C Lambda_0 delta^(-j)D,
    int_a^b int |D_v^beta R|^2/rho
                         <=C Lambda_0^2 delta^(-2j)D.      (VCC6)

The same calculation gives, for j=1,2,

    int_a^b int rho |D_v^beta pi|^2
                                      <=C delta^(-2j)D.    (VCC7)

There is no factor eta^(-1) in any of these estimates.

## VCC3. The rough coefficient information current is paid

From VCC4--5,

    |int_a^b int R:D_v^2 pi|
       <=C Lambda_0 delta^(-2) int_a^b int h^2/rho
       <=C Lambda_0 delta^(-2)D.                           (VCC8)

Equivalently, one can integrate by parts once and combine VCC6--7 for
j=1; the result has the same scale. The direct proof avoids any spatial
integration by parts.

In the deleted-law family of VOF5, delta=epsilon=N^(-1/2) and
N=c log(1/alpha). Its paid decoder error D is a positive power of
the transferred TSC/AHB error; with c chosen as in BOD/VOF, this error
decays faster than every fixed negative power of log(1/alpha).
Consequently D/delta^2=N D tends to zero. Thus the previously rough
coefficient–tag covariance in the local velocity matrix contributes
o(1) to the quadratic information balance for these faithful
observations.

This assertion uses the actual bound for D. The bare statement D->0
with an unrelated delta->0 would not suffice.

## VCC4. Exact quadratic information balance, with horizontal term retained

Let B=B_0+B_1 and C=B_1-pi B, with the exact horizontal currents in VOF2.
For fixed positive eta and delta, set

    E(t)=int rho pi(1-pi) dx dv.

The observed tag mass int q_1 is constant. The exact forward equations
in VOF3 give

    E(b)-E(a)
      =2 int_a^b int G:(grad_v pi tensor grad_v pi)
       -2 int_a^b int R:D_v^2 pi
       +2 int_a^b int C.grad_x pi.                         (VCC9)

A rigorous chain rule follows by first replacing rho in the denominator
by rho+zeta and using compact phase cutoffs, then taking zeta down to
zero and the cutoffs to infinity. Alternatively, the positive smooth
convolutions make rho and q_1 absolutely continuous in L1 in time:
the transport contribution is bounded by
C eta^(-1) E|V_t|, and the jump contribution by C delta^(-2)Lambda_0.
The perspective map q_1^2/rho has bounded first derivatives on
0<=q_1<=rho. The L1 chain rule applies. Bounded logarithmic derivatives
of the convolution kernels bound the spatial derivatives of pi by
C/eta and its velocity derivatives by C/delta, so every integration
by parts is justified using the finite current mass and then cutoffs.

For clarity, the two algebraic identities are

    2G_1:D_v^2 pi-G:D_v^2(pi^2)
       =2R:D_v^2 pi-2G:(grad_v pi tensor grad_v pi),

    int [2pi div_x B_1-pi^2 div_x B]
       =-2 int C.grad_x pi.

These first describe the derivative of int q_1^2/rho; changing sign
gives VCC9. The covariance term is paid by VCC8. The nonnegative
velocity energy is also at most C delta^(-2)D by VCC7 and G<=C rho.
Neither fact controls the last term in VCC9 without further structure.

## VCC5. Gaussian and heavy-tail horizontal identities are different

For a centered velocity Gaussian of covariance delta^2 Id, the exact
Stein identity gives

    B_i=-delta^2 grad_v rho_i,
    C=-delta^2 rho grad_v pi.                              (VCC10)

The horizontal contribution to E' is then exactly

    -2 delta^2 int rho grad_v pi.grad_x pi.                 (VCC11)

Small velocity posterior energy does not bound this mixed expression:
x derivatives can be arbitrarily large when the faithful spatial
smoothing eta was chosen only after the field and law. Moreover the
heavy-tail estimates VCC3--8 must not be applied to the Gaussian
without an additional argument: Gaussian segment likelihood ratios
are unbounded globally.

For the heavy-tail density p_m used here there is a different exact
identity. Let tilde rho_i denote the SAME prior convolved in velocity
with p_(m-1), at the same delta and spatial eta. Since

    y p_(m,delta)(y)
       =-[delta^2/(2m-d-2)] grad_y p_(m-1,delta)(y),

one has

    B_i=-[delta^2/(2m-d-2)] grad_v tilde rho_i,

    C=-[delta^2/(2m-d-2)]
                (grad_v tilde rho_1-pi grad_v tilde rho).   (VCC12)

It is invalid to replace tilde rho by rho in this identity. Either
VCC11 in the Gaussian case or VCC12 in the present heavy-tail case
must remain in a further rigidity argument.

## VCC6. What has and has not been gained

The common exact-X decoder from actual receiving work pays the entire
rough coefficient–color matrix current, including two velocity
derivatives, at cost D/delta^2. No spatial modulus of the raw field
is used. The estimate survives arbitrary spatial convolution chosen
to preserve that decoder and has no dependence on its width.

The horizontal current is still present. A mere action bound
int |B|^2/rho=O(delta^2) cannot be discarded in a kinetic equation:
its spatial derivative has higher kinetic order. This note supplies
no unblurred phase L^p estimate, no overlap theorem, and no transfer
of the decoder to BOD's full-phase diffusion observation. The complete
original Hölder target remains unresolved.

Next concrete action: use the exact posterior form in VCC10 or VCC12,
together with the native backward field equation or an integrated
kinetic observation identity, to bound the mixed spatial/velocity
information work. A bound inferred only from small horizontal action
would not be sufficient.
