# Stationary one-dimensional nonlocal kinetic Hölder estimate

Date: 22 November 2026. Author: `/root/proof_challenge`.

**Status:** independently reviewed alternative proof for an already
established restricted solution class. This is NOT a new theorem scope and
is NOT the unrestricted target theorem.
The additional premise is stationarity of the solution and one spatial
dimension. The coefficient row may depend measurably on BOTH position and
velocity, at every mark, with arbitrary fixed ellipticity contrast.

## 0. Reconciled prior results and contribution of this proof

The same stationary one-dimensional estimate was already proved in ST1--6,
`research/legacy-root/notes/undated/stationary_holder.md`, exact blob
`6284deb73f74ef832b40ac7e9d3773ce692776c7`, with independent audit
`research/legacy-root/notes/undated/stationary_holder_audit.md`, exact
`e296abd175f1835afc2514ec329a5ff978d87899`. Both were read completely
when this prior result was recovered during the current run.

The earlier planar extension already treats all velocity dimensions:
`research/2026-10-28-window/planar_stationary_holder_all_velocity_dimensions.md`,
exact `ca515cb48068f2035f7e33d02cae35c98bcd2384`, with matching audit
`label_rigidity_planar_stationary_audit.md`, exact
`1d95f524b204ffd8f0df0ad9ea10e59989e52dc0` in that same directory.
The earlier affine-phase theorem also already gives constants uniform in
(a,b) for `f(t,x,v)=F(a t+b dot x,v)` in every dimension:
`research/2026-10-28-window/label_rigidity_affine_phase_holder.md`, exact
`f742c497161cc621635c0ddb6ffbe7a2e159e534`, with matching audit
`counterexample_probe_affine_phase_holder_audit.md`, exact
`066c7901744b7f1accfe6b65f0a36b3583236266`. The planar and affine-phase
proofs were read completely; the proposed current-run profile extension
was therefore parked as already covered.

The proof below uses a different fixed-scale input: ordinary parabolic
regularity creates one open anchor patch, which an actual original-row
velocity tube reaches. The earlier ST/PSH proof instead uses a scalar
crossing/coarea argument to hit an arbitrary fixed positive-measure phase
set. Both retain all receiving tails and the fixed-test small-mark limit.
The present argument is useful as an alternative proof mechanism, not as
an extension of those earlier conclusions. Its complete mathematical
review is `../audits/contact_audit_stationary_one_dimensional_holder.md`
(exact `6b3cc4335f153ac23861af0cc9c426b4d9ec9689`), followed by the
exposition delta audit `../audits/contact_delta_audit_stationary_clarifications.md`
(exact `d1b43c93df92321de6766b156084e450cd10045d`). Those audits concern
the unchanged proof bytes preceding this provenance-only addition.

## 1. Statement and exact additional premise

Fix `0<sigma<2` and `0<lambda<=Lambda`. Let u be bounded on
`(-1,1)_x times R_v`, classical in `(-1,1)^2`, and satisfy

    v u_x(x,v)=L_k u(x,v)+h(x,v),                  (T1)
    L_k u=(1/2) int delta_w^2 u(x,v) k(x,v,w)
                                      |w|^(-1-sigma) dw,
    lambda<=k<=Lambda,     k(x,v,w)=k(x,v,-w).

Then there are positive beta and C depending only on sigma,lambda,Lambda
such that

    ||u||_(C^beta((-1/2,1/2)^2))
      <=C[||u||_(L^infty((-1,1) times R))+||h||_(L^infty((-1,1)^2))]. (T2)

The pointwise proof first assumes locally continuous classical derivatives
and a pointwise source bound on a slightly smaller source rectangle. Section 7
explains the cutoff/Pucci passage from the usual a.e. bounded-source convention
and merely bounded exterior velocity data. No source-receiver symmetry,
coefficient continuity, factorization or small contrast is assumed.

For the repository target, this is the d=1, time-independent-solution
subclass. A time-dependent original row causes no problem for that subclass:
the stationary function satisfies the same extremal inequalities obtained
from a time slice, and Section 7 realizes a row for those inequalities.

## 2. One external input, checked at its exact interface

Use Schwab--Silvestre, *Regularity for parabolic integro-differential equations
with very irregular kernels*, Analysis & PDE 9 (2016), 727--772, Theorem 7.1
(the no-drift Hölder estimate). Primary text:
<https://msp.org/apde/2016/9-3/apde-v9-n3-p08-s.pdf>, Section 7, and
<https://arxiv.org/html/1412.3790v1>, Theorem 7.1.

The input needed here is only this: bounded functions satisfying the two
parabolic stable extremal inequalities, with bounded source and zero drift,
have an interior Hölder modulus controlled by those bounds and the structural
parameters. Our pointwise two-sided stable bounds imply their annular upper
and positive-density lower hypotheses; evenness makes their odd-part condition
zero. Their `(2-sigma)` normalization is absorbed into lambda and Lambda at
the fixed sigma. No coefficient regularity is used.

On `1/2<v<3/2`, T1 is exactly the parabolic equation

    u_x=L_(k/v)u+h/v,                              (T3)

with x as time, zero velocity drift, and comparable even kernels. This
use of stationarity is decisive. For a genuinely time-dependent kinetic
solution, division by v leaves `(1/v) partial_t u`; T3 is then false.

The local-second-order motivation is Zhu, *Stationary kinetic Krylov--Safonov
estimates in space dimension one*, arXiv:2608.31158v1, Theorem 1.1 and Lemma
2.1. That paper is not invoked as a theorem about nonlocal operators; the
nonlocal argument below is supplied explicitly.

## 3. Uniform original-row velocity tubes

We first work with a finite interlacing realization. Extend the row by the
constant lower row outside the stopped source region before constructing the
interlacing process; the extension does not affect any pre-exit estimate.
Replace k below epsilon
by the constant lower row lambda and keep its original values for
`|w|>epsilon`. The generator becomes an additive stable baseline plus a finite
nonnegative state-dependent jump correction. Dominating that correction by
`(Lambda-lambda)|w|^(-1-sigma) 1_(|w|>epsilon)` gives a literal Poisson-proposal
construction for every Borel row, including arbitrary x-dependence. Set

    X_t=X_0-int_0^t V_s ds.

All assertions in this section are uniform in epsilon. Before exits, the
actual velocity increments satisfy, conditionally at every stopping time tau,

    P(sup_(0<=r<=a)|V_(tau+r)-V_tau|>b | F_tau)
                    <=C Lambda a b^(-sigma).      (T4)

Indeed marks larger than b/4 have total rate at most `C Lambda b^(-sigma)`.
The smaller compensated martingale has conditional second moment at most
`C Lambda a b^(2-sigma)`. Doob's inequality proves T4. Evenness makes the
finite-annulus compensating drift zero; the proof also covers sigma<=1.

Let gamma:[0,T]->R be Lipschitz with prescribed bounded T, Lipschitz constant
and range. For every eta>0 there is p>0, depending only on those data and
sigma,lambda,Lambda, such that, from `V_0=gamma(0)`,

    P(sup_(0<=t<=T)|V_t-gamma(t)|<eta)>=p.          (T5)

Here is an original-law proof retaining x-dependence. Divide the interval
into N equal blocks of length a, so small that the center moves less than
eta/8 in a block and T4 at tolerance eta/8 is less than 1/8. If the block
starts with velocity within eta/4 of its center, mark an ORIGINAL finite
channel whose receiving velocity is uniform in
`(gamma(block end)-eta/8,gamma(block end)+eta/8)` while the current velocity
is within eta/2 of the block-start center. A constant density
`lambda (2 eta)^(-1-sigma)` on that receiving interval is below the original
jump density. Its enabled rate Q is a positive constant comparable to
`lambda eta^(-sigma)`.

Before the first marked jump, the probability of a tolerance violation or
an earlier marked jump is at most `C Lambda a eta^(-sigma)+Qa`. Thus, after
decreasing a, the appropriate pre-jump event has probability at least 1/2
at every time in the first half-block. First-jump compensation and T4 after
the receiving jump give a block success probability at least `Qa/8`.
The trajectory stays within eta of gamma and finishes within eta/4 of the
new center. Iterate the conditional estimate: `p=(Qa/8)^N>0` suffices.

This argument never conditions the row on suppressing all marked jumps and
never changes the original intensity. Different positions after a reset do
not need a common continuation: only the uniform conditional bound T4 is
used. Since X is the actual time integral, T5 gives

    sup_t |X_t-[X_0-int_0^t gamma(s) ds]|<=T eta.   (T6)

This is an open-tube hitting estimate, not a full-phase density or total
variation overlap estimate. It is compatible with the singular-adjoint
examples already preserved in the repository.

## 4. A fixed-scale stationary oscillation reduction

Write `Q_r={|x|<r^(1+sigma), |v|<r}`. There are structural constants
`rho in (0,1/8)`, `epsilon_*>0`, and `delta in (0,1)` with the following
property. Suppose T1 holds in Q_4, `0<=u<=1` on
`{|x|<4^(1+sigma)} times R`, and `||h||_infinity<=epsilon_*`. Then

    osc_(Q_rho) u <=1-delta.                       (T7)

At the anchor `(-1,1)`, either u or 1-u is at least 1/2. Denote that
choice by f; its source has the same absolute bound. Apply the parabolic
input to T3 in a fixed rectangle around this anchor, with v in (1/2,3/2),
using the provisional source bound `||h||_infinity<=1`. The global velocity
bound is one. Therefore a structural radius r_*>0
exists such that

    f>=1/4  on E={|x+1|<r_*, |v-1|<r_*}.          (T8)

For every `(x,v) in Q_rho`, take T=2 and the explicit velocity center

    gamma(t)=v+(1-v)t/2 + [pi(x-v)/4] sin(pi t/2).

It satisfies `gamma(0)=v`, `gamma(2)=1`, and
`int_0^2 gamma(t)dt=x+1`, so its kinetic endpoint is exactly `(-1,1)`.
For rho<=1/8 its velocity and spatial path stay strictly inside
`{|x|<3, |v|<2}` with structural margins, and its Lipschitz constant is
bounded structurally. Choose the tube width eta small enough that T6
and T5 put the terminal phase in E while the whole path remains in Q_4.
The resulting probability p>0 is independent of u, its row, and epsilon.

Stop the finite-interlacing process at T or its first exit from a compact
rectangle strictly inside Q_4 that contains all successful tubes. True
receiving values are used on an exit jump. Nonnegativity of f at every
receiver and spatial boundary point gives, by Dynkin,

    f(x,v) >= p/4 -2||h||_infinity-o_epsilon(1).    (T9)

The approximation term is bounded by
`C epsilon^(2-sigma) sup|f_vv|` on the fixed pre-exit compact. At each
fixed classical f it vanishes when epsilon goes to zero. Thus choosing
`epsilon_*<=min(1,p/16)` proves `f>=p/8` in Q_rho and T7 with delta=p/8.
No rough-limit martingale law or uniform derivative bound is required.

## 5. Tail-stable form and explicit oscillation iteration

The same reduction applies if `0<=u<=1` is known only on Q_4, provided
the deviation of exterior receiving values from [0,1] has sufficiently
small stable tail on the smaller source rectangle used in Section 4.
Indeed clip u to [0,1] outside `|v|=4`. It is unchanged on all sources
used for T3 and T9, while its equation changes there by at most

    C Lambda sup_(|x|<4^(1+sigma))
      int_(|v'|>4) dist(u(x,v'),[0,1])
                                       (|v'|-2)^(-1-sigma) dv'. (T10)

The clipped function is classical at those sources; its nonsmoothness at
far receiving points is irrelevant. All receivers remain accounted for.

Set `eta_0=rho/4`. Choose a positive exponent b so small that

    b<sigma/2,
    eta_0^b>=1-delta,
    C Lambda int_4^infinity
       [(r/(4 eta_0))^b-1](r-2)^(-1-sigma) dr <=epsilon_*/4. (T11)

Such b exists: dominated convergence gives the last expression tending to
zero as b decreases to zero. The domination can use `r^(sigma/2)`.
The constants in T7 were fixed BEFORE this choice, so there is no circular
choice of a Hölder exponent.

For clarity first center at `(0,0)` and assume the source domain contains
Q_1. Put `R_j=eta_0^j`. Normalize the initial amplitude by a structural
multiple A of `||u||_infinity+||h||_infinity` so that the scaled source below
is at most epsilon_*/4. We construct nested intervals `[m_j,M_j]` with

    u(Q_(R_j)) subset [m_j,M_j],
    M_j-m_j=A R_j^b.                              (T12)

The initial interval has length A and contains the entire global velocity
range in the source x-strip. Suppose T12 holds through j. At stage j use

    u_j(x,v)=[u((R_j/4)^(1+sigma)x,(R_j/4)v)-m_j]/(A R_j^b).

Then `0<=u_j<=1` on Q_4. Its source is bounded by
`(R_j/4)^sigma ||h||/(A R_j^b)<=epsilon_*/4` since b<sigma.
For `|v'|=r>4`, choose the smallest earlier containing velocity scale.
The previously constructed nested intervals, or the initial global bound
when that scale exceeds one, give

    dist(u_j(x,v'),[0,1])
                         <=(r/(4 eta_0))^b-1.      (T13)

This holds for every `|x|<4^(1+sigma)`: the corresponding physical x
already lies in the smallest current x-interval and hence in all earlier
ones. For example, if the smallest containing earlier scale is R_l,
then `R_l/R_j<=r/(4 eta_0)` and the outer interval has normalized length
`(R_l/R_j)^b`. Nestedness gives both sides of T13. If no earlier scale
contains v', the original global range gives the same bound.

Equations T10--11 permit the clipped T7 argument and give
`osc_(Q_rho)u_j<=1-delta<=eta_0^b`. Hence u on Q_(R_(j+1)) fits an
interval of length `A R_(j+1)^b` contained in `[m_j,M_j]`. This supplies
the next interval and proves the induction. In particular

    osc_(Q_r)u<=C A r^b,     0<r<=1.               (T14)

The same estimate holds around `(x_0,0)` at every fixed interior spatial
center, with the structural initial scale reduced to stay in the domain.

## 6. From the zero-velocity line to the full interior

The parabolic input gives regularity directly on compact sets with
`|v|>=v_*>0`. To make the constants uniform as v approaches zero,
combine it with T14 as follows.

Let two nearby points have kinetic separation

    r=|v-w|+|x-y|^(1/(1+sigma)),

and let V=max(|v|,|w|). If `V<=C_0 r`, both lie in a zero-velocity
box of radius `C r`, and T14 bounds their difference by `C A r^b`.
If `V>C_0 r`, their velocities have the same sign and are comparable
to V. Scale x by `V^(1+sigma)` and v by V. On a fixed rectangle about
the normalized velocity +1 or -1, the equation, with x or -x as time,
has uniformly comparable even kernels and zero drift.

Subtract a local zero-velocity interval endpoint and divide by `A V^b`.
T14 bounds the resulting function on a fixed enlarged normalized velocity
ball; its exterior growth is at most `C(1+|v'|^b)`. Truncating it outside
that enlarged ball changes its source in the smaller parabolic rectangle
by at most a structural constant, because b<sigma. The original rescaled
source is bounded as well. Thus Theorem 7.1 applies with a structural
Hölder exponent theta and constant. Here theta may be taken as a Euclidean
Hölder exponent, reducing the parabolic exponent if necessary. Decrease b,
if necessary, to have
`b<=theta`; the earlier tail and contraction conditions remain true.

The normalized Euclidean coordinate differences are bounded by
`C r/V` (the normalized x difference is at most `(r/V)^(1+sigma)`).
Consequently

    |u(x,v)-u(y,w)|
      <=C A V^b (r/V)^theta <=C A r^b.             (T15)

At velocities bounded below by a fixed interior constant, use the same
argument without the small-V normalization. Spatial centers can be covered
by fixed interior rectangles; pairs farther apart are paid by the sup norm.
Finally `r^b<=C |(x,v)-(y,w)|^(b/(1+sigma))` for Euclidean separation
at most one. This proves T2 with beta=b/(1+sigma).

## 7. Classical/exterior/source conventions

For merely bounded exterior receiving values, first multiply u by a smooth
velocity cutoff that equals one on `|v|<=3/4` and vanishes before `|v|=7/8`.
On `|v|<=5/8`, the difference from the original collision term has absolute
value at most `C||u||_infinity`, because all changed receivers have a fixed
positive velocity distance from the source. The target rectangle remains
inside this region. The cutoff function has locally continuous derivatives
and compact receiving support. Its extremal collision terms are continuous
on each compact source region, by dominated convergence using its local
second derivatives and its bounded full receiving values.

Therefore an a.e. source bound implies the two extremal inequalities at
every source in the smaller region. If needed, realize these inequalities
with a Borel even row: the maximizing row takes Lambda where the second
difference is positive and lambda where it is negative, while the minimizing
row does the reverse. Their generator values bracket every admissible row
value. Interpolate between these two rows when the material derivative lies
between the two extremal values, and choose the nearest endpoint otherwise.
The resulting source has the displayed uniform bound. This is a newly
realized exact row for this restricted proof; no previous source-law resource
is transferred to it. Section 3 then applies to that row and Section 4 takes
the finite-classical cutoff limit before using any oscillation iteration.

For a stationary solution of the original time-dependent equation, Fubini
first gives the stationary extremal inequalities a.e. in (x,v). The preceding
continuity and selector argument applies. Thus the additional premise is
stationarity of the solution, not time independence or continuity of the
coefficient.

## 8. Exact relation to the unresolved target

The argument uses the full original PDE to obtain a structural OPEN patch
from a single high anchor value: that is T3 and the parabolic Hölder input.
Once such a patch is available, original finite jumps and transport can
reach it with uniformly positive probability, even for fully rough rows.
This is the favorable interface missing from a mere contact-source bound;
the periodic-stripe diagnostic fails T3's globally bounded parabolic source.

For time-dependent kinetic solutions, an anchor at nonzero v does not create
a uniformly parabolic equation in x: the unbounded derivative `u_t/v`
remains. The present proof supplies neither its control nor a full-phase
patch for the native majority fields. The unrestricted target therefore
remains open. A possible next use is to isolate a time-regular or stationary
blow-up limit with enough uniformity to retain T3, but that reduction is
not supplied here.
