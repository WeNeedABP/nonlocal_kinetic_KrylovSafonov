# Independent audit: bounded scalar source potentials

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `geometry_bounded_source_scalar_potential_limits.md`, final
frozen Git blob `88ed8efe6fc0a9d35978265b42747d27fce3e93c`.
Status: **NO GAP FOUND after two minor wording clarifications.**
The source now distinguishes local from global ordinary-time continuity
and conditional martingale variance from total variance at random initial
states. Neither correction changes the estimates or the diagnostic.

## BSPA1. Scalar potential and the actual-law residual

For X'=V and scalar stable velocity noise, the position increment has
characteristic exponent proportional to
integral_0^h (h-r)^sigma dr=h^(1+sigma)/(1+sigma). The displayed
convolution formula therefore gives the scalar backward source potential.
For each fixed smooth bounded-derivative g, differentiation or dynamic
programming gives A_m phi=-g, phi(T)=0, and ||phi||<=T.

Under any actual structural row q, apply the smooth-test martingale
formula to phi and localize in phase. Its full kinetic derivative and
collision difference are bounded for that fixed g, and its velocity
increments have a finite square rate. Bounded convergence removes the
localization without using any derivative of the ancient sharp profile.
The result is exactly

    E_q[integral g-phi(0)]
       =(1/2)E_q integral (q-m)D_w phi nu(dw)dt.

The sign and factor one half are correct. The payoff is bounded by 2T,
or T when 0<=g<=1, independently of derivative norms.

## BSPA2. Kernel derivatives and increment bounds

Gaussian subordination gives stable-density first and second derivative
L1 norms using the finite negative moments of its positive stable
mixing variable. The stated gamma-integral formula proves all those
negative moments finite. Scaling the position noise by
h^(1+1/sigma) then gives ||grad^k p_h||_1<=C h^(-k(1+1/sigma)).

A velocity displacement w creates position displacement hw. Thus its
centered second difference is bounded by
C min(1,|w|^2 h^(-2/sigma)). Integrating in h and splitting at
h=|w|^sigma yields C_sigma min(T,|w|^sigma), because 2/sigma>1.
The first-difference split gives exactly the three stated regimes:
|w|^sigma for sigma<1, |w|(1+|log|w||) for sigma=1, and |w| for
sigma>1. For a spatial displacement xi, the split at
h=|xi|^(sigma/(1+sigma)) gives the claimed spatial Holder exponent.
All these bounds use only the source amplitude.

The family is uniformly phase Holder with gamma=sigma/(1+sigma).
The corrected source also notes local ordinary-time continuity: dynamic
programming compares phi(t,z) with E phi(t+h,Z_h), and gamma<sigma
allows stable increment moments. This is a local-in-phase estimate;
unbounded velocity prevents asserting an unrestricted global ordinary-
time modulus from these arguments alone.

## BSPA3. Square energy and the critical absolute tail

The centered bound at small w gives radial square integrand
r^(2sigma)r^(-1-sigma)=r^(sigma-1), proving the uniform C delta^sigma
tail. Large marks use boundedness of phi and yield C R^(-sigma).
The first-increment square integral is also finite in all regimes:
for sigma<1 its radial power is sigma-1; at sigma=1 the remaining
logarithm squared is integrable in dr; for sigma>1 the power is
1-sigma>-1. These are uniform amplitude bounds.

The first POWER of the centered bound instead produces dr/r. This
alone is only a failed estimate, but BSP4 supplies the exact example
needed to show a genuine uniform-tail obstruction.

## BSPA4. Plane-wave computation

For g_N=(1+cos(Nx_1))/2, the constant part of phi is (T-t)/2 and has
zero velocity increments. At x=v=0 the oscillatory centered increment
is exactly

    integral_0^H e^(-c_m N^sigma h^(1+sigma))
                            [cos(Nh w_1)-1]dh<=0.

Let h_N=N^(-sigma/(1+sigma)), a_N=N^(1/(1+sigma)), and
delta_N=1/a_N. Both identities
N h_N delta_N=1 and h_N delta_N^(-sigma)=1 hold. Rescaling h and w
therefore removes every N-dependent factor from the shrinking absolute
tail, leaving the positive finite limiting integral in BSP14.
Its inner integral is at most C u^2 since sigma<2; exponential decay
provides an integrable bound for all u. It is strictly positive for
u>0. Dominated convergence proves the nonzero limiting tail.

Uniformly in phase and time, the oscillatory potential, its first
velocity derivative, and its second derivative have bounds
C h_N, C h_N a_N, C h_N a_N^2. Thus

    |D_w phi_N|<=C h_N min(1,a_N^2|w|^2),
    |Delta_w phi_N|<=C h_N min(1,a_N|w|).

Stable scaling gives full square energy at most
C h_N^2 a_N^sigma=C h_N, which tends to zero. This verifies that
vanishing square energy can coexist with an order-one shrinking
absolute centered-generator tail. The diagnostic concerns scalar
smooth probes, not the authoritative kinetic regularity statement.

## BSPA5. The two annular comparisons are different

For a target q^g=m+epsilon D_w phi_g, its OWN scalar-annular truncation
leaves residual proportional to |D_w phi_g|^2 and benefits from the
uniform square-tail estimate. Changing a sharp baseline only on an
annulus instead leaves (q_ref-m)D_w phi_g outside the annulus. Its
coefficient is merely bounded and supplies no second factor. The
absolute-tail obstruction applies to that latter passage. Uniform
phase continuity of the potential does not create a uniform path
modulus for the high-frequency SOURCE payoff integral g(t,X_t)dt.

For the scalar process, the backward-source martingale has terminal
value A=integral g and initial value E[A|F_0]. Its jump isometry equals
E[(A-E[A|F_0])^2]=E Var(A|F_0), which is at most Var(A). The corrected
source states this distinction. When 0<=g<=1 and E A tends to zero,
Var(A)<=T E A tends to zero. Evenness bounds the centered-increment
Gram by four times the first-increment energy, up to the fixed scalar
normalization. Hence the stated scalar Gram degeneration is valid.

Uniform bounded source payoffs, square energies, and phase moduli do
not by themselves give uniform FPS Gram coercivity or uniform absolute
baseline-to-scalar tail approximation. The source correctly leaves
those obligations open.
