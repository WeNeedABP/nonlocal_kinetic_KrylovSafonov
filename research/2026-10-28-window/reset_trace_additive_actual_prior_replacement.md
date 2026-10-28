# Vanishing additive replacement from the actual terminal color error

Date: 2026-10-28. Author: `/root/reset_trace`. Status: proved scoped
corollary; independent audit requested. This removes the Haar-initial-law
restriction from AMV on every fixed positive horizon, and allows
deterministic measurable time dependence of the additive coefficient.
It does not cover phase-dependent generators or spatial terminal fields.

Input AMV: `counterexample_probe_additive_martingale_vanishing.md`,
`cacb2ac317b1981e7b9dbd3e80bd7b3be3ea2dd4`, independently audited in
`reset_trace_additive_vanishing_audit.md`,
`11607b507c5d8a62fb9982f5a08e1980d07a85ec`.

## AAP1. Actual law, terminal budget, and conclusion

Fix d>=1, 0<sigma<2, T>0, positive stable bounds, and either a fixed
retained radius 0<R0<infinity or R0=infinity. Let the ACTUAL velocity
be the additive independent-increment process with deterministic Borel
even jump measure

    1_(|w|<=R0) k(t,w)|w|^(-d-sigma)dw dt,
    lambda<=k(t,w)<=Lambda.                           (AAP1.1)

Initial velocity has ANY probability law on R^d, independently of future
increments. No density or moment assumption is needed. Set X'=V if a
kinetic realization is desired. The terminal field below depends only
on velocity and is periodic on one fixed torus.

Write P_(t,T) for the additive transition convolution and let g be smooth
periodic. Then U(t,v)=P_(t,T)g(v) satisfies
U(t,V_t)=E[g(V_T)|F_t], a true bounded martingale. For a constant i put

    e=E|g(V_T)-i|,         K=[g]_(C^alpha(T^d)),
    0<alpha<=alpha_0<1.

Let c_t be any predictable scalar with |c_t|<=c_+. Let L_(1,R0) be
the isotropic generator with the same retained radius, and L_(k(t),R0)
the actual instantaneous generator. For every fixed 1<p<2,

    E int_0^T |(c_t L_(1,R0)-L_(k(t),R0))U(t,V_t)|dt
       <=C_(T,R0,p) [e+alpha^(-1/2)e^(1/p)K^(1-1/p)]. (AAP1.2)

Constants depend only on the displayed structural parameters, the fixed
torus and alpha_0, and are independent of the initial probability,
coefficient's time/radial regularity, adaptive scalar, and g. A constant
g has zero replacement. In particular e=O(alpha), K=O(1), and p=4/3
give O(alpha^(1/4)) on this fixed positive horizon. The color quantity
is the ACTUAL terminal expectation, not an assumed Haar norm.

## AAP2. A uniform terminal lower bound with no initial density

Choose b>0 with b<min(1,R0) when R0 is finite, and b<1 otherwise.
A fixed finite uniform-ball density

    J0(w)=j0 1_(|w|<b),
    0<j0<=lambda b^(-d-sigma)/2,

is dominated by every actual jump density. Split off this deterministic
compound-Poisson channel. Its normalized jump density h is uniform on
B_b, and its rate is q0=int J0. A sufficiently high convolution power
h^(*N), with N>=2 and Nb exceeding the diameter of a fundamental cube,
is continuous and strictly positive on that closed cube. Indeed the
convolution is positive at every point of the interior ball B_(Nb),
by integrating over open sets of increments whose sum is the point;
continuity follows already from the convolution of two bounded compact
densities. Compactness then gives a strictly positive minimum there.

The event of exactly N selected channel jumps by time T has probability
exp(-q0 T)(q0 T)^N/N!>0. Its torus transition density therefore has a
positive uniform lower bound c_T. Convolution with the independent
remaining increment law and with ANY initial torus probability preserves
that lower bound. Thus the actual terminal marginal satisfies

    Law(V_T mod torus) >= c_T Haar,
    m:=||g-i||_(L1(Haar)) <= c_T^(-1)e.               (AAP2.1)

This argument also covers bounded jumps and deterministic time dependence.
It uses only the common lower channel, not an unproved density property
of the remainder.

## AAP3. Uniform positive-time upper density and early-time smoothing

For a transition of duration s, split off the lower truncated isotropic
channel. If R0=infinity its semigroup is the ordinary lambda-stable
convolution q_s. If R0 is finite, write that lower-channel semigroup as

    q_s * H_s,

where H_s is the convolution inverse of the missing finite-tail compound-
Poisson law. Its signed total variation is at most exp(2q_tail s), with
q_tail=lambda int_(|w|>R0)nu(dw). This follows by the absolutely convergent
signed convolution exponential. The remaining actual increment law is
a probability convolution R_(t,t+s), even when k depends measurably on
time. Hence every actual transition has the representation

    P_(t,t+s)=q_s * H_s * R_(t,t+s),                   (AAP3.1)

with H_s=delta_0 in the full-stable case. The actual transition itself
is positive; the signed representation is only used for norm estimates.

For s>=T/2, the torus stable kernels q_s have uniformly bounded sup norms
and uniformly bounded second derivatives. This follows directly from
the absolutely convergent Fourier sums
sum_n |n|^j exp(-a s|n|^sigma), j=0,2. Formula AAP3.1 therefore gives
a uniform actual density upper bound D_T at every physical t>=T/2,
independently of the initial probability.

For either instantaneous comparison generator D_t=L_(k(t),R0) or
L_(1,R0), evenness and the stable upper bound yield

    ||D_t q_s||_infinity
      <=C int min(4||q_s||_infinity,
                         |w|^2||D^2q_s||_infinity)nu(dw)
      <=C_T,                s>=T/2.                  (AAP3.2)

Convolving with H_s and the probability remainder preserves a uniform
bound with the stated R0,T dependence. Convolution of this bounded
kernel against g-i gives

    ||D_t P_(t,T)(g-i)||_infinity<=C_(T,R0) m
                                      for 0<=t<=T/2. (AAP3.3)

This pays the early-time part of replacement by C m under ANY actual
initial law, without an initial density bound.

## AAP4. Late-time AMV and the actual terminal normalization

For t>=T/2 the actual velocity density is at most D_T relative to Haar.
Thus Holder gives E|F(V_t)|<=D_T^(1/p)||F||_p. First bound the adaptive
scalar pointwise by c_+ times the isotropic term plus the actual term.
The proof of AMV2 applies uniformly to each current generator D_t and
the remaining transition P_(t,T): the full stable factor has duration
T-t, H_(T-t) has uniformly bounded total variation, and the remaining
transition is a probability convolution. Consequently the same dyadic
estimate and time integration give

    late replacement <=C_(T,R0,p) sum_j||Delta_jg||_p.

AMV3--4's low-pass interpolation, upper square function, and packets of
ceil(1/alpha) bands now give

    late replacement
       <=C_(T,R0,p) alpha^(-1/2)m^(1/p)K^(1-1/p).     (AAP4.1)

Those arguments concern the terminal function and Haar norms only; they
do not require stationarity of the actual law. The density upper bound
is the explicit interface to that law. Add the early estimate AAP3.3
and then use AAP2.1 to obtain AAP1.2 entirely in terms of the ACTUAL
terminal color error e.

## AAP5. Conditional scope and remaining limitation

The proof is uniform over arbitrary initial probability laws. It therefore
also applies after any positive-probability past event at a deterministic
restart, provided the future kernel remains deterministic additive and
the remaining physical horizon has a fixed positive lower bound. Rare
event probabilities do not enter its constants. Constants may deteriorate
as that horizon decreases to zero; no contrary uniformity is asserted.

The deterministic time-dependent extension uses independent increments
and convolution commutation, not stationary increments. It does not
permit state-dependent or history-dependent actual k. The comparator
scalar may be adaptive because it is bounded pointwise before averaging.

The terminal field remains periodic and velocity-only. No replacement
claim is made for the spatially dependent ancient two-anchor profiles
of the unrestricted investigation. The new positive conclusion is that
neither an arbitrary initial prior, bounded jumps, nor deterministic
time dependence prevents the additive vanishing estimate on a fixed
positive horizon. The missing ingredient is its analogue for the actual
non-additive kinetic profile laws.

## AAP6. The comparison row may itself be fully adaptive and increment dependent

The scalar comparator can be replaced by ANY predictable increment-even
row ell_t(omega,w) with |ell_t(omega,w)|<=Lambda_ref. In the bounded-jump
version it may be restricted to the same retained ball; allowing full
stable-upper comparison marks also satisfies the following argument.
The actual law remains exactly the deterministic additive law AAP1.1.
This strengthening was suggested by `/root/label_rigidity` and is
reconstructed here explicitly.

For a smooth deterministic f, define its positive second-difference
envelope

    A f(v)=int |f(v+w)+f(v-w)-2f(v)|nu(dw).

Pointwise at EVERY actual history and state,

    |L_(ell_t)f(V_t)-L_(k(t),R0)f(V_t)|
                                  <=C A f(V_t).       (AAP6.1)

There is no derivative of ell and no independence assertion about it.
For each dyadic band, AMV's smooth stable annular kernel Q and the
probability/signed convolution factors give, by Minkowski and Young,

    ||A(P_(t,T)Delta_j g)||_p
      <=C_(T,R0) int min(4||Q||_1,|w|^2||D^2Q||_1)nu(dw)
                                                     ||Delta_jg||_p
      <=C_(T,R0)2^(j sigma)exp(-c(T-t)2^(j sigma))
                                                     ||Delta_jg||_p. (AAP6.2)

Subadditivity of A permits the same summation and packet estimate as
before. At early times use instead
||A(P_(t,T)(g-i))||_infinity<=C_(T,R0)m, proved by the identical
fixed-positive-time kernel calculation. Thus AAP1.2 holds unchanged,
with its constant allowed to depend on Lambda_ref, for the fully
adaptive comparison row. Only the ACTUAL process must stay additive;
allowing adaptation in the comparison row does not enlarge that scope.
