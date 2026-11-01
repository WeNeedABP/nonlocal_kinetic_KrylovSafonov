# Spatial Fourier decay from the cost of frequency resets

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: proved for the positive Fourier-packet majorant and therefore for
every actual characteristic dominated by that majorant. This is an
all-orders result for restricted packet classes, not for arbitrary
measurable stable-comparable rows.

The new subclasses allow arbitrary dense Fourier measures and unrestricted
velocity writes. Their additional hypotheses concern either spatial writes
or the covariant writes m+s n. No finite Fourier support, word truncation,
or smallness beyond q=epsilon/a0<1 is used.

## SRG1. Positive killed frequency process and exact scope

Let 0<sigma<2, p=1+sigma, and

    nu(dw)=|w|^(-d-sigma)dw,
    integral (1-cos(eta.w))nu(dw)=c_(d,sigma)|eta|^sigma.

At each physical time s and mark w let mu_(s,w)(dn,dm) be a nonnegative
Borel Fourier measure on the spatial and velocity writes (n,m), with
total mass at most epsilon<a0. These are the variation measures of the
original packet. Define the accepted rate measure

    J_(s,eta)(dn,dm)
       =integral (1-cos(eta.w)) mu_(s,w)(dn,dm)nu(dw),
    lambda(eta)=a0 c_(d,sigma)|eta|^sigma,
    d_(s,eta)=lambda(eta)-J_(s,eta)(all).

Then J(all)<=q lambda and d>=(1-q)lambda, where q=epsilon/a0.
The positive backward frequency process, started at terminal data
(t,xi,eta), runs toward physical time zero. Between events its spatial
frequency Xi is constant and d Eta/du=Xi in elapsed backward time u.
An accepted event adds (n,m); a death event terminates the path. The
total event rate is lambda(Eta).

The positive Duhamel solution with initial Fourier reward one is exactly

    F(t,xi,eta)=P_(t,xi,eta)(survive to physical time zero).       (SRG1)

For an arbitrary initial probability law, the absolute value of its
characteristic is at most F, by taking absolute values in every Fourier
word. This uses the established Fourier Duhamel representation. The
frequency construction and the bound themselves do not require an
additional existence assertion for a physical majorant law. Whenever
that actual law is supplied, F is its characteristic as in PPM.

Conditionally at any event history, the probability that the next event
before the horizon is accepted is at most

    integral exp(-integral_0^u lambda(Eta_v)dv) J_(t-u,Eta_u)(all)du
      <=q integral exp(-integral_0^u lambda(Eta_v)dv)lambda(Eta_u)du
      <=q.

Consequently, for the number N of accepted events before death or the
horizon,

    P(N>=n)<=q^n.                                            (SRG2)

This proves nonexplosion of the killed process. Every path with finitely
many writes has finite frequency states, and each of its free flights
has bounded rates on a finite time interval. Frequencies and writes can
nevertheless be arbitrarily large across different paths.

## SRG2. Long survival away from small spatial frequencies is expensive

Fix a backward horizon H<=t. Let tau_M be the first accepted event at
which |Xi|<M, including time zero if the starting state already lies
there. For any integer r>=0,

    P(survive H, tau_M>H, N_H<=r)
       <=exp[-a0 c_(d,sigma)(1-q) M^sigma H^p
                              /(2^sigma p (r+1)^sigma)].     (SRG3)

First, an affine flight of length h obeys

    integral_0^h |b+u a|^sigma du
                         >=|a|^sigma h^p/(2^sigma p).        (SRG4)

Project onto the direction of a and minimize the resulting scalar
integral over its intercept. Its minimum is attained at a zero at the
midpoint, giving the displayed constant. A path with n<=r accepted
events has n+1 flights of lengths h_i summing to H. On tau_M>H their
spatial frequencies have magnitude at least M. Thus

    integral_0^H lambda(Eta_u)du
       >=a0 c_(d,sigma) M^sigma/(2^sigma p) sum_i h_i^p
       >=a0 c_(d,sigma) M^sigma H^p/(2^sigma p (r+1)^sigma).

For the probability bound, remove killing and retain only the accepted
rates J. The likelihood of a finite accepted trajectory surviving death
is multiplied by exp(-integral d), at most exp(-(1-q)integral lambda).
The accepted-only trajectory measure has total mass at most one.

This last statement needs localization: an accepted-only process with
arbitrary amplifying writes need not be globally nonexplosive. Stop it
on leaving a bounded frequency region and after r+1 events. On that
localized process the usual finite-rate construction and killing
likelihood are valid. Every trajectory counted in SRG3 has finitely many
finite states, so it is retained for sufficiently large localization.
Monotone exhaustion, or the equivalent finite-word likelihood integral,
proves SRG3. No global nonexplosion of the process with killing removed
is assumed.

## SRG3. Optimization and the frequency-entry reduction

Put

    X=[a0 c_(d,sigma)/(2^sigma p)]^(1/p) H M^(sigma/p).

Split survival without entry according to N_H<=r and N_H>=r+1.
Using SRG2--3 and q^n<=exp(-(1-q)n), with n=r+1, gives

    P(survive H, tau_M>H)
       <=exp(-(1-q)X^p/n^sigma)+exp(-(1-q)n).

For X>=1 choose n=ceil(X)<=2X. For X<1 use the trivial probability
bound one. Therefore a uniform convenient estimate is

    P(survive H, tau_M>H)
       <=3 exp[-2^(-sigma)(1-q)X]
       <=3 exp[-c_*(1-q)a0^(1/p) H M^(sigma/p)],       (SRG5)

where c_*>0 depends only on d,sigma. In particular

    F(t,xi,eta)
      <=P(tau_M<=H before death)
          +3 exp[-c_*(1-q)a0^(1/p) H M^(sigma/p)].     (SRG6)

The terminal velocity frequency eta is arbitrary in this estimate.
All remaining work is a bound on the probability of actually resetting
the spatial frequency into the small ball. Entry cannot simply be
discarded for unrestricted packets; the previously audited SPS reset
examples show that it can have order-q probability.

## SRG4. Uniformly bounded spatial writes: full-series decay

Assume the same actual measures mu_(s,w) are supported on |n|<=N_0,
with no restriction at all on m. Start at R=|xi|>0 and use M=R/2.
To enter that ball, the accumulated displacement in Xi must have
magnitude at least R/2. Hence at least ceil(R/(2N_0)) accepted events
are needed, and

    |f_t(xi,eta)|<=F(t,xi,eta)
       <=q^(ceil(R/(2N_0)))
          +3 exp[-c_1(1-q)a0^(1/p) H R^(sigma/p)],    (SRG7)

for every H<=t. If N_0=0 the first term is zero. The harmless distinction
between a strict and non-strict entry threshold can only increase the
integer lower bound on the number of required events.

This is an all-orders estimate for arbitrary dense per-mark spatial
Fourier measures with bounded support. It is uniform over velocity
frequencies and velocity-write measures. For t>=a>0 take H=a; the
spatial marginal characteristic f_t(xi,0) then decays faster than every
power of |xi|. Fourier inversion gives a bounded smooth spatial density,
with bounds for each spatial derivative depending on a,N_0,a0,q,d,sigma.
This does not imply a joint phase-space density or any regularity in
velocity. In particular it is consistent with singular velocity laws.

## SRG5. Moment-controlled spatial writes

Suppose instead that for some gamma>0,

    M_gamma=sup_(s,w) integral |n|^gamma mu_(s,w)(dn,dm)<infinity.

The weighted accepted rate satisfies

    integral |n|^gamma J_(s,eta)(dn,dm)
                               <=(M_gamma/a0)lambda(eta).

Consequently, conditionally after any event history, the unconditioned
gamma moment of the next accepted spatial write, counted as zero if
death or the horizon comes first, is at most M_gamma/a0. It is important
not to divide this estimate by an accepted probability that might be
arbitrarily small.

Let Y_i be the magnitude of the i-th spatial write, set to zero if
there are fewer than i accepted events. SRG2 gives

    E Y_i^gamma <=(M_gamma/a0) q^(i-1).

For 0<gamma<=1 use subadditivity of the gamma power. For gamma>=1 use
Minkowski's inequality on finite partial sums, then monotone convergence.
The result is

    E(sum_i Y_i)^gamma <=(M_gamma/a0) C_(q,gamma),
    C_(q,gamma)=1/(1-q),                         0<gamma<=1,
    C_(q,gamma)=(1-q^(1/gamma))^(-gamma),         gamma>=1.  (SRG8)

Both formulas agree at gamma=1. Markov's inequality and the displacement
needed to enter |Xi|<R/2 now yield

    |f_t(xi,eta)|
       <=2^gamma C_(q,gamma)(M_gamma/a0) R^(-gamma)
          +3 exp[-c_1(1-q)a0^(1/p)H R^(sigma/p)].     (SRG9)

The moment assumptions need only hold on the physical time slab being
examined. Time dependence, mark dependence, arbitrary dense support,
and arbitrary velocity writes are allowed. For t bounded away from zero,
SRG9 implies spatial H^b regularity whenever gamma>b+d/2. A small positive
gamma by itself only supplies polynomial Fourier decay; no absolute
continuity is inferred from that weaker fact alone.

## SRG6. Conserved covariant frequency: unbounded spatial writes allowed

For a flight at physical time s define

    Zeta_s=Eta_s+s Xi_s.

It is constant between accepted events. A write (n,m) at physical s
changes it by

    l=m+s n.                                               (SRG10)

Suppose every mu_(s,w) is supported on l=0. Then Zeta is conserved,
with terminal value zeta=eta+t xi, although Xi and Eta themselves can
undergo arbitrarily large writes.

For any interval I of length h contained in [0,t], and every vector a,

    integral_I |zeta-s a|^sigma ds
       >=[1/(2^(2sigma)p)] (|zeta|/t)^sigma h^p.       (SRG11)

To prove this for zeta!=0, project onto e=zeta/|zeta|. If
|e.a|<=|zeta|/(2t), the projected magnitude is at least |zeta|/2 on
all of [0,t]; use h<=t. Otherwise apply affine coercivity SRG4 to that
projection, whose slope exceeds |zeta|/(2t). The case zeta=0 is trivial.

Sum SRG11 over the accepted flights and repeat the kill/count argument
on the full horizon t. It gives

    |f_t(xi,eta)|
       <=3 exp[-c_2(1-q)a0^(1/p)
                           t (|eta+t xi|/t)^(sigma/p)].       (SRG12)

In particular, on the spatial trace eta=0,

    |f_X(t,xi)|
       <=3 exp[-c_2(1-q)a0^(1/p)t |xi|^(sigma/p)].     (SRG13)

No bound or moment on n is needed. The physical packet class is

    k(s,x,v,w)=a(s,x-sv,w),

where the y-dependent perturbation of a0 has a Fourier representation
of per-mark variation at most epsilon. Its spatial frequencies may be
arbitrarily dense and unbounded. The function a can depend arbitrarily
on s and on w, subject to the packet and stable-comparability hypotheses.
This genuinely mark-dependent class is different from the mark-independent
transport-invariant energy class in `direct_packet_loop_resolvent.md`.
The proof here uses conservation of a frequency coordinate, not a physical
weighted energy identity. The variation measure preserves the support
condition l=0, so the argument applies also to signed original packets.

More generally, on a fixed terminal interval [0,t] suppose |m+s n|<=L_0
on each support. Starting with Z=|eta+t xi|>0, entry into |Zeta|<Z/2
requires at least ceil(Z/(2L_0)) accepted events. On its complement apply
SRG11 with each flight's own constant Zeta, whose magnitude is at least
Z/2. This proves

    |f_t(xi,eta)|
       <=q^(ceil(Z/(2L_0)))
          +3 exp[-c_3(1-q)a0^(1/p)t (Z/t)^(sigma/p)].  (SRG14)

For L_0=0 use SRG12. Likewise, if

    L_gamma(t)=sup_(0<=s<=t,w)
                 integral |m+s n|^gamma mu_(s,w)(dn,dm)<infinity,

the first term of SRG14 can be replaced by

    2^gamma C_(q,gamma)(L_gamma(t)/a0) Z^(-gamma).      (SRG15)

The same unconditional next-event moment argument proves this claim;
it does not require regularity of the time-dependent write law.

These results explain a concrete mechanism by which compatible full
word sums can close: either a large spatial reset requires many accepted
events, or a conserved covariant frequency prevents successive resets
from keeping the velocity phase small. Neither mechanism is available
for completely unrestricted spatial and covariant writes. No general
arbitrary-packet occupation estimate is asserted here.

## SRG7. A stronger general reduction: entry into an anisotropic phase box

There is a useful gate even without any restriction on the Fourier writes.
For M>0 let

    Q_M={(xi,eta):|xi|<=M^(1+sigma), |eta|<=M},

and let tau_Q be the first entry into this closed box before death.
Entry may occur during a free flight, not just at an accepted event.
For every horizon H<=t,

    P(survive H, tau_Q>H)
       <=3 exp[-c_(d,sigma)(1-q)min(a0,1) M^sigma H].  (SRG16)

To prove this, partition a path with n-1 accepted events into n free
flights. On a flight of length h_i outside Q_M, either its constant
spatial frequency has magnitude greater than M^(1+sigma), or it does
not. In the first case affine coercivity gives

    integral_flight |Eta|^sigma du
                     >=c_sigma M^(sigma(1+sigma)) h_i^(1+sigma).

In the second case no entry forces |Eta|>M throughout that flight, so
the same integral is at least M^sigma h_i. Set

    x_i=M^sigma h_i,       S=sum_i x_i=M^sigma H.

In either case its contribution is at least
c_sigma min(x_i,x_i^(1+sigma)). The following genuinely convex lower
surrogate avoids assuming that the minimum itself is convex:

    g(x)=x^(1+sigma)/(1+x)^sigma,
    g''(x)=sigma(1+sigma)x^(sigma-1)/(1+x)^(sigma+2)>0.

It satisfies g(x)<=min(x,x^(1+sigma)). Jensen therefore gives

    sum_i min(x_i,x_i^(1+sigma))
       >=n g(S/n)=S[S/(n+S)]^sigma
       >=2^(-sigma)S min(1,(S/n)^sigma).              (SRG17)

Use SRG17 for paths with at most n-1 accepted events and split off
the count tail P(N>=n)<=q^n. If S>=1 choose n=ceil(S)<=2S. The pathwise
integrated baseline rate is then at least c a0 S, while the count tail
is at most exp(-(1-q)S). Localized killing removal, exactly as in SRG2,
proves SRG16. For S<1 the probability bound one is absorbed by the
prefactor, after choosing c_(d,sigma)<=1. The factor min(a0,1) is a
convenient unoptimized bound; no assertion of optimal scaling in a0 is
needed here.

Consequently every packet majorant obeys the two-coordinate reset bound

    F(t,xi,eta)
       <=P(tau_Q<=H before death)
          +3 exp[-c_(d,sigma)(1-q)min(a0,1)M^sigma H]. (SRG18)

Unlike the spatial reset gate, this does not count a write that makes
Xi small while leaving Eta large as a successful reset. The hitting
probability in SRG18 remains an actual same-coefficient quantity. No
uniform bound on it for arbitrary packets is established here; the
lemma identifies the stronger entry estimate an integrated argument
would have to supply.
