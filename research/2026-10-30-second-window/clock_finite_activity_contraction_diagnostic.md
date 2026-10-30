# Why the next contraction must use the small-jump lower bound

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete actual finite-activity diagnostic. This process FAILS
the target's stable lower bound and is NOT a counterexample to the
unrestricted Holder target.

The example shows that rational-score estimates, finite A-channel
bounds, and finite total clock-size budgets do not by themselves force
the strict discounted-entropy contraction missing in ZTD. Those
estimates remain true in a process with a genuine singular source.

## FAD1. An actual centered Gaussian jump process

In d=1 start at X_0=V_0=0. Let N be a Poisson process of rate lambda>0,
with independent standard Gaussian marks w_j. Define

    V_t=sum_(t_j<=t) w_j,
    X_t=integral_0^t V_s ds.

The jump row is even, centered, and has every moment. Its finite rate
is constant and its endpoint density is Gaussian. One may give every
event a fixed operational mark q=1 and attach the ordinary Gaussian
bridge, or split a bounded q band with a deterministic finite mark
intensity. The expected total operational clock length is finite.
Physical time between these finitely many jumps is retained explicitly;
no continuous inverse for a nonexistent infinite clock is assumed.

Use every event as the finite A channel. Put W_t=2^(-N_t) and whole
weight G_t=2-W_t, exactly as in DBP. Fix an interior physical time band
[a,b] contained in (0,T), and let the base carrier be

    E={(t,x):a<=t<=b, x=0}.

Accept a birth at an A event only if its incoming base is in E,
its incoming velocity is zero, and 1<|w_j|<2. Its weight is W_(t_j-)/2.
These are the same finite-channel/predictable-preweight/endpoint-
acceptance conventions used in DBP. Its normal component is uniformly
nonzero, and its outgoing velocity is bounded.

## FAD2. Positive singular source and exact recent escape

Before the first jump, X_t=V_t=0. The no-jump probability is
exp(-lambda t), so the old spacetime base measure has the positive
singular component

    1_(a<=t<=b) exp(-lambda t)dt delta_0(dx).

The first-jump contribution alone gives the accepted receiving source
strictly positive total mass

    (lambda/2) P(1<|w|<2) integral_a^b exp(-lambda t)dt>0.

It is supported over E. Thus this is an actual source of the process,
not a chosen external measure on a carrier.

After the first accepted birth, every subsequent velocity is nonzero
almost surely: each partial sum of finitely many independent Gaussian
marks has a continuous law, and there are only countably many such
sums. On every interjump interval the position is affine with nonzero
slope. Its set of zeros therefore has Lebesgue time measure zero;
the jump times themselves also have zero time measure.

Let Z_h be the actual exponentially discounted accepted-birth weight.
Every path contributing to Z_h(t) has already had an accepted birth.
Consequently the recent spacetime base measure satisfies the stronger
identity

    N_h(E)=0                 for every h>0.

The receiving source remains positive on E. Its original-source
Gaussian/rational observations satisfy the usual fixed-observation
source domination, since the accepted |w| is bounded.

## FAD2a. A quantitative actual entropy lower bound

Choose a fixed smaller terminal-time band [a',b'] inside (a,b), and
take h small enough that [t-2h,t-h] lies inside (a,b) whenever
t is in that smaller band. Let

    A_h={(t,x):a'<=t<=b', h<=x<=4h}.

Consider the event that the first jump occurs at r=t-lag with
lag in [h,2h], its mark belongs to (1,2), and there is no subsequent
jump before t. The first-jump and no-further-jump factors multiply
to lambda exp(-lambda t)dr. The accepted weight is 1/2 and
X_t=lag*w belongs to [h,4h]. Therefore

    n_h(t,{h<=x<=4h})
       >=(lambda/2)exp(-lambda t)P(1<w<2)
                                   integral_h^(2h) exp(-lag/h)dlag/h.

After integrating t in [a',b'], this gives N_h(A_h)>=c_0>0,
with c_0 independent of h.

For the old population, condition on all jump times before t. If
there has been at least one jump, then X_t is centered Gaussian with
variance sum_j(t-t_j)^2, which is at least (t-t_1)^2. Hence

    P(h<=X_t<=4h | jump times)
       <=C min(1,h/(t-t_1)).

The no-jump atom is outside this event. Integrating the first-jump
density, and using G_t<=2, yields uniformly on the smaller band

    mu_t({h<=x<=4h})
       <=C integral_0^t min(1,h/(t-r))dr
       <=C h[1+log(T/h)].

Thus mu(A_h)<=C h[1+log(T/h)] for the spacetime old measure.
Any fixed velocity observation preserves these base-event masses.
The log-sum inequality on A_h, together with the lower bound
`n log(n/m)>=-m/euler` on its complement, proves

    D_h >=c_0 log(1/[h(1+log(T/h))])-C.                 (FAD1)

Here D_h is the fixed-velocity, exact-base relative logarithmic
entropy on spacetime. This is a quantitative actual-law divergence,
not a frozen-prior construction. It uses only the event just
described; later returning paths do not reduce the lower bound.

## FAD2b. The logarithmic physical current is already infinite at fixed age

Fix h>0 and retain the fixed rational velocity observation. At exact
base observation the recent ratio r_h is zero on E, while the receiving
source S_R has positive mass L on E and satisfies S_R<=C_R m_R.
Let r_(h,e),S_(R,e) be the common spatial Gaussian observations.
Under the source measure lifted through that observation,
r_(h,e) converges to zero in probability as e decreases to zero.
This follows from the usual conditional-expectation approximation
under the old measure and transfers to the source by its domination.

For every M>0, the truncated logarithm
`max(log r_(h,e),-M)` is bounded above by max(log(1/h),-M), is
continuous at ratio zero after taking value -M there, and has source integral
converging to -M L. Therefore

    limsup_(e->0) integral S_(R,e) log r_(h,e)<=-M L.

Letting M increase proves that the untruncated source logarithm tends
to minus infinity at EACH fixed h. No interchange with the h limit
is used.

All other terms in the exact physical logarithmic balance are bounded
in both signs, uniformly in e at this fixed h. The entropy and
terminal entropy are capped by the finite old/recent masses. The
finite Gaussian jump channel satisfies |c_f|<=C_R f_R by rational
moderation, so its entire logarithmic collision contribution is
bounded using n|log r|. The whole receiving source also satisfies
S_all,R<=C_R m_R, because its Gaussian endpoint has finite polynomial
moderation moments; its r-weighted contribution is consequently
bounded. Source/death unit masses are finite.

The exact entropy balance therefore forces

    P_R^physical(h,e)->+infinity as e->0
                         for EVERY fixed h>0.           (FAD2)

In contrast RAC's fixed-terminal strip current has a bound uniform
in e at every fixed h and epsilon; its finite-channel proof applies
here directly, with no non-A intervals to fill. Thus the sufficient
uniform diagonal inequality RAC25 specifically FAILS in this actual
finite-activity class. This is a diagnostic of the missing lower-
activity input, not a counterexample under the target hypotheses.

## FAD3. The existing upper-activity estimates survive

A fixed rational velocity observation has the same bounded score,
bounded relative Hessian, and polynomial moderation as RAC. The finite
A state operator obeys the same two-sided current estimates: its
endpoint first moments and moderation moments are finite, the old
postweight is predictable, and the recent future-birth remainder has
the same deterministic rate cap. The Gaussian bridge also has the
same zero-remainder Stein identity. There are only finitely many
bridge intervals, so their total q budget is finite without any
infinite-activity limiting argument.

The physical discounted logarithmic balance and uniform-integrability
argument are valid for this finite-activity law. Since its receiving
source has positive mass on E while N_h(E)=0, its fixed-rational
relative entropy diverges and its physical signed current satisfies
the analogue of RDG16. Thus the strict current bound or strict
entropy absorption needed to contradict that scenario cannot be a
consequence of just these upper-activity/score/finite-channel facts.

There is no conflict with RAC's finite-strip estimate: ZTD shows that
direct zero-temperature diagonal conversion returns the full discounted
entropy with coefficient one. This example realizes the situation in
which that lack of strictness is necessary.

## FAD4. Exact scope of the diagnostic

The physical jump kernel here has finite total mass and a Gaussian
tail. It is not bounded below by c |w|^(-1-sigma) at small w for any
sigma>0; in particular it has no infinite stable small-jump activity.
It therefore lies outside the authoritative problem.

The conclusion is only methodological and precise: a future strict
contraction must use the target's small-mark lower intensity or an
equivalent quantitative consequence of uniform nonlocal ellipticity.
The currently paid rational-score and finite-clock-size budgets use
upper covariance/moment information and do not supply that missing
gain. Any next proof should identify where this finite-activity
example is excluded by an essential estimate.
