# Fixed mark complexity closes the revised probe's coefficient class

Date: 2026-11-15 UTC. Author: `/root`.
Abbreviation: **HSC**, version 1.
Status: application of an already proved repository theorem, plus
explicitly numerical fixed-scale evidence. No new target theorem.

## 1. The recovered exact proper-class theorem

The complete HHC statement and proof have been reopened:
`../../legacy-root/notes/2026-10-27a/hilbert_factorization_holder_corollary_20261027a.md`,
Git blob `91d0e17d7e2a61655f7f81243d59059d028f830a`.
Its separate complete-closure audit is
`../../legacy-root/notes/2026-10-27a/hilbert_factor_holder_closure_independent_audit_20261027a.md`,
`d90945d607b1d944bc9883cee3c8f211d4e1cc13`.

HHC proves the EXACT bounded-classical target, with constants also
depending on a uniform Hilbert factor norm. Its extra hypothesis is

    q(t,z,w)=<b(t,z),c(t,w)>_H,
    ||b||<=B0,  ||c||<=C0,  R_H=B0 C0<infinity,

with strongly measurable factors and even c in w. Arbitrary physical
time dependence of c is allowed. Hilbert dimension, phase derivatives,
and moduli of continuity are not parameters. The proof includes the
original-coefficient cutoff law, null-set/classical interface, kinetic
growth and covering argument, velocity tails, and the requested
Euclidean conclusion. It is not merely an occupation-density claim.

The scalar and summably separated classes were already established
before HHC. Recovering this theorem is a scope correction for the
current numerical/counterexample work, not a newly derived result.

## 2. Exact finite-template bound

Suppose at each physical time the mark multiplier has the form

    q(t,z,w)=sum_(b=1)^B a_b(t,z) kappa_b(t,w),
    lambda<=a_b<=Lambda,
    kappa_b>=0,   sum_b kappa_b=1,   kappa_b(t,-w)=kappa_b(t,w).

Disjoint mark bands are a special case. Take the Hilbert space R^B
and factors `(a_1,...,a_B)` and `(kappa_1,...,kappa_B)`. Since the
second vector lies in the probability simplex,

    ||b(t,z)||_2<=Lambda sqrt(B),
    ||c(t,w)||_2<=sum_b kappa_b=1,
    R_H<=Lambda sqrt(B).                                  (HSC1)

Thus a FIXED number B of templates is a proved Holder class, uniformly
over arbitrary measurable phase dependence of the a_b. Positive
spatial/velocity smoothing of a_b preserves their box bounds and the
same conclusion. Positive mark partitions of unity also preserve it.

There may be arbitrarily many temporal switches or even infinitely
many stages. If only B templates are active at each time, reindexing
them into c(t,w) still gives HSC1. Their frequencies and radii may change
with time without changing R_H. Therefore an unbounded stage count
alone does not escape HHC. Nor does increasingly fine dependence on
position or velocity with a fixed mark-template family.

Any counterexample sequence built this way must have UNBOUNDED optimal
Hilbert factor norm. Increasing the displayed B is necessary for this
particular representation to avoid HSC1, but is not sufficient: highly
correlated templates may admit a different uniformly bounded factorization.
The unrestricted target has no R_H hypothesis; HHC does not settle it.

## 3. What the revised computation actually tests

The revised solver uses seven fixed physical mark bands at sigma=1,
one common phase-dependent row, and contrast 16. Hence its continuum
coefficient family lies within HHC, with the normalized factor bound
`R_H<=16 sqrt(7)`. Under the target's unnormalized Levy convention,
the kernel multipliers and this bound are multiplied by `1/pi`.

The test has initial spatial separation delta=1/16, common smooth
velocity support `|v|<.45`, physical horizon .75, and velocity period 8.
The transport is smooth periodic and exactly v on `|v|<=1.5`, as needed
for the PCE interior embedding. The coarse row has 32 position nodes,
32 velocity nodes, eight time blocks, and seven mark bands. Its nodal
values are bilinearly interpolated to the finer state mesh.

After 40 local ascent iterations on a 256-by-128 state grid, the
achieved discrimination is D=0.585613 and spatial TV=0.458659. The
same-row constant-coefficient starting values were D=0.00456221 and
TV=0.0443774. These are achieved numerical values, not certified optima.

The optimized coarse row was then held FIXED while refining the state
and time discretization. No new optimization was performed in either
refinement evaluation:

| State grid (x,v) | Time steps | Smallest retained mark | D | Spatial TV |
|---|---:|---:|---:|---:|
| 256,128 | 96 | 1/16 | 0.5856130353 | 0.4586588652 |
| 512,256 | 192 | 1/32 | 0.5845466355 | 0.4576324104 |
| 512,512 | 192 | 1/64 | 0.5817851213 | 0.4562172197 |

Mass error is below `3e-14` in these runs and all reported densities
are positive. The central-difference check of the complete interpolated
control adjoint has error below `3e-13` at step `1e-4`. These checks
establish the intended finite computation; they do not supply a
continuum error bound. LAC explains why the earlier one-cell, coupled
mesh experiment has an exact arithmetic artifact.

The fixed-row refinements are consistent with a substantial finite-scale
effect. They do not challenge HHC: one fixed separation, and even a
fixed-B sequence of separations, cannot refute the target's existence
of some positive exponent with an unspecified structural constant.

## 4. Files and exact continuation point

Code: `../code/common_row_resolved_kinetic_probe.py`.
Material results and the saved full coarse control:

- `../results/resolved_common_row_gradient_check.json`;
- `../results/resolved_common_row_c32_rx8_rv4_k16_delta16.json`;
- `../results/resolved_common_row_c32_rx8_rv4_k16_delta16.npz`;
- `../results/resolved_common_row_fixed_c32_rx16_rv8_t192_delta16.json`;
- `../results/resolved_common_row_fixed_c32_rx16_rv16_t192_delta16.json`.

The JSON results bind the code and control bytes by SHA256 and record
all mesh, mark, time, mass, positivity, and remap-error diagnostics.
Older large lattice dumps are preserved losslessly in `../results/raw/`
as gzip files; their concise JSON companions retain the original dump
hash and path. No omitted control slice has been treated as a proof.

The useful next numerical action is a FULL-MARK residual certificate
for an explicit smooth field, using exact periodized Cauchy band
multipliers. That can verify admissibility and a finite-scale estimate
without relying on a weak-law limit. A genuine target countersequence
would additionally need growing simultaneous mark-factor complexity,
an exact common smooth row, and a separation lower bound defeating
EVERY positive exponent at one fixed structural tuple.

Fixed research window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
