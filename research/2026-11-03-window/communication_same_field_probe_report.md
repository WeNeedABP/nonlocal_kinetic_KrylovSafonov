# Same-field finite-grid communication probe

Date: 2026-11-03. Author: /root/communication.
Status: completed numerical diagnostic, not a continuum theorem or a
counterexample. Every run uses ONE common state/time dependent even row
for both initial colors.

## SFP1. Question and finite model

The probe asks whether a bounded-contrast common coefficient can preserve
substantially more distinction between two incoming phases than either
constant endpoint coefficient. It complements SRS/STS: those singular
terminal constructions cannot be tested merely by replacing two colors
with two differently controlled laws.

The model is a finite Markov chain on a periodic position grid of length
4 and a periodic velocity grid of length 8. Velocity has an odd number of
points and includes zero. Streaming is the positive upwind generator,
with jump rate |v|/dx to the appropriate neighboring position cell.
Velocity increments are symmetric pairs +/-m dv with stable quadrature
weights

    c_sigma dv |m dv|^(-1-sigma).

The retained offsets are grouped in dyadic bands. A control a_b(t,x,v)
in [1,contrast] multiplies BOTH signs in a band at the same departure.
It is the SAME control for both colors. Unresolved smaller marks and all
marks outside the finite velocity grid are omitted. Streaming consequently
also contains numerical diffusion, and periodic wraparound is part of the
model.

Forward Euler has dt times the maximal exit rate at most 1/2. It therefore
preserves positivity and total mass as a finite stochastic evolution.
The horizon is 1. Initial laws are unit atoms at two listed position
cells with zero velocity.

## SFP2. Objective and verified adjoint calculation

For g=p0-p1 maximize the finite terminal total variation

    J(a)=0.5 sum |g_T|.

At a given control, the exact discrete adjoint starts at
u_T=0.5 sign(g_T). If L_b is a symmetric band generator, the derivative is

    partial_(a_b,n,x,v) J
                 =dt g_n(x,v) [L_b u_(n+1)](x,v).

A damped endpoint update chooses contrast for positive derivative and
1 for negative derivative, and accepts only an increase in J. The line
search uses steps 1/2 through 1/64. All runs start from the constant lower
row. There are 20 or 30 accepted iterations as recorded below. This is
a local ascent diagnostic, with no global optimizer certificate.

Each run separately checks a central finite difference in one fixed-seed
random direction at an interior control and the exact adjoint duality.
Across the seven outputs:

- gradient absolute discrepancy is at most 6.30e-12;
- adjoint duality discrepancy is at most 5.56e-17;
- each probability mass discrepancy is at most 3.34e-16;
- all final cell probabilities are positive;
- common mass plus total variation agrees with one to floating precision.

These checks validate the implemented finite calculation. They do not
validate a small-mark limit or a kinetic continuum approximation.

## SFP3. Observed values

Common mass means sum min(p0,p1), exactly 1-TV for these probability vectors.

| sigma | contrast | position x velocity grid | initial position separation | iterations | constant lower TV | constant upper TV | controlled TV | controlled common mass |
|---:|---:|:---:|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 32 x 33 | 0.5 | 20 | 0.513930 | 0.184583 | 0.573799 | 0.426201 |
| 1 | 4 | 64 x 65 | 0.5 | 20 | 0.531465 | 0.192790 | 0.588927 | 0.411073 |
| 1 | 16 | 32 x 33 | 0.5 | 20 | 0.514092 | 0.169922 | 0.738788 | 0.261212 |
| 1 | 16 | 64 x 65 | 0.5 | 30 | 0.531405 | 0.195029 | 0.757604 | 0.242396 |
| 0.5 | 4 | 32 x 33 | 0.5 | 20 | 0.639520 | 0.241281 | 0.676456 | 0.323544 |
| 1 | 16 | 32 x 33 | 0.125 | 30 | 0.182618 | 0.043547 | 0.466008 | 0.533992 |
| 1 | 16 | 64 x 65 | 0.0625 | 30 | 0.088975 | 0.025005 | 0.382687 | 0.617313 |

The fixed-separation starts are at -0.25 and 0.25. The last two experiments
start at 0 and one position cell to its right.

For the tested common fields, overlap remains substantial. Feedback can
nevertheless preserve more information than the constant lower row, even
though the constant upper row mixes much more strongly. Thus the finite
model does not support a pointwise monotonicity heuristic that adding
arbitrary state-dependent even jump activity always improves communication.

## SFP4. Refinement limitations and mathematical use

The 32-to-64 comparisons change the unresolved mark cutoff, the velocity
periodic grid, the streaming diffusion, and the admissible control space
together. They are not a convergence study. In particular the adjacent-cell
runs have initial separation comparable to the upwind mesh scale. Fitting
a Holder exponent from those two values would be unjustified.

No output proves the absence of a stronger control, a uniform overlap
constant, or any continuum Holder modulus. Conversely it provides no
fixed-contrast continuum counterexample. The original problem has all
stable marks, unbounded velocity, nonperiodic local geometry, and actual
same-field futures. SRS's increasingly fine terminal encodings can fall
outside every one of these finite grids.

The useful diagnostic is narrower: common-field control and original
increment evenness do not force information to decrease monotonically
as the departure-dependent coefficient is increased. Any positive
communication proof must use more than that monotonicity intuition.
The actual overlap/common-component question remains open in the full
arbitrary-row class.

## SFP5. Reproduction and retained outputs

Script: communication_same_field_control_probe.py,
Git blob c9f2132d2e2008dc2be5ea2a540ef6a12f8294b0,
SHA256 d8b9cf41a9a6672fc0557c39010d1184fc1da8bb3c6eef5ca2ba287ecb72180d.

Example commands, from the repository root:

    python research/2026-11-03-window/communication_same_field_control_probe.py \
      --nx 64 --nv 65 --sigma 1 --contrast 16 --iterations 30 \
      --output research/2026-11-03-window/communication_same_field_probe_s1_c16_n64.json

    python research/2026-11-03-window/communication_same_field_control_probe.py \
      --nx 64 --nv 65 --sigma 1 --contrast 16 --separation 0.0625 \
      --iterations 30 \
      --output research/2026-11-03-window/communication_same_field_probe_s1_c16_d00625.json

The two contrast-4 sigma-1 outputs, the 32-grid contrast-16 sigma-1
output, and the sigma-0.5 output were produced before the optional
--separation argument was added, using script SHA256
c09ff467f6307d10532aeccb914bc8f11c7105fcff4e0cda98855179428227f5.
The default 0.5-separated numerical evolution is unchanged in the current
script. The 64-grid contrast-16 and both adjacent-cell runs record the
current script hash. Each JSON retains its own exact hash, parameters,
objective curve, accepted steps, band summaries, numerical checks, and
measured execution seconds.

Exact output blobs:

- communication_same_field_probe_s1_c4_n32.json:
  a52204a37b84465481b5079aced5b44c81b57d45.
- communication_same_field_probe_s1_c4_n64.json:
  a7ec63d2ac3df04d813b80f26db09d088a1054f2.
- communication_same_field_probe_s1_c16_n32.json:
  b9a807ad7138cb33e54eecbc9c3f782ce0ff8ff1.
- communication_same_field_probe_s1_c16_n64.json:
  f7ccc3ad4816d963e0d23849221d42249743773c.
- communication_same_field_probe_s05_c4_n32.json:
  2fe6cb5453c0a8216d79e9b9894e283c8bed7771.
- communication_same_field_probe_s1_c16_d0125.json:
  d7bd864f2cb76c0ada5620af164b7903e6add380.
- communication_same_field_probe_s1_c16_d00625.json:
  ff2f721683b4023613a4dd33049e3aa6f675d22b.

No optimization checkpoint is being presented as a global proof.
