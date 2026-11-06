# Independent audit of solution-weighted Galilean currents

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen versions, provenance and verdict

The complete source `solution_weighted_galilean_current_20261025c.md`,
authored by `/root/solution_overlap`, was first reviewed at Git blob
`19ae72b9eedc8fdac8ba0c177e0f152efc8497cc`. Its complete dependency SGC
was independently reconstructed at blob
`7540ebce62b34e188d41aa0c0a4dadaff125c4c8`; that separate review is
`signed_endpoint_galilean_current_audit_20261025c.md`.
The complete CLR interface was reread at
`904587d099a0406943af82a1ac6e2aa88ba6ee34`.

The reviewer requested a generator-scope clarification: a law with an
active added jump mechanism K+j does not satisfy the displayed identity
`Gf=-h_solution` for its own generator. The author explicitly restricted
the note to the ORIGINAL K process with Cox survival, representing the
pre-first-reset component, including a legitimate pre-reset cap stop.
The revised complete source was reread and its hash verified as
`1c02db07386fbc5d610fba530fecf2d691c95664`.

**Verdict: NO_GAP_FOUND after the stated scope clarification.** No
algebraic estimate changed. All current identities and bounds apply to
the displayed original generator and its survival-weighted occupation.
They do not apply unchanged to an active K+j generator. The result is
an energy-paid weak current defect retaining physical clock, not a
receiving-current divergence bound in total variation, an observability
inequality, or a solution of the target problem. No source or shared
index was edited by the reviewer.

## SWG1: the observable's jump energy

At fixed s,x, a velocity jump changes `sign(v-u)` only for u between
v and v+w. Hence

    |delta_w A_F| <= 2 ||F||_infinity
                         min(1, ||H||_infinity |w|).

This remains true when F depends on s and u; neither variable changes
in the collision. Splitting the stable integral at
`|w|=1/||H||_infinity` gives

    Gamma_K(A_F)
       <= C_sigma Lambda ||H||_infinity^sigma ||F||_infinity^2.

The two radial integrals are respectively proportional to
`H_infinity^2 (1/H_infinity)^(2-sigma)` and
`(1/H_infinity)^(-sigma)`. Thus the dependence on H and the restriction
sigma<2 are correct; no derivative of F is present. Pointwise
Cauchy--Schwarz in the jump variable, then in the survival-weighted
path/time measure of mass at most T, proves

    E integral xi |Gamma_K(f,A_F)|
                    <= C sqrt(T E) ||F||_infinity.

The energy is the original outgoing Gamma evaluated along the same
actual source path, not a receiving-law energy.

## SWG2: domination and receiving replacement

For `0<|z|<L`, dividing the upper estimate for B by the stable lower
estimate for K gives

    B(z)/K(v,v+z)
      <= 2(Lambda/lambda)|z|^(1+sigma)
                       integral_(|z|)^L(w-|z|)w^(-1-sigma)dw.

Put `|z|=L t`. The right side is `2(Lambda/lambda)L^2` times

    t^(1+sigma) integral_t^1 (s-t)s^(-1-sigma)ds.

This last expression is bounded on (0,1) for every fixed 0<sigma<2:
for sigma<1 the integral is bounded, for sigma=1 its upper bound is
`log(1/t)`, and for sigma>1 it is at most `C_sigma t^(1-sigma)`.
Thus SWG2.1 has exactly the stated L^2 scaling. The value at z=0
is irrelevant to Lebesgue receiving integrals, and B vanishes outside L.

The H and pressure weights are dominated using `|v-u|<=D` on their
support. The H' source is handled by the same B/K bound, since H' has
the same fixed compact receiving support. The retained tail source has
receiving density

    H(u) integral_(|w|>=L)
         [sign(v+w-u)-sign(v-u)]K(w)dw;

its absolute value is at most `C_sigma Lambda L^(-sigma)H(u)`, and is
also dominated by the original receiving kernel on this bounded support.
All absolute weight integrals are uniformly finite, including B's
possible integrable singularity at u=v.

For any of these nonnegative absolute weights w(u), write
`w<=C K` and `integral w<=C_0`. Then

    integral w(u)|f(s,x,u)-f(s,x,v)|du
       <= C_0^(1/2) C^(1/2) Gamma_K(f)^(1/2).

Pushforward to `(s,x-us,u)` cannot increase total variation. Integrating
with xi and summing the three component bounds proves SWG2.2. In
particular the comparison occurs before averaging away s. No conditional
receiving density, kernel symmetry between source and receiver, or sector
estimate is used.

## SWG3: exact product and boundary/source signs

With `G=-partial_s-v partial_x+L_K`, classical solution convention
`Gf=-h_solution`, and the survival factor xi, the exact product formula is

    G(f A_F)=f G A_F-A_F h_solution+Gamma_K(f,A_F).

At fixed u, the transport derivative of F(s,x-us,u) is
`-F_s+(u-v)F_y`. Its multiplication by sign produces
`-H sign(v-u)F_s-H|v-u|F_y`. The small-jump collision contributes
`B H'F+B H F_u-S B H F_y`. Thus the entire derivative term is
minus the local current

    J=(C,M+Q_S,-Q)

paired with `(F_s,F_y,F_u)`, and the remaining terms are precisely the
H' source and the original retained tail source.

Let R be initial minus stopped-terminal `xi f A_F`, plus the two
outgoing-f-weighted collision sources, minus the survival source
`integral xi h_reset f A_F`. Stopped Dynkin then gives exactly

    <J_f^out,grad F>-R(F)
      = E integral xi[-A_F h_solution+Gamma_K(f,A_F)] dr.

This confirms both the boundary sign and the survival sign in the
source's definition of R. It proves SWG3.1. Every term of R is a finite
signed boundary/source measure because A_F is bounded and the interior
source weights have the bounds reconstructed above. The endpoint is
the actual stopped outgoing record, including an exit overshoot; no
endpoint moment or incoming replacement is introduced.

Adding the interior current replacement yields the additional
`C sqrt(T E)||grad F||_infinity` term in SWG3.2. It cannot be
absorbed into `||F||_infinity`. Accordingly the claim is a controlled
weak defect and does not give a total-variation estimate for the
divergence of the incoming current. The source preserves this distinction.

## The repaired actual-law interface

Before the first added reset, the compatible independent-driver
description consists of the original K path and its predictable Cox
hazard. With the cap evaluated as its legitimate pre-reset path
functional, the expected original outgoing energy up to first reset
or pre-reset stop is exactly the K-path integral with survival xi.
It is a nonnegative component of the full capped controlled-law energy:
the latter retains K and includes the added mechanism's nonnegative
Gamma as well. Thus CLR's full energy controls the E used here.
The all-marks-admitted convention is the same as in SGC/PWR; a
receiving-dependent rejection would change the observation identity.

This representation does not change the generator used in SWG's
Dynkin formula. If one instead worked directly under K+j while j
was active, then `G_(K+j)f=-h_solution+L_j f`; the terms
`f L_j A_F`, `A_F L_j f`, and `Gamma_j(f,A_F)` would have to be
retained. The author's new convention paragraph expressly excludes
that unmodified use. This was the only requested clarification.

## Remaining scope

The incoming multiplier is exactly the physical Galilean solution
`g(s,y,u)=f(s,y+us,u)`. Both energy estimates and the current identity
retain s. An average of the positive phase current does not make this
factor independent of the conditional record clock, and no Poincare
or observability estimate follows merely from the displayed weak
defect. The original residual jumps are retained throughout.
