# Bounded scalar source potentials: uniform square energy and a critical tail

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: proved auxiliary estimates and an explicit obstruction to uniform
absolute small-mark approximation; independent audit requested. These
results concern the scalar reference and smooth probes, not a resolution
of the unrestricted Holder problem.

This note addresses the narrowed source class suggested after ULC. A
bounded smooth spatial source has a scalar backward potential with
uniformly bounded residual payoff and jump square energy. Nevertheless,
its absolute small-mark generator tail need not vanish uniformly. The
distinction matters when comparing a sharp-profile baseline row with the
scalar row. No derivatives or arbitrary-law Ito formula for the original
continuous sharp field U_alpha are used here.

## BSP1. The scalar potential and its bounded payoff

Fix 0<sigma<2, dimension d, horizon T, and scalar multiplier m>0. Write

    nu(dw)=c_(d,sigma)|w|^(-d-sigma)dw,
    L_m phi=(m/2) integral D_w^v phi nu(dw),
    D_w^v phi(x,v)=phi(x,v+w)+phi(x,v-w)-2phi(x,v),
    A_m=partial_t+v.grad_x+L_m.

The normalization constant can instead be absorbed into m. For the
scalar kinetic law X'=V, its position-noise increment after duration h
has characteristic function exp(-c_m h^(1+sigma)|xi|^sigma), with
c_m>0 fixed. This follows by integrating the scalar stable velocity
noise: its characteristic exponent is a positive constant times
integral_0^h (h-r)^sigma dr.

Let g(t,x) be smooth with bounded derivatives and ||g||_infinity<=1.
For 0<=t<=T define

    phi_g(t,x,v)=E_(m,x,v) integral_t^T g(s,X_s)ds
      =integral_0^(T-t) [p_h*g(t+h,.)](x+hv)dh,         (BSP1)

where p_h is the position-noise density above. Then

    A_m phi_g=-g,    phi_g(T)=0,    ||phi_g||<=T.        (BSP2)

For each fixed smooth g this is a classical kinetic test with bounded
velocity derivatives and bounded kinetic derivative. Smooth-test
localization, followed by bounded convergence, permits it in every
actual structural row law q. In particular the scalar residual payoff

    F_g=integral_0^T g(t,X_t)dt-phi_g(0,X0,V0)          (BSP3)

has |F_g|<=2T, independently of every derivative norm of g, and

    E_q F_g=(1/2)E_q integral_0^T integral
                              (q-m)D_w phi_g nu(dw)dt. (BSP4)

Tag indicators may multiply both sides. For 0<=g<=1, |F_g|<=T.
This is a statement about the smooth test phi_g; U_alpha is not being
promoted to a classical function.

## BSP2. Kernel bounds and uniform phase continuity

For the normalized isotropic sigma-stable density p, its first and
second derivatives are integrable. One direct verification uses
Gaussian subordination: if the positive sigma/2-stable variable S has
Laplace transform E exp(-uS)=exp(-u^(sigma/2)), then p is a Gaussian
mixture. Gaussian derivative L1 norms are bounded by constants times
S^(-k/2). Every negative moment is finite, since for a>0

    E S^(-a)=Gamma(a)^(-1)
                  integral_0^infinity u^(a-1)exp(-u^(sigma/2))du.

Differentiation of the Gaussian mixture gives the asserted bounds.
Scaling therefore yields, for k=1,2,

    ||grad^k p_h||_1 <= C h^(-k(1+1/sigma)).           (BSP5)

Only ||g||<=1 is used in the following estimates. Since changing v by w
shifts x+hv by hw, BSP5 and the trivial boundedness estimate give

    |D_w^v [p_h*g(t+h)](x+hv)|
                           <=C min(1,|w|^2 h^(-2/sigma)).

Splitting the h integral at h=|w|^sigma proves

    |D_w phi_g(t,x,v)|<=C_sigma min(T,|w|^sigma),       (BSP6)

where constants also include the fixed scalar normalization. The same
argument for first differences gives, for |w|<=1,

    |phi_g(t,x,v+w)-phi_g(t,x,v)| <=
      C_T |w|^sigma,                         sigma<1,
      C_T |w|(1+|log |w||),                  sigma=1,
      C_T |w|,                              sigma>1. (BSP7)

For spatial displacements xi, split at
h=|xi|^(sigma/(1+sigma)) instead to obtain

    |phi_g(t,x+xi,v)-phi_g(t,x,v)|
                   <=C_T min(1,|xi|^(sigma/(1+sigma))). (BSP8)

Consequently this family is uniformly Holder in phase with exponent
gamma=sigma/(1+sigma), for each time t. On a fixed mark annulus the
coefficients D_w phi_g have the same uniform phase modulus. No uniform
GLOBAL ordinary-time modulus over unbounded velocities is asserted.
A local-in-phase time modulus is available from the dynamic programming
identity, the phase Holder bound, and the scalar gamma moment with
gamma<sigma; it is not needed for these estimates.

## BSP3. Square energy, including uniform square tails

Integrating BSP6 against the stable measure yields

    sup_(t,x,v) integral |D_w phi_g|^2 nu(dw)<=C_T,      (BSP9)
    sup_(t,x,v) integral_(|w|<=delta)
                         |D_w phi_g|^2 nu(dw)<=C_T delta^sigma
                                    for 0<delta<=1,   (BSP10)
    sup_(t,x,v) integral_(|w|>=R)
                         |D_w phi_g|^2 nu(dw)<=C_T R^(-sigma)
                                    for R>=1.         (BSP11)

BSP7 likewise gives a uniform finite square integral of the FIRST
velocity increment. For sigma=1 the harmless logarithm is square
integrable against r^(-2)dr after the r^2 increment factor.

The absolute first-power centered tail behaves differently. BSP6 only
gives the critical radial bound

    integral_0^delta r^sigma r^(-1-sigma)dr
                                      =integral_0^delta dr/r.

Each fixed smooth source has a finite absolute generator integral by
its own second derivative bound. There is no uniform vanishing tail
over the bounded smooth source family, as the next exact example shows.

## BSP4. An explicit bounded smooth source with an order-one shrinking tail

Take

    g_N(x)=(1+cos(N x_1))/2,       0<=g_N<=1.

Fix t<T and H=T-t>0. The constant source contributes H/2 to phi_N and
has zero centered velocity increment. The oscillatory part is exactly

    phi_N^osc(t,x,v)=(1/2) integral_0^H
      exp(-c_m N^sigma h^(1+sigma)) cos(Nx_1+Nhv_1)dh.  (BSP12)

At x=v=0 its centered increment has a definite sign:

    D_w phi_N=integral_0^H exp(-c_m N^sigma h^(1+sigma))
                                  [cos(Nh w_1)-1]dh<=0. (BSP13)

Set

    h_N=N^(-sigma/(1+sigma)),
    a_N=N^(1/(1+sigma)),       delta_N=a_N^(-1).

Then N h_N delta_N=1 and h_N delta_N^(-sigma)=1.
Changing variables h=h_N u and w=delta_N y in BSP13 gives

    integral_(|w|<=delta_N)|D_w phi_N|nu(dw)
      =c_(d,sigma) integral_0^(H/h_N) exp(-c_m u^(1+sigma))
           integral_(|y|<=1) (1-cos(u y_1))|y|^(-d-sigma)dy du
      --->c_*>0.                                      (BSP14)

The inner integral is at most C u^2 because sigma<2, so exponential
decay supplies an integrable majorant on all u. It is strictly positive
for every u>0. Dominated convergence proves both finiteness and strict
positivity of c_*. Thus delta_N tends to zero while the absolute
small-mark contribution remains bounded away from zero.

This example also has VANISHING square energy. Directly from BSP12,
uniformly in 0<=t<=T and all x,v,

    ||phi_N^osc||<=C h_N,
    ||grad_v phi_N^osc||<=C h_N a_N,
    ||D_v^2 phi_N^osc||<=C h_N a_N^2.

Hence

    |D_w phi_N|<=C h_N min(1,a_N^2|w|^2),
    |Delta_w phi_N|<=C h_N min(1,a_N|w|),

and stable scaling proves

    sup_(t,x,v) integral (|D_w phi_N|^2+|Delta_w phi_N|^2)nu(dw)
                       <=C h_N^2 a_N^sigma=C h_N--->0. (BSP15)

The constant H/2 makes no contribution to either velocity increment.
BSP14--15 show that even vanishing full square energy does not force
a vanishing absolute generator tail. This is a scalar probe diagnostic,
not a counterexample to the target Holder estimate.

## BSP5. What improves in the finite-probe construction, and what does not

The GVR/GCV bounded-payoff optimization can use BSP3 with a fixed
multiplier without paying derivatives of g. ULC then supplies one
matching-law label and common smooth approximants within that fixed
cost class. BSP6--11 further give frequency-independent square-energy
control and phase Holder control for target rows of the form

    q^g=m+epsilon D_w phi_g

when epsilon is small enough to keep a fixed positive row interval.

However, replacing a sharp baseline q_ref by such a target only on
delta<|w|<R leaves the scalar residual term

    (1/2)E integral_(|w|<=delta or |w|>=R)
                              (q_ref-m)D_w phi_g nu(dw)dt. (BSP16)

The large-mark part is uniformly small by ||phi_g||<=T. The small-mark
part is not controlled by BSP9--11: it contains the bounded order-zero
coefficient q_ref-m, not a second factor D_w phi_g. BSP14 rules out a
frequency-uniform pointwise absolute-tail estimate. Direct coupling
of paths does not remove this issue, since the source payoff
integral g(t,X_t)dt has no frequency-independent path modulus.

This is distinct from approximating q^g by its OWN scalar-annular
truncation. That comparison has square tail |D_w phi_g|^2 and can
benefit from BSP10. It does not scalarize q_ref.

## BSP6. No uniform scalar Gram lower bound from bounded sources

For the scalar law the process

    phi_g(t,Z_t)+integral_0^t g(s,X_s)ds

is the bounded Doob martingale of integral_0^T g(s,X_s)ds. If
0<=g_j<=1 and its scalar occupation integral tends to zero, then

    Var_m(integral_0^T g_j)<=T E_m integral_0^T g_j--->0.

The compensated-jump isometry identifies its full first-increment
energy with E Var(A|F_0), where A=integral_0^T g_j; this is at most
the displayed total variance (and equals it for deterministic initial
state). Evenness and |a+b|^2<=2|a|^2+2|b|^2 bound the full
centered-increment Gram by four times the first-increment energy.
Thus its scalar Gram also tends to zero. Such a sequence is compatible
with approximating a label carried by a Lebesgue-null spatial set,
because the scalar positive-time spatial law has a density.

The explicit plane waves in BSP15 give another direct vanishing-Gram
sequence. A frequency-uniform Gram lower bound, or a frequency-uniform
baseline-to-scalar residual approximation, is therefore unavailable
from bounded sources and their square-energy estimates alone.

Dependencies: ULC, `geometry_universal_label_and_fixed_cost_approximation.md`;
FPS, `geometry_finite_probe_scalarization_from_annular_stability.md`;
GCV, `geometry_global_raw_curvature_value.md`; CBF,
`geometry_common_baseline_finite_probe_obstruction.md`. The estimates
and examples above are derived here independently of profile regularity.
