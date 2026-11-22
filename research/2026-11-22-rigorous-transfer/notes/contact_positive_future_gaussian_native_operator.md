# A positive local matrix for a future-observed native feature

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **PFG35-contact**.
Status: **proved original-field comparison; independent audit requested**.

KVO's future source observer permits a positive local matrix which was
not available from a velocity observer alone. The construction keeps
the receiver-velocity direction distinct from the starting-velocity
direction. Its mixed derivative and an added receiver-velocity Hessian
combine into a strictly positive matrix of the kinetic intrinsic size.
The source, gradient energy and feature fidelity of this specified
smoothing are paid on the ACTUAL auxiliary carrier. That carrier has
not been shown to satisfy the adjoint equation of the new local matrix.
This last distinction prevents a direct application of local kinetic
regularity theory.

## 1. Exact inputs and finite source localization

Use KVO35,
`contact_two_clock_kinetic_observer_and_native_phase_energy.md`, exact
**355789096cb05e26b90bc07ee54fcee6a3c48a05**, with full audit
**615b4950d8e0332aa8979532d573a08905084d38** and independent
Sections 2--4 audit **55cb1916b1d2f64c0e174a1f654cc085323d7c21**.
Use its actual IPB physical and auxiliary occupations n,a and its
constant-reference kinetic semigroup P_s. Write

    r=h^(1/sigma),       h<=s<=2h,
    Y=partial_t+v.grad_x.

Fix a calendar margin tau>0 and restrict a to a0 supported at t<=T-tau,
with 2h<tau/2. The native G is bounded between zero and one, with full
original budgets

    int [J_G+E_G+|YG|]dn<=D_n,
    J_G=(1/2)int |delta_w^2 G|nu(dw),
    E_G=int |G(v+w)-G(v)|^2nu(dw).                       (P1)

Choose a smooth bounded test extension H, 0<=H<=1, agreeing with G on
the live source box and on every receiving velocity |v|<=R_tail at
its live bases. Here R_tail is larger than twice the live velocity
radius. On the interior output calendar t<=T-tau/2, H may be formed
by smooth spatial and velocity cutoffs of the fixed classical native
field, with cutoffs equal to one on those declared sets. The original
source box is chosen large enough before the classical approximation
to include these finite cutoffs. Outside the relevant calendar strip
H can be any bounded extension; no differentiation there is used.

On actual live sources, the material derivative is unchanged and the
full velocity cutoffs have the explicit tail price

    |YH|=|YG|,
    J_H+E_H<=C[J_G+E_G+(R_tail-R_live)^(-sigma)].        (P2)

For example `delta_w^2(H-G)` vanishes unless at least one true receiver
leaves the agreed velocity box; the bounded difference and the stable
tail integral prove P2. This is an estimate for a TEST extension. No
physical mark or original receiving value is deleted from the law.

Let B_stage be a global bound, on the interior output calendar, for
`|YH|+J_H+E_H`. Such a bound is finite at this fixed compact smooth
stage. Define the exact available budget

    D_*=C[D_n+T(R_tail-R_live)^(-sigma)
                    +B_stage h P(noncalendar physical termination)].
                                                               (P3)

Constants below are structural. The fixed classical derivatives occur
only through the explicit last term, for which h is chosen afterwards.

## 2. A future Gaussian dominated by the actual kinetic kernel

Fix a sufficiently small structural epsilon>0. Define Q_s by

    Q_s H(t,x,v)
      =E H(t+s,x+s v+xi,v+eta),                        (P4)

where the centered Gaussian (xi,eta) has ACTUAL covariance

    C_s=epsilon r^2 [[2s^2 I,s I],[s I,I]].             (P5)

The brackets are a two-by-two block matrix. It is positive definite.
Equivalently eta is Gaussian of covariance epsilon r^2 I and
`xi=s eta+zeta`, where zeta is an independent Gaussian of covariance
epsilon s^2 r^2 I.

KVO's subordinator proof gives, uniformly for s in [h,2h],

    Q_s(z,dz')<=C P_s(z,dz').                          (P6)

Indeed its reference kernel dominates a Gaussian of covariance a fixed
small multiple of diag(s^(2+2/sigma)I,s^(2/sigma)I). The scaled shape
of C_s is bounded uniformly because s/h is in [1,2]. Choose epsilon
small enough and compare Gaussian densities. The same domination holds
for the second covariance C'_s used below.

For any nonnegative Phi supported on the interior output calendar,
KVO's exact physical resolvent identity therefore gives

    (1/h)int_h^(2h) int Q_s Phi da0 ds
       <=C int Phi dn+C B_Phi h P(noncalendar physical termination)
                                                               (P7)

whenever Phi is globally bounded there by B_Phi. The factor 1/h is the
probability-resolvent normalization, not an additional source loss.
The calendar-completion virtual tail is absent on this output strip.
In particular P7 pays `|YH|,J_H,E_H` by D_*.

## 3. Starting and receiving velocity derivatives

Set q_s=Q_s H and define the vector differential operator

    D_s=D_v-s D_x.                                    (P8)

This is the RECEIVER-velocity derivative of P4: changing the starting
velocity while compensating the starting position by -s times that
change leaves the receiving position fixed. Consequently D_s acts
as D_v on H at the receiver. It is not the original physical source
velocity direction D_v and is not substituted for it in any original
jump characteristic.

Direct Gaussian integration by parts gives

    Y q_s+epsilon r^2 div_x D_v q_s=Q_s(YH).           (P9)

For clarity, applying Y to P4 differs from the receiver material
derivative by `-eta.grad_x H`. Gaussian integration by parts writes

    E[eta.grad_x H]
       =epsilon s r^2 Delta_x q_s
                         +epsilon r^2 div_x D_s q_s
       =epsilon r^2 div_x D_v q_s.

This proves the plus sign and the cancellation of the two spatial
Laplacians in P9.

## 4. A positive matrix with a paid Hessian source

Define the deterministic local operator

    K_(s,h)=Y+epsilon r^2 div_x D_v
                            +(epsilon r^2/s) D_s.D_s. (P10)

In the ordinary (x,v) derivatives its symmetric diffusion matrix is

    M_(s,h)=(epsilon r^2/s)
                       [[s^2 I,-(s/2)I],[-(s/2)I,I]]. (P11)

The scaled two-by-two matrix [[1,-1/2],[-1/2,1]] has eigenvalues
1/2 and 3/2. Hence M_(s,h) is STRICTLY positive and satisfies

    c epsilon [s r^2|p_x|^2+(r^2/s)|p_v|^2]
       <=(p_x,p_v).M_(s,h)(p_x,p_v)
       <=C epsilon [s r^2|p_x|^2+(r^2/s)|p_v|^2].       (P12)

The added D_s Hessian in P10 is paid by original receiving curvature.
Conditioning P5 on xi gives

    E[eta|xi]=xi/(2s),
    Cov(eta|xi)=(epsilon r^2/2)I.

Split this conditional Gaussian into two equal variance halves. The
elementary sender estimate

    |D_v^2 S_r H|<=C r^(sigma-2) J_H                  (P13)

holds for a velocity Gaussian, as proved directly by the zero integral
of its even second derivative in NVO35, exact
**d4666281c91eec44d24b557481f79e5e53fc7c11**, audited at
**4f8ef1e22d02e17812499337e773a1117ddccb6b**. Applying P13 to the inner
half and retaining the outer half yields the POINTWISE bound

    |D_s.D_s q_s|<=C r^(sigma-2) Q'_s J_H,             (P14)

where Q'_s has the same deterministic mean as Q_s and covariance

    C'_s=epsilon r^2 [[2s^2 I,s I],[s I,(3/4)I]].       (P15)

Its block determinant is positive: the scalar scaled determinant is
`2*(3/4)-1=1/2`. Its scaled shape is uniformly nondegenerate. Thus P6
and P7 hold for Q'_s as well. The constant in P14 absorbs the fixed
epsilon-dependent inner Gaussian width.

Combining P9--P10 and P14,

    |K_(s,h) q_s|
       <=Q_s|YH|+C(r^sigma/s)Q'_s J_H.

Since r^sigma=h and h/s is between 1/2 and one, P7 proves

    (1/h)int_h^(2h) int |K_(s,h)q_s| da0 ds<=C D_*.    (P16)

This is an original-field source estimate for a genuinely positive
local matrix. There is no alpha/h price and no missing signed mixed
Hessian: the mixed term is literally part of the positive matrix P11.
The new operator acts on q_s, not on the original G.

## 5. Original-feature fidelity and positive matrix energy

Let

    D_var=int [Gamma_c(G)+2|A_cG|]dn,
    p_exit=P(noncalendar physical termination).

KVO K14, P6 and Jensen give for every s in [h,2h]

    int |q_s-G|^2 da0<=C h(D_var+p_exit).               (P17)

The deterministic mean in P4 is the kinetic mean, and its covariance
has the intrinsic Fisher bound. Subtracting the numerical constant
G(z) under its zero-mass derivative and applying Cauchy--Schwarz gives

    int [s r^2 |D_x q_s|^2+(r^2/s)|D_v q_s|^2] da0
                                  <=C(D_var+p_exit).  (P18)

Equivalently, P12 gives

    int (D_(x,v)q_s).M_(s,h)D_(x,v)q_s da0
                                  <=C(D_var+p_exit).  (P19)

These estimates use the actual source/exit law of the ORIGINAL feature,
not the equation of a fictitious Gaussian law. They do not require a
material derivative of the bounded extension outside the source box in
the stopped-variance argument. Its fixed-stage global derivative bound
is used only in the explicit resolvent error of P3 and P16.

Under KVO's legal native exhaustion, take the own-height guard of order
1/alpha below half the two-height separation and the velocity guard of
order alpha^(-1/sigma). Then D_var=O(alpha) and p_exit=O(alpha).
Choose the larger receiving agreement radius R_tail before the
classical approximation so its P2 tail cost is o(alpha). Finally choose
the row library and h after that fixed stage so
`B_stage h=o(alpha)`. The order is compatible with all finite-stage
IPB and KVO requirements. Thus P16 and P19 are O(alpha), while P17 is
O(h alpha).

For 0<sigma<1, SBV35 strengthens the field-fidelity part. Its full
physical first-variation action

    int [|YG|+c int|G(v+w)-G(v)|nu(dw)]dn=O(alpha)

and the same stopped Campbell calculation give

    int |q_s-G| da0=O(h alpha).                        (P20)

The proof replaces the stopped square identity by the pathwise total
variation inequality, then adds the same single bounded exit debit.
No unproved derivative-to-density bound for the kinetic stable kernel
is needed for P20.

## 6. The exact gate after this positive comparison

P11 is positive, P16 pays its source on the actual auxiliary carrier,
and P19 pays its local energy there. This is a strict improvement over
a velocity-only field comparison with an unhandled mixed derivative.
It does NOT establish the adjoint identity

    partial_t a+v.grad_x a=div div(M_(s,h) a)+paid source.

The actual carrier still comes from the balanced nonlocal law, and its
physical current retains the distinct n and a measures. Nor has the
specified q_s been identified with the binary posterior of any other
observed carrier. A local Aleksandrov or Harnack theorem cannot be
applied by assuming either statement.

The next concrete mathematical task is to compare that SAME carrier's
signed current with P11, or to formulate a binary coercivity argument
using only the literal field-source, fidelity and energy estimates
P16--P20. The intrinsic scale remains tied to the fine implementation
mesh throughout.
