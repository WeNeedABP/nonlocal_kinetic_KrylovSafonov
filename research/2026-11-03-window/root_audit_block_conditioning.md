# Root audit of near-identity block conditioning and full signed-current transfer

Date: 3 November 2026. Reviewer: /root.
Candidate: alternative_near_identity_block_conditioning_and_current_transfer.md,
blob 04b48a7b0b0181166032b649127b8db50910bbad.
Review: full reading and independent reconstruction by root; shared context.
Verdict: NO_GAP_FOUND in NIB1--7's exact path-law, compensator, information
and physical-pair-product scope. No whole-target or own-chart identification
is certified.

## The conditioning is on the original law

The deterministic finite channel has density lambda/(2 r^(d+sigma)) on
B_r, hence lies below half the full stable lower row. Its marked counting
process has deterministic compensator nu dt with deterministic mark law.
The conditional counting-process exponential martingale gives the required
Poisson independent-increment property relative to the enlarged past. It
does not make the whole future physical path independent of that channel.

The probability of success in every block is p^N conditionally on the
initial history. Under conditioning, the density process depends only on
the current unborn/success flag and time; nonchannel jumps do not change
that density, so their compensator stays unchanged. Before the first event
in a block the channel hazard becomes nu/[1-exp(-nu(H-t))]. Its excess
is the stated positive kappa. Multiplying by the TRUE conditioned unborn
probability cancels the denominator and gives exactly nu exp(-q)/p.
Thus total introduced mass is Nq exp(-q)/p, although the original channel
has order Nq events. Keeping these two counts separate is essential.

The extra mark can be selected at the actual first event with probability
kappa/nu_hat. It is a genuine predictable positive part and retains the
actual postvalue. The global likelihood bound and TV distance are exact.
For q=c log N, c>1, both the law change and introduced source mass vanish.
Intermediate left laws are only dominated by the original law, not equal
to it; NIB3.2 correctly preserves their prior successful-block conditioning.

The drift/energy estimate follows from Cauchy--Schwarz in that actual
extra-event measure. Its square increment mass is bounded by the pathwise
quadratic variation, whose positive expectation transfers by bounded
likelihood. This does not assert that U remains a martingale after the
law change. The scalar hinge mass and boundary variation are r^2/6 and
r/2 per unit extra source; no broad common receiver is supplied as r shrinks.

## Four faces give the current comparison without a score loss

For binary color densities the derivatives of a1^2/(a0+a1) lie in [-1,1].
The integral perspective is therefore 1-Lipschitz in total mass variation,
which is twice the chosen sup-event TV for probability laws. The same
independent copy is a Markov output and cannot increase TV. Hence both
noisy information functions differ by at most 2 delta_N, uniformly in
all positive copied horizons.

Root read the complete LVM note at blob
40797f3c3ec8a4a9f71d73bba2a8ce2d14f80878, in addition to EWR
 eef042befe06f2fde5a5e206bba7b154bb39a08b. LVM's required positive local
observed moments transfer by the bounded path likelihood. The unchanged
path identity X'=V and immutable label therefore give the same spatial
continuity equations, the same convolved perspective chain rule, and the
same vanishing spatial entropy-flux cutoff. No structural upper bound for
the conditionally enhanced velocity hazard is used in this transfer.

The weighted signed current equals B_w(E_X) under both laws. The initial
physical face agrees exactly. The remaining terminal physical face costs
2 exp(-AT)delta_N/A, and each copied-horizon face costs at most
2 delta_N/A. This proves the stated bound 6 delta_N/A with all faces kept.
The signed spatial-cutoff limit is taken first at each positive lower
copy horizon. This is not an absolute-integrability assertion at zero.

## Pair products and boundaries of the result

Under the original product law the monotone-pressure clock has the stated
uniform exponential moment, and the genuinely stopped opposite-label
linear clock has its separate clearance-dependent bound. The product-law
conditioning changes its density only on the bad event and by a constant
on the good event. Integrating the exponential tail over a bad event of
probability at most 2 delta_N gives C delta_N log(e/delta_N). The BCI pair
algebra bounds each relevant physical signed product by these clocks,
uniformly in the common spatial observation and bounded receiver test.
This validates NIB6 in physical coordinates. Time observation is removed
in the prescribed order; no unrelated cross-time bound is used.

The result transfers the WHOLE EWR current to a concrete near-original
selected law. It does not prove a favorable estimate of that selected
current, identify it with own-chart U work, or compare inverse charts.
The source radius tends to zero, so a structural common macroscopic
receiver is absent. Summing N one-block ell^gamma estimates still fails
because gamma<1. These are substantive remaining obligations.
