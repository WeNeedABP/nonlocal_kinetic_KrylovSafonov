# Positive-age focusing obstructs general reset-record translation bounds

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.
No target counterexample or near-extremal solution sequence is constructed.

This note uses the written geometric-shell invariant-bias result GSF1--3
in `geometric_shell_focus_integrability_20261025c.md`, frozen Git blob
`1e212dc58dc9425eef19c04ab04c1bd068d9f6f1`. That source was read in full.
Only its circle invariant probabilities and the explicit concentration
sets are needed; the kinetic lift below is rederived. The one-coordinate
steering construction was developed in discussion with
`/root/crossing_geometry`; its needed version is proved here in full.

## PAT1. Precisely retained geometric-shell input

Fix `0<sigma<2` and `0<lambda<Lambda`. There are constants `L>2`,
`b>0`, `c>0`, `kappa_0>0`, all structural, and finite-shell even circle
generators

    M_J phi(y)=PV integral [phi(y+z)-phi(y)] b_J(y,z)|z|^(-1-sigma) dz,
    lambda<=b_J<=Lambda,

with smooth invariant probabilities `nu_J`, such that, writing

    S_J(y)=-(1/J) sum_(i=1)^J cos(L^i y),
    D_J=(1/J) sum_(i=1)^J L^i,

one has

    nu_J{S_J>b/2}>=kappa_0,
    H{S_J>b/4}<=exp(-cJ),
    ||S_J'||_infinity<=D_J.                         (PAT1.1)

Here H is normalized Haar measure on the 2pi circle, and `D_J -> infinity`.
The nonconstant shells of every fixed b_J stay away from zero. These
are exactly GSF2.3--GSF3.3, with `b=b0`, `c=b0^2/32`, and `kappa_0=b0/4`.
The initial probabilities below may depend on J. Any theorem asserted
uniformly over deterministic starts would also hold for their mixtures,
so this is sufficient to disprove such a uniform theorem.

## PAT2. One unchanged coordinate focuses at a fixed positive age

Choose a small structural number `0<r_0<=1/1024`, put

    G=64 r_0,   a=r_0/(8pi),

and define, for `0<=t<G`, the global original kernel

    K_J(t,x,v,v+w)
       =b_J((x+(G-t)v)/a,(G-t)w/a)|w|^(-1-sigma).     (PAT2.1)

For `t>=G` use the constant baseline coefficient of b_J. These kernels
are measurable, increment-even, and have the same stable bounds
lambda,Lambda. Each fixed J has a positive lower radius below which its
coefficient is constant, uniformly in `0<=t<=G`. Thus additive constant
small jumps plus finitely many accepted larger proposals construct its
actual infinite-activity process. No original jumps are removed.

Start coordinate 1 with `V_1(0)=0`, and with `X_1(0)/a` modulo 2pi in
law nu_J, choosing the centered spatial period. In particular
`|X_1(0)|<=r_0/8`. With the forward convention `dX_1=V_1 dt`, put

    M_t=X_1(t)+(G-t)V_1(t).

Transport cancels in dM, and the generator of `M_t/a` on circle tests is
`((G-t)/a)^sigma M_J`. Its modulo law therefore remains nu_J under this
deterministic time change. At t=G, `M_G=X_1(G)` literally. Consequently

    P{S_J(X_1(G)/a)>b/2}>=kappa_0.                  (PAT2.2)

This identity remains true under every joint control below because only
coordinate 0 is reset; coordinate 1's original generator and driving
noises remain unchanged. Dependence of coordinate 0's control on
coordinate 1 does not alter coordinate 1's marginal law.
Evaluate PAT2.2 on the globally continued original coordinate 1, including
after a common record stop. All added kernels are disabled at that stop,
and failed records are discarded, but this auxiliary continuation is not
frozen there. Thus no invariant-law assertion is made for a process
stopped at coordinate 0's exit. On E_noise all paths stay within the
specified boxes, so the continuation leaves every successful comparison
unchanged; the proof subtracts its complement by the displayed union bound.

For later use, fix `e=1/1024`. Split the original jumps of each coordinate
at magnitude e/2, and let `M_i^small` denote its cumulative compensated
original small-jump martingale; added reset jumps are excluded. For any
bounded control of coordinate 0, evenness and the stable upper bound give

    P{an original jump >=e/2 before G+1/4 l}
       +P{max_i sup_(t<=G+l/4)|M_i^small(t)|>e}
           <= C_sigma Lambda (G+l/4) e^(-sigma).    (PAT2.3)

The bound is uniform in J, in the number and rates of the resets, and in
their predictable receiving centers. It is the sum of the large-jump
rate bound and Doob's L2 inequality, using quadratic variation at most
`C Lambda (G+l/4)e^(2-sigma)`. Choose r_0 so small that the right side
is at most `kappa_0/16` whenever `0<l<=r_0`. Let E_noise be the resulting
good event. On it, coordinate 1 stays in `|V_1|<=e`; between any reset
time and any later time, coordinate 0's accumulated original increment
has magnitude at most 2e.

## PAT3. One-coordinate finite steering to the same fixed age G

This is an explicit actual-law construction for each `0<l<=r_0`.
Start coordinate 0 independently from the same initial law as coordinate
1, with `V_0(0)=0`. Before controls the two original noises and starts are
independent. Set `Y=X_1-X_0` and choose n so that

    r_n=2^(-n)r_0<=l/4,   r_(n-1)>l/4.

First wait `64r_n`. Then run n consecutive stages, stage k having length
`32r_k`, `k=0,...,n-1`. The total elapsed time is exactly

    64r_n+32 sum_(k=0)^(n-1)r_k=64r_0=G.

During only the first r_k of stage k, add a reset to coordinate 0 at
constant rate `q_k=A_n/r_k`, disabled after its first tag, where

    A_n=log(16n/kappa_0).

At time t in this first subinterval, with stage end t_k^end, choose the
fresh velocity from the uniform density on the radius-e interval around

    c_k(t)=clip_[-1/8,1/8](Y_t/(t_k^end-t)).

This center is predictable (use pre-jump values). Each stage has finite
rate, and its receiving velocities lie in a fixed bounded interval.
The separate exponential clocks give probability at most
`n exp(-A_n)=kappa_0/16` that any stage lacks its tag, provided no domain
stop has occurred. In the estimates below a stop cannot occur on the
good event, so this upper bound applies to the relevant failure event.

Here is the deterministic contraction on E_noise when all stage tags
occur. Initially `|Y_0|<=r_0/4`; during the initial wait both velocities
have magnitude at most e, so its change is at most `128 e r_n`, giving
`|Y|<=r_0` at the first stage. Suppose `|Y|<=r_k` at stage k's start.
Every inherited first velocity has magnitude at most `1/8+3e`, so until
its new tag `|dY/dt|<=1/8+4e<1/4`. At the tag, therefore,

    |Y_tag|<=5r_k/4,
    |Y_tag/(t_k^end-t_tag)|<=5/124<1/8.

The clip is inactive. After the tag, the first velocity differs from
the chosen center by at most `e+2e=3e`, whereas `|V_1|<=e`. Therefore

    |Y_(t_k^end)|<=4e (t_k^end-t_tag)
                 <=128e r_k<r_k/2=r_(k+1).         (PAT3.1)

This proves all induction steps and `|Y_G|<=r_n<=l/4`. Throughout,
`|V_0|<=1/8+3e` and `|V_1|<=e`. The positions stay in a fixed small
interior interval by integrating these velocity bounds. One may stop at
`|x_i|=1/2` or `|v_i|=3/4`, retain stopping jumps, and discard failed
records; no such stop occurs on this good event when r_0 is small.

The receiving centers depend on both paths, but only coordinate 0 is
reset. Thus PAT2.2 is untouched. All original residual noise remains.

## PAT4. Final close-pair reset records retain terminal concentration

On `[G,G+l/4]` add one final reset to coordinate 0 with rate

    (kappa/l) 1_(|Y_t|<=l),
    kappa=4 log(16/kappa_0),

disabled after its first tag. Use one fixed bounded receiving density H
supported in `[-e,e]`, and let the success record be `(S,X_0(S),X_1(S),U)`.
This is the same physical time and same fresh U for both positions.
Retain only records before the common domain/time stop.

On E_noise and the successful preliminary-stage event, `|Y_G|<=l/4`
and `|dY/dt|<=1/8+4e<1/4` before the final tag. Hence `|Y_t|<l` throughout
the final window, and its accumulated hazard is kappa/4. The probability
of no final tag on this event is at most
`exp(-kappa/4)=kappa_0/16`. This can be seen pathwise from the independent
final exponential threshold; no independence from E_noise is asserted.

Let `mu_(i,J)` be the resulting successful marginal on `(S,X_i(S),U)`.
Choose the width

    l=l_J=min(r_0/8, a b/(16D_J)).

It tends to zero. On the focus event in PAT2.2 and all the preceding
good events, coordinate 1 moves by at most `e l_J/4` after time G, and
the two record positions differ by at most l_J. Hence

    |X_i(S)-X_1(G)|<=2l_J,
    S_J(X_i(S)/a)>b/4,   i=0,1.

The last conclusion follows from the Lipschitz bound D_J and the chosen
width. All those positions remain in `[-1/4,1/4]`. Set

    F_J={x in [-1/4,1/4]: S_J(x/a)>b/4}.

Covering this fixed interval by a structural number of periods and using
PAT1.1 gives `|F_J|<=C_a exp(-cJ)->0`. A union bound, without any false
conditioning independence, now gives

    mu_(i,J)(R_s x F_J x R_u)
       >=kappa_0-3kappa_0/16>=kappa_0/2.             (PAT4.1)

These are actual successful close-pair records, observed only after one
fixed positive age G, with the full stable original kernels, bounded
pre-stop/receiving velocities, and `|X_0-X_1|<=l_J` at the same S and U.

Their marginal spatial laws are not uniformly integrable. They also
have no uniform x-translation modulus in full `(s,x,u)` total variation.
Indeed for any unit-mass-or-less measure mu and any measurable spatial
set F, convolution with a smooth probability rho_e yields

    mu(R_s x F x R_u)
       <=||mu-rho_e*_x mu||_TV + ||rho||_infinity |F|/e.

The first term is bounded by the supremum of translation distances over
`|h|<=e`. Taking `e=sqrt(|F_J|)` in PAT4.1 shows that some shifts h_J
tending to zero have variation distance at least `kappa_0/3` for all
sufficiently large J. This is the arbitrary-small-set version of RXT1.

## PAT5. Reset-count, entropy and exact scope

For each J the entire construction has n+1 sequential one-tag stages,
where `n=O(log(1/l_J))`. On the bounded source/receiving range the original
K lower bound gives `j_k/K<=C q_k` and `j_final/K<=C/l_J`.
The exact one-tag entropy estimate SRE1, summed over the sequential
stages, consequently gives the finite bound

    H(Q_J|P_J)
       <=sum_(k=0)^(n-1) log(1+C A_n/r_k)+log(1+C/l_J)
       <=C (1+log(1/l_J))^2.                        (PAT5.1)

The second coordinate is unchanged under Q_J. The construction therefore
has exactly the structural features of the multiscale, one-coordinate
geometric steering route. A coefficient-uniform RTB translation estimate
for all such records is false, even after a positive-age gate. In
particular bounded source velocities, retained noise, a logarithmic
number of resets and finite entropy cost do not imply that estimate.

This does NOT refute RTB for the ORIGINAL single thin-strip observation
over a fixed-length interval after a fixed number of preliminary resets.
The number of controls above grows, and the final time window shrinks
with l. It also does NOT refute a comparison that uses the special
near-extremal solution values and their energy: no such solution or
label sequence is supplied. The full target remains unresolved.

There is an even simpler one-coordinate version: omit coordinate 0 and
all preliminary steering, retain the focusing coordinate 1, and add its
single final reset at rate kappa/l_J on `[G,G+l_J/4]`. Before that tag the
coordinate is original and has the same concentration proof. Its record
alone has PAT4.1 with only ONE reset. This excludes a general theorem
that every positive-age, one-tag record with finite logarithmic entropy
has a structural spatial translation modulus. It is not a close-pair
counterexample; the multiscale construction supplies that additional
feature.

## Next mathematical obligation

The same-clock/same-U positional coupling is real but insufficient for
a general TV translation theorem along the multiscale steering protocol.
To use that protocol toward the target one must exploit the actual
solution's near-extremal constraints in the signed comparison itself,
or choose a different observation scheme whose law avoids this focusing
example. In dimension one, the fixed-window, fixed-count crossing scheme
has not been excluded by the present construction.
