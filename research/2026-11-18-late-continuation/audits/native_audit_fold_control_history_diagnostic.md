# Focused audit of the finite-grid fold-control history diagnostic

Date: 2026-11-18 UTC. Auditor: /root/native_current.
Identifier: FHC31-A1.
Audited code: computations/fold_control_history_probe.py,
Git blob 89cbf6c8c79a713f7ab193fcb017160ce687cb4a.

Audited first two result files:

- fold_control_sigma1_history.json,
  d8b2e0275488d60a0e81c38b94c80fe0da724c2a;
- fold_control_other_orders.json,
  189c2654e8427ca96286d7317ef318aa36b564fd.

**Verdict: the stated finite convex-update algebra checks.
The records do not certify continuum persistence, a native history,
or a counterexample.** The lower-rate kinetic layer is unresolved
in the high-contrast runs, and the recorded complement diagnostic
has substantial deviations in some runs. Those are material limits
on interpretation, not passed accuracy checks.

No source code or result was changed in this audit.

## 1. Stable cell weights and the paired normalization

For positive grid mark j, the ray weight is the sum of the exact
integrals over cells centered at (kn+j)dv, k>=0. For sigma!=1,

    sum_k integral_((kn+j-1/2)dv)^((kn+j+1/2)dv)
                                       w^(-1-sigma)dw
      =(n dv)^(-sigma)
         [zeta(sigma,(j-1/2)/n)
           -zeta(sigma,(j+1/2)/n)]/sigma.

For 0<sigma<1 the difference of the Hurwitz functions still
equals the convergent difference series; one does not sum the
two divergent positive series separately. At sigma=1 its limit
is the displayed digamma difference. The computed weights in
both result files are finite and positive.

For j<n/2 the residue n-j contributes the same paired second
difference, and the code correctly adds that ray. At the
Nyquist mark j=n/2 there is only one residue ray, while the
paired increment itself contains the same opposite site twice.
This is the correct discrete normalization. Residue zero has
zero second increment on the periodic grid and contributes zero.

The small unresolved core is explicitly a proxy:

    integral_0^(dv/2) w^(1-sigma)dw
                    *delta_1^2 u/dv^2.

Its coefficient in the code is correct. It is not an exact
evaluation of arbitrary fine-scale curvature inside that core.

The full real-line paired operator has factor one half against
all marks, equivalently no factor one half against positive
marks. The code uses the latter convention consistently.

## 2. Positive update, transport sign, and selector

Writing a_j for the positive weights and c_j for their selected
coefficients, the collision substep is

    u_new=(1-2dt sum_j a_j c_j)u
                  +dt sum_j a_j c_j(u_(+j)+u_(-j)).

The chosen maxrate is 2 upper sum_j a_j. Thus the displayed CFL
bound at most 0.6 makes every coefficient nonnegative and their
sum one. The range preservation asserted and checked by the
program follows. The Nyquist double receiving value is harmless.

Transport evaluates the previous field at x+v dt using positive
linear interpolation. Its sign is that of

                   W_tau-v W_x=L_k W,

the stated backward-physical-time diagnostic. This is also a
convex substep. The numerical transport has its own interpolation
diffusion; the separately evolved advection-only RMS is a useful
record of that effect.

For a sender below one half, positive paired curvature points
toward the middle and selects the lower coefficient; negative
curvature selects the upper coefficient. Above one half the
choices reverse. This matches the described outward fold
control. At each grid sender the coefficient is increment-even
and lies in the prescribed finite interval.

It is not the native CPB expanded-row law or a certified
continuum classical solution. The periodic velocity and its
sawtooth physical transport coefficient are explicit artificial
features of this finite model.

## 3. The lower-rate kinetic resolution is the relevant warning

The code records

                   dv (pi mode)^(1/(1+sigma)).

This is a unit-amplitude kinetic scale. Near a region where the
controller uses the LOWER amplitude, balancing

              k v against lower |D_v|^sigma,
              k=pi mode,

gives the lower-rate velocity scale

          ell_v=(lower/k)^(1/(1+sigma)).

The corresponding grid ratio is therefore

       dv/ell_v=dv (pi mode/lower)^(1/(1+sigma)).         (FHC-A1)

This is a dimensional diagnostic, not a proof that the nonlinear
controlled solution has exactly this width. It is a necessary
scale to inspect before interpreting persistence near v=0.
Omitting the lower amplitude understates the unresolved layer
at high contrast.

For sigma=1 and mode=4, the ratios are:

| Grid | lower=0.01 | lower=0.001 |
|---|---:|---:|
| 128 x 64 | 4.431 | 14.012 |
| 256 x 128 | 2.216 | 7.006 |

Thus even the finer initial grid has several cells per LOWER-rate
layer width in the wrong direction: the layer is narrower than
one velocity cell. In particular the high persistence at the
zero-velocity row is compatible with grid locking.

The issue is stronger at sigma=0.5: for lower=0.001 the same
ratios are 67.564 and 33.782. At sigma=1.5 they are 5.452 and
2.726. These numbers do not establish a continuum instability.

The observed sigma=1, lower=0.01 oscillation changes from about
0.606 to 0.418 under the first refinement. For lower=0.001 it
changes from about 0.934 to 0.899. Neither pair is a convergence
study resolving FHC-A1. The advection-only RMS also changes under
refinement, so the spatial interpolation and velocity effects
should not be conflated.

## 4. The midpoint selector and the complement diagnostic

For values strictly on opposite sides of one half, the selector
is compatible with exchanging u and 1-u. At the exact midpoint,
the code uses the convention base<=0.5 for BOTH complementary
values. If the paired curvature there is nonzero, that tie
choice need not preserve complement symmetry.

More generally, the hard sign decision is discontinuous at the
midpoint. A tiny roundoff perturbation can therefore select
different finite coefficients. The current run has no fixed
smooth gray-band regularization that would supply a uniform
Lipschitz dependence on that decision.

This is visible in the recorded half-wave complement diagnostic.
For sigma=0.5, lower=0.01 on 128 x 64, its maximum is about
0.1654. Other high-contrast runs have smaller but nonzero values.
The field named half_wave_complement_error is RECORDED, not
enforced by an assertion. It must not be described as a passed
symmetry check.

These effects do not invalidate the convexity/range property and
do not themselves prove that every observed persistence is a tie
artifact. They do prevent treating the output as a controlled
symmetric continuum calculation. A fixed smooth symmetric
selector could be a separate diagnostic, but no such unrun
calculation is imported into these results.

The global mean is also a recorded statistic. A sender-dependent
nondivergence row need not conserve the uniform grid mean, so
its near-one-half value is not an independent conservation theorem.

## 5. What the numerical result supports

The code is a transparent finite-state test of an outward fold
control with positive full-periodic-alias quadrature and a stated
small-core proxy. It shows that, on these finite grids, stronger
contrast can delay the observed loss of oscillation. The two
initial result files also expose substantial resolution and
selector sensitivity.

There is no proven discretization convergence, no error estimate
for the unresolved core at the evolving controlled field, no
removal of the artificial velocity boundary, and no construction
of a common classical native field with vanishing original work.
One fixed initial Fourier mode at finite resolution cannot
refute an all-positive-exponents Holder assertion.

The useful research conclusion is the concrete warning FHC-A1
and the need to interpret the already launched finer/CFL records
within this same limited diagnostic scope. This audit authorizes
no mathematical promotion of those records to a target result.

