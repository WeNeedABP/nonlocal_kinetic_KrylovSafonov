# Full-velocity extension of the paid two-color pressure ledger

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **PJF27**, version 1.
Status: complete auxiliary extension; separate audit requested.

This extends frozen PJD27 v1 from the feature PV to the FULL feature V,
under PCM27's partial-position observation. The ambient law and every
physical receiving mark remain unchanged. No native decoder/face bridge
or target regularity conclusion is added.

## 1. Exact mixed-dimensional setting

Use PCM27 v1, blob `6cc817637fb8b69842e01e71e1bdaba4457a3731`, with full
velocity V in R^D, partial position Y=PX+epsilon Z_m, `PP^T=Id_m`,
Student exponent beta>m, and ORIGINAL immutable eta_D-product colors.
Assume `p_*>=4` and `beta+p_*<D+2sigma`, with all dimensions and orders
fixed. The partial initial position PX_birth is compact.

Write

    A=V-E_y V, Sigma=E_y[A tensor A], p=E_y I,
    b=Sigma^(-1)E_y[(I-p)A], e=I-p-b dot A,
    R_y=E_y e^2, R=int m_Y R_y,
    H=E_y[e (P A) tensor A],
    Pcal=int m_Y tr(H Sigma^(-1)H^T),
    T=2 int m_Y H:grad_y b,
    j(y)=E_y[b^T Gamma_Q(V)b], J=int m_Y j.

H has m rows and D columns. PCM supplies the FULL covariance floor
at every partial output and the original-color conditional moment bounds

    M_2(epsilon)<=C epsilon^(-2beta/p_*),
    M_4(epsilon)<=C epsilon^(-4beta/p_*),

for the FULL velocity. Its complete physical ledger is
`-R'=T+C_I`, with `C_I<=2C_L R-J/2` at fixed width.

## 2. The mixed pressure payment

Let `mu_i=E_y[V|I=i]`, `a_I=V-mu_I`, and use PCM's exact binary
residual decomposition

    e=tau(I-p)-b dot a_I, r=p(1-p), R_y=r tau,
    0<tau<=1.

Set

    H_0=E_y[tau(I-p)(P A) tensor A],
    H_1=E_y[(b dot a_I)(P A) tensor A].

For every scalar Z, conditional Bessel in the FULL affine feature space
gives `E_y[Z A]^T Sigma^(-1)E_y[Z A]<=E_y Z^2`. Apply it row by row,
now with `Z_j=tau(I-p)(P A)_j` and
`Z_j=(b dot a_I)(P A)_j`. Since `|P A|<=|A|`,

    Pcal_y<=2 tau^2 E_y[(I-p)^2|A|^2]
                              +2E_y[(b dot a_I)^2|A|^2].

The first term is bounded by C M_2 R_y exactly as in PJD8. The second
is bounded by C M_4 |b|^2 by conditional fourth moments. The actual
full reset bracket gives

    j(y)>=c_reset_full |b|^2,
    c_reset_full=a_* lambda_min(Cov_eta_D(V))>0.

Consequently

    BOX: Pcal<=A_epsilon R+B_epsilon J,
    A_epsilon=C_2 epsilon^(-2beta/p_*),
    B_epsilon=(C_4/c_reset_full)epsilon^(-4beta/p_*). (PJF1)

This has no inverse covariance factor. The full covariance floor is used
for legality and normal equations, not spent as a quantitative inverse
in the pressure bound. The reset is an existing component of the full J.

## 3. Complete scale path and exact retained inequality

The Student scale identity involves only the m-dimensional observation:
with `nu=beta-m`, `z=-log epsilon`, and

    chi=epsilon^2/(epsilon^2+|Y-PX|^2),
    L=E[e^2 chi], L2=E[e^2 chi^2],

it is `partial_z R=-nu R+beta L`. The exact score projection is now
onto span(1,V), but its contraction property is unchanged. Thus SSC's
matrix pressure estimate and moving-width ledger apply to this mixed H:

    -dR/dt<=(2C_L+nu z')R
             +[beta/(epsilon^2 z')]Pcal-J/2-beta z'L2,
                                                        z'>0.

Choose B_0 so that both A_epsilon and B_epsilon are at most
`B_0 epsilon^(-4beta/p_*)`, and set

    z'=4 beta B_0 epsilon^(-2-4beta/p_*).

Then the SAME conclusion as PJD14 holds with FULL-feature J:

    BOX: -dR/dt<=(2C_L+1/4+nu z')R-J/4-beta z'L2.  (PJF2)

The schedule and retained integrating-factor inequality are exactly
PJD15--17, with `gamma=2+4beta/p_*`, `K=4beta B_0`, and the full
reset constant included in B_0. In particular, for positive endpoints,

    R(t_1)>=exp[-(2C_L+1/4)(t_1-t_0)]
                         (epsilon_1/epsilon_0)^(beta-m) R(t_0).

The time interval must lie inside the actual buffered strip. No zero-noise
endpoint or time-trace selection from PFF is inferred. If using PFF's
integrated physical-time face, one must average admissible translated
starting times before comparing terminal curves; a pointwise value on
`t_1(epsilon)` does not follow from a time-integrated upper bound.

## 4. Scope and provenance

CCA's compact-core lower bound already permits full-V affine prediction
under this partial observation. A decoder depending only on PX is still
an admissible intercept and hence bounds this risk from above. The native
construction must prove that it supplies that decoder with its unchanged
birth/time weights; this note does not manufacture it.

The remaining observation cost is still the exact tail power beta-m.
A polynomial lower face and PFF's logarithmic fine upper face coexist.
An additional source keeps its literal incoming-parent/refit term.

Frozen inputs read completely:

- PCM27 v1: `6cc817637fb8b69842e01e71e1bdaba4457a3731`; separately reviewed here in `../audits/audit_pressure_full_velocity_partial_student_observation.md`.
- PJD27 v1: `7c4456fac3bac84b92c570fd5897ce467114bdbb`; its separate review is `../audits/joint_current_audit_projected_pressure_paid_schedule.md`, blob `1c62ee27187f7038f0d1441e3667b29056677b1a`.
- SSC27 v1: `7f2a7d1cf6e1cb03c7d0df73693e9423e7c9ed90`.

The only change from PJD is the mixed m-by-D conditional Bessel step and
the full reset covariance constant. This extension has its own source
version and does not overwrite the independently reviewed PJD v1.
