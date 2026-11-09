# A soft velocity birth tag and the exact singular-base trace gate

Date: 2026-11-09 UTC. Author: `/root/native_regularization`.
Abbreviation: SVT.
Status: **same-law short-age estimates and an explicit remaining trace
interface; no new singular-carrier exclusion**.

The all-order affine-hyperplane reduction is historical PSH, not a
new result of this window. The new question is whether OPRT/EBT's
canonical receiving posterior makes its missing product-source
interface automatic. A bounded smooth velocity tag gives an O(h),
rather than merely unspecified vanishing, own-cohort error. It still
does not identify a spatial representative at the receiving source.

## 1. Exact existing rank input and its scope

For the actual occupation rho, the bounded positive matrix measure

    M=int exp(-|v|^2) (1,v) tensor (1,v) rho(dt,dx,dv)

has finite row divergence for every actual stable-upper row. Its
initial and true stopped faces are retained. Its trace and the
projected occupation have the same null sets. De Philippis--Rindler,
Theorem 1.1, Remark 1.3, and Corollary 1.13, imply that the singular
polar of M has deficient rank. A nonzero null vector (s,xi) gives

    int exp(-|v|^2)|s+xi.v|^2 pi_(t,x)(dv)=0.

Thus the conditional velocity on the singular projected occupation
lies in a proper affine hyperplane, and in dimension one is a point.
This exact implication, including all 0<sigma<2, was already proved
in PSH and reconciled in the November 2 scope note below.

Primary theorem checked directly on 2026-11-09:
<https://cvgmt.sns.it/media/doc/paper/2912/AfreeMeasures.pdf>.
Remark 1.3 allows measure-valued right sides. Corollary 1.13 applies
to a matrix measure with measure-valued row divergence. Neither
requires a density of the actual occupation.

## 2. A velocity tag has a structural linear-age error

Let S be one genuine product-source birth with selected probability
p_B>0, compact receiving velocity law r, and the SAME original common
postbirth kinetic family. Assign at that birth the real immutable tag

    Y=phi(V_S),       phi in C_b^2(R^d), 0<=phi<=1.

It is retained as an additional birth variable; it does not change
the physical row. Conditional on the birth phase, the future is
independent of Y. There is no assertion that Y was an initial tag
before S, or that it has the original native near-bit budget.

For the full even row with upper bound Lambda nu define constants

    C_1=sup_(t,z)|L_q phi(t,z)|,
    C_2=sup_(t,z) int q(t,z,w)|phi(v+w)-phi(v)|^2 nu(dw).

Both are finite and structural in the fixed test, because second
differences pay small marks in C_1, squared first differences pay
them in C_2, and bounded phi pays the entire large-mark tail.
Stopped Dynkin and its compensated martingale therefore give

    E[|phi(V_(S+u))-Y|^2 | F_S]
                   <=2 C_2 u+2 C_1^2 u^2.          (SVT1)

The same bound holds at a bounded postbirth stopping duration, with
the right side using its first two expected moments. True stopped
phases are kept before localization is removed. No first velocity
moment, coefficient derivative, or lower-row argument enters SVT1.

Take an independent exponential death of mean h, capped at a fixed
T beyond the birth strip. Its complete record A_h and the birth
record B have equal finite mass p_B. Let R_Y denote minimum squared
loss for the bounded real tag Y. The deterministic estimator
`phi(V_death)` and SVT1 imply

    R_Y(B)=0,
    R_Y(A_h)<=p_B(2C_2 h+4C_1^2 h^2).               (SVT2)

The cap only reduces the duration moments. It does not need to be
replaced by an unobserved cemetery.

The reverse-martingale proof of EBT applies unchanged to a bounded
real tag: its orthogonality and conditional-expectation contractions
are quadratic Hilbert-space identities, not binary-specific. Let
M_h be the alive occupation, u_h its ordinary posterior mean of Y,
and u_h^tr its common canonical receiving trace. Then

    int B |phi(v)-u_h^tr(t,x,v)|^2
      +int M_h(dt,dz) int q(t,z,w)
          |u_h^tr(t,z+(0,w))-u_h(t,z)|^2 nu(dw)
        <=R_Y(A_h)<=C p_B h,     0<h<=1.            (SVT3)

This is EBT's OWN-cohort birth trace and full physical-row energy.
It is not a trace of a posterior fitted after an independent copy.
The fixed real tag also admits the same maximal squared-loss bound.

For the normalized interior arrival N_h=M_h/h,

    int N_h |u_h(t,z)-phi(v)|^2<=C p_B h.           (SVT4)

Indeed conditional projection bounds this by the error of
`phi(V_t)` as an estimator of Y. Integrating SVT1 against
`exp(-u/h)du/h` proves the displayed estimate, retaining the actual
birth times and the terminal restriction. In contrast, dividing the
SECOND term of SVT3 by h only gives an O(1) jump-energy bound for
N_h. It does not give a vanishing normalized energy.

## 3. What the singular-base argument would additionally need

For one selected birth, `M_h(t)<=mu_t` before normalization, since
the selection/survival weight is at most one. Therefore on a
one-dimensional singular projected carrier E of the original law,
where `V=b(t,x)`, the ordinary u_h has a spatial representative

    u_h(t,x,v)=g_h(t,x)     on ordinary M_h over E.

SVT4 compares it to `phi(b(t,x))` there. This ordinary equality has
not been established on B, whose receiving velocities have density r.

The exact sufficient trace would be

    int_(B over E) |u_h^tr(t,x,v)-g_h(t,x)|^2 ->0,   (SVT5)

with a spatial version g_h on the B-base and a positive fixed amount
of that base in E. If SVT5 held, SVT3 would imply

    int_(B over E) |phi(v)-g_h(t,x)|^2 ->0.

But product receiving velocities give the uniform lower bound

    int_(B over E) |phi(v)-g_h(t,x)|^2
        >=Var_r(phi) B_base(E)>0                   (SVT6)

for any fixed phi nonconstant under r. This is a precise possible
contradiction. OPRT/EBT do NOT supply SVT5.

Their canonical trace is a PHASE receiving representative. A function
which is spatial on the ordinary graph can have different right
traces along the freshly receiving velocity directions. Right
continuity of the future-posterior process along each actual path
does not identify all those directional traces with its ordinary
spatial value at the birth base. The receiving and ordinary measures
are mutually singular in velocity over an affine-hyperplane carrier.

Even free flight illustrates the immediate information issue: from
a fixed birth position and known positive age u, the spatial position
`x+u V_birth` identifies V_birth exactly. A weak short-age limit does
not bound this revelation. Free flight is only an interface test,
not an allowed full stable-row counterexample.

## 4. The genuine product-source moment currents expose the missing derivative

This can also be seen directly in the source equation. For a compact
incoming multiplier kappa and product receiver r, write the actual
first-source spatial intensity as m_t, its incoming transport flux as

    J_t(dx)=int v kappa(v) zeta_t(dx,dv),

and its finite signed production as

    S_t(dx)=int [(L_q kappa)(t,x,v)-kappa(v)bar kappa]
                                                   zeta_t(dx,dv),
    bar kappa=int r(v)kappa(v)dv.

The exact killed law gives, distributionally,

    partial_t m+div_x J=S,       |J|<=R_0 m.         (SVT7)

For any fixed bounded receiving velocity test psi, its BIRTH moment
current is

    T_psi^B=(c_psi m, d_psi m),
    c_psi=int r psi,          d_psi=int v r psi.

Its divergence is exactly

    div_(t,x) T_psi^B
       =c_psi S+div_x(d_psi m-c_psi J).              (SVT8)

Only the first term is already a finite measure. Boundedness of J/m
does not make the last spatial distribution a measure. If all rows
of the positive full-rank receiving moment matrix were normal, DPR
would immediately force m to be absolutely continuous. That row
normality is an additional spatial derivative estimate, not a
consequence of the ordinary occupation currents or of SVT3.

Multiplying the ordinary currents by the Borel indicator of a
singular base similarly introduces an unproved boundary distribution.
The new posterior energy has not supplied this restricted-current
normality or a total-variation short-age convergence of base measures.

## 5. Exact historical checks and consequence

The following complete sources were read for this renewed test:

- NHC `research/2026-10-30-window/current_normal_currents_no_lusin_holder_countermodel.md`,
  `7427327a8e386a33328ecb2d633ce537feba06f2`: free kinetic normal
  currents can have no positive-measure Holder graph piece at any
  exponent. No stable lower row is present in that countermodel.
- SNC `research/2026-10-30-window/cutoff_source_equivalence_normal_current_countermodel.md`,
  `863d8fbc9ef67d17ea20fec401d84488979db066`: positive full-velocity
  source, equivalent source/occupation base, and finite normal currents
  coexist with a singular base. Its bounded acceleration and finite
  Gaussian resets are outside the actual full stable, zero-drift class.
- OGE `research/2026-10-30-window/scalar_critical_graph_osgood_extension.md`,
  `6fa56e417fc3a90e7a047da6b17eb67fa15a3cd1`: actual full stable rows
  exclude velocity graphs only under the stated spatial Osgood modulus.
  It supplies no such modulus for the arbitrary PSH graph.
- QPD `research/2026-11-05-native-overlap/notes/krylov_actual_core_palm_native_decoder_gate.md`,
  `4a6b337eb1df522ac9150b041a67d0f05e910099`: a spatial binary decoder
  is not an unobserved velocity carrier; its quantitative carrier
  transfer requires the extra error/age comparison.
- `research/2026-11-02-evening/trace_pressure_scope_reconciliation.md`,
  `9db278611f5002ba104dcfdf5dfb31d3fd4c08f1`: exact all-order PSH
  reduction and the restriction/receiving boundary scope.
- EBT `exponential_source_posterior_receiving_trace.md`,
  `1dd8b14c7c326386d61b02519ead8a9cdb0bb2b7`.

The new available estimate is SVT3 on its own actual cohort, with a
linear-age error for a smooth bounded velocity tag. The next missing
statement is specifically SVT5, or a genuine spatial derivative bound
that makes SVT8 a normal current. Neither follows from the existing
normal-current structure and canonical phase-label trace. This note
does not exclude a proof using an additional full stable-row estimate.

There is a useful scope calibration: SNC's bounded drift and finite
Gaussian resets also have bounded `L phi` and bounded squared-jump
generator for a fixed smooth bounded phi. The proof of SVT1--4 thus
applies there as well, with its own constants, although SNC has a
singular base and a positive product source. Therefore even adding
this linear-age tag trace to the normal-current/source hypotheses
does not remove the need for an extra consequence of the ORIGINAL
full stable row and zero-drift structure. The new estimate is not
misrepresented as such a consequence by itself.

