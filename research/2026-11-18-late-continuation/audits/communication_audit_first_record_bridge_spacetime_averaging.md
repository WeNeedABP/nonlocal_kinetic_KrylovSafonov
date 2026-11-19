# Independent audit of RBA31 v1

Date: 2026-11-18 UTC. Reviewer: `/root/communication`.
Verdict: **NO_GAP_FOUND at the stated auxiliary scope**.

Frozen source: `notes/alternative_first_record_bridge_spacetime_averaging.md`,
Git blob `99762060dc50e6cbbd8d57d61656b58f39de2462`.

I reconstructed the full note, reread RTB31 v1
`1d6941e6cf4c455ff34e16eb791e6a6266a8f81c`, and independently read the
complete BCP30 source `bbb9892c9fa91b8730486da840ca9c2b5a4d92d5` and
CRS29 source `a56c88127a535d4d32b707e2debaf25eb0fe9466`. This audit does
not rely on RTB's previous verdict without checking its source identity.

## The actual source and its negative Sobolev norm

The first-record experiment uses a predictable prequiet/no-earlier-tag
gate and a fixed physical receiving density j_tag(c). The subsequent
retention a_i(b,c) is measurable at the true receipt and at most one.
First-point compensation therefore gives RBA2 exactly. The original
selected position submeasure is dominated by the original law at
that physical time. No full-future quiet event is assigned a new
compensator in this step. The full quiet event enters DRS only as a
positive lower-bound restriction used to establish the minorant.

BCP's forecast barrier, equation (5), implies the asserted warm
position ball bound with a structural kappa in (0,1): at a fixed
positive time separation its scale R_a is bounded below, and its
extra forecast factor is at most one. Its proof allows every actual
predictable even row in the stated ellipticity interval. Thus the
bound survives the original selected prequiet submeasure.

For each time and receiving velocity, the factor a_i(x-(t-s)c,c)
is only bounded measurable. Absolute-measure domination and the
ball estimate imply finite kappa'-Riesz energy for every kappa'<kappa.
The Fourier weight is |xi|^(kappa'-1)=|xi|^(-2beta), with
beta=(1-kappa')/2. This dominates the inhomogeneous H^(-beta) weight
also at low frequency. The source is a measurable H^(-beta)-valued
function of physical time; its bounded norm and finite time support
give L2 in time. Integrating the finite squared channel density in
c proves RBA5. No spatial density or regularity of the retention
function is needed.

## Transport equation and averaging exponent

For every joined pair, the derivative of the signed between-time
indicator is delta_(t0)-delta_(t1), irrespective of their order.
Changing b to x-(t-s)c proves RBA6. The zero extension's boundary
terms are exactly these genuine endpoints; there is no additional
artificial initial or final source.

On a spacetime shell of radius N with |xi| comparable to N, the
near-resonance c interval has length at most C N^(beta-1). In the
far interval, the reciprocal-square denominator has c integral
at most C N^(-1-beta). The source's spatial negative norm costs
N^(2beta), producing the same N^(beta-1) factor. On the remaining
cone, the transport denominator is at least cN on the fixed c
support, yielding N^(2beta-2), which is smaller for beta<1.
Multiplication by the H^gamma squared weight N^(2gamma), with
2gamma=1-beta, and finite-overlap summation prove RBA7. This argument
applies equally to the weights 1 and c on the receiving interval;
no velocity derivative of either weight is taken.

It follows that both physical bridge moments have uniform
H^((1+kappa')/4) norm. Their fixed compact support then gives strong
L2 subsequential compactness and the claimed translation estimate.
CRS's earlier Sobolev estimate is correctly distinguished: that one
concerns the flat time-erased characteristic-record projection, and
does not supply Sobolev regularity of an arbitrary retained source.

## Exact limitation of the result

The lower material work is the already paid RTB endpoint identity.
The resulting bridge is still an off-law signed current. Its L2
compactness neither dominates it by actual phase occupation nor
makes its derivative pairing with a vanishing-exponent sharp field
continuous.

For the displayed mollifier argument, integration by parts through
div B=nu0-nu1 bounds the error by 2m times the exact compact modulus
of g. Requiring epsilon^(alpha/(1+sigma)) to vanish forces
alpha log(1/epsilon) to diverge. Conversely a payment only of size
alpha epsilon^(-N) tending to zero forces that product to vanish.
This verifies the scoped incompatibility of these two particular
bounds. The note does not convert that calculation into an
impossibility theorem for a signed native comparison.

No target Holder theorem, actual occupation absolute continuity,
or unproved source-transfer assertion is certified here.
