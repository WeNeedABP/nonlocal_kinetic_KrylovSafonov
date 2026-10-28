# Actual realization of a bounded classical Riccati Pucci profile

Date: 2026-10-28. Author: `/root/counterexample_probe`.
Status: written construction, author checked; root reconstruction requested.
This discharges the actual-realization premise in REX for the bounded C2
profile class stated below. No common Markov selection or Borel uniqueness
is inferred.

Source read in full: `sharp_profile_relaxed_martingale_realization_20261027a.md`,
blob `24bf43568433987c8b6f000bae1ca60d227d8b25`, especially MRP4's compact
control/martingale passage. The construction below spells out its specific
selector, mollifier, drift cutoff, and clock. One global operational-time
law replaces a potentially inconsistent gluing of separately stopped laws.

## RRM1. Statement

Fix a>0, 0<sigma<2 and 0<lambda<=Lambda. Put b(z)=a z^2 and
nu(dw)=|w|^(-1-sigma)dw. Suppose F is bounded and C2 on R and

       M^-F(z)<=-b(z)F'(z)<=M^+F(z)       for every z,          (RRM1.1)

with the physical centered extremals used in MKF. From every finite
initial point z0 there exists a maximal actual semimartingale Z up
to its lifetime zeta, with

       dZ_t=b(Z_t)dt+dM_t,

where M has zero symmetric-truncation drift, no continuous covariance,
and a predictable even jump density in [lambda, Lambda] times nu.
Along this law F(Z) is a bounded local martingale up to zeta. This is
exactly REX6.1. The predictable kernel may retain history.

The global operational-time construction below also ensures that the
stopped laws for different compact regions belong to this SAME law.

## RRM2. Explicit measurable exact multiplier

At each z, define the even extreme multipliers

       k^-(z,w)=lambda if delta_wF(z)>=0, and Lambda otherwise,
       k^+(z,w)=Lambda if delta_wF(z)>0, and lambda otherwise.

Both have value lambda at zero second difference; that choice has
no effect on the integrals. Their centered operators are M^-F and
M^+F. Write g(z)=-b(z)F'(z) and D(z)=M^+F(z)-M^-F(z)>=0. If
D(z)>0 put theta(z)=[g(z)-M^-F(z)]/D(z); otherwise put theta(z)=0.
The sandwich gives theta in [0,1], and D=0 forces g=M^-F=M^+F.
Thus

       k(z,w)=(1-theta(z))k^-(z,w)+theta(z)k^+(z,w)

is jointly Borel, even, in [lambda,Lambda], and satisfies exactly

       L_(k(z,.))F(z)=g(z).                                 (RRM2.1)

The operator integrals are finite and continuous in z on compact
sets: Taylor's theorem pays small increments, while boundedness and
dominated convergence pay the remaining stable-integrable tails.
Consequently the selector above is measurable even at D=0.

## RRM3. Base mollification keeps ellipticity and makes the residual small

Let eta_epsilon be a standard nonnegative compactly supported
approximate identity in the z variable, and set

       k_epsilon(z,w)=integral eta_epsilon(z-y) k(y,w)dy.

This is smooth in z, measurable and even in w, and retains the exact
interval [lambda,Lambda]. For each fixed R,

       sup_(|z|<=R) |b(z)F'(z)+L_(k_epsilon(z,.))F(z)| ->0.   (RRM3.1)

Indeed, subtract (RRM2.1) inside the convolution. The error is at most

       (Lambda/2) sup_(|z|<=R, |y-z|<=epsilon)
          integral |delta_wF(z)-delta_wF(y)| nu(dw)
         + sup_(|z|<=R, |y-z|<=epsilon)|g(y)-g(z)|.

Both terms vanish. The map z->delta_wF(z) is continuous in L1(nu):
on small increments use the compact-uniform continuity of F'',
multiplied by |w|^2; on increments bounded away from zero use
boundedness of F and dominated convergence. Compactness makes that
continuity uniform. This argument retains all receiving velocities;
it does not mollify F or discard its tails.

Truncating the mollified operator at |w|>delta adds at most
C_R delta^(2-sigma) to the residual on |z|<=R, uniformly in epsilon.

## RRM4. Finite-jump laws with a bounded operational drift

Choose epsilon_n,delta_n decreasing to zero. Let chi be a smooth
cutoff, one on [-1,1], zero outside [-2,2], and in [0,1]. Set

       b_n(z)=chi(z/n)b(z),       c(z)=1/(1+z^2).

Thus 0<=c b_n<=a, and b_n agrees with b on [-n,n]. Construct a
global operational-time process Y^n with drift c(Y^n)b_n(Y^n) and
jump density

       c(Y^n_(u-)) k_(epsilon_n)(Y^n_(u-),w)
                         1_(|w|>delta_n) nu(dw).

The construction is explicit: use proposals from a Poisson random
measure of finite rate Lambda integral_(|w|>delta_n)nu(dw), accept
a proposal w at state y with probability c(y)k_(epsilon_n)(y,w)/Lambda,
and follow the globally bounded smooth ODE y'=c(y)b_n(y) between
proposals. There are finitely many proposals on each finite time
interval. Hence this gives an actual global law, not merely an
operator formula. Evenness eliminates every finite-annulus drift
correction under the symmetric convention.

The drift is uniformly bounded by a and the jump upper bound by
Lambda nu. The same jump split as in REX2 gives compact containment
and Aldous bounds on every finite operational-time horizon, uniformly
in n. For example, for beta<min(1,sigma),

       E sup_(u<=T)|Y^n_u|^beta<=C_T(1+|z0|^beta).

The drift contribution is bounded deterministically by aT. Large
jumps have a finite beta moment, and compensated small jumps have
a uniformly bounded square-moment rate. These estimates also exclude
fixed-time jumps in a limit.

## RRM5. One global controlled limit and the exact F constraint

Let m(dw)=(1 wedge |w|^2)nu(dw), a finite measure, and let U be the
even multipliers in [lambda,Lambda] in L-infinity(m), equipped with
its compact metrizable weak-star topology. Retain

       eta_n(du,dk)=du delta_(k_(epsilon_n)(Y^n_(u-),.))(dk).

The cutoff 1_(|w|>delta_n) is NOT inserted into U; it is a separate
vanishing generator error. On every finite horizon the controls with
time marginal du form a compact space. Joint tightness with Y^n and
a diagonal subsequence over integer horizons give a single global
law (Y,eta), with eta(du,dk)=du q_u(dk).

For compact smooth test phi, the limiting controlled generator is

       G^k phi(y)=c(y)[b(y)phi'(y)+L_k phi(y)].               (RRM5.1)

It is bounded and jointly continuous in (y,k). The transport term
has compact support; the nonlocal term follows from L1(m)
continuity of delta_w phi(y)/(1 wedge |w|^2). The omitted small
jumps cost C delta_n^(2-sigma) uniformly. The difference between
b_n and b in the test drift is zero once n exceeds the support
radius of phi'.

The generator martingales pass to the joint limit exactly as in
MRP4: under a Skorokhod representation the state paths converge at
almost every time; on their compact range joint continuity is uniform
in k; control measures all have the atomless time marginal du.
Bounded continuous tests of the joint past, including restrictions
of eta, may be multiplied into the martingale identities. A
countable smooth core and a monotone-class argument give the
martingale problem in the joint natural filtration, not merely its
one-time weak equation.

The predictable barycenter bar k_u of q_u lies in U. As in MRP4,
left time averages of the past control measure give predictable
versions on a countable continuous core; finite partitions of m
give a jointly measurable representative in (u,omega,w). The
characteristics of Y are drift c(Y)b(Y), jump density c(Y)bar k_u nu,
and zero continuous covariance. Local coordinate/product tests and
tests away from the jump diagonal identify them; the uniform
small-jump square-moment bound C epsilon^(2-sigma) excludes an
additional Brownian part. Exact multiplier bounds and evenness are
preserved by the barycenter.

It remains to retain F, which need not have bounded derivatives at
infinity. Put H(y,k)=b(y)F'(y)+L_kF(y). For any nonnegative compact
cutoff rho_R, the function

       rho_R(y)c(y)|H(y,k)|

is bounded and jointly continuous. By (RRM3.1), its integral against
the approximate state/control law tends to zero. The same path/control
passage therefore gives

       integral_0^T integral_U rho_R(Y_u)c(Y_u)|H(Y_u,k)|
                                            q_u(dk)du=0

almost surely. Taking a countable sequence of cutoffs covering R,
and using c>0, yields H(Y_u,k)=0 for du q_u(dk)-almost every pair,
almost surely. Linearity in k gives

       b(Y_u)F'(Y_u)+L_(bar k_u)F(Y_u)=0       du-a.e.         (RRM5.2)

Local Itô formulas now make F(Y) a local martingale. One may first
replace F by compact smooth cutoffs agreeing on a fixed live compact,
then send the receiving cutoff to infinity; boundedness of F pays
the stable tail uniformly on that compact. Thus unbounded derivatives
outside it introduce no unproved integrability premise. Since F is
bounded, these localized martingales have the needed bounded
optional-stopping identities.

## RRM6. Recover physical time without gluing separate stopped laws

Define the continuous clock

       T(u)=integral_0^u c(Y_s)ds,       zeta=lim_(u->infinity)T(u).

For every finite u, the càdlàg path Y is bounded on [0,u], so c(Y)
has a positive lower bound there. Hence T is strictly increasing.
For t<zeta let U(t) be its inverse and put Z_t=Y_(U(t)). The
time-change rules for the displayed characteristics give

       dZ_t=b(Z_t)dt+dM_t,
       jump density of M = bar k_(U(t))(w)nu(dw)dt.

The same time change preserves (RRM5.2), so F(Z) is a bounded local
martingale before zeta. Predictability is retained under this
continuous adapted time change. The original physical lower and
upper ellipticity constants are restored exactly: the factor c in
the operational density cancels du/dt=1/c(Z_t).

On every bounded physical-time interval before zeta, the physical
noise has the deterministic stable upper bound. Its small compensated
jumps have bounded expected quadratic variation and converge at a
finite lifetime; its jumps larger than one have finite expected
count. Consequently M has a finite càdlàg limit and is bounded up
to every finite zeta. If Z also stayed bounded there, then

       U(t)=integral_0^t 1/c(Z_r)dr

would remain bounded, contradicting U(t)->infinity as t->zeta.
Thus a finite zeta is a genuine explosion. Since
Z_t-M_t=z0+integral_0^t aZ_r^2dr is nondecreasing, the explosion
is to +infinity. The noise can then be extended independently after
zeta as in REX. The REX theorem implies that zeta is almost surely
finite, with its uniform conditional lifetime bound.

Every local stopping time used in the argument is now a stopping
time of this one physical law. There is no assertion that independently
constructed compact-domain solutions agree, and no gluing based on
unproved Borel uniqueness. This completes the actual realization.

## RRM7. Resulting scope

Combining RRM with REX8 proves: if 0<sigma<1 and bounded C2 F
satisfies (RRM1.1), then F is constant, without monotonicity or any
endpoint-limit assumption. Thus the exact degree-zero stationary
profile F(v/x^(1/(1+sigma))) with bounded source is excluded in
dimension one throughout these orders, even with oscillatory tails.

For all 0<sigma<2, a finite limit only at +infinity suffices for the
same conclusion by REX6. For sigma>=1 without such a trace, the
current argument retains the outflow problem explicitly. None of
these one-dimensional profile statements resolves arbitrary kinetic
space/time dependence in the target problem.
