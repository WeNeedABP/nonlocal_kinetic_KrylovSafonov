# The actual natural law has a velocity-uniform small-scale maximal bound

Date: 2026-11-15 UTC. Author: `/root/independent_route`.
Abbreviation: **NMO**, version 1.
Status: proved auxiliary estimate; independent audit requested.
The authoritative target and the exact-fiber trace gate remain open.

NLA's prefix density gives an immediate compact-start comparison with
the original even law. At small displacement scales, one can instead
use its exact canonical drift and obtain constants independent of
the starting velocity. This avoids unnecessarily large constants
when a genuine product receiver lies in a far but fixed velocity
interval. Every physical tail remains in the law.

## 1. Exact same law

Fix one GSM classical stage and the complete natural law from NLA v2,
blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`, Section 4. Let
`g(v)=c <v>^(-d-sigma)` and let the original increment-even row q
have fixed positive structural bounds. Write

    Q(t,x,v,w)=q(t,x,v,w)g(v+w)/g(v),
    b_g(t,x,v)=int_(|w|<=1) w q(t,x,v,w)
                              [g(v+w)/g(v)-1] nu(dw),
    nu(dw)=|w|^(-d-sigma)dw.                         (NMO1)

The natural generator has compensated marks below one, full marks
above one, and the drift b_g. This is the actual NLA10 generator;
no new evenness is asserted for Q. The argument also applies to
the authorized original-even controlled rows with the same structural
bounds. Constants below use no derivative of q.

For `|w|<=1`, the Student ground gives, uniformly over ALL v,

    Q(t,x,v,w)<=C,
    |g(v+w)/g(v)-1|<=C|w|,
    int_(|w|>1) Q nu(dw)<=C.                       (NMO2)

The multiplier Q is thus uniformly bounded on small marks. The
last bound is exactly NLA12 with the
original row upper bound. In particular, for `0<r<=1`,

    int_(|w|>r) Q nu(dw)<=C r^(-sigma),
    int_(|w|<=r)|w|^2 Q nu(dw)<=C r^(2-sigma).       (NMO3)

## 2. The canonical drift after truncation

At a genuine bounded stopping time S, retain its complete actual
postjump history. For `0<r<=1`, split the exact velocity increment
into its compensated marks of size at most r, its full marks
larger than r, and the remaining drift. The latter is

    b_r=b_g-int_(r<|w|<=1) w Q nu(dw)
       =int_(|w|<=r) w q[g(v+w)/g(v)-1] nu(dw).      (NMO4)

The equality uses original increment evenness on the annulus
`r<|w|<=1`; that annulus integral of `w q` is zero. The final
small integral is absolutely convergent even when sigma>=1,
because its integrand is O(|w|^2). Consequently

                         |b_r|<=C r^(2-sigma)       (NMO5)

uniformly in t,x,v and the classical stage. Omitting b_g before
performing this cancellation would give the wrong estimate.

Let `M^r` be the compensated small-mark martingale starting at S,
and let N^r count the full marks larger than r after S. For any
u>0 in the fixed physical horizon, the conditional compensator and
bracket estimates are

    E[N^r_(S+u)-N^r_S | F_S]<=C u r^(-sigma),
    E[sup_(a<=u)|M^r_(S+a)|^2 | F_S]
                                      <=C u r^(2-sigma). (NMO6)

These are on the full natural continuation. The random intensities
may depend on every earlier state; neither a residual path nor the
sampled initial receiver is declared independent.

## 3. Maximal estimate

Choose a structural c_0>0 such that if `u<=c_0 r^sigma`, then

    sup_(a<=u)|int_S^(S+a)b_r dt|
                       <=C u r^(2-sigma)<=r/2.

On the event with no mark larger than r and
`sup|M^r|<=r/2`, the full increment stays within r. Markov's
inequality for N^r and the conditional L2 maximal bound give

    P{sup_(a<=u)|V_(S+a)-V_S|>r | F_S}
                               <=C u r^(-sigma).      (NMO7)

Increasing C makes the same statement trivial for
`u>c_0 r^sigma`. Thus NMO7 holds for every `0<r<=1` and every
admissible u, with the right side also capped by one. In particular
there are structural A and h_0>0 such that, for `0<u<=h_0`,

    P{sup_(a<=u)|V_(S+a)-V_S|<=A u^(1/sigma) | F_S}
                                                   >=1/2. (NMO8)

Here h_0 is chosen so `A h_0^(1/sigma)<=1`. Both A and h_0 are
independent of the starting velocity, the immutable bit, the chosen
source stopping time, and all individual coefficient derivatives.
Exact transport then gives on the same event

    |X_(S+u)-X_S-uV_S|<=A u^(1+1/sigma).             (NMO9)

This is an original-law statement for the already defined natural
transform, with its canonical drift and complete large-mark channel.

## 4. Application and limitation

In BSA, the receiving ball can be selected after the fixed set of
source velocities is specified. NMO8 keeps the residual-oscillation
constant structural even if that set is centered far from zero.
The fixed receiving and spatial validity compacts may still depend
on that source set; their required buffers precede the native index.
The stable smoothing ratio and the grounded curvature estimate in
BSA are unchanged. NMO therefore improves that interface's constants
without supplying any spatial modulus for the common Bellman field.

The restriction `r<=1` matters. A bound `C u r^(-sigma)` uniform
in ALL starting velocities at arbitrarily large r would contradict
the genuine constant-rate product reset: from `|V_S|` much larger
than r, that reset has a fixed positive rate of landing in a unit
ball, and hence of causing a jump larger than r. The natural
transform retains these real return jumps. Compact-start original
prefix comparisons remain appropriate for large-scale confinement.

Most importantly, NMO8 does not compare values of an arbitrary Borel
field at the two positions in NMO9. It supplies no uniform
integrability for a zero-age receiving trace and no bound on the
actual conditional-velocity bad-fiber tail in BFT. Those remain
separate native obligations.
