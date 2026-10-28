# Time-Lipschitz quantiles can have genuinely moving singular carriers

Date: 2026-10-28. Author: /root/l1_quantile.
Status: exact deterministic countertest, independent audit requested.
This disproves a proposed intermediate carrier-stationarity principle.
It is not a two-current kinetic law and is not a target counterexample.

## MSC1. A fat Cantor time set and a coded singular probability

Fix an integer m>=2 and choose

    0<c<1-2^(1-m).

Starting from [0,1], at stage n remove the centered open interval of
length ell_n=c 2^(-m(n-1)) from each of the 2^(n-1) remaining closed
intervals. Let E be the resulting symmetric fat Cantor set. The
remaining interval lengths are positive because

    sum_(n>=1) 2^(n-1)ell_n=c/(1-2^(1-m))<1.

Write e=|E|=1-c/(1-2^(1-m))>0. A point t in E has a unique left/right
code b(t)=(b_1,b_2,...) in {0,1}^N. The code map is a homeomorphism
between the product Cantor space and E. Normalized Lebesgue measure on
E gives the bits independent fair laws: by symmetry, every level-n
cylinder contains exactly e 2^(-n) units of E's Lebesgue measure.

For a fixed code b, define a probability nu_b on [0,1] by the binary
digit expansion of a random number a. In each consecutive block of
m+1 binary digits, choose the first m digits independently and fairly,
and fix the last digit equal to the corresponding b_n. Binary
expansion ambiguity has zero probability. This law is nonatomic,
because the mass of each allowed n-block cylinder is 2^(-mn).
It is singular: it is carried by the Borel set N_b where all the
specified digits have those values, and Lebesgue measure of that set
is at most 2^(-n) for every n, hence zero.

Let C_b(a)=nu_b([0,a]) be its continuous CDF. If b and b' share the
first n-1 bits, their masses agree on every allowed (n-1)-block
cylinder. Within any such cylinder each CDF can differ from the same
left-endpoint cumulative mass by at most 2^(-m(n-1)). Therefore

    ||C_b-C_b'||_infinity <=2^(-m(n-1)).               (MSC1.1)

If t,s in E first have different codes at level n, they lie on opposite
sides of one removed level-n gap, so |t-s|>=ell_n. Consequently

    ||C_(b(t))-C_(b(s))||_infinity <=c^(-1)|t-s|.      (MSC1.2)

This includes every pair of distinct E points, with no unspecified
modulus at the gap endpoints.

## MSC2. Extend across the time gaps

For t in E set nu_t=nu_(b(t)). On each complementary interval (l,r)
of E, define

    nu_t=((r-t)/(r-l))nu_l+((t-l)/(r-l))nu_r.          (MSC2.1)

Every nu_t remains nonatomic and singular: inside a gap it is a
mixture of only two such measures. Its CDF C(t,.) is the corresponding
linear interpolation. The resulting map t|->C(t,.) is Lipschitz into
the uniform norm, with constant c^(-1). To verify the extension bound,
use the endpoint Lipschitz estimate for points in E and the same
constant on each gap; for points in different gaps, split the interval
at the adjacent endpoints and add their lengths. The countably many
gaps and continuity give the same estimate for arbitrary points.

The CDFs are also uniformly continuous in a. For instance an interval
of binary length 2^(-(m+1)n) meets at most two n-block cylinders, each
with mass at most 2^(-mn). A fixed multiple of that bound gives a
uniform Holder modulus of exponent m/(m+1), and the convex mixtures
preserve it. Thus C is jointly continuous.

Despite singularity at EVERY time, the average over E is ordinary
Lebesgue measure:

    integral_E nu_t dt = e 1_(0,1)(a) da.             (MSC2.2)

Indeed, under normalized Lebesgue time on E, the fixed bits b_n become
independent fair bits, independent of all the already random digits.
All output binary digits are therefore independent fair bits. This
proves (MSC2.2) first on binary cylinders and then on all Borel sets.

There is consequently NO single Lebesgue-null set N in rank space
carrying nu_t for almost every t. Such a set would carry their average
over E, contradicting (MSC2.2). More strongly, averaging singular
spatial derivatives can produce a wholly absolutely continuous measure
on a set of times of positive Lebesgue measure.

## MSC3. A strictly ordered quantile with these singular spatial parts

Put

    G(t,a)=a+C(t,a),               0<=t,a<=1.         (MSC3.1)

Then G is jointly continuous, uniformly Lipschitz in time, and a
strictly increasing homeomorphism from [0,1] onto [0,2] at each time.
For every t, its distributional spatial derivative is

    D_a G(t,.)=da+nu_t,                             (MSC3.2)

so its singular part is exactly nu_t. In particular that singular part
cannot be confined to one time-independent rank-null carrier.

The reference marginals

    mu_1(t)=G(t,.)_# da

have ordinary densities between zero and one at every time, because
G(t,.) expands distances by at least their original amount. The
reference paths G(.,a) are uniformly Lipschitz. Thus this is genuinely
an ordered marginal representation with bounded-speed reference paths,
not merely a formal family of measures.

The distributional identity

    partial_t(D_a G)=partial_a(G_t da)

holds with bounded absolutely continuous flux G_t da. It therefore
does NOT imply a fixed carrier for the singular part of D_a G. The
counterexample is stronger than the elementary changing-atomic-weight
example: the singular spatial carriers themselves vary in a way whose
time average has a density.

## MSC4. Both spatial colors can be AC, but the second current is unpaid

There is a useful exact scope check. Let

    mu_0(t)=G(t,.)_# nu_t.

Since G is continuous and strictly increasing, pushing its Stieltjes
measure D_aG through G gives Lebesgue measure on [0,2]. Hence

    mu_0(t)+mu_1(t)=1_(0,2)(x)dx.                    (MSC4.1)

These two measures are mutually singular: da and nu_t are mutually
singular, and an injective Borel map preserves that property. Therefore
both have ordinary densities, and those densities are complementary
binary functions. They are weakly continuous in time. A common Borel
version of the time-dependent binary spatial partition can be chosen
from the Radon--Nikodym derivative of dt mu_1 against dt dx.

This does NOT produce two bounded-speed tagged populations. During any
gap interpolation for which nu_l!=nu_r, the reference current is
nonzero and is supported on mu_1. If the second marginal had an
absolutely continuous path superposition with integrable velocity, its
current would be supported on mu_0. But their sum is the stationary
Lebesgue measure in (MSC4.1), so the sum of their currents has zero
spatial derivative. After extending by zero outside [0,2], integrability
makes that constant current zero. Mutual singularity would then force
each current to vanish separately. This contradicts the changing
reference marginal in the gap. In particular no bounded-speed second
path law exists throughout such a gap.

For the nonzero reference-current assertion, the reference current is
the pushforward of G_t(t,a)da. In a nontrivial interpolation gap,
G_t=(C(r,.)-C(l,.))/(r-l), a continuous nonzero function of a, so it is
nonzero on a set of positive rank measure. Injectivity prevents its
signed pushforward from vanishing. Its absolute value is bounded by
c^(-1)mu_1.

Thus even complementary AC marginals, a time-Lipschitz quantile, and
bounded absolutely continuous flux for D_aG do not settle the two-L1
kinetic problem. The actual opposite transport current is indispensable.
No stable jump production, two-current law, or immutable kinetic tag is
claimed by this construction.
