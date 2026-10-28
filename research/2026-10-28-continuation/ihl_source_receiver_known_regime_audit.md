# Independent applicability audit of the established symmetric regime

Date: 2026-10-28. Author: /root/ihl_audit.
Verdict: the stated proper-class conclusion is supported. Two local
interface details are made explicit below.

Repository source: `source_receiver_symmetric_known_regime.md`.
Primary source independently opened and read: Imbert--Silvestre,
arXiv:1608.07571v3, https://arxiv.org/pdf/1608.07571 , assumptions
(1.3)--(1.7), Theorem 1.5, Lemma 5.6, and Definition 5.7.

The theorem supplies interior Holder control for the linear kinetic
equation under its coercivity, upper-tail, and cancellation conditions.
Its weak formulation admits bounded exterior values together with
local fractional Sobolev regularity. The theorem and its hypotheses,
rather than a general analogy with divergence-form equations, are
the external result used here.

## A. The kernel conditions are paid

Suppose the original rows have source-receiver symmetry when both
velocities lie in B1. Retain those rows, transpose them when the first
velocity is outside and the second inside B1, and use the stable
baseline when both are outside. This is a Borel symmetric extension,
preserves the stable interval, and changes no original equation row.

For each symmetric truncation |v-v'|>delta, exchanging v and v'
gives exactly half the quadratic difference energy. Monotone
convergence of this nonnegative energy and the pointwise lower
bound pay coercivity with a structural constant. This is a bilinear
form argument. The extended rows outside the original equation ball
need not be increment-even, and no pointwise principal value there
is required. On original equation rows the original classical PV is
unchanged and remains legitimate.

The pointwise upper stable bound pays both receiver and source tail
integrals. Exact source-receiver symmetry makes both antisymmetric
cancellation expressions zero. The positive half-ball quadratic
moment is a fixed positive dimensional fraction of the radial
integral of r^{1-2s}; it pays the additional condition for s<1/2.
All constants are structural, and the global extension pays the
paper's enlarged kernel-base radius.

## B. Local classical jets imply the required weak membership

The target only assumes bounded jets on compact classical subsets;
it need not supply a global energy bound up to every original cylinder
boundary. To avoid that inference, choose fixed small Galilean
cylinders whose enlarged spatial and velocity closures remain inside
the original classical region, with top times strictly below 1.
On each such cylinder, individual bounded classical jets give the
local L2 fractional Sobolev membership, transport membership, and
time continuity required in Definition 5.7. Lemma 5.6 accommodates
the remaining bounded exterior tail. Integration against compact
tests identifies the classical and weak equations.

Symmetry and stable bounds survive this scaling and Galilean change.
The theorem's constants depend on the structural bounds, not on the
individual jet norms used only for membership. The fixed-scale,
later-time pair covering from LAR5 therefore returns the exact
original interior estimate, including pairs approaching the upper
open time edge. This supplies the full classical/exterior interface
without adding an energy hypothesis to the target.

## C. Consequence for velocity-independent phases

If the increment kernel is kappa(t,x,w), independent of the source
velocity, evenness in w gives K(v,v')=K(v',v). Its arbitrary measurable
dependence on t and x causes no obstruction to the cited theorem.
Thus the one-dimensional quadratic-phase subclass with no velocity
argument is already covered for every 0<s<1, with no curvature bound
needed for this applicability statement. It must not be presented
as a new result or an unresolved subcritical special case.

For general source-velocity dependence, increment evenness alone does
not supply source-receiver symmetry or the two cancellation identities.
This audit therefore does not extend the cited theorem to the complete
unrestricted problem.
