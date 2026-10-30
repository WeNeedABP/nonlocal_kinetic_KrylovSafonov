# Independent audit: joint clock kernel, pair energy, and spatial crossing

Date: 2026-10-30. Auditor: `/root/matrix_pressure_trace`.
Verdict: **NO_GAP_FOUND in the stated scopes.**

Frozen sources:

- `root_common_clock_joint_kernel_and_energy.md` (JKE), Git blob
  `0ffdd8b5f9cf59467c561f8751fa4621a9a5a672`.
- `geometry_full_replica_spatial_crossing.md` (FSC), Git blob
  `5eccf01dfd8c14c43888511249f7ce8301c67f49`.

The actual infinite-activity input is SLC, independently reconstructed
in `geometry_audit_same_law_clock_lift.md`. FSC itself states the
same-law input as an explicit hypothesis; SLC supplies it on its
canonical existing-law realization. Neither source proves spatial
absolute continuity or the unrestricted Holder estimate.

## AJC1. Full and projected stable kernel bounds

Write `a=lambda^(2/sigma)`, `b=Lambda^(2/sigma)`,
`r=lambda/Lambda`, and `D=Nd`. At a common size q, each endpoint
Gaussian variance lies in `[aq,bq]`. Its bounded tilt is between
`r` and `r^(-1)`. The lower density bound uses `(bq)^(-D/2)`
in the normalization and `aq` in the exponential, and the upper
bound uses the opposite choices. This gives exactly

    r^N(a/b)^(D/2) g_(aq)^D
        <= product endpoint density
        <= r^(-N)(b/a)^(D/2) g_(bq)^D.

Integration against the d-dimensional clock multiplies the
D-dimensional stable density by `c_(d,sigma)/c_(D,sigma)` and by
`a^(sigma/2)=lambda` or `b^(sigma/2)=Lambda`. Thus both displayed
constants in JKE2 are correct. The kernel is centrally symmetric and
in fact even under each individual velocity-block sign reversal.

For the orthogonal projection P removing the mean, choose orthonormal
coordinates in its `n=d(N-1)` dimensional image and d-dimensional
kernel. The integral

    integral_R^d (|z|^2+|w|^2)^(-(Nd+sigma)/2) dw

is a finite structural multiple of `|z|^(-n-sigma)`. This gives FSC2.
No coordinate-axis support or invalid independent-copy comparison
enters the calculation. A clock cutoff only decreases this positive
kernel, preserving its upper bound.

## AJC2. Different existing laws and conditional pair energy

SLC's Palm factorization applies separately to different causal
conditional kernels K_i having the same Poisson clock marginal.
Consequently their conditional product retains every entire marginal
law and has the stated simultaneous endpoint kernel. An initial-bit
conditioning preserves the clock marginal because the Poisson clock
is independent of the initial sigma-field. Future-dependent
conditioning is correctly excluded from this assertion.

For conditionally iid velocities, the event that all copies lie in
`B(V_1,R)` implies `|PV|<=sqrt(N-1)R`. The inverse spread estimate
therefore bounds the `(N-1)`st moment of conditional ball mass by
`C t^(-beta/sigma)R^beta`. Holder is then applied to the probability
measure `Pi(dn)rho_(t,n)(dv)`, and produces the exponent
`kappa=beta/(N-1)` in JKE6.

Layer cake splits at `R=t^(1/sigma)`. Its two pieces are bounded by

    C t^(-kappa/sigma) integral_0^(t^(1/sigma))
                              R^(kappa-gamma-1)dR,
    integral_(t^(1/sigma))^infinity R^(-gamma-1)dR.

They give `C t^(-gamma/sigma)` exactly when `0<gamma<kappa`.
The inverse-spread dimension condition allows every strict exponent
`gamma<d ell2/(2 upp2)` by taking N sufficiently large. No unconditional
velocity tail moment, maximum conditional atom, or spatial conditioning
is used.

## AJC3. The normalized-current jump bound

For `h(u)=b.u/(epsilon^2+|u|^2)`, `|b|<=1`, put
`R=(epsilon^2+|u|^2)^(1/2)`. On `|z|<=R/2`, the radius along
`u+tz` stays at least `R/2`; hence its Hessian is bounded by
`C R^(-3)`. The centered second difference integrates to
`C R^(-1-sigma)` against the projected stable upper kernel.

On `|z|>R/2`, the untranslated term has the required tail bound.
For the translated singular region `|u+z|<=R/4`, the additional
condition `|z|>R/2` keeps the kernel bounded by `C R^(-n-sigma)`.
The integral of `|u+z|^(-1)` over that region is finite and of order
`R^(n-1)` precisely for `n>1`. Outside it the translated value is
at most `4/R`. Thus FSC3 is uniform in epsilon and in the frozen row.
Central symmetry supplies the centered formula; no receiver symmetry
is required.

## AJC4. Radial corrector sign and complete physical generator

For `psi_r(y)=(r^2+|y|^2)^(1/2)`, convexity gives a nonnegative
Hessian everywhere and a lower eigenvalue `2^(-3/2)/r` on `|y|<=r`.
With

    H=-U.grad psi_r(Y)/(epsilon^2+|U|^2),

the physical derivative `Y'=U` is

    -U^T D^2 psi_r(Y) U/(epsilon^2+|U|^2).

Its sign is negative globally. No adverse spatial annulus or cutoff
term is omitted. The jump error is bounded absolutely by FSC3.
The positive correction `K R^(-1)` has a negative jump generator by
GTC at beta one, and a large fixed K pays the entire jump error.
The inequalities `(K-1)R^(-1)<=Phi<=(K+1)R^(-1)` show that the
terminal value is nonnegative, as used by Dynkin.

At fixed epsilon and r, Phi, its jump generator and its physical drift
are all bounded. The potentially unbounded velocity in physical
transport cancels in `|U|^2/(epsilon^2+|U|^2)<=1`. Thus localization
followed by dominated convergence is legitimate even when large jumps
lack first or second moments. No random-time inverse-spread bound is
needed; only the fixed deterministic time `t_*` enters the initial
expectation.

## AJC5. Fine limits and the spatial pair exponent

At a finite clock cutoff delta, all bounds require
`epsilon^2>=n delta`, exactly as FSC states. After SLC identifies the
actual infinite-activity coupling, this restriction disappears. The
inverse moment at each fixed positive time gives `P(U_t=0)=0`.
Fubini and monotone convergence then remove
`|U_t|^2/(epsilon^2+|U_t|^2)` from FSC6 and prove FSC7.

For conditional iid positions, all points lying in `B(X_1,r)` implies
`|PX|<=sqrt(N-1)r`; FSC's `sqrt(N)` is harmless slack. The joint
event probability is the integral of the `(N-1)`st power of conditional
ball mass. Holder on `Pi(dC)dt rho_(C,t)(dx)` gives the pair exponent
`1/(N-1)`. The constant in this Holder step includes the finite time
window factor `(T-t_*)^(1-1/(N-1))`; FSC's generic C is understood with
T fixed. Layer cake gives time-integrated conditional pair energy at
every strict smaller exponent.

This is spatial concentration control under ONE common clock across
the physical time interval. It is not an estimate of velocity spread
conditioned on equal physical positions. Positive finite Riesz energy
permits singular spatial measures, so the stated limitation concerning
base uniform integrability is essential and correct.
