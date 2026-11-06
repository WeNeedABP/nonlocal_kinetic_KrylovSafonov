# A source-paid outward scalar fan from the actual minimum receiver seed

Date: 2026-11-06. Author: `/root/native_overlap`. Abbreviation: SOF.

Status: **WRITTEN AUXILIARY PROOF AND CONDITIONAL SCALAR REDUCTION;
independent audit requested.**
The actual scalar endpoint families can be chosen monotone in an
independent initial center, and their two outer endpoints bracket any
fixed target interval with uniformly positive probability. Position
feedback is retained. Absolute continuity of the limiting endpoint
maps remains unproved. This note does not resolve even the scalar
target, and makes no corresponding ordered-fan claim in higher dimension.

## 1. Exact inputs and the useful subquadratic receiver growth

Work in d=1 and fix `0<T_0<T_1`, `b>0`, and `J>0`. Start at the common
actual good time supplied by GMT, translated to time zero. The actual
good time may depend on j; it is chosen in a fixed interval with a
future buffer and then retained on a common subsequence. For each
color i and native index j, suppose its positive classical deficit
`h_(j,i)` has a global minimum at `(x_(j,i),v_(j,i))`, with

    |x_(j,i)|+|v_(j,i)|<=M,
    0<=m_(j,i)=h_(j,i)(0,x_(j,i),v_(j,i))<=M,
    int_(|u-v_(j,i)|<=R_rec)
        [h_(j,i)(0,x_(j,i),u)-m_(j,i)]
                         |u-v_(j,i)|^(-1-sigma)du <= S. (SOF1)

The constants M and S are independent of the finite receiving radius
R_rec. Indeed GMT5--8 choose a fixed common defect threshold from a
radius-independent total minimum-defect budget. After the choices of
epsilon and R below, choose R_rec>=2R and the classical native index
after that radius; then choose the common actual good time at which
GMT4 supplies SOF1, with its lambda factor absorbed into S. This order
does not assert a full Borel receiving integral at a prelimit minimum.
The full prelimit minimum defect, rather than only its absolutely
continuous limiting part, is used in choosing that time. The two
initial positions need not agree.

The source hypotheses are those already used in FLR/NSE:

    h_(j,i)>=0,
    (T+L_(k_j))h_(j,i)<=a_j(t)+epsilon_j,
    a_j<=A on [0,T_1],  epsilon_j->0,                   (SOF2)

on every required fixed source compact, with the original full receiving
values and uniform coercivity. The actual native fields and rows are
unchanged. Taking the individual color deficits with MTP's or NUP's
logarithmic barrier supplies these assumptions. This argument does not
replace them by the common union profile, so their original color
fidelity remains available.

Exact sources:

- GMT, `native_overlap_global_minimum_time_budget.md`,
  `a06780d2e1010f836d7fdf24fc3ac23a3c4d737e`.
- NSE, `../../2026-11-04-window/core_native_brownian_center_envelope_law.md`,
  `15ac751466206b6d6582058b09d1e3eaa28de537`, and its complete audit
  `a2c053e34eef9ea3d125d9ea1804514f7e12084d`.
- SOP, `native_overlap_scalar_ordered_proximal_fan.md`,
  `0712ee799c77f8e15491e2fda3b19538446cceab`.
- FLR, `../../2026-11-04-window/challenge_native_finite_locus_reduction.md`,
  `9b1d427185a693d19b7930ff652bf8a839cddb37`.

The point of SOF1 is its growth on a remote ball whose radius is a fixed
fraction of its distance. If `z=+R` or `-R`, `0<epsilon<=1/8`, and
`R>=2(M+1)`, then

    fint_(B(z,epsilon R)) h_(j,i)(0,x_(j,i),u)du
                   <=M+C_sigma S epsilon^(-1)R^sigma.  (SOF3)

Indeed `|u-v_(j,i)|<=2R` on this ball. Multiply SOF1 by `(2R)^(1+sigma)`
and divide by its length `2epsilon R`. The exponent is sigma, not
`1+sigma`, because this receiver ball grows with R. Since `sigma<2`,
this cost is subquadratic in the center radius.

## 2. Actual boundary-center height estimates

For one color, use the actual proximal envelope

    D_j(t,x,c)=inf_v[h_j(t,x,v)+b|v-c|^2],

and the actual NSE split-step scheme, with initial position x_j and
center history

    C_t^z=z+sqrt(2) B_t.                                (SOF4)

All offsets use the same Brownian path. At `z=+R` or `-R`, choose a
receiver from SOF3 as an initial competitor. It gives

    D_j(0,x_j,z)
       <=M+C_sigma S epsilon^(-1)R^sigma
                                      +b epsilon^2 R^2. (SOF5)

For every fixed source/center and height stopping region, the same
normalized source proof as NSE (or FLR with reference upper value one)
gives

    y(t):=E D_(t wedge tau)
       <=D_initial+(A+1+2b)t
           +C b^(sigma/2)int_0^t y(s)^(1-sigma/2)ds
           +o_mesh(1).

Since `y^(1-sigma/2)<=1+y`, there is a constant
`G=G(b,T_1,A,sigma,lambda,Lambda)` such that

    E D_(t wedge tau)<=G(D_initial+1)+o_mesh(1),
    0<=t<=T_1.                                        (SOF6)

Crucially G does not depend on R, epsilon, or the height cutoff. This
is an expected stopped-height estimate on the actual selected scheme.
The same predictable alive-step and last-full-Gaussian convention as
NSE is used.

Set

    H_R=bR^2/16.

Stop when D first reaches H_R, when `|sqrt(2)B|` first reaches R/4,
or on a larger fixed source-compact exit. Choose that source compact
to contain `|v|<=2R` and `|x|<=M+2RT_1+1`; it is fixed before the
native index. Before the first two stops,

    |v-C^z|<=sqrt(D/b)<=R/4,
    |C^z-z|<=R/4,

so the source compact cannot be exited. Vanishing mesh overshoots are
handled by the displayed margin.

At a height stop, the retained height is at least H_R, including a
Gaussian overshoot. SOF5--6 therefore imply

    P(height stop before the center stop)
       <=16G[(M+1)/(bR^2)
             +C_sigma S epsilon^(-1)R^(sigma-2)/b
             +epsilon^2]+o_mesh(1).                    (SOF7)

First choose one epsilon small enough that the last term is at most
`1/64`. Then choose one finite R large enough that the remaining terms
are at most `1/64`. This is possible precisely because `sigma<2`.
All choices precede the native index; no height is later sent to
infinity to obtain the outward event.

Doob's inequality also gives

    P(sup_(t<=T_1)|sqrt(2)B_t|>R/4)<=128T_1/R^2.         (SOF8)

Increase R so this is at most `1/32`, and so

    R T_0/2 >=M+J+1.                                  (SOF9)

On the complement of these stops, every selected velocity for z=R
is at least R/2 and every selected velocity for z=-R is at most -R/2.
Consequently, throughout `T_0<=t<=T_1`,

    X_t^{+R}>=J+1,   X_t^{-R}<=-J-1.                   (SOF10)

Apply the estimate to both boundary offsets for both color profiles,
using the common Brownian path. The four height-stop probabilities
are each at most `1/32`, while their center-stop event is shared.
Thus the simultaneous outward event has probability at least
`1-5/32>3/4`, after vanishing mesh errors. The unit margins allow
the non-strict version of SOF10 to pass to all retained limits.

## 3. An actual parameter family, with the local source ledger retained

Take offsets in `[-2R,2R]`, and adjoin an independent initial parameter
Z uniform on this interval. Its density is `1/(4R)`. Brownian increments
after time zero are still the actual fresh independent increments in
NSE. The minimum velocity v_j in SOF1 supplies the elementary bound

    D_j(0,x_j,z)<=M+b(|z|+M)^2<=C_R

for every such offset. Hence the source, height, curvature and spatial
action estimates are uniform over this parameter interval.

To construct a jointly ordered family, first use a bounded-velocity,
globally x-Lipschitz extension on a large compact, agreeing with the
original profile and its minimizers before the corresponding height,
center and source exit. For example, restrict to a sufficiently large
classical velocity compact and clamp the spatial input outside a
larger classical interval. This is only a comparison device outside
the valid region. The original source is used solely before its exit.

At each fixed field the spatial Lipschitz constant L_j of that finite
extension is finite. Choose the mesh after the field so that
`mesh times L_j ->0`, as well as satisfying the original Taylor and
receiving-continuity requirements. SOP gives exact ordering for each
fixed pair of offsets once their separation exceeds `mesh L_j/b`.

The extension can be removed in the actual native limiting order.
SOF6 bounds the probability of reaching a height H by `C_R/H`.
The Brownian center bound and `b|v-C|^2<=D` give NSE's uniform second
moment bound for the spatial maximum, hence a vanishing source/center
exit probability as those compacts increase. The native classical
index is selected after each enlarged compact. Thus no source bound
is asserted for the artificial extension itself.

Retain all rational-offset paths in a countable product, their common
Brownian center history, and the actual path whose initial offset is
the independent Z. Tightness follows first for each finite collection,
then by a diagonal argument. SOP ordering passes for every rational
pair. It also passes between Z and a rational q: on `|Z-q|>=delta`
the required mesh inequality eventually holds, and delta then tends
to zero. The rational-offset family is independent of Z at every
approximation stage, so this independence survives the joint limit.

For each residual outcome omega and each time t, the rational family
defines a nondecreasing map

    A_i(t,z;omega)=X_t^{z,i}.                            (SOF11)

Its left and right monotone extensions can differ at only countably
many z for each fixed t. Fubini and independence of Z identify the
actual sampled position with the monotone extension for almost every
(t,z), which is exactly the identification needed for occupation
measures below. If a path representative is desired, first perform
the same squeezing at the countable set of rational times and use
the continuous actual Z-path to extend those values in time. No
uniform-in-z time continuity of the whole unlocalized rational family
is asserted. Thus the law obtained by sampling independent uniform Z
is the actual selected mixture, not an arbitrarily chosen solution
of a convexified differential inclusion.

All selections at the mesh level use only past noise. Brownian
martingale identities pass against every finite collection of
rational-offset past-cylinder tests and then the countable family, as
in SOP/NSE. The deterministic comparison conditional on a whole noise
history does not reveal future noise to a selector.

The two individual-color families can be retained jointly in this way.
Their common residual object includes any auxiliary selection
randomness introduced by compactness. Their maps remain nondecreasing,
and with probability at least 3/4 both satisfy

    A_i(t,-R)<=-J,  A_i(t,R)>=J
       for every t in [T_0,T_1],  i=0,1.               (SOF12)

The offsets +/-R are interior to the sampled interval, avoiding any
endpoint-representative issue in the conditional criterion below.

## 4. The remaining scalar criterion is absolute continuity

Here is a precise sufficient condition for the native scalar overlap
gate. Suppose the limiting actual families in SOF11 can be selected
so that, for almost every `(omega,t)`,

    z -> A_i(t,z;omega)

is absolutely continuous on an interval containing `[-R,R]`, for
both colors. No uniform numerical derivative bound is needed for the
following qualitative contradiction; this is a statement about the
already retained limiting family. Absolute continuity is the UNPROVED
extra condition.

To see the implication, let

    nu_i(dt,dx)=dt Law(X_t^i)

be the actual time-retaining spatial occupation of the uniform-Z
mixture. If a Borel set E in `[T_0,T_1] times (-J,J)` has `nu_i(E)=0`,
then for almost every residual outcome and almost every t the set

    {z in [-2R,2R]:(t,A_i(t,z)) in E}

has zero Lebesgue measure. On the positive-probability event SOF12,
the continuous absolutely continuous map covers `(-J,J)`. It maps
null parameter sets to null image sets, so `|E_t|=0`. Fubini gives
this conclusion for almost every t, because the common range event
has positive probability. Therefore

    dt dx restricted to [T_0,T_1] times (-J,J) << nu_i.  (SOF13)

Both occupations consequently have positive Lebesgue densities almost
everywhere on this rectangle, in their Lebesgue decompositions. Their
minimum densities supply a nonzero common occupation component.

The individual-color NSE/FLR receiver budgets are retained on these
actual mixtures. In the common native epigraph passage they make h_i
finite at almost every bounded receiving velocity for nu_i-almost
every time/position. A common nonzero component would make both h_0
and h_1 finite at the same time, position and almost every receiver,
contradicting FLR's exact finite-level separation. This is the usual
native overlap contradiction, now with a specific scalar map criterion.

## 5. What was paid and what was not

SOP supplies the ordered actual scalar family. SOF supplies its outer
range using the full original minimum receiver budget, the subquadratic
growth R^sigma, and the actual source/height ledger. The physical
position feedback is present in both arguments.

Neither argument excludes jumps or a singular continuous part in the
limiting nondecreasing parameter maps. Pointwise classical regularity
at each finite field does not supply absolute continuity after the
native limit. NBG's center-Hessian work is not yet an endpoint
Stieltjes-derivative estimate. A generic assertion of such a transfer
would discard the unresolved feedback term.

The next concrete scalar action is therefore to prove the absolute
continuity condition in Section 4 from the original source, actual
receiving curvature, and retained center/flight work, or to identify
which additional native estimate it needs. In dimensions above one,
SOP's ordering is unavailable, and a separate geometric argument
remains necessary. The unrestricted target is still open.
