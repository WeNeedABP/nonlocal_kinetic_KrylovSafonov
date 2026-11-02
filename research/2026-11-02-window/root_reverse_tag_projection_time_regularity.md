# Reverse projection of the actual source tag and its time-increment bound

Date: 2026-11-02. Author: /root.
Status: auxiliary theorem; independently reconstructed in the rank audit
65e7f626ec6ad1ed282017b7b94d3bcf5dbb77ea and the RCT proof.
The audited core version is eb034712ae07d5481443c6a227457cfae2921c55.
It uses EOS/SCF on the selected feedback law and the actual additive
Poisson source. It does not establish the nonlinear rank entropy chain.

## RTP1. Actual label, conditional mean and future filtration

Use the EOS replacement law with its true constant annular source
count N of rate lambda. For h>0 let

 T_h(t)=h^(-1) integral_(0,t] exp[-(t-s)/h]dN_s,
 a_h(t,z)=E[T_h(t) | Z_t=z].

The coefficient a_h has a jointly Borel version for dt Law(Z_t).
On a whole ordinary graph, its value along the actual path equals
the ordinary base conditional mean E[T_h(t)|X_t] at almost every
time. The source count is genuinely Poisson even though the future
physical path responds to its marks. Thus

 E T_h(t)^2 = lambda^2(1-exp(-t/h))^2
                         +lambda(1-exp(-2t/h))/(2h)
             <=lambda^2+lambda/(2h)=:M_h.

Fix b<=T. Let G_t^b contain the phase segment on [t,b] and the
actual source markings strictly after t through b. These sigma-fields
decrease as t increases. EOS stopped-future independence, and SCF's
independence of unrevealed future marking coins, give

          E[T_h(t) | G_t^b]=a_h(t,Z_t)                 (RTP1)

at ordinary deterministic times. Only an almost-everywhere-in-time
version will be used. This does not assign the ordinary mean to a
singular pressure or source Palm state.

## RTP2. A reverse conditional martingale representation

The pathwise affine label evolution is

 T_h(b)=exp[-(b-t)/h]T_h(t)
                  +h^(-1) integral_(t,b] exp[-(b-s)/h]dN_s.

The integral on the right is G_t^b-measurable. Set

                     M_t^b=E[T_h(b)|G_t^b].

In decreasing physical time, M^b is a square-integrable martingale.
Taking the conditional expectation in the preceding evolution gives

 a_h(t,Z_t)=exp[(b-t)/h] M_t^b
                  -h^(-1) integral_(t,b] exp[(s-t)/h]dN_s. (RTP2)

In particular it is a reverse martingale term plus explicit finite
variation, on every fixed time window. This statement concerns its
dt dP version. A right-continuous reverse version uses the usual
reverse-filtration completion and physical left limits at source
jumps. No equality of this version with an arbitrary Borel a_h at
singular random times is claimed.

For the estimates below no filtration regularization is needed:
the raw conditional expectations satisfy, for s<t,

 E|M_s^b-M_t^b|^2=E|M_s^b|^2-E|M_t^b|^2,
                       E|M_t^b|^2<=M_h.               (RTP3)

## RTP3. Local time-translation estimate without an exponential in T/h

Suppose b-a<=2h and 0<delta<=h. For s,s+delta in [a,b], subtract
RTP2 at the two times to obtain the EXACT formula

 a_h(s,Z_s)-a_h(s+delta,Z_(s+delta))
  =[exp(delta/h)-1]a_h(s+delta,Z_(s+delta))
   +exp[(b-s)/h](M_s^b-M_(s+delta)^b)
   -h^(-1) integral_(s,s+delta] exp[(r-s)/h]dN_r.   (RTP4)

The square of the sum is bounded by three times the sum of squares.
The first term integrated in s is bounded by
C(delta/h)^2 (b-a) M_h <=C delta M_h.
For the second, the decreasing function f(s)=E|M_s^b|^2 gives

 integral_a^(b-delta) E|M_s^b-M_(s+delta)^b|^2 ds
   =integral_a^(b-delta) [f(s)-f(s+delta)]ds
   <=delta[f(a)-f(b)]<=delta M_h.                 (RTP5)

The exponential factor is at most exp(2). For the third term, the
unconditional Poisson increment identity gives

 E(N_(s+delta)-N_s)^2=lambda delta+lambda^2 delta^2.

Since the exponential in the integral is at most exp(1), its integrated
contribution is at most
C(b-a)h^(-2)(lambda delta+lambda^2 delta^2)
<=C delta(lambda/h+lambda^2).
Consequently

 integral_a^(b-delta)
  E|a_h(s+delta,Z_(s+delta))-a_h(s,Z_s)|^2 ds
                  <=C delta(lambda/h+lambda^2).        (RTP6)

The constant C is numerical. There is no factor exp(T/h).
Cover [0,T] by windows of length at most 2h, starting at a grid of
spacing h. Each pair (s,s+delta), delta<=h, belongs to the window
starting immediately before s. Summing RTP6 therefore yields

 integral_0^(T-delta)
  E|a_h(s+delta,Z_(s+delta))-a_h(s,Z_s)|^2 ds
       <=C(1+T/h) delta(lambda/h+lambda^2).             (RTP7)

Exceptional deterministic times in the Borel conditional version do
not affect the integrals, also after translation by a fixed delta.
This is an L2 time-translation bound along actual trajectories. It
is not a spatial Sobolev bound for a_h(t,x) or a bound at fixed rank.

## RTP4. A quantitative root-freezing consequence after a state cap

Consider one of AGT's regular anchored root selections, with gap and
velocity cutoffs. Its slope-marked clock nu_omega(dt,dw) has time
marginal p_rho(t,Z_t)dt. Further restrict the ACTUAL roots to
p_rho<=K. ECI then makes this time marginal bounded by K dt pathwise.
The linearized root kernels have slopes in delta0<=|w|<=2M and
are bounded by one Gaussian approximate-identity envelope.

On an interior time window, RTP7 and Fubini give

 E integral nu_omega(dt,dw) integral K_(epsilon,w)(s-t)
       |a_h(s,Z_s)-a_h(t,Z_t)|^2 ds
          <=C_(delta0,M) K (1+T/h)(lambda/h+lambda^2) epsilon
             +an exponentially small endpoint/tail term,          (RTP8)

for epsilon sufficiently small compared with the fixed interior
buffer and with h. For |s-t|<=h use RTP7; integrate |s-t| against
the Gaussian envelope to get O(epsilon). For larger separations use
the L2 bound M_h and the Gaussian tail. Extend only inside the stated
time buffer, or retain the corresponding endpoint term.

This is a quantitative improvement for the ROOT-FREEZING part of
AGT's linearized selected tubes. Passing from those tubes to the
actual nonlinear tubes currently has only the earlier qualitative
L1 error, and ordinary spatial posterior recovery likewise has no
uniform rate. RTP8 does not silently make those other errors O(epsilon).

## RTP5. Exact limitation

The reverse projection is possible because EOS identifies future
conditional laws on the selected actual feedback law. It retains
the genuine source history and its deterministic affine evolution.
It supplies a time-translation modulus along actual ordinary paths,
and a quantitative freeze under a bounded regular clock density.

It does not identify the ordinary tag mean at off-graph source or
pressure points. It does not prove a continuous reverse source
compensator, a small-gap estimate for the signed secant, a bound for
the spatial receiving derivative, or control of singular pressure.
In particular RTP7 cannot simply be inserted as a bound for
partial_r log(1+a_h) in RID or BCR.

Dependencies: EOS, SCF with its actual marked-future extension,
ASP's affine source evolution and Poisson moments, ECI and AGT only
for RTP4. All source and phase objects belong to the same replacement
law and same physical filtration.
