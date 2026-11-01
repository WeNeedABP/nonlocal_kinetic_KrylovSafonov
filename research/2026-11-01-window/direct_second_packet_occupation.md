# Two arbitrary dense Fourier interactions have spatial L2 occupation

Date: 2026-11-01. Author: `/root/direct_route`.
Status: complete finite-order proof, using an independently reconstructed
geometric kernel. No full Neumann-series summation is claimed.

Inputs: ODP `../2026-10-29-window/trace_one_interaction_dense_packet_occupation.md`;
BCS2 `../2026-10-29-window/trace_bounded_copy_spectrum_uniform_occupation.md`;
SPK `direct_second_packet_geometric_kernel.md`.

## SOD1. The statement closes the previously open second-order estimate

Use exactly ODP's arbitrary finite Fourier-measure coefficient class:

    k(t,z,w)=a0+integral exp(i(n.x+m.v)) Gamma_(t,w)(dn dm),
    ||Gamma_(t,w)||_TV<=epsilon<a0,

with its joint measurability, reality, and increment-evenness conventions.
Spatial and velocity frequency supports can be arbitrary, including dense
packets. The Fourier measures may depend arbitrarily on time and stable
mark w. Let q=epsilon/a0<1, nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2,
and let T and F0 be the exact Duhamel operator and free characteristic in
ODP1, with an arbitrary initial phase probability.

For every 0<a<b<infinity,

    integral_a^b integral_(R^d) |T² F0(t,xi,0)|² dxi dt
                    <=C_(a,b,d,sigma,a0) q² epsilon².  (SOD1)

There is no packet-size, frequency-separation, radial-shell, bounded-word,
velocity-frequency, or initial-moment assumption in this estimate.
Consequently the second signed spatial correction has an L² representative
in spacetime on every such buffered interval. It need not be positive.

## SOD2. Exact word measure and Jensen

Write the later backward interaction time as s, the earlier as u, so
0<u<s<t. Put h=t-s, k=s-u, and let (n1,m1) be the shift at s and
(n2,m2) the shift at u. The exact intermediate variables are

    A=h xi+m1,       X=xi+n1,
    B=A+kX,
    X2=X+n2,        Y2=B+m2.

The two mark factors are

    H1=1-cos(h xi.w1),       H2=1-cos(B.w2),

and the free factors are

    P1=exp[-a0 c_(d,sigma) h^(1+sigma)|xi|^sigma/(1+sigma)],
    P2=exp[-a0 c_(d,sigma) integral_0^k |A+rX|^sigma dr].

The positive variation word measure at fixed terminal (t,xi) is

    dmu_(t,xi)=1_(0<u<s<t) P1 P2 H1 H2
       du ds nu(dw1)nu(dw2)
       |Gamma_(s,w1)|(dn1 dm1)|Gamma_(u,w2)|(dn2 dm2).

The complex word integrand differs from this measure only by unit phases
and F0(u,X2,Y2). The complete earlier-interaction variation measure has
mass at most q by the free hazard identity, for every fixed later shift
and terminal frequency. Applying that same identity to the outer
interaction gives mu_(t,xi)(1)<=q². Thus Cauchy--Schwarz gives

    |T² F0(t,xi,0)|²
       <=q² integral |F0(u,X2,Y2)|² dmu_(t,xi).         (SOD2)

This retains the actual initial characteristic with |f0|<=1. No phase
orthogonality or discrete initial Haar law is used. All subsequent
integrals are nonnegative; Tonelli applies before any finiteness claim.

## SOD3. The later frequency measure must be retained until after k integration

First restrict to u>=a/3. Free positive-time coercivity gives

    |F0(u,X2,Y2)|²<=exp[-c(|X2|^sigma+|Y2|^sigma)].

Fix s,w1,n1,m1. For each u=s-k and w2, integrate t and xi first, and
enlarge the terminal h interval to (0,b). The resulting expression is
bounded by a constant times SPK's I_k. Since the earlier coefficient
measure has total variation at most epsilon,

    integral |Gamma_(u,w2)|(dn2 dm2) I_k
                          <=epsilon sup_(n2,m2) I_k.

Its dependence on u and w2 is fully allowed in this step. SPK1 then says

    integral_0^b dk integral nu(dw2) sup_(n2,m2) I_k
                          <=C W_sigma(w1),             (SOD3)

uniformly over the FIXED later frequencies n1,m1. Only now integrate
their variation measure |Gamma_(s,w1)| and use its epsilon bound. The
remaining integral of W_sigma against nu is finite, and s has bounded
range. This part of the word integral in SOD2 is at most C epsilon².

This is the essential measure order. The argument never takes a later
frequency supremum separately for every earlier k,w2. Doing that would
discard the fixed-frequency hazard structure and lose the estimate.

## SOD4. Reconstruction of the geometric gain used in SOD3

For clarity, the key quantitative content of SPK is recalled here.
On a dyadic spatial shell |xi|~R>=1, set

    p=1+sigma,    xi=R e,
    z=h R^(sigma/p),    tau=k R^(sigma/p),
    M=m1/R^(1/p),       N=n1/R,
    w2'=R^(1/p)w2.

The free-before velocity exponential, integrated along h at fixed xi,
gives exactly a factor R^(-1). The free-before spatial exponential has
uniformly bounded xi integral under any frequency translation. The
outer mark and a portion of its damping give
min(|w1|² R^(2/p),1). The remaining normalized affine-flight kernel S
satisfies, for FIXED M,N,

    integral_0^T dtau integral nu(dw2') S(tau,w2';M,N)
                                  <=C(1+log_+T).       (SOD4)

For tau<=1 this follows from affine coercivity and the bound

    integral nu(dw2') S
      <=C exp[-c tau |M|^sigma-c tau^p |N|^sigma]
                          (|M|^sigma+tau^sigma|N|^sigma+1).

The two frequency terms integrate by the derivatives of tau|M|^sigma
and tau^p|N|^sigma. For tau>=1, endpoint coercivity bounds the complete
mark integral by C/tau. This explains the one logarithmic loss.
The dk and stable-mark rescaling factors cancel exactly. Thus the shell
cost is

    C R^(-1) min(|w1|²R^(2/p),1)(1+log R).

Summing dyadic shells gives, for 0<r=|w1|<=1,

    W_sigma(r)=r^(1+sigma)(1+|log r|), sigma<1;
    W_1(r)=r²(1+|log r|)²;
    W_sigma(r)=r², sigma>1.

Set W_sigma=1 for r>1. Each small-mark power is strictly larger than
sigma, so the stable mark integral is finite in every d. Bounded spatial
frequencies use the exact inner hazard integral directly, as in SPK4.
I independently reconstructed these scaling factors, the normalized
small-tau estimate, and its fixed-frequency quantifiers; no gap was found.

## SOD5. Early first interaction is paid by a long free flight

If u<a/3 while t>=a, then h+k=t-u>=2a/3. It suffices to cover the two
possibly overlapping cases h>=a/3 and k>=a/3.

In the first case drop |F0|<=1 and integrate the entire inner variation
word, whose mass is at most q. The outer free factor is bounded by
exp(-c_a|xi|^sigma), and its full mark integral is at most
C epsilon |h xi|^sigma. All remaining t,s,xi integrals are finite,
giving a word-integral bound C q epsilon=C epsilon²/a0.

In the second case, first drop F0 and integrate the earlier mark and
frequency measure. The result is at most C epsilon |B|^sigma.
Because a/3<=k<=b, affine coercivity and |B|^sigma<=C_b(|A|^sigma+|X|^sigma)
give

    P2 |B|^sigma<=C exp[-c(|A|^sigma+|X|^sigma)].

The earlier time interval has length at most b. The remaining outer
h,xi,w1 integral is exactly ODP's one-interaction geometric estimate,
uniform in n1,m1, with its stable-integrable outer mark weight. Applying
the later epsilon variation bound gives C epsilon².

Adding these early and late bounds and multiplying by the q² in SOD2
proves SOD1. Constants involving a0 from the early hazard estimate are
included in the displayed C_(...,a0).

## SOD6. Uniform Fourier tails and a spatial Sobolev gain

The proof yields more than a bound on the total L² norm. On each dyadic
shell R<=|xi|<=2R, R>=1, the late-u estimate before its final stable
outer-mark integration is

    C q²epsilon² R^(-1)
                min(|w1|²R^(2/(1+sigma)),1)(1+log R).

The complete stable mark integral of the minimum is exactly a constant
times R^(sigma/(1+sigma)). Thus

    integral_a^b integral_(R<=|xi|<=2R) |T²F0(t,xi,0)|² dxi dt
       <=C q²epsilon² R^(-1/(1+sigma))(1+log R).         (SOD3)

The early h>=a/3 case has an exponentially decreasing shell bound. The
early k>=a/3 case is ODP's shell argument and has the same power without
the extra logarithm. Therefore SOD3 applies to the complete correction.

It follows by summing dyadic shells that, for every

    0<=beta<1/[2(1+sigma)],

the spatial inverse Fourier correction belongs uniformly to
L²([a,b];H^beta(R^d)). The logarithm does not affect this strict range.
This is a quantitative uniform tail statement over the full arbitrary
packet class; a total L² bound alone would not imply such uniformity.

## SOD7. Outcome and next dependency

ODP's previously open T²F0 estimate is now closed at arbitrary dense
spatial and velocity packets under the same per-mark absolute Fourier
budget. The free term, first correction, and second correction all have
spatial L² spacetime representatives.

This does not control the growth of the L² norms of T^rF0 with r.
The available geometric contraction q^r is an L-infinity characteristic
bound; it is not itself an L² bound or a summation theorem. The next
executable action is to retain the fixed-frequency normalized hazard
argument through a third interaction, or derive a finite-order induction
with its explicit growth in r. The unrestricted kinetic kernel need not
have any finite absolute Fourier budget, so even a closure for this
structured class would require a separate connection to the full target.
