# Stationary spatial equivalence, stationary tags, and time-erased occupations

Date: 2026-10-30. Author: `/root/scalar_defect`.
Status: complete auxiliary candidate; author reconstructed, independent audit
requested. The bounded-primitive invariance argument was proposed by `/root`.
The finite-channel reachability proof below works on the actual law and uses
no Markov uniqueness or change of law.

Dependency: SOA, `scalar_stationary_kinetic_ou_spatial_ac.md`, frozen blob
`d7392f7d01a3cdf5a0d9f9b6396c949cddb9a65f`. Its all-order spatial AC theorem
uses PSH and the explicitly retained actual-law hypotheses. This addendum
proves the reverse absolute continuity and then excludes stationary spatial
tags. SAE6 also proves equivalence for time-erased occupations of general
conservative actual laws. It does not stationarize the ancient sharp family
or identify a joint physical-time/space density.

## SAE1. Statement

In the actual one-dimensional kinetic OU setting

    dX=(V-kappa X)dt,
    dV=-beta Vdt+dM,
    beta,kappa>0,
    lambda<=k_t(w)<=Lambda,
    k_t(w)=k_t(-w),             0<sigma<2,

assume the one-time phase law is a stationary probability pi, as in SOA.
Then its spatial marginal is EQUIVALENT to Lebesgue measure:

    pi_X << dx,             dx << pi_X.                (SAE1.1)

Equivalently, its density is finite and strictly positive almost everywhere.
No uniform density norm or lower bound is claimed here.

Consequently there cannot be a retained nontrivial bit I for which the
one-time law of (I,X_t,V_t) is stationary and

    I=chi(t,X_t)       for dt times probability almost every point, (SAE1.2)

with a Borel decoder chi, even if chi depends on physical time. The two
conditional actual laws would each have spatial marginals equivalent to
Lebesgue measure and therefore could not be separated by that decoder.

## SAE2. Uniform actual-law access to an open spatial interval

The reachability statement does NOT require stationarity. Let an existing
actual law satisfy the displayed kinetic OU characteristics on a finite
interval. For each R<infinity and each nonempty bounded open spatial
interval O, there are h>0 and p>0, depending only on R,O and the structural
parameters, such that

    P(X_h in O | F_0)>=p       on {|X_0|,|V_0|<=R}.     (SAE2.1)

The same assertion holds after a bounded stopping time, relative to its
retained past. The row may depend predictably on all that past.

### Exact mild position formula and its conditional noise estimate

Put

    A(u)=integral_0^u e^(-kappa(u-r))e^(-beta r)dr.

For 0<=u<=1, A(u) is positive, at most u, and at least c u, with
c>0 depending only on beta,kappa. After any stopping time tau<h,

    X_h=e^(-kappa(h-tau))X_tau+A(h-tau)V_tau+R_(tau,h),
    R_(tau,h)=integral_tau^h A(h-s)dM_s.                (SAE2.2)

The transformed mark density has upper stable time

    Lambda integral_tau^h A(h-s)^sigma ds
                                   <=C Lambda h^(sigma+1).

The large-jump/small-martingale split therefore gives, conditionally on
F_tau and uniformly over all permitted predictable rows,

    P(|R_(tau,h)|>r | F_tau)
                       <=C Lambda h^(sigma+1)r^(-sigma). (SAE2.3)

The bound follows by splitting transformed jumps at r/2. The rate of
larger transformed jumps and the variance of the smaller compensated
ones are respectively bounded by C h^(sigma+1)r^(-sigma) and
C h^(sigma+1)r^(2-sigma). Evenness makes the compensating drift zero.
This proof is valid at every stable order and does not assume a first
moment of a large jump. The terminal h may be replaced by a duration
known at tau, using the same bounded integral of A^sigma.

The analogous maximal estimate for velocity on [0,h] is

    P(sup_(s<=h)|V_s-e^(-beta s)V_0|>1 | F_0)<=C h,   (SAE2.4)

for h<=1. Apply the same split to `integral_0^s e^(beta r)dM_r` and
then its martingale maximal inequality; multiplying by e^(-beta s)
does not enlarge its supremum. The corresponding position error is
at most h times this velocity-error supremum.

### A literal finite receiver steers the deterministic part

Choose y,r with `(y-r,y+r) subset O`. Take h<=1 sufficiently small
that the right side of SAE2.3, with threshold r/2, is at most 1/2,
and the right side of SAE2.4 is at most 1/4. Let K be the compact phase
box `|x|,|v|<=2R+2`. On the event in which the supremum in SAE2.4 is
at most one, the pre-birth path remains in K up to h/2: velocity is
at most R+1 and position is at most R+(R+1)h.

For 0<t<h/2 and (x,v) in K, define the desired mark

    w_*(t,x,v)=[y-e^(-kappa(h-t))x]/A(h-t)-v,
    d=r/(8h).

These centers and their intervals `[w_*-d,w_*+d]` lie in a fixed
bounded mark interval [-B,B], with B finite and depending on R,y,r,h.
Choose a positive q such that

    q/(2d)<=lambda B^(-1-sigma),       q h/2<=1/4.

The predictable finite receiving subkernel

    J_(t,x,v)(dw)=q 1_(0<t<h/2)1_K(x,v)
                       (2d)^(-1)1_(|w-w_*(t,x,v)|<d)dw (SAE2.5)

is bounded above by the ACTUAL jump compensator density, by its lower
stable bound. No exclusion near w=0 is needed: its own density is
bounded and finite, while the stable lower density only increases there.
The singleton zero mark has zero receiving mass.

Independently mark the actual jump random measure and thin it with the
ratio of SAE2.5 to its actual density. This only adds auxiliary labels;
it does not change (X,V) or its law. The selected count N has predictable
rate `q 1_(0<t<h/2)1_K(X_(t-),V_(t-))`. Let tau be its first point.

Stopped compensation and the bound `P(N_(t-)>0 | F_0)<=q t` give

    P(tau<=h/2 | F_0)
       =q E[integral_0^(h/2)
                  1_(N_(t-)=0)1_K(X_(t-),V_(t-))dt | F_0]
       >= q h/4                                         (SAE2.6)

on the initial box. Indeed the departure leaves K with probability
at most 1/4 by SAE2.4, and a previous selected point has probability
at most qh/2<=1/4. All indicators in compensation concern the pre-jump
state, so a large selected receiving overshoot is retained.

At that selected point, X has no jump and the received velocity is
`V_tau=V_(tau-)+w`. The deterministic part of SAE2.2 differs from y
by at most `A(h-tau)d<=r/8`, for EVERY mark accepted in SAE2.5.
Conditional on the full receiving state and past, SAE2.3 then gives

    P(X_h in O | F_tau)>=1/2           on {tau<=h/2}.

Combining with SAE2.6 proves SAE2.1 with p=qh/8. This proof used a
literal actual receiver and the actual future characteristics. It did
not replace the future by an independent free process or a chosen
restart law. Deterministic compensation estimates and their stopped
versions provide the same argument after a bounded stopping time.

## SAE3. A stationary null set gives a continuous pathwise invariant

Let E be a bounded Borel set with pi_X(E)=0. Define the bounded
one-Lipschitz nondecreasing primitive

    Phi(x)=integral_(-infinity)^x 1_E(y)dy.              (SAE3.1)

Stationarity and Fubini give, on every finite interval, almost surely

    integral_0^T 1_E(X_t)dt=0.                         (SAE3.2)

For each sample path X is absolutely continuous, indeed Lipschitz on
every bounded time interval because V is cadlag and locally bounded.
The composition Phi(X_t) is absolutely continuous and satisfies

    d/dt Phi(X_t)=1_E(X_t)(V_t-kappa X_t)     for a.e. t. (SAE3.3)

To justify the chosen representative of 1_E, Phi'=1_E holds outside a
Lebesgue-null subset of the line. The one-dimensional area formula for
the Lipschitz path X shows that X'=0 at almost every preimage time of
that exceptional subset. At such times the derivative of the Lipschitz
composition is also zero. Thus the exceptional differentiability points
of Phi cause no missing term in SAE3.3.

Equations SAE3.2--3 imply

    Phi(X_t)=Phi(X_0)        for every t>=0, almost surely. (SAE3.4)

This step is pathwise and uses no differentiability of the actual
coefficient or of the set E.

## SAE4. Reachability forces the primitive to be constant

If |E|>0, Phi is continuous and nonconstant. Choose a real c0 in the
essential range of Phi(X_0), a sufficiently small delta>0, and a compact
initial phase box so that the initial event

    B={|X_0|,|V_0|<=R, |Phi(X_0)-c0|<delta}

has positive probability. Since Phi is nonconstant, c0 and delta can
be chosen with an open bounded target interval O on which

    |Phi(x)-c0|>2delta.

Apply SAE2 conditionally on the full initial sigma-field. It yields
`P(B and X_h in O)>=p P(B)>0`, contradicting SAE3.4. Hence |E|=0.
For an unbounded pi_X-null set, apply this conclusion to its bounded
intersections. Therefore `dx << pi_X`.

The other direction, `pi_X << dx`, is SOA. This proves SAE1.1. In
particular pi_X has full topological support, also directly implied by
SAE2 and stationarity. Neither argument gives a quantitative density
lower bound on arbitrary measurable sets.

## SAE5. Exact stationary-tag consequence and the remaining research debt

Suppose 0<P(I=1)<1 and the one-time law of (I,X,V) is stationary, with
I retained in the filtration. Conditioning on either value of I preserves
the actual stable bounds and evenness. Each conditional law satisfies
SOA and SAE1, so its spatial marginal is equivalent to dx.

If SAE1.2 held, Fubini would provide almost every deterministic t for
which chi(t,x) is one on a full conditional color-one spatial set and
zero on a full conditional color-zero spatial set. Equivalence makes
both sets have full Lebesgue measure. This is impossible. Thus a
nontrivial stationary spatial occupation tag is excluded at every order.

The original ancient sharp family has not been reduced to this stationary
setting. Lamperti scaling and time averaging can preserve a retained bit
on path space while losing its readability from the averaged position.
Keeping an absolute-time or coefficient environment in the observation
retains readability, but its conditional spatial laws are not the stationary
laws used above. The exact additional obligation is a stationary reduction
preserving the spatial decoder, or a nonstationary version of the bounded-
primitive invariance argument for the time-dependent decoder.

## SAE6. General time-erased occupations are equivalent to Lebesgue measure

There is a stronger nonstationary consequence in the time-ERASED sense.
Let an existing conservative actual law satisfy the kinetic characteristics
of SAE2 on a deterministic interval I of positive finite length. Stationarity
is not assumed. Define

    nu_I(E)=E integral_I 1_E(X_t)dt.                     (SAE6.1)

Then

    dx << nu_I.                                        (SAE6.2)

The claim also holds for the unconfined original kinetic process
`dX=Vdt, dV=dM`: all of SAE2 remains valid with beta=kappa=0, since
then A(u)=u. More generally its proof permits beta,kappa>=0 on a fixed
finite interval. No stopping at a spatial boundary is included here;
the process is conservative throughout the interval in question.

To prove SAE6.2, take bounded E with nu_I(E)=0. Fubini and the same
pathwise chain/area formula imply that Phi_E(X_t) is constant throughout
I almost surely. Select an interior deterministic base time s, a compact
positive-probability phase event on which Phi_E(X_s) is close to one
value c0, and an open target interval where it differs from c0. If
|E|>0 such a target exists by continuity and nonconstancy of Phi_E.
The proof of SAE2 works for EVERY sufficiently small h, with a possibly
smaller positive q and p. Choose h so that s+h still lies in I and
apply it conditionally on F_s. It contradicts pathwise constancy.
Unbounded null sets are treated by bounded intersections.

For completeness, the reverse direction `nu_I << dx` follows directly
from the checked PTC terminal theorem, with no stationarity or moments.
For the OU law the terminal impulse response in QSP3 gives a non-atomic
law for `Y_t=V_t-kappa X_t` at every deterministic positive age from
the interval's left endpoint: apply PTC on the last window of length
at most tau0, where its multiplier g is bounded away from zero. For
the original kinetic law this is simply PTC for V_t. Thus

    E integral_I 1_(V_t-kappa X_t=0)dt=0.               (SAE6.3)

For a Lebesgue-null spatial set N, the one-dimensional area formula
for each locally Lipschitz path X gives

    integral_I 1_N(X_t)|V_t-kappa X_t|dt=0.

Splitting into `|V-kappa X|>1/n` and the zero set in SAE6.3 proves
nu_I(N)=0. Hence the full time-erased equivalence is

    nu_I is equivalent to dx.                          (SAE6.4)

The PTC input here is `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`; its OU application is
proved in `cutoff_stationary_ou_spatial_krylov.md`, blob
`016d604d7cc1aef8288c425f35e3f171df9f37d9`, QSP3. Only its last-window
actual-law argument is used, not the stationary current identity.

This result does not say that the physical-time-retaining measure
`E delta_(t,X_t)dt` is absolutely continuous with respect to dt dx.
Time-dependent null carriers and decoders can disappear under projection
onto x. In particular, equivalence of each color's time-erased occupation
does not exclude a bit readable from (t,X_t). The stationary consequence
in SAE5 is stronger precisely because the conditional spatial marginals
are the same at almost every physical time.
