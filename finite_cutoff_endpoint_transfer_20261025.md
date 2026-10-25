# Finite-cutoff endpoint transfer without a singular feedback law

Written by `/root/uniform_switching`, 2026-10-25.
**Complete auxiliary candidate; author checked, separate review requested.**
This is an interface for a prospective coupling proof. It does not
establish the required uniform full-state capture or contraction.

## FCT1 — A fixed-cutoff same-kernel endpoint modulus

Use the actual SK2 process in `same_kernel_coupling_bridge.md`: the
increment coefficient is arbitrary Borel and even, between lambda and
Lambda, and is lambda below a fixed `delta>0`. Both starts use the SAME
coefficient. Write `P_(s,s+h)^delta(z,.)` for its endpoint law, in either
the forward or reflected backward kinetic convention. Let

    R_delta=(Lambda-lambda) int_(|w|>=delta)|w|^(-d-sigma)dw.

This is the rate of the independent residual proposal envelope, not
the state-dependent accepted rate. Let `B_eta(z,.)` denote the endpoint
of the full additive lambda-stable kinetic baseline. For `0<eta<=h`,

\[
 \|P_{s,s+h}^{\delta}(z,\cdot)
       -P_{s,s+h}^{\delta}(z',\cdot)\|_{\rm TV}
 \le R_\delta\eta+
            \|B_\eta(z,\cdot)-B_\eta(z',\cdot)\|_{\rm TV}.
 \tag{FCT1.1}
\]

Here TV means `sup_A |mu(A)-nu(A)|`, bounded by one for probabilities.
The inequality is uniform over s, z,z', the later duration h>=eta and
all the specified coefficients. Its right side need not be uniform in
delta.

Proof: couple the events of no residual proposal in the first eta
units of time. Their common probability is `p=exp(-R_delta eta)`.
On that event the endpoint marginals are exactly B_eta. Couple these
two endpoints maximally. When they agree, use common future baseline
noise and common residual proposals/marks for the same original
coefficient. The two paths then stay identical. On the other branches
use any valid conditional marginal continuation. The probability of
failure to agree at time eta is at most

    1-p+p TV(B_eta(z,.),B_eta(z',.))
      <=R_delta eta+TV(B_eta(z,.),B_eta(z',.)).

The conditional first-interval law on the event of at least one proposal
is supplied by SK2's explicit finite proposal construction; no relation
between different coefficients is used. This constructs the claimed
endpoint coupling and proves FCT1.1.

The additive kinetic law has an L1 density by SK2.1. Translation
continuity in L1, together with kinetic scaling, therefore gives the
following consequence: for every fixed delta and h0>0 there is a
modulus `omega_(delta,h0)(r)->0` such that

\[
 \sup_{h\ge h_0}\sup_s
 \|P_{s,s+h}^{\delta}(z,\cdot)
       -P_{s,s+h}^{\delta}(z',\cdot)\|_{\rm TV}
 \le\omega_{\delta,h_0}(d_*(z,z')),
 \quad d_*=|v-v'|+|x-x'|^{1/(1+\sigma)}.
 \tag{FCT1.2}
\]

This modulus is uniform in the base locations and the admissible
coefficient, at the stated FIXED cutoff. To make the limiting argument
explicit, first choose eta<=h0 so `R_delta eta` is small, then make the
starting distance small enough for the translated baseline densities.
Equivalently, for small r one can choose `eta=r^(sigma/2)<=h0`.
After scaling the baseline noise to time one, the translation size is
at most

    2r eta^(-1/sigma)+(r eta^(-1/sigma))^(1+sigma),

which tends to zero with r. No uniform gradient bound on the baseline
density is needed.

## FCT2 — From approximate capture to a genuine terminal overlap

Fix delta and T>h0>0. Consider any actual coadapted pair up to a bounded
joint stopping time tau<=T-h0, with each marginal conditional on its
joint past having the original SK2 law. This holds for the ordinary
finite capped proposal couplings under discussion. Let G be an event
known at tau such that `d_*(Z_tau,Z'_tau)<=epsilon` on G.

There is a continuation with the original full marginal laws and

\[
 \mathbb P\{Z_T=Z'_T\}
       \ge\mathbb P(G)-\omega_{\delta,h_0}(\varepsilon).
 \tag{FCT2.1}
\]

Indeed apply the FCT1 coupling conditionally on the joint past at tau,
with remaining duration T-tau>=h0. On G it loses at most the displayed
modulus; on its complement no success is counted. The first-interval
maximal coupling is measurable: for the two translated baseline
densities use their pointwise minimum and the corresponding residual
densities. The finite-proposal conditional law and subsequent common
continuation are Borel in their starting parameters. If whole paths
are needed, regular conditional baseline path laws given endpoints
lift this endpoint coupling, as in SK1; this is an ordinary measurable
probability disintegration, not a claim of within-block synchronous
baseline paths before the matched endpoint.

More generally, if G is known at tau and only
`E[1_G d_*(Z_tau,Z'_tau)^gamma]<=e` is available, Markov's inequality
gives the lower bound

    P{Z_T=Z'_T} >= P(G)-e epsilon^(-gamma)
                           -omega_(delta,h0)(epsilon).

Thus a sequence of capped couplings with a uniform positive capture
probability and with full-state capture radii tending to zero gives
the same positive terminal overlap at every fixed residual cutoff.
Every approximating coupling is an ordinary actual finite-proposal
object. One may optimize the two vanishing errors without constructing
or identifying a zero-cap feedback process.

## FCT3 — Correct order of limits and limitation

This observation removes an unnecessary construction obligation from
one possible route: prove the needed estimates uniformly for finite
feedback caps, send the capture error/cap to zero at FIXED delta using
FCT2, and only afterwards use a delta-uniform PDE comparison or
contraction argument. The singular hazard in FE3 does not have to be
resolved by asserting an entrance law at q=0.

It does not remove the mathematical bottleneck. The probability of
full-state approximate capture, its time budget, and any required
contraction/error estimates must still be uniform in delta. The
first-phase capture of BC25 controls only an affine phase and does not
satisfy this full-state premise. The shrinking capture probabilities
in the current feedback experiment do not provide it either. Nor may
FCT1.2 itself be called cutoff-uniform: R_delta diverges when Lambda
exceeds lambda and delta tends to zero.

The result concerns a SAME-kernel continuation. At two matched states
with different prescribed future kernels, synchronous continuation
would not have the required marginals. No coefficient-stability or
different-kernel endpoint claim is inferred.
