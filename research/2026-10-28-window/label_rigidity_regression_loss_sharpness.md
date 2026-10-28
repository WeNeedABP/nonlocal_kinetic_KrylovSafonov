# Exact spatial labels at one time do not cancel the affine transport loss

Date: 2026-10-28. Author: /root/label_rigidity.
Status: explicit scoped diagnostic. It concerns a single initial time,
not an all-time immutable label and not a counterexample to the target.
Input: temporal_binary_regression_system.md (TBR1--5), read in full.

## RLS1. A compact exact-label prior

Use any smooth positive polynomial observation kernel phi_r with bounded
score, and give V the three values -1,0,1 with equal probabilities. Give
the corresponding binary tag the values 0,1,0. For a fixed a>0 and an
observation scale r>0, set

    X_0=a r V_0.

The phase support is compact uniformly for 0<r<=1 and fixed a. The tag is
EXACTLY a binary Borel function of X_0 because the three positions are
distinct. Start from this prior any additive even truncated stable velocity
law, retaining the label. Its true quadratic source is a fixed positive
number A_0=int_(|w|<=R) w^2 K(w)dw. Thus positive source and exact spatial
determinism coexist at this initial posterior.

## RLS2. The dimensionless affine residual is positive and tends to zero

For the dimensionless spatial observation y, define

    w_-(y,a)=(1/3)phi_1(y+a),
    w_0(y,a)=(1/3)phi_1(y),
    w_+(y,a)=(1/3)phi_1(y-a).

The minimum squared error in predicting the three labels by an affine
function of their three velocities is

    f(y,a)=4/[1/w_-(y,a)+4/w_0(y,a)+1/w_+(y,a)].

To verify it, the orthogonal complement of the two design columns (1,v)
is generated, in unweighted coordinates, by (1,-2,1). Weighted least
squares therefore has residual norm squared
[(1,-2,1).(0,1,0)]^2 / [1/w_-+4/w_0+1/w_+], as displayed.

Let F(a)=integral_R f(y,a)dy. All weights are positive, so F(a)>0 for
every finite a. The nearest-center classifier has error at most
Probability(|Z|>a/2), with Z of density phi_1. Affine regression residual
is no larger than the ordinary binary posterior risk (using a constant
predictor in velocity), which is no larger than this classification error.
Hence F(a)->0 as a increases to infinity.

The function F is continuously differentiable. One can differentiate the
explicit positive rational formula: each weight derivative obeys
|partial_a w_j|<=C w_j, and each partial derivative partial f/partial w_j
is bounded by a fixed constant. On every bounded a interval, translates
of phi_1 provide an integrable envelope. Therefore some finite a_0>0
has F'(a_0)<0: otherwise the positive differentiable function F could
not decay to zero.

## RLS3. The inverse-scale transport term is exact

At time zero for the actual stable law with a=a_0, change variables x=r y
in TBR's observed moments. Its affine residual entropy is F(a_0),
independent of r. The spatial transport part of its instantaneous
derivative is exactly the derivative of the free flow with that same
initial prior. Under free flow,

    X_t=(a_0 r+t)V_0,

so the observed residual is F(a_0+t/r). Therefore

    -2 integral z_x D_2 dx = F'(a_0)/r.                    (RLS3.1)

The positive collision production at that instant is

    integral a z^2 dx=A_0 integral p z^2 dx=C_0,

where C_0 is finite and independent of r by the same change of variables.
The affine regression coefficients are bounded functions of the three
positive weights; for example the weighted least-squares line is a
weighted combination of the three pair-interpolating lines, all with
bounded intercepts and slopes. Thus its squared slope has a finite
posterior average, justifying the last assertion. TBR gives the exact
right derivative

    F_r'(0)=C_0+F'(a_0)/r.                                (RLS3.2)

Equivalently, the magnitude of the transport remainder is at least a
fixed positive multiple of F_r(0)/r. A bound replacing this inverse-scale
factor by a scale-independent constant, or merely a power of log(1/r),
cannot follow from exact spatial determinism at a single posterior plus
the positive quadratic source. The extra logarithm in TBR4.6 is absent
in this compact prior, but the factor 1/r is sharp.

## RLS4. What this does and does not rule out

This initial tag will generally cease to be exactly spatial under the
subsequent stable evolution. Thus the example does NOT disprove a
cancellation that uses the SAME label's visibility throughout a physical
time interval. It shows why that temporal hypothesis must enter genuinely:
binary algebra at one observation time, finite moments, and fresh positive
jump production do not remove the transport remainder.

The construction can be repeated for any fixed polynomial predictor degree
using sufficiently many distinct velocity atoms with labels not interpolable
at that degree. It does not rule out a simultaneous degree/scale argument
with carefully controlled collision constants and temporal identities.

