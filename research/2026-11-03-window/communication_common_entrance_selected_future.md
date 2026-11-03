# Same-field communication survives arbitrary common futures after an additive entrance interval

Date: 3 November 2026. Author: `/root/communication`.
Status: complete auxiliary candidate; independent audit requested.
This is a positive communication lemma with an explicit extra entrance
premise. It is not a claim that an arbitrary target row has that premise.
It also audits the communication scope of SRS/STS: their common-field
focusing mechanism does not segregate two compactly initialized original
laws, even on normalized shrinking selected slabs.

## CEF1. Common continuation and the exact entrance premise

Write `sigma=2s`, with `d>=1` and `0<sigma<2`. Fix a physical horizon
`[0,T]`, an entrance duration `t0>0`, and a compact set
`K0 subset R_x^d x R_v^d` of allowed initial phases. Let the actual
kinetic family have `X'=V` and one common time-inhomogeneous Markov
continuation in physical phase. The row after time `t0` may be any
admissible even stable row depending measurably on `(t,x,v)`.

The extra entrance premise is that, for `0<=t<=t0`, the row is

    k0(t,w),
    lambda |w|^(-d-sigma) <= k0(t,w)
                                  <= Lambda |w|^(-d-sigma),
    k0(t,w)=k0(t,-w).                                  (CEF1)

Thus the entrance noise has independent increments and is independent
of the initial phase. Time dependence and nonradial increment dependence
are allowed. The common Markov family is an actual specified family;
this statement is not a uniqueness theorem for arbitrary measurable
rows and not a projection of an arbitrary history-dependent control.

Choose the SAME genuine deterministic finite source channel `j(w)dw`,
of rate `lambda_j`, with

    0<=j(w)<= (lambda/2)|w|^(-d-sigma),
    j(w)=j(-w),        integral j(w)dw=lambda_j<infinity. (CEF2)

Retain the original channel flags and actual marks. The source can be
BVT/SOT's finite uniform ball channel. Before a forced first event its
residual row is `k-j`, still with a fixed positive lower stable floor.

There is a number `p>0`, depending only on the displayed structural
data, `t0`, `T`, `K0` and the fixed channel, such that the following holds.
Take ANY two initial probability laws supported in `K0`, use this SAME
field and family for both, and take any GSL first-source tilted slab
`J=(s,t]` with `s>=t0`, using the same slab and exponential tilt for
both colors. Their actual selected path laws restricted to J have a
common subprobability measure of mass at least p. Consequently EVERY
common measurable output of those paths has common mass at least p.
In particular this applies to normalized time-position occupations,
with any common deterministic probability time weight on J. There is
no lower bound on the slab length in this assertion.

The continuation can produce singular terminal distributions. The
common component is transported by that actual continuation, and no
Lebesgue minorant is claimed after the entrance interval.

## CEF2. A full-phase entrance minorant with the entire additive row retained

First condition on no selected-channel event up to time `t0`. The
remaining entrance row is the additive row `k0(t,w)-j(w)`, with lower
bound `lambda/2` and upper bound `Lambda`. Its full kinetic noise is

    N = ( integral_0^t0 (t0-r)dZ_r, Z_t0 ).           (CEF3)

We record a direct elementary minorant for N on every fixed compact
set of output phases, uniform over the additive rows in these bounds.
The point is to retain all smaller and larger jumps, not to delete
an infinite-activity remainder.

Split off a fixed isotropic row `c|w|^(-d-sigma)`, with `c=lambda/4`.
The remaining row is nonnegative, additive and uniformly upper bounded.
The associated two kinetic noises are independent. For every
`0<q<min(1,sigma)`, the usual large/small-jump decomposition gives

    E ( |Z_t0|^q + |integral_0^t0(t0-r)dZ_r|^q ) <= C. (CEF4)

For completeness, marks larger than one form a finite Poisson sum
whose q-moment is bounded by `C integral_(|w|>1)|w|^q nu(dw)`.
For the smaller compensated marks, the L2 martingale estimate and
`q<=1<2` bound their q-moment; the deterministic weight is bounded
by `t0`. Evenness removes the annular drift. These estimates apply
also to a time-dependent additive residual. Hence its kinetic noise
belongs to one fixed compact box with probability at least one half.

It remains to give a compact-output minorant for the fixed isotropic
kinetic noise. This can be done without invoking a heat-kernel theorem.
Choose three separated jump-time intervals near `t0/4`, `t0/2` and
`3t0/4`. Split the isotropic Poisson measure into the finite annulus
`1<|w|<M` and its independent complement. The complement's kinetic
noise is in a fixed compact box with probability at least one half,
for all sufficiently large M: the small-mark part has a uniform L2
bound and the probability of any mark of size at least M is
`O(t0 M^(-sigma))`.

On the annulus require exactly one jump in each of the three selected
time intervals and no other annular jumps. Fix the third mark in a
small ball around `M e/5`, where e is any unit vector. For fixed
jump times `r1<r2<r3`, third mark w3, complementary-noise realization,
and desired compact output `(xi,eta)`, the first two marks are exactly

    w1=[xi-(t0-r2)eta+(r3-r2)w3]/(r2-r1),
    w2=eta-w3-w1.                                   (CEF5)

Here `(xi,eta)` already subtracts the complementary noise. The chosen
time intervals keep both time differences comparable to `t0`.
For M sufficiently large relative to the fixed output and complement
boxes, these first two marks and w3 lie strictly in `1<|w|<M`.
Their norms are comparable to M. More explicitly, use intervals of
radius `t0/100` around the three centers, so
`(r3-r2)/(r2-r1)` lies in `[23/27,27/23]`; w1 is near
this ratio times `M e/5`, and w2 is near `-(1+a)M e/5`, with
`a=(r3-r2)/(r2-r1)`. All three norms are then below M and above one.

The three event densities have a positive constant lower bound on
these regions. The no-other-annular-jump factor is
`exp[-t0 integral_(1<|w|<M)c|w|^(-d-sigma)dw]>0` and is retained.
The inverse endpoint Jacobian in `(w1,w2)` is `(r2-r1)^(-d)`.
Integration over the third mark, times and the favorable independent
complement therefore supplies a uniform positive density minorant
on the prescribed compact output box. This is an exact calculation
with the entire additive noise, since its complement is independent
of the selected marks and enters (CEF5) only as a translation.

Finally convolve with the bounded-probability residual event from
(CEF4). This proves that, for all starts in `K0`, the conditional
no-source entrance transition satisfies

    P_res(0,z;t0,dz') >= p nu0(dz'),    z in K0,       (CEF6)

where `nu0` is normalized Lebesgue measure on one fixed phase ball,
and p is positive and structural in the stated data. One may decrease
p below one. Integrating over either allowed initial probability law
preserves (CEF6). No regularity of the entrance row in time or marks
has been used.

## CEF3. The no-source history and the GSL tilt preserve the same component

This is the measure-sensitive step; path closeness is not used.
Let `P_i` denote the two original laws, conditional on their respective
initial tags. The deterministic-rate channel has the exact common
exponential first-event distribution. Conditional on its survival to
s, the physical phase evolves under the residual row `k-j` before s.
This retains the full unselected row, including the entrance noise in
CEF2. By the actual common Markov continuation, write its transition
from `t0` to s as `R_(t0,s)`. Then the two GSL left phase laws obey

    mu_i^s >= p nu0 R_(t0,s).                         (CEF7)

The measure on the right has mass p, independently of s and of the
slab length. There is no factor `exp(-lambda_j s)` left in (CEF7),
because these are the conditional no-source laws and the channel rate
is deterministic. Equivalently, one can keep the unnormalized
survival factors throughout and cancel their same normalization at
the end. A state-dependent selected rate would require a different
calculation and is not included.

GSL9 identifies precisely these left laws. Conditional on the left
phase and the alive/unborn flag, the future tilted experiment on J
is one SAME probability kernel `F_J`: the first source time has the
same deterministic tilted density, the pre-source evolution is the
actual residual row, its distinguished mark has its original law,
and its post-source future is the original full-row common family.
The likelihood of the first-source tilt is known at the actual source
and so introduces no further reweighting of that postfuture.

Consequently, for the path law on J,

    Q_i^J = mu_i^s F_J
              >= p (nu0 R_(t0,s)) F_J.              (CEF8)

This is a common subprobability measure on the actual path space, not
an auxiliary free extrapolation. Every genuine source mark and every
actual post-source path is included. If a common independent time is
then drawn from any deterministic probability measure on J, the same
minorant pushes to its time-phase or time-position output. In the
convention `TV=sup_A|mu(A)-nu(A)|`, all of these normalized outputs
therefore have TV at most `1-p`.

## CEF4. What happens under genuine color-dependent deaths

A fidelity death for color i can remove the common path component,
since its rule depends on i. This loss must be retained. If the two
actual killed path/output measures lose masses at most `epsilon_0`
and `epsilon_1`, respectively, then their common mass is at least

    max(0,p-epsilon_0-epsilon_1).                     (CEF9)

Indeed remove from the common path submeasure the union of the two
removed events. The remaining submeasure is dominated by both killed
laws. This proof includes immediate deaths and deaths at the true
source or its actual postvalue; it does not omit a boundary face.
The same argument includes genuine velocity or spatial exits, with
their actual removal probabilities.

For a common measurable original profile U, the common full-phase
component at any actual time also gives the direct fidelity bound

    E_0 |U-i| + E_1 |U-i| >= p,                      (CEF10)

where the i in each expectation is its own tag. On the common
component this is simply `|U|+|U-1|>=1`. Thus a family with both
original-profile errors tending to zero cannot have the entrance
premise uniformly. Formula (CEF10) uses the SAME evaluation of U
at the same physical phase; no receiving trace is substituted.

## CEF5. Application to the common SRS/STS focusing field

SRS leaves its field exactly additive up to the first active stage
`t_N`. Its construction chooses the stage tail with operational size
at most half the full operational horizon. Therefore

    t_N >= T[1-2^(-1/(1+sigma))] =: t0>0.             (CEF11)

This is a uniform positive physical entrance interval, independent of
the residual cutoff epsilon. The SRS field is smooth on each finite
stage, and its actual continuation through the endpoint is specified
by the explicit common-noise construction. It is one common Markov
family on the open finite stages and has the stated deterministic
terminal limit. Thus CEF applies to every pair of compactly supported
initial phase laws evolved under ONE of these same SRS fields.

For any common GSL slab with left edge after t0, their actual selected
path and normalized time-position laws retain common mass at least p,
uniformly in the slab length and in epsilon. This remains true when
those laws concentrate near the fixed SRS null carrier, or when STS's
fixed measurable spacetime set captures nearly all final-slab mass.
The singular carrier is common to both inputs. It does not destroy
the common component already present before the focusing stages.

TSG instead uses two different sign-controlled fields. Its opposite
Riesz supports do not contradict CEF: there is no single common
future kernel after the additive entrance. Keeping this distinction
is essential when using either diagnostic in the research problem.

## CEF6. Exact unresolved premise for the target

The unrestricted target permits arbitrary state dependence from the
initial instant. It supplies neither the additive entrance (CEF1)
nor a pre-existing full-phase common component (CEF6). CEF does not
manufacture that component from tube probability, weak closeness,
positive-age spatial Frostman control, or terminal singular support.
Those facts are strictly different measure statements.

The useful general reduction is precise: once a structural common
component has been produced at ANY actual phase time before source
selection, all subsequent same-field GSL conditioning and original
futures preserve it without a shrinking-slab penalty. The remaining
communication task is to produce that component, or a sufficient
original-profile-sensitive substitute, for the arbitrary original
entrance rows. No complete solution or admissible target counterexample
is claimed here.

## Source/version ledger

- GSL: `../2026-11-02-evening/trace_first_source_good_slab_fidelity.md`,
  blob `c31c759024c320ff67c7a42f009d2b4d97ddd1c7`; complete statement,
  tilted density and actual left/pre/post chronology read.
- SOT: `../2026-11-02-evening/entropy_source_segregation_original_occupation.md`,
  blob `71133b015320fa3ded205ee5e704c57c51dbc441`; original/selected
  occupation distinction and exact receiving overlap reduction read.
- SRS: `communication_small_residual_terminal_singularity.md`, blob
  `aa54c044fbf495b6b355afd07b5bd6f9cdceae55`; entrance timing and actual
  same-field continuation used in CEF5.
- STS: `communication_shrinking_slab_fixed_borel_obstruction.md`, blob
  `f6f6653f2020354beaf5f47b25826bc1ad040683`.
- TSG: `communication_two_control_shrinking_occupation_segregation.md`,
  blob `8d2b5ba1c91256979af3eaecb508d5d3cb00a095`.

The additive entrance minorant and selected-path preservation above are
proved directly here. An independent artifact audit is still pending.
