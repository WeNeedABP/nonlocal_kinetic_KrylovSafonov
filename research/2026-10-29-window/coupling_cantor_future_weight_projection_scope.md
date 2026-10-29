# Future-weight Fourier gain and projection powers still allow a Cantor trace

Date: 2026-10-29. Author: `/root/coupling`.
Status: explicit strengthening of an inherited diagnostic; review pending.
This is a finite-activity, single-observed-curve example. It is not an
original stable law, two-AC-tag construction, or target counterexample.

## CFP1. Exact inherited process and priority

The complete TCT,
`../2026-10-28-continuation/source_transverse_cantor_time_countertest.md`,
Git blob `01e6a5bddb7974a333dadc88a17166499f6e298a`, was read. TCT
already proves a singular nonatomic crossing trace with every
deterministic spatial marginal absolutely continuous, and its TCT4
adds a persistent diffuse finite-jump source. The present note only
checks two additional properties of that same construction.

It complements the frozen FWC,
`root_future_weight_crossing_scope_test.md`,
`f91d14881ea4e918c3bf4a1d3b7093fd1cbb5c39`, and the actual-law MWP,
`trace_martingale_weighted_packet_energy.md`,
`243e24d2ecc429604d9060bf42de09c87aa242f2`. It changes none of them.

Let Tau have a singular nonatomic probability law nu on [1/3,2/3]
with a uniform Frostman bound

    sup_s nu([s-r,s+r])<=C_nu r^beta,       0<r<=1,  0<beta<1.

Such a choice is elementary: use the affine image of the standard
middle-thirds Cantor probability and any beta at most log(2)/log(3).
At the n-th stage each interval has length comparable to 3^(-n) and
mass 2^(-n); an interval at that scale meets only a bounded number
of stage intervals, giving the displayed estimate.

Independently let B be uniform on [-1,1], with density f_B=1/2 there,
and let J be a compound Poisson martingale with an even finite
absolutely continuous Levy measure m of positive mass q. B and Tau
are revealed initially; J has its ordinary independent increments.
On [0,1] put

    V_t=B+J_t,
    X_t=(t-Tau)B+2Tau+A_t,       A_t=integral_0^t J_sds.          (CFP1.1)

This is exactly TCT4. Its actual compensator is m(dw)dt and its
symmetric-truncation drift and continuous velocity martingale part
are zero. It has finite, not stable infinite, jump activity.

## CFP2. Uniform future-weight exponent one

For EVERY complex H in L2 on this probability space or any enlargement,
and every N>0,

    integral_0^1 |E[H exp(iN X_t)]|^2dt
                   <=(2 pi ||f_B||_infinity/N) E|H|^2.             (CFP2.1)

To prove it, condition H on (B,Tau,the entire J path), obtaining
h(b,u,j). Its L2 norm under f_B(b)db nu(du)P_J(dj) is at most
||H||_2. For fixed u,j set

    F_(u,j)(t)=integral h(b,u,j) f_B(b)exp(iN(t-u)b)db.

The exact observation is

    E[H exp(iN X_t)]
       =integral exp(iN[2u+A_t(j)]) F_(u,j)(t) nu(du)P_J(dj).

Jensen in the probability law of (u,j), then Tonelli, bounds the
left side of (CFP2.1) by the integral of |F_(u,j)|^2. Extend only
that last time integral to the real line. Plancherel in N(t-u)
gives

    integral_R |F_(u,j)(t)|^2dt
       =(2 pi/N) integral |h(b,u,j)f_B(b)|^2db.

Since f_B^2<=||f_B||_infinity f_B, (CFP2.1) follows. The potentially
rough random phase A_t(j) has modulus one before Jensen; it is not
removed from a purported Fourier identity in t.

The estimate holds on every smaller time interval. Subtracting any
deterministic reference curve from X multiplies the expectation by a
unit time phase and leaves the bound unchanged. In particular it
holds for Y_t=X_t-2t. Hilbert duality gives the corresponding expected
squared path-oscillation estimate for every deterministic L2 time
weight, uniformly in an additional deterministic time frequency.

Thus the full finite-jump process has the stronger exponent one for
every future L2 path weight, rather than only an estimate for its
initial bit or its no-jump part.

## CFP3. All deterministic normalized phase projections have a power

For a^2+b^2=1, every t in [0,1], every center z, and 0<r<=1,

    P(|a X_t+b V_t-z|<=r)<=C r^beta.                            (CFP3.1)

Condition on Tau=u and the J path. The only remaining random
variable B enters this projection with coefficient

    D(u)=a(t-u)+b,

and the other terms only translate the interval being tested.
If |a|<=1/8, normalization and |t-u|<=1 give |D(u)|>=1/2. The
conditional B-density bound therefore gives C r.

If |a|>1/8, set s=t+b/a. Then |D(u)|=|a||u-s|, and the conditional
small-ball probability is at most

    min(1,C r/|u-s|).

Integrate this against nu. The region |u-s|<=C r costs O(r^beta).
On successive annuli of radii 2^j C r up to radius one, the costs
are at most

    C r^beta 2^(-j(1-beta)).

Their sum converges because beta<1. The remaining far region costs
O(r), which is no larger than O(r^beta). Large constant multiples
of r are absorbed by the trivial probability bound. This proves
(CFP3.1), uniformly over t, the projection direction, the center,
and the entire conditioned J path. Averaging J changes nothing.

This is a terminal normalized-projection power of the same formal
type used from PTC in packet estimates. It is not the full collection
of original stable conditional transition estimates at stopping
times, nor does it assert the original stable characteristics.

## CFP4. The singular crossing-time measure remains

Every deterministic X_t marginal is absolutely continuous: conditional
on u,j with u!=t, B has nonzero coefficient t-u, and nu({t})=0.
Tonelli consequently gives an L1 spatial occupation density, with no
exceptional deterministic atomic or singular marginal. This is the
original finite-jump law, not a tilted law.

Let theta be the first t in [0,1] with X_t-2t<=0, or a cemetery value
if there is none. Initially X_0=(2-B)Tau>0. The no-jump event E has
probability exp(-q), independently of B,Tau, and on E

    X_t-2t=(B-2)(t-Tau),       theta=Tau,
    2-V_t=2-B>=1.

Thus, as nonnegative measures,

    Law(theta)>=exp(-q)nu.                                    (CFP4.1)

The crossing-time law has a nonzero singular nonatomic component.
Equivalently the fixed full-path weight 1_E gives a bounded-velocity
reference population whose CDF along x=2t is exp(-q) times the
Cantor CDF. This weighted reference still satisfies (CFP2.1); no
martingale-compensator assertion under that future weight is made.

## CFP5. Exact remaining original inputs

Future-weight Fourier gain, a positive normalized phase-projection
power, all deterministic spatial marginals AC, and a persistent even
finite-jump source therefore do not alone imply an AC trace on one
smooth uniformly transverse curve. These additional checks strengthen
TCT's diagnostic; TCT retains priority for the trace obstruction itself.

The original stable lower bound and its infinite activity at every
small scale are absent. Adding such a source removes the positive
no-jump event used in (CFP4.1); this note makes no crossing assertion
for that modification. The initial X_0=(2-B)Tau is correlated with
V_0=B, and no independent fresh product birth carrying the singular
crossing component has been established. The component in (CFP4.1)
in fact has no actual jump before its crossing.

Finally, the observed line x=2t has singular spacetime occupation.
The example is not two spatially segregated AC observed populations,
and it has no exact continuous sharp-field martingale. A valid target
argument can still use the second actual population, genuine first
product-source structure, and the full stable conditional compensator.
No further generic Fourier-to-crossing implication is claimed here.
