# Small acceleration and a smooth fresh receiver do not transfer a fixed spacetime decoder

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Identifier: **KTO27**, version 1.
Status: complete kinematic method diagnostic; independent audit requested.
This is NOT an admissible uniformly elliptic jump-row example and is NOT
a counterexample to the exact target or the CWG forward-graph gate.

The inherited SRS construction blocks fixed-terminal Borel transfer
under small residual jump activity. The question raised after CWG27 is
whether retaining a whole physical-time interval repairs that inference
from path closeness alone. The following elementary construction shows
that path closeness, small drift/bracket UPPER bounds, and a smooth fresh
velocity receiver still do not suffice. Any positive argument for the
truncated natural law must use more of its actual jump structure.

## 1. Precise diagnostic statement

On [0,1], start at X_0=0 and let V_0 have any absolutely continuous
probability density; a genuine one-dimensional eta receiver is allowed.
For each k>=1 put kappa_k=2^(-k). There are explicit continuous kinetic
paths and globally bounded Borel acceleration fields B_k(t,x,v) such that

    X'_t=V_t, V'_t=B_k(t,X_t,V_t),
    sup |B_k|<=C kappa_k,
    sup_(0<=t<=1)(|X_t-t V_0|+|V_t-V_0|)<=C kappa_k.  (KTO1)

The velocities have zero quadratic variation. Nevertheless one FIXED
Borel set E in (0,1] times R, independent of k, has two-dimensional
Lebesgue measure zero and carries every one of these complete
time-position occupations:

    P((t,X_t) in E for every t>0)=1.                 (KTO2)

The ballistic law Xbar_t=t V_0 has an absolutely continuous
time-position occupation on every positive-time strip. Thus one fixed
test 1_E separates the actual and ballistic occupations with full mass
on every strip [a,1], a>0, despite the uniform path convergence KTO1.

## 2. Continuous staircase approximations of identity

Let C be the usual continuous Cantor staircase on [0,1], with C(0)=0
and C(1)=1. It is locally constant off the ternary Cantor set, a
Lebesgue-null set, and takes only countably many values there. Extend
its staircase with unit-period increments:

    H_delta(v)=delta [j+C(v/delta-j)],
    j=floor(v/delta), delta>0.

At integer boundaries the pieces agree, so H_delta is continuous and
nondecreasing on R. Moreover

    |H_delta(v)-v|<=delta                           (KTO3)

for every v. Off a countable union of scaled translated Cantor sets,
H_delta is locally constant and belongs to a countable range A_delta.
The exceptional set is Lebesgue null.

Fix t_n=2^(-n), n>=1, and set

    delta_(k,n)=kappa_k t_n^4,
    h_(k,n)=H_(delta_(k,n)).

For each fixed k there is one full-Lebesgue-measure set F_k of initial
velocities on which ALL h_(k,n) take values in their respective
countable ranges. This follows by taking a countable intersection.
The absolutely continuous receiver gives P(V_0 in F_k)=1.

## 3. Smooth interpolation in physical time

Choose a fixed C-infinity increasing switch S:[0,1]->[0,1], flat to
every order at its endpoints, with S'>0 in (0,1). On
I_n=[t_(n+1),t_n], set

    s_n(t)=(t-t_(n+1))/(t_n-t_(n+1)),
    a_n(t)=S(s_n(t)),
    h_k(t,v)=[1-a_n(t)]h_(k,n+1)(v)+a_n(t)h_(k,n)(v).

For t>=t_1 use h_k(t,v)=h_(k,1)(v). Define

    X_t=t h_k(t,V_0),
    V_t=h_k(t,V_0)+t partial_t h_k(t,V_0), t>0,     (KTO4)

and keep X_0=0,V_0 as declared. At stage endpoints all time derivatives
of the switch vanish, so the formulas join smoothly. Since the interval
length is t_n/2 and KTO3 holds,

    |h_k-v|<=C kappa_k t_n^4,
    |partial_t h_k|<=C kappa_k t_n^3,
    |partial_t^2 h_k|<=C kappa_k t_n^2              (KTO5)

on I_n, uniformly in v. Hence V_t->V_0 as t decreases to zero and

    |V'_t|=|2 partial_t h_k+t partial_t^2 h_k|
                                                   <=C kappa_k t_n^3.

The derivative tends to zero at the initial endpoint. Thus X is C^2
in physical time, V is C^1, and KTO1 follows with a universal C.
No derivative in the initial velocity parameter is being asserted.

## 4. One globally bounded common Borel acceleration field

The preceding paths can be realized by a field of the CURRENT kinetic
state, not merely an initial-parameter forcing. Inside a stage, put

    d=h_(k,n)(V_0)-h_(k,n+1)(V_0).

Then partial_t h_k=a_n' d, and along the path

    V_t-X_t/t=t a_n' d,
    V'_t=(2 a_n'+t a_n'')d.

For t in the stage interior define

    B_k(t,x,v)=clip_[-C kappa_k,C kappa_k]
            { [2/t+a_n''(t)/a_n'(t)] [v-x/t] }.     (KTO6)

Choose the clipping constant at least as large as the uniform bound
from KTO5. Put B_k=0 at all stage endpoints, at t=0, and for t>=t_1.
The switch derivative is positive in each open stage, so the formula
is Borel and globally bounded. On every constructed path clipping is
inactive and the displayed algebra proves V'=B_k(t,X,V). At the
endpoints both sides vanish. This is a legitimate bounded Borel ODE
field with an explicit actual solution family; no uniqueness claim
for that ODE is needed.

## 5. A fixed null set for the whole time-position occupation

For V_0 in F_k and t in I_n, the pair

    (h_(k,n)(V_0),h_(k,n+1)(V_0))

belongs to a countable set. Thus the entire position graph in that stage
belongs to the countable union of smooth curves

    x=t{[1-a_n(t)]b+a_n(t)a},
    (a,b) in A_(delta_(k,n)) times A_(delta_(k,n+1)). (KTO7)

For t>=t_1 the analogous curves are x=t a with countably many a.
Each graph is Borel and has zero two-dimensional Lebesgue measure.
Take their countable union over n and k, adding the countably many
stage-endpoint vertical time slices if desired. The resulting ONE
Borel set E is null and gives KTO2 simultaneously for every k.

By contrast, on each t>0 the ballistic position has density
t^(-1)rho_V(x/t). Its time-position law therefore has density
t^(-1)rho_V(x/t) dt dx on every [a,1]. It assigns zero mass to E,
whereas each constructed occupation assigns it the full strip mass.
This proves the asserted failure of fixed-Borel occupation transfer.

## 6. Exact relevance and limitation

The diagnostic has a genuine smooth fresh velocity distribution and
the exact kinetic identity X'=V. Its drift and bracket satisfy arbitrarily
small upper bounds, and its paths converge uniformly to ballistic ones.
It even keeps the complete time variable in one fixed separating Borel
test. Therefore these properties alone do not justify a Lusin/weak-limit
passage of the fixed CWG decoder under a truncated-law approximation.

The example has a continuous velocity drift and no uniformly positive
jump row. It does not satisfy the full natural truncated generator, whose
canonical drift is tied to its increment-even original jump multiplier
and whose small marks retain a structural lower bound. Those additional
facts may prevent this mechanism. No statement here says otherwise.
The next positive test must explicitly use that coupling or a genuine
occupation estimate derived from the actual full row.

Relevant inherited check: SRS,
`research/2026-11-03-window/communication_small_residual_terminal_singularity.md`,
blob `aa54c044fbf495b6b355afd07b5bd6f9cdceae55`, was read completely
and materialized at its exact path/hash. It concerns actual stable rows
at ONE deterministic terminal time. The present kinematic construction
concerns the different, weaker collection of hypotheses often used to
try to infer time-occupation convergence. It does not upgrade SRS to an
actual stable-row occupation counterexample.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
