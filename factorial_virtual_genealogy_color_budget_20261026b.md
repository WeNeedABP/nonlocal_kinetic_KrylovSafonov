# Ordered original tags control many virtual generations

Date: 2026-10-26. Author: `/root/assignment_coupling`.
Status: auxiliary theorem, self-checked; independent audit requested.
No projected occupation overlap or target Hölder estimate is asserted.

This is a refinement of `all_mark_poisson_birth_color_budget_20261026b.md`
(PMB, frozen hash 38a35ca10bfb3119edeacaa32f37ef83885c79f5).
The parent suggested using ordered-tag factorial moments and required an
exact distinction between born and surviving populations. The mechanism
is related to existing finite-control likelihood and reset entropy
arguments; no claim of a fundamentally new change-of-measure principle
is made. Its useful feature is a direct quantitative bound for a growing
number of virtual generations, without iterating the one-generation
Orlicz loss and then discarding the factorial mass.

## FVG1. Fixed Markov and killing interface

Work first in an original finite or full-baseline SCI approximation
admitting the Markov/Dynkin and marked-channel construction already used
in PMB and LFD. The original kinetic generator, its compensation, and its
time dependence are unchanged. Let Z denote its state, augmented by any
inherited Markov flags needed by the stopping rule. The comparison region
and final clock T are fixed. A path is killed on its first exit, retaining
the actual endpoint color, or at T. Write this time as tau.

The original generator contains a finite physical reset channel q(R-I),
q>0, where R changes velocity to the probability density H and leaves
time and position fixed. It is implemented by a rate-q candidate Poisson
clock with independent H marks. Candidates after killing are ignored.
The residual generator includes exactly the drift/compensation required
to preserve the original generator; it need not itself be increment-even.
All estimates using increment-evenness below concern the FULL original
generator between inserted resets.

Choose a common birth deadline 0<T_b<=T. Count by N_r all original
channel marks no later than T_b and before or at tau. Include a mark
which causes exit. Its candidate count is Poisson with mean q min(r,T_b).
For the actual low or high color assume

    0<=F<=1,      dF=dM+b dr before tau,      |b|<=e,
    E F_0<=c,    delta=c+eT<=1,              E F_tau<=delta.   (FVG1.1)

All terminal values are actual original colors, including overshoots.
There is no conditioning on future survival. This note does not supply
a new construction of a process for an arbitrary rough coefficient:
the cited SCI/finite original-law interface is an explicit premise.

A virtual child is born at rate gamma R along a live parent's path,
only before T_b. Its future is a fresh original Markov path from the
post-reset state. Every generation inherits the SAME absolute clock,
comparison region, and killing rule. An exiting birth is counted with
its endpoint color, then has no descendants. Parents remain unchanged.

Let nu_0 be the initial probability law. Recursively define the expected
n-th BORN measure by

    nu_(n+1)(ds,dz')
      = gamma int nu_n(da,dz)
          P^kill_(a,z)(Z_(s-) in dxi, s<=tau) R_s(xi,dz') ds,
                                                        (FVG1.2)

where a<s<=T_b, and a child starting outside the live region has zero
occupation. Endpoints causing exit are retained in nu_(n+1). This is an
unconditional Duhamel recursion for a positive measure, not a selection
of paths by future behavior. Put

    m_n = nu_n(1),       c_n = int F(s,z') nu_n(ds,dz').

These are born mass and first birth-color cost. They are not the mass or
color of the n-th population surviving at T.

## FVG2. Exact ordered-tag representation

For every integer n>=1,

    m_n = (gamma/q)^n E binom(N_tau,n),                    (FVG2.1)

    c_n = (gamma/q)^n E sum_(counted tags s)
                         F_s binom(N_(s-),n-1).          (FVG2.2)

More generally, a bounded nonnegative test of the last birth state can
replace F. To prove this, expand (FVG1.2) n times. The resulting ordered
simplex integral has one original killed propagator between consecutive
R insertions. The iterated original marked compensator gives exactly
the same integral for the sum over n ordered original tags, with q^n
instead of gamma^n. The Markov property at each tag supplies the same
future killed propagator. This proves the formula first for bounded
simple tests, then for nonnegative tests by monotone approximation.

In particular, the parent of a virtual child is replaced only inside an
expectation by its Markov continuation from that birth. No selected
ancestor is required to survive a future observation. A common hereditary
killing rule is essential: restarting a different lifetime, dropping an
inherited flag, or restarting a new final clock would change the iterated
propagator and invalidate these formulas.

The product rule, with binom(k,n)=0 for k<n, gives

    c_n = (gamma/q)^n [ E(F_tau binom(N_tau,n))
                      - E int_0^tau binom(N_(r-),n)b_r dr ]. (FVG2.3)

Indeed at a counted tag the extra product increment is
F_post[binom(N_-+1,n)-binom(N_-,n)]
=F_post binom(N_-,n-1). At every other time the count is constant.
Initially binom(N_0,n)=0. Stop first at the k-th counted tag, apply the
bounded-predictable-integrand martingale identity, and then let k grow.
The endpoint, source, and birth-sum terms are dominated by an appropriate
fixed polynomial of the candidate Poisson count. Its moments are finite.
Thus the passage needs no unproved N^(2n) Gamma integrability estimate.

Write mu=qT_b and

    A_n = T - n T_b/(n+1),        T/(n+1)<=A_n<=T.

Poisson factorial moments imply

    m_n <= (gamma T_b)^n/n!,                              (FVG2.4)

    |E int_0^tau binom(N_(r-),n)b_r dr|
        <= e mu^n A_n/n! <= delta mu^n/n!.               (FVG2.5)

The exact time integral is
q^n/n! times [T_b^(n+1)/(n+1)+(T-T_b)T_b^n].
For T_b=T this recovers the additional factor 1/(n+1).

For a finite initial injection of total mass m<=1, append an absent dummy
path and replace delta by c+eTm. Formula (FVG2.5) then has e m in place
of e; (FVG2.1)--(FVG2.3) remain valid by linearity. The normalized
asymptotics below are stated for an initial probability population; an
arbitrarily small injected mass must also be retained in normalization.

## FVG3. A direct Poisson-tail bound and growing generations

For 0<delta<1 choose any integer j>=1 with

    P(P_mu>=j)<=delta,       P_mu distributed as Poisson(mu).

Set k=n+j-1. The pointwise split into N<=k and N>k, followed by Poisson
domination, gives

    E[F_tau binom(N_tau,n)]
       <= delta binom(n+j-1,n)
           + E[binom(P_mu,n) 1_(P_mu>n+j-1)]
       = delta binom(n+j-1,n) + (mu^n/n!)P(P_mu>=j).

The last equality follows directly by shifting the Poisson summation
index by n. Hence

    c_n <= (gamma/q)^n delta
              [ binom(n+j-1,n) + (mu^n/n!)(1+A_n/T) ].    (FVG3.1)

If the actual n-th born mass has the lower bound

    m_n >= p_n (gamma T_b)^n/n!,       p_n>0,              (FVG3.2)

then

    c_n/m_n <= (delta/p_n)[ (j)_n/mu^n + 2 ],            (FVG3.3)

where (j)_n=j(j+1)...(j+n-1). The normalized additional source budget is
eT<=delta for the initial probability normalization.

For fixed mu>0 let j be the smallest permitted integer. As delta tends
to zero, with L=log(1/delta), Stirling's formula or the two elementary
Poisson-tail bounds give

    j=(1+o(1))L/log L.

For any fixed 0<a<1 and n=floor(a L/log L),

    log[(j)_n/mu^n] = a L+o(L).

For example, bound (j)_n between j^n and (j+n)^n; both logarithms are
aL+o(L). Thus, provided p_n>=exp(-o(L)),

    (c_n+eT m_n)/m_n <= delta^(1-a+o(1)).                (FVG3.4)

For n=o(L/log L) the corresponding exponent is 1-o(1). The dependence
of the integer n on the actual original deficit is explicit; no modulus
of coefficient or solution regularity enters it. This is a quantitative
color bound only. The normalized n-th population itself changes with n,
and small color does not prove that its spatial occupation overlaps any
other population.

If delta=0, then c=e=0 and F_tau=0 almost surely. Equation (FVG2.3)
gives c_n=0 for every finite n. The positive-mu assumption excludes the
trivial absent-channel or zero-birth-window cases.

## FVG4. Born mass, terminal mass, and an insertion survival criterion

In a deterministic-time initial population, let P^[n] be the law obtained
by adding n independent H resets at the ordered values of n independent
uniform times in [0,T_b], to an otherwise original path. They are finite
insertions, with ordinary original dynamics between them. Use the same
comparison domain and killing convention. Let S_n be the last inserted
time. The Poisson Mecke formula, equivalently the iterated compensator
calculation of FVG2, yields

    m_n = ((gamma T_b)^n/n!) P^[n](all n insertions occur
                                      before killing).   (FVG4.1)

An insertion which itself causes exit is included in this event. Write
rho for geometric exit, so tau=rho wedge T. The expected n-th generation
mass still alive at the final clock is instead

    l_n(T) = ((gamma T_b)^n/n!) P^[n](rho>T),              (FVG4.2)

The born event is rho>=S_n, with an insertion at rho retained as a birth.
These distinct events must not be conflated. Equality of an independent
insertion time with a pre-existing continuous exit time is null; a reset
which creates exit is deliberately counted as an exiting birth.

For a fixed final receiving interval [T_b,T], its n-th live occupation
mass is

    O_n = ((gamma T_b)^n/n!) E^[n] int_(T_b)^T 1_(r<rho) dr.
                                                        (FVG4.3)

Suppose the initial velocities and supp H lie a fixed distance a>0
inside B_R, and all initial positions lie inside a fixed spatial box
with margin b>0. For the ORIGINAL increment-even upper-bounded stable
kernel, uniformly over coefficients and the finite SCI approximations,

    P_(r,z)(sup_(r<=s<=r+Delta) |V_s-V_r|>a)
                  <= C Delta a^(-sigma),                 (FVG4.4)

up to the corresponding velocity exit. One proves this by removing
jumps larger than a/2, whose rate is bounded by C a^(-sigma), and using
the compensated small-jump martingale and its second moment
C Delta a^(2-sigma). Evenness gives zero truncation drift. The local
version uses stopped jumps and retains overshoots. This is the same
elementary maximal estimate already used in NCL, not a density estimate.

Condition on the inserted times and marks. Apply (FVG4.4) separately on
the n+1 time segments between insertions, stopping on the first bad
segment. Every insertion returns V to the prescribed interior velocity
set. The segment lengths sum to T, so their conditional failure
probabilities sum to at most C T a^(-sigma), independently of n.
On the good event |V|<=R; if R T<b, spatial exit is impossible. Therefore

    P^[n](rho>T)>=p:=1-C T a^(-sigma),                    (FVG4.5)

uniformly for all n, and p>=1/2 for a sufficiently small structural T.
This gives (FVG3.2) with p_n=p. It also yields

    l_n(T)>=p (gamma T_b)^n/n!,
    O_n>=p(T-T_b)(gamma T_b)^n/n!   if T_b<T.             (FVG4.6)

The velocity margin may be decreased by a fixed factor when applying
the maximal estimate. No constant depends on the number or spacing of
the inserted resets. Time/space dependence of K is permitted throughout:
each segment follows its own actual original dynamics from its actual
start state. No single velocity path is reused under another launch law.

These geometric hypotheses are a sufficient interior-box criterion,
not an assertion for every boundary-injected moving tube or for an
additional arbitrary source stop. Such settings must prove their own
insertion-survival bound. Keeping T_b<T also avoids the loss of receiving
age which would occur if the n-th births were concentrated near T.

## FVG5. Cutoffs, limitations, and the next mathematical obligation

For a pure cutoff, qH is not an original channel across |u-v|<=epsilon.
The formulas above therefore apply directly to full-baseline SCI, or to
the consistently truncated/thinned virtual channel with its same gate.
They do NOT assert exact full-H genealogy identities for a pure cutoff.
Extending the latter requires retaining every missing-diagonal insertion
error, including its multiplicity as n grows. PMB's one-generation hole
bound alone is not silently reused as a uniform-in-n error bound here.

For each fixed finite genealogy the original-law interface and original
source norms must still be supplied by SCI/SRE. Source terms, terminal
overshoots, and hereditary flags are retained in all formulas. The
result proves a many-generation budget on this interface, not a global
rough-coefficient Markov construction.

The remaining analytic obligation is a positive lower bound for common
projected (r,x) occupation of low and high colored populations for
arbitrary measurable t,x-dependent kernels. FVG permits a number of
interior uniform-velocity renewals growing almost like L/log L while
keeping the normalized original colors small. Neither large renewal
counts nor weak concentration around a controlled spatial path supplies
the needed measure overlap. The existing fixed-clock focusing
counterexamples also do not decide overlap on the reserved receiving
time interval.
