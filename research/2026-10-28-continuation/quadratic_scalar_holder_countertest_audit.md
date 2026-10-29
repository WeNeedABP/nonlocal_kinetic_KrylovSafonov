# Independent audit of the quadratic-phase proper class

Date: 2026-10-28. Reviewer: `/root/l1_countertest`.
Source: `quadratic_scalar_phase_exact_holder.md`, complete QPH1--7
read at blob `9fabde72031a25eec4eff0adfdeaea81763409ed`, followed by
the coefficient-extension clarification at updated blob
`8b9c91ae6086a0f18fdff10823b3a7892eb0ae67`.
Verdict: **NO_GAP_FOUND** in the stated proper class, conditional on
the separately audited sharp-failure/actual-label inputs.

The reviewer independently reconstructed BDF in
`coupling_bounded_drift_countertest_audit.md`, blob
`77708beae43ce36bbc45ac86d9856d8d7c3c3d86`, and ASC's geometric and
clock interfaces in `affine_scalar_holder_countertest_audit.md`, blob
`4fe2eb69c0ffdd31cb6cc0cf1ddb4e93de687c7c`. This audit checks the new
quadratic invariance, exact accelerated coefficient class, bounded-
and divergent-linear-parameter passages, and vector extension. It does
not rederive every inherited STF/STE/DSC/ROR/MRP/LSP lemma.

## 1. Scaling and class preservation

Substituting the displayed Galilean dilation into
x+a t+(q/2)t^2 gives a constant plus

    r^(1+sigma) x'
      +r^sigma(a+q t0+v0)t'
      +(q/2)r^(2sigma)t'^2.

After division by r^(1+sigma), the exact new parameters are those in
QPH2.1. Thus |q|<=B survives every shrinking scale r<=1 when sigma>=1.
Translations and velocity reflection do not introduce forbidden
velocity dependence. The source correctly allows the linear parameter
to diverge; keeping it bounded would not be an invariant failure class.

For the vector class, a Galilean shift and dilation change v_perp by
an affine transformation absorbed into kappa. They do not introduce
dependence on v1. Simultaneous spatial/velocity/increment rotation
allows any fixed unit distinguished direction and preserves the
stable bounds and target geometry. The curvature bound refers to
this normalized unit spatial direction, exactly as stated.

The finite-interlacing small-jump baseline and fixed-channel removal
preserve the displayed coefficient form. Coefficient extensions must
likewise be made only in the phase and permitted velocity variables:
in d=1 no current-velocity cutoff is inserted, and in QPH7 extensions
may use v_perp but must not use v1. The existing class-preserving ROR
procedure permits this choice; its stopping region and classical test
cutoff need not restrict the coefficient outside that region. Finite-
stage phase absolute continuity then pays equation/source exceptions
without arbitrary base-dependent repairs.

## 2. Acceleration removes the quadratic phase exactly

For each raw law, Xhat=X+(q_n/2)t^2 e1 and U=V+q_n t e1 satisfy
Xhat'=U and dU=q_n e1 dt+dV. Their actual jump kernel is

    kappa_n(Y,U_perp,w),    Y=Xhat1+a_n t.

There is no hidden physical-time argument because U_perp=V_perp and
the coefficient has no v1 dependence. For a coefficient depending on
v1, the argument U1-q_n t would survive and the common clock-time
velocity continuation would fail; QPH correctly excludes that class.

The pair (Y,U) is autonomous Markov for the raw finite-interlacing
laws. Passing to elapsed time after t0 changes a_n to a_n+q_n t0 and
absorbs a constant into the phase argument. It preserves the finite
versus divergent a_n alternatives and makes the new U_0 equal to the
original V_(t0). The raw diagonal converges to the SAME already
constructed exact-label law Q before acceleration; q_n->q then gives
convergence of the accelerated paths. No Markov or quadratic-kernel
claim about Q is made or needed.

## 3. Finite linear parameter

In one dimension W_n=V_n+q_n t+a_n has physical drift q_n and the
clock derivative is Y_n'=W_n. On m<W_n<M, inverse clock substitution
therefore gives drift q_n/W and jump kernel kappa_n(y,w)/W. The drift
bound B/m and the stated residual stable bounds are uniform. The
common Markov clock family is supplied by the explicit raw time
change, not by an unproved Borel-drift existence theorem. BDF applies
for sigma>=1, giving the uniform killed Fourier estimate.

Adding uniformly convergent deterministic continuous functions to J1
velocity paths preserves their convergence, so W_n->W in J1.
Positions and Y_n converge uniformly. The previously audited generic-
boundary/compact-arrival argument applies to these variables without
change: the unrestricted hit is independent of the killing boundary,
generic endpoints exclude boundary-maximum atoms, countable jump-plane
values are excluded at almost every plane, and strict positive clock
speed gives the needed compact arrival interval and terminal buffer.
The killed Fourier bounds thus pass to the actual Q arrival measures.

The label identity transfers by dY=W dt. In elapsed time the correct
physical spatial coordinate on the plane is
y-a tau-(q/2)tau^2, while the original time is t0+tau, exactly as in
QPH4.1. The deterministic time reset does not silently change the
classifier. Both retained arrival laws are consequently segregated.

The common open-support proof also survives acceleration. A prescribed
positive clock-speed path determines a physical-time velocity center
V=W-a-qt. If the control is specified in clock time, solve dy/dt=W(y)
first; bounds m<=W<=M and a Lipschitz control make this pullback a
Lipschitz physical-time center. Original actual stable tube estimates
apply to it and keep W in the chosen strict slab. Shrinking the
common initial box yields the same common open interval of arrivals
as in ASC. This argument uses actual Q characteristics, not a Markov
coefficient for Q. Continuous density and common support contradict
the transferred segregation.

## 4. Divergent linear parameter

On |U|<R and |a_n|>=2R, z=t+Xhat/a_n is strictly increasing. Its
inverse time factor is a_n/(a_n+U), in [2/3,2]. Multiplying the physical
drift by this factor gives q_n a_n/(a_n+U), bounded by 2B. The jump
kernel and additive transport are exactly QPH5.1 and NMC3; both signs
of a_n are covered. BDF supplies a uniform high-frequency majorant.

The stopped accelerated position has derivative bounded by R, so the
NMC inverse-time discrepancy is O(1/|a_n|) uniformly on the initial
compact. Generic-radius selection for the prefix maximum of V+qt
and the absence of fixed-time jumps identify the weak limit with the
actual confined accelerated-position sublaw. Smoothness transfers
back to X by a deterministic translation. Label visibility is the
original visibility of Q restricted to this sublaw.

Near-constant accelerated-velocity controls correspond to Lipschitz
original controls V=U-qt. They give a common open reachable position
interval under both initial tags while retaining the strict constraint
on U. Thus the same contradiction applies in the divergent case.

## 5. The vector statement and scope

For finite a the arrival transport in QPH7 is
(1/(a+U1),U_perp/(a+U1)), with the same explicit inverse used in ASC.
The clock drift q e1/(a+U1) is bounded on the selected velocity ball.
VCF+BDF therefore smooth the FULL d-dimensional arrival vector.
Common open vector support follows by the inverse map and short
clock-time ramps, pulled back to the original velocity center as above.
Generic-radius selection and the label change of variables are vector
versions already paid in ASC.

For divergent a the VCF3 vector transport has uniform derivative,
inverse derivative and Hessian bounds; its drift q e1 a/(a+U1) is
bounded by 2B. The additive vector is the accelerated position with
its first coordinate reflected. Fixed-time confined convergence and
the common open physical-position support therefore carry over.

The resulting proper-class Holder conclusion is supported for every
d, 1<=sigma<2, and coefficients
kappa(x1+a t+(q/2)t^2,v_perp,w) with |q|<=B, arbitrary displayed Borel
dependence, even stable increments, and no dependence on v1. Constants
may depend on B but not a or kappa. Neither sigma<1 nor an additional
independent time/current-v1 argument is included. The unrestricted
authoritative target remains unresolved.
