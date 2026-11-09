# The complete periodic-source ledger retains a favorable collision square

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: PSCOMP.
Status: **written complete leading-current calibration; independent audit requested**.

PSO proves that the copied second-prior remainder need not be `o(h)`,
even at the current optimal posterior. That remainder is not the
complete physical ledger. The original physical collision action
contains a larger negative square in the same periodic family.
Keeping both produces a uniformly favorable leading term.

This distinction was proposed by `/root` after reviewing PSO. The
calculation below verifies every coefficient, the changing-age sign,
the kinetic free-flight term, and the true cap convention. It does
not silently change either frozen PSR or PSO, and does not claim a
general variable-row closure.

## 1. Same actual family and all fixed parameters

Use exactly PSO's family with `1<sigma<2`, original initial bit,
genuine first compact product source B_e, true cap T, periodic row
`q(v/e)`, and resonant mean age `h_e=e^sigma/c_sigma`.

For EACH e the row q_e, the entire actual common law, and B_e are
held fixed during differentiation with respect to h. Only after
taking that derivative is `h=h_e` substituted. The derivative below
does not differentiate the external family parameter e.

The common observation is TFV's `C_tau`, with a fixed velocity
Student factor and copy amplitude `0<A_0<lambda`, where
`lambda<=q<=Lambda`. Evaluate at one fixed positive `tau=tau_*`;
all error statements are local uniformly on compact positive copy
age intervals. Exact physical time is retained.

Let

    P_B=B_e C_tau,       beta_B=posterior(P_B),
    r_B=Risk(P_B),       D_B=D_nu(P_B),
    P_h=(B_e R_h^T)C_tau,     r_h=Risk(P_h),
    u_h=posterior(P_h).

The actual free-flight derivative of the BIRTH observation is

    K_B=d_du Risk(B_e E_u C_tau)|_(u=0),
    E_u(x,v)=(x+uv,v),                                (PSCOMP1)

where arrival time is shifted from birth s to `s+u`. This is a
derivative of the fixed product birth and observation, not of the
rough physical row. It exists with a structural fixed-copy bound
by PSO's bounded birth velocities and relative spatial copy scores.

On the micro torus keep the exact functions

    R=(Id-q A)^(-1),
    u=Rq,       g=R^2q,       H=g-u,
    bar u=mean(u),  bar g=mean(g),  bar H=bar g-bar u<0.
                                                               (PSCOMP2)

R is a conservative positive Markov resolvent. Consequently

    lambda<=u,g<=Lambda,
    lambda<=bar g<bar u<=Lambda.                     (PSCOMP3)

Strictness of the middle inequality follows from PSR6 for nonconstant q.

## 2. The true coefficient density on the exponential population

The relevant physical coefficient is NOT the birth average `mean(q)`.
It is the row averaged along the actual short exponential-age law.
At the fixed positive copy floor,

    (q_e mu_(h_e,i))C_tau
                  =bar u (B_(e,i)C_tau)+o_TV(1),    (PSCOMP4)

on the physical interior, integrated in physical time. The same
statement holds after applying the fixed output collision generator
L_nu. The true-cap terms have exponentially small mass and are kept
separately.

To verify this, for a smooth bounded test a use the periodic corrector

    R_(h_e)[q_e a]=u(v/e)a+O(e+h_e)

in sup norm. Applying `Id-h_e q_e L_nu` to the leading expression
leaves only the product commutator from PSO9. Averaging against the
fixed compact product receiver replaces u by bar u with error O(e).
For copied tests the necessary norms are controlled by fixed L1
derivatives of the copy, uniformly over bounded output tests; this
gives total variation. Applying L_nu to the copy instead gives the
stated collision-tested version.

Actual position versus free flight costs `O(age^(1+1/sigma))` after
copying. The compact receiving velocity and the actual copied
birth-time identity supply the remaining `O(h_e)` errors. For this
bounded coefficient label those estimates require no derivative of
q_e. They are the first-order counterparts of PSO11--15 and retain
both source support edges.

In particular both colors have the SAME leading coefficient bar u.
Any finite-floor coefficient covariance in this family tends to zero
in the complete collision-tested sense; no such assertion is made
for a general rough row.

## 3. The complete physical collision current

Write T_h for EAE's interior backward physical current, including
its reference-copy square:

    T_h=int P_h(do)int nu(dw)
       [2 Cov(I,q_e|O=o) Delta_w u_h
         -(E[q_e|O=o]-A_0)(Delta_wu_h)^2].           (PSCOMP5)

Its integral over physical time satisfies

    T_h=-(bar u-A_0)D_B+o(1),       h=h_e.           (PSCOMP6)

For an exact sign check, let `Q_i=(q_e N_(h,i))*k_tau` on the
interior. The full physical FORWARD collision contribution to risk is

    C_phys=sum_i int(i-u_h)^2 L_nu Q_i.

Moving the symmetric generator to the loss shows that the backward
current is exactly `-C_phys+A_0 D_nu(P_h)`. PSCOMP4 and PSO's
current-to-birth posterior convergence therefore give PSCOMP6.

All tail passages are legitimate at this fixed positive floor.
One may use the collision-tested total-variation convergence, then
truncate output phase and use the uniform weighted L1 norms of
L_nu k_tau to remove that truncation. The copied posteriors converge
uniformly on each fixed compact after the initial-age scalar
normalization. This avoids an unproved global bound of
`|L_nu P_B|/P_B`.

The negative term in PSCOMP6 includes the ENTIRE leading physical
rate bar u. Replacing it prematurely by only a reserved structural
core would discard a potentially necessary part of the payment.

## 4. The source action and the true h derivative

Use exactly MRA's convention

    S_C=r_h-r_B-J_B,
    J_B=int P_B|beta_B-u_h|^2.                      (PSCOMP7)

The source enters the backward physical risk ledger as `S_C/h`.
The physical and scale expansions are

    S_C/h=K_B+bar u D_B+o(1),
    partial_h r_h|_(h=h_e)=K_B+bar g D_B+o(1).      (PSCOMP8)

Here the partial derivative holds C_tau, q_e and B_e fixed, as in
Section 1. To check these formulas, PSO14 gives the complete observed
first-order expansions relative to exponential and gamma-two free
flight. Their collision coefficients are respectively

    c_1=bar u,       c_2=bar u+bar g.

Their free-flight mean ages are h and 2h. QSR pays every birth and
receiving refit by `o(h)`, including the initial scalar deficit and
the postbirth support edge. Optimal-posterior perspective expansion
therefore gives

    r_h-r_B=h(K_B+bar u D_B)+o(h),
    Risk(B_e(R_h^T)^2C_tau)-r_h
                         =h(K_B+bar g D_B)+o(h).

The first line and `J_B=o(h)` prove the source statement. MRA4,

    h partial_h r_h
       =Risk(B_e(R_h^T)^2C_tau)-r_h+J_scale,

with its PLUS receiving square and `J_scale=o(h)`, proves the second.

Subtracting gives PSO's positive standalone remainder,

    S_C/h-partial_h r_h
             =(bar u-bar g)D_B+o(1)=-bar H D_B+o(1).
                                                               (PSCOMP9)

It is real, but it is smaller than the physical collision payment
which has been retained in PSCOMP6.

## 5. The complete local schedule and its exact sign

MRA8 reads

    S_C/h+h'(tau)partial_h r_h
      =(1+h'(tau))partial_h r_h
                        -(1/h)L_(u_h)(B_e(R_h^T-Id)^2C_tau).

Thus the cancellation slope is exactly

    h'(tau)=-1,                                      (PSCOMP10)

not `+1`, and not an assertion that the expression `h'-1` vanishes.
It can be tested locally around a point with `h=h_e` by the schedule
`h(tau)=h_e-(tau-tau_*)` on an interval where h remains positive.
This local calibration does not assert that such a schedule covers
an entire fine-to-coarse copy strip.

At this slope the COMPLETE leading collision/source/age expression is

    T_h+S_C/h-partial_h r_h
       =-(bar g-A_0)D_B+o(1)
       <=-(lambda-A_0)D_B+o(1).                    (PSCOMP11)

The same free-flight term K_B occurs with opposite signs in PSCOMP8
and cancels exactly. The elementary coefficient inequality behind
this absorption is

    bar u-bar g<=bar u-lambda,
    (bar u-A_0)-(bar u-bar g)=bar g-A_0>=lambda-A_0.

No small ellipticity contrast is required. An estimate using only
the bare reserved core does not follow from these inequalities;
PSCOMP11 uses the full leading physical rate on the current law.

There is an independent check of the transport/reference-copy signs.
The exact reflected PDE for C_tau gives, for the product birth,

    partial_tau Risk(B_e C_tau)=K_B+A_0 D_B.         (PSCOMP12)

The total observed transport is divergence-free; its remaining term
is the actual free-flight derivative of the birth, while the stable
copy contributes the positive `A_0 D_B`. Thus PSCOMP6 plus the first
line of PSCOMP8 agrees with PSCOMP12. Adding the true derivative
with slope -1 again gives PSCOMP11.

## 6. The terminal record and the exact limit scope

All expressions r_h and the h derivative above use the COMPLETE
arrival measure, including its true time/phase cap. EAE's interior
source differs from S_C by the terminal risk. Differentiating the
cap contributes its own h derivative, and integrating the interior
physical-time equation has its actual terminal face.

On the fixed buffered birth strip these differences are bounded by
a constant times

    (1+h^(-2)) exp(-(T-b)/h)

at fixed positive copy age. Hence they are included in the `o(1)`
of PSCOMP8--11, rather than set equal to zero. No initial occupation
face is lost: it is zero before the genuine first birth, and the
birth interval support edges were retained in PSO14.

PSCOMP is a COMPLETE leading calibration for the periodic PSO family.
It establishes that a standalone demand for `o(h)` of the second
prior action was stronger than necessary in this example. The true
full signed current has favorable cancellation.

For arbitrary physical rows depending on time, position, velocity
and mark, one still needs a same-prior identity or estimate that
retains the corresponding full collision dissipation and every
remaining coefficient covariance. The positive effective rate in
PSCOMP11 has been proved here by this family's explicit corrector;
it is not declared to exist for the unrestricted row class. Nor is
a global schedule, native fine-face transfer, or target resolution
claimed by this local calculation.

Frozen sources:

- PSO, `actual_source_optimal_posterior_second_increment.md`,
  `4c9c87d0b9046441de799182cc14574cc4e430f0`.
- PSR, `periodic_actual_source_second_resolvent_test.md`,
  `8f917f560f1fcf41b868c7738746a5b7e46fce31`.
- MRA, `changing_mean_age_copied_resolvent_and_prior_commutator.md`,
  `2e6bf3bf6cf8aa7730627a47fee37f1771f4f072`.
- QSR v2, `quantitative_copied_source_refit_from_time_regular_birth.md`,
  `021ee2f2971ff65903a2f6c544bf7c9f722fa710`.
- TFV, `transported_fixed_velocity_observation_and_native_fine_face.md`,
  `68c81526cb857e6d7cbc8a123e24260e9ea595f0`.
