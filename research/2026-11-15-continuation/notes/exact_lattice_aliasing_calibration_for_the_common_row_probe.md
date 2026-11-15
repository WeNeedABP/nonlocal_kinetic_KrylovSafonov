# Exact lattice aliasing in the first common-row numerical probe

Date: 2026-11-15 UTC. Author: `/root`.
Abbreviation: **LAC**, version 1.
Status: exact finite-model calculation; numerical diagnostic only.

The first common-row optimization has a correct discrete adjoint, one
shared increment-even row, positivity, and conservation. Those checks
do not make its observed separation evidence for the continuum target.
This note identifies an exact arithmetic residue already present for
the CONSTANT row, and records the change needed in the experiment.

## 1. The precise finite model

In `../code/common_row_kinetic_discrimination_probe.py`, level k has

    Nx=16*4^k,   dx=1/Nx,   hv=2^(-k),
    Nv=2R/hv,    dt=dx/hv,  H=1/2,  Nt=H/dt=8*2^k.

Both Nx and Nv are even, and Nt is even. Velocity is hv times an
integer j. Each transport step moves position by exactly j grid cells.
Before that transport, m positive collision Euler substeps of length
ds=dt/m are applied. The jump weights are the full periodization of
the lattice measure

    c_sigma hv^(-sigma) |ell|^(-1-sigma),  ell in Z\{0},
    c_sigma=sigma*2^(sigma-1)*Gamma((1+sigma)/2)
                         /[sqrt(pi)*Gamma(1-sigma/2)].

Marks congruent to zero modulo Nv have no effect and may be omitted.
This retains the periodized LARGE lattice tails. It is still a lattice
quadrature, and contains no nonzero velocity mark smaller than hv.

The two populations start at adjacent position cells, with the same
velocity distribution. The constant-row calculation below works for
ANY such common initial velocity law. Its total mass is one per color.

## 2. An exact high-frequency coefficient

Let psi(theta) be the constant-row velocity jump symbol with multiplier
one. At the velocity parity frequency,

    psi(pi)=-4 c_sigma hv^(-sigma)
                  (1-2^(-1-sigma))*zeta(1+sigma).          (LAC1)

Indeed even integer marks contribute zero and odd marks contribute
minus twice their weight. Periodization preserves parity because Nv
is even, so the sum is exactly the full integer sum. At sigma=1,

                         psi(pi)=-pi/(2hv).                (LAC2)

Test the final spatial distribution against the Nyquist character
`chi(x_j)=(-1)^j`. Under one backward transport step the velocity
character acquires the factor `(-1)^j`. Hence its velocity frequency
alternates between pi and zero at successive steps. A collision
substep multiplies a velocity character at frequency theta by
`1+ds psi(theta)`. Since Nt is even, the initial velocity character is
again constant. Therefore the exact spatial coefficient of the first
population is, up to its initial spatial sign,

    A_grid=[1+ds psi(pi)]^(m Nt/2).                         (LAC3)

The initial velocity distribution has disappeared from this formula.
In the recorded runs the bracket is positive. The same formula with
absolute value is available whenever its sign needs to be retained.

The second population is a one-cell spatial translate of the first
for the constant row, so its Nyquist coefficient is the negative of
the first. Duality and Cauchy--Schwarz imply

    TV(mu_0,mu_1)>=|A_grid|,
    D(mu_0,mu_1)>=2 |A_grid|^2,                            (LAC4)

where `D=int (rho_0-rho_1)^2/(rho_0+rho_1)` and TV has its usual
probability convention. These are exact properties of this finite
model; they are not lower bounds for a full stable PDE.

At fixed mesh and continuous collision substepping, the residue tends
to `exp(H psi(pi)/2)`. At sigma=1 this is `exp[-pi H/(4hv)]`.
Thus increasing only the number of collision Euler substeps does not
remove it.

## 3. Reproducible arithmetic check

`../code/common_row_lattice_nyquist_calibration.py` compares LAC3 with
the actual constant-row forward solver. The material output is
`../results/common_row_exact_lattice_nyquist_calibration.json`.
With m=4, R=16, sigma=1, H=1/2:

| Level | hv | Initial separation | Exact Nyquist amplitude | Observed constant-row TV |
|---|---:|---:|---:|---:|
| 0 | 1 | 1/16 | 0.6719317150599158 | 0.6719317150599157 |
| 1 | 1/2 | 1/64 | 0.4514922297033598 | 0.4514922297033602 |
| 2 | 1/4 | 1/256 | 0.2038452334825114 | 0.2038452334825116 |

The Fourier identity agrees to less than `4e-16` in these float64
runs. The equality of TV and the bound in this table is an observed
feature of these three runs; LAC4 alone asserts only the inequality.

The natural kinetic velocity scale of an initial position separation
delta is `delta^(1/(1+sigma))`. For these sigma=1 meshes,

                       hv=4 sqrt(delta).                  (LAC5)

Thus the smallest retained mark is FOUR TIMES that kinetic scale at
every reported level. Refining along this diagonal does not resolve
the small marks relevant at the tested initial separation. In addition,
the exact arithmetic transport can preserve lattice characters. A
large optimized TV on these meshes consequently has no established
continuum interpretation.

For comparison only, the UNWRAPPED constant stable process has
`X_H=x+H V_0+S`, with `E exp(i xi S)=exp[-H^(1+sigma)|xi|^sigma/(1+sigma)]`.
Its spatial density has a translation-TV bound proportional to delta
at fixed H. At sigma=1, the Cauchy noise scale is `H^2/2`, and
convolution with any initial velocity law gives

    TV(mu,mu(.−delta)) <= (2/pi) arctan(delta/H^2)
                       <=2 delta/(pi H^2).                (LAC6)

This is a calibration for a different, unwrapped constant model. It
is not an identification of the velocity-periodic prototype with that
model. The exact internal diagnosis LAC1--5 does not rely on it.

## 4. Revised finite experiment and remaining gates

`../code/common_row_resolved_kinetic_probe.py` makes independent
choices of the control mesh, the state mesh, the time step, and the
initial separation. It uses one coarse common row bilinearly extended
to the state mesh; changing that mesh can therefore test the SAME
row, rather than reoptimizing an unrelated grid control. Its mark bands
are fixed in physical size. The initial velocity receiver is a smooth
bump supported in `|v|<.45`, and H=.75 is strictly inside the target's
time interval. A smooth periodic transport equals v on `|v|<=1.5`.
These are the geometric conventions needed by the audited PCE lift.

Transport is now a positive conservative linear remap. Its artificial
per-step displacement variance is at most `dx^2/4`, so the accumulated
root-mean-square bound `sqrt(Nt) dx/2` is explicitly reported relative
to the initial separation. This is a NUMERICAL error scale, not a
proved weak/PDE convergence rate for the optimized rough rows.
The full collision/transport/interpolation adjoint has an independent
central-difference check recorded in
`../results/resolved_common_row_gradient_check.json`.

Even this revised experiment cannot settle the target without all of:

- full small-mark, time-step, and transport-remap convergence;
- a smooth common-row realization preserving a quantitative lower bound;
- a fixed structural tuple and a sequence defeating EVERY positive
  Holder exponent, as required by PCE and the exact target.

The new finite probes address concrete discretization risks. They do
not replace these mathematical obligations or certify an optimum.

Exact PCE source: `periodic_common_row_semigroup_test_has_an_exact_classical_target_embedding.md`,
`ab7ecc18574eee16d6f37e6dcba8f79477cb04be`; independent audit
`../audits/spatial_audit_periodic_common_row_classical_embedding.md`,
`1a99a31e3814ce50d7c8300fc83e7ccc0c02936c`.

Fixed research window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
