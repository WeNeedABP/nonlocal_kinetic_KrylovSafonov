# Actual spatial terminal singularity at a focal time

Date: 2026-11-03. Author: `/root/communication2`.
Status: complete auxiliary candidate; independent audit requested.
Abbreviation: FTS. This extends RLO's kinetic embedding to its focal
terminal time. It disproves a generic spatial terminal-density premise
for the full class of actual martingale laws. It does not supply a
classical common profile, opposite anchors, or a positive-time spatial
occupation obstruction.

## FTS1. Exact assertion and supplied real-line construction

Fix `0<sigma<2` and `0<lambda<Lambda`. There are a deterministic positive
time T, one Borel increment-even kinetic row in the original fixed
interval `[lambda,Lambda]`, and two actual conservative kinetic
martingale laws with the following properties:

* They have the SAME compactly supported smooth probability density
  for their initial phase `(X_0,V_0)` on `R^2`.
* They have no continuous velocity martingale and zero drift under
  symmetric truncation. They obey `X'=V` on the whole closed interval
  `[0,T]`.
* Their actual spatial terminal values `X_T` are carried by two
  disjoint Lebesgue-null Borel subsets of the real line.

The time can be normalized to one by the usual kinetic scaling, without
changing lambda or Lambda. The same initial density does not mean the
two laws admit opposite initial values of one deterministic classical
profile; indeed it prevents that interpretation.

The input is RLO1--4 in
`comm_real_line_nonkinetic_occupation_obstruction.md`, frozen
`26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`, with independent audit
`6f1cf3bb35acf7cdc4b44db7360d76c249148915`. It supplies one periodic
Borel even row `khat(y,j)` in `[lambda,Lambda]`, two real cadlag
martingale laws Y, a common uniform initial law on `[0,P)`, `P=2pi`,
and disjoint periodic null Borel sets B_i such that

    integral_0^U 1_{B_i^c}(Y_u)du = 0 almost surely
    for every finite U, on branch i.                       (FTS1)

The row is `khat(Y_(u-),j)|j|^(-1-sigma)dj`. No Markov selection or
uniqueness is assumed. The supplied characteristics have zero
symmetric-truncation drift and no continuous covariance.

By Fubini there is a common full-Lebesgue-measure set of deterministic
u>0 on which `P_i(Y_u in B_i)=1` for both branches. Choose one Q in

    [1/(1+sigma), 2^(1+sigma)/(1+sigma)]

from that set, and put

    T=((1+sigma)Q)^(1/(1+sigma)) in [1,2].                 (FTS2)

Every deterministic time is a no-jump time almost surely for Y, since
its jump compensator is absolutely continuous in ordinary time. In
particular `Y_(Q-)=Y_Q` almost surely. Singularity at Q is selected
using FTS1; it is not inferred from right continuity of a null carrier.

## FTS2. Smooth the genuine initial source by an initial tilt

Choose a fixed smooth probability density `psi` compactly supported in
`(0,P)`. On either supplied law change measure by the bounded
time-zero factor

    P psi(Y_0).

It has expectation one under the common uniform initial law. Because
the factor is measurable at time zero, every localized martingale
identity remains a martingale identity under the tilted law. The actual
row and both pathwise characteristics are unchanged. The pathwise
occupation property FTS1 and the probability-one terminal property at
Q are preserved by absolute continuity. Now Y_0 has the same smooth
density psi in both laws.

Independently add a random initial velocity A with a fixed smooth
compactly supported probability density g. This initial enlargement
preserves the Y martingale identities. The common smooth initial phase
density below will be

    p_0(x,v)=psi(x+T v) g(v).                              (FTS3)

It is a genuine probability density: the map `(y,a)->(y-T a,a)`
has determinant one. It is compactly supported and smooth on `R^2`.

## FTS3. Transform on buffered intervals first

For `0<=t<T` define

    h(t)=T-t,
    q(t)=integral_0^t h(r)^sigma dr,
    V_t=A+integral_0^t h(r)^(-1)dY_(q(r)),
    X_t=Y_(q(t))-h(t)V_t.                                 (FTS4)

On each buffered interval `[0,T-epsilon]` the deterministic integrand
is bounded and the stochastic integral is ordinary semimartingale
integration. The product rule gives `dX_t=V_t dt` and the true initial
phase is `(Y_0-T A,A)`, with density FTS3.

A Y mark j becomes the physical velocity mark `w=j/h(t)`. Since
`q'(t)=h(t)^sigma`, its compensator is

    q'(t) khat(Y_(q(t)-),h(t)w)
               |h(t)w|^(-1-sigma) h(t)dw dt
      = khat(X_t+h(t)V_(t-),h(t)w)
               |w|^(-1-sigma)dw dt.                      (FTS5)

Consequently the common PHYSICAL Borel state row is

    k(t,x,v,w)=khat(x+h(t)v,h(t)w),  t<T.                  (FTS6)

It has exactly the original ellipticity constants and increment
evenness. Symmetric changes of truncation produce no extra drift:
on every finite annulus the relevant odd integral is zero. There is
no continuous velocity martingale. The row can oscillate arbitrarily
fast as t approaches T; its boundedness and measurability survive.

## FTS4. The physical velocity really has a finite terminal limit

It is not enough to write FTS4 at t=T with an unbounded integrand.
The following direct argument constructs the terminal integral.

On every buffered interval, the physical upper row in FTS5 gives the
conditional maximal estimate

    P(sup_(s<=r<=t)|V_r-V_s|>a | F_s)
        <= C (t-s) a^(-sigma),       0<=s<t<T.            (FTS7)

To prove it, exclude actual marks larger than a/2, whose expected
number is at most `C(t-s)a^(-sigma)`. The remaining compensated
velocity martingale has bracket at most
`C(t-s)a^(2-sigma)`. Doob's inequality gives the same bound after
division by a squared. Symmetry cancels the finite-annulus drift;
there is no first-moment assumption on large jumps. The argument is
conditional on the full actual incoming filtration.

Let `epsilon_n=T 2^(-n)` and choose `0<kappa<1/sigma`. Letting t
increase to T in FTS7 gives

    P(sup_(T-epsilon_n<=r<T)
           |V_r-V_(T-epsilon_n)|>epsilon_n^kappa)
         <= C epsilon_n^(1-kappa sigma).                 (FTS8)

The right side is summable. Borel--Cantelli therefore makes the
oscillation on the entire terminal interval tend to zero almost
surely. In particular V_t has a finite limit as t increases to T.
Define V_T to be that limit. The resulting velocity path is cadlag
on `[0,T]`, bounded there pathwise, and has no added jump at T.

The same estimate on terminal tails gives convergence in probability
uniformly over the tail interval. Thus the martingale problem extends
to T: for each velocity test with bounded value and bounded first two
derivatives, its compensated jump generator is bounded by a structural
multiple of that bounded C2 norm. For a compactly supported C2 phase
test the transport contribution is bounded as well, by
`sup |v partial_x phi|`; this term would not be bounded for an arbitrary
bounded C2 phase test. For these specified test classes the generator
integrals converge by dominated convergence and the bounded terminal
tests converge in L1. Localized velocity characteristics have the
same extension. Alternatively, the stochastic-integrability criterion
is transparent in the original clock:

    integral_0^Q h(t(u))^(-sigma)du
       =integral_0^T h(t)^(-sigma)q'(t)dt=T<infinity.

The argument using FTS7--8 supplies the required actual terminal
path directly and does not rely on an unstated endpoint integral.

## FTS5. At the focal time the actual spatial coordinate is singular

Since q(t) increases to Q, `Y_(q(t))` tends almost surely to
`Y_(Q-)=Y_Q`. The finite terminal velocity from FTS4 gives
`h(t)V_t -> 0`. Hence

    X_T := lim_(t increases to T) X_t = Y_Q.               (FTS9)

Because V is bounded on the compact path interval, the buffered
identity `X_t=X_0+integral_0^t V_rdr` passes to T as well. Thus X
is the genuine continuously transported physical position throughout
the closed interval; it has not been redefined by an unrelated
terminal projection. The terminal spatial laws are carried by B_i
by the choice of Q, proving the assertion.

Define k(T,x,v,w), and for t>T if desired, to be any fixed constant
in `[lambda,Lambda]`. After T one may append an independent stable
velocity process with this coefficient and continue X by transport.
The time-T coefficient has no effect on the martingale time integral.
This provides a common Borel full-time row and conservative laws,
rather than a process stopped before an unresolved terminal face.

For normalization to terminal time one set

    Vtilde_t=T^(-1/sigma)V_(Tt),
    Xtilde_t=T^(-(1+1/sigma))X_(Tt),      0<=t<=1.

The transformed row is
`k(Tt,T^(1+1/sigma)x,T^(1/sigma)v,T^(1/sigma)w)`, still in
`[lambda,Lambda]`. The common initial density remains smooth and
compactly supported, and the scaled terminal carriers remain disjoint
null sets. The choice T in [1,2] prevents any degeneration of the
initial density's elementary support and upper bounds in this step.

## FTS6. Exact scope for the current trace problem

Even from a common smooth compact full-phase initial density, the
actual spatial terminal law need not have a Lebesgue density for
arbitrary measurable increment-even stable-comparable kinetic rows
and arbitrary compatible martingale laws. A universal terminal
Lebesgue Lp estimate or total-variation smoothing assertion in this
scope is therefore false. The two laws also show that common initial
phase density and a common physical Borel row do not themselves force
overlap of the terminal spatial laws.

This does NOT prove singular ordinary-time occupation of X. It proves
singularity at one preassigned focal time after the row has been
designed with that time. An independent continuously distributed
inspection time, which the physical row is forbidden to read, avoids
this single time almost surely. Thus FTS does not invalidate FSW's
random-inspection construction or pay/disprove its missing spatial
copy trace.

Nor does FTS equip these two laws with one common continuous classical
near-binary profile, a sharp alpha modulus, and opposite initial
anchors. Their identical initial phase law expressly prevents opposite
initial values of any deterministic common profile. The exact target
remains unresolved. A successful trace can still depend essentially
on that common-profile package rather than on generic density.
