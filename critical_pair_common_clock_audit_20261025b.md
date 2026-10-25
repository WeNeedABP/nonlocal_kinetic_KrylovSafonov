# Whole-note audit of the critical pair common-clock extension

Date: 2026-10-25. Reviewer: `/root/rank_spread/audit_fractional_rank`.
Verdict: **NO_GAP_FOUND** for CPC1--3 within their signed-transport
conditional scope. This is an independent LLM mathematical review,
not formal verification or external expert certification. No unconditional
projected occupation or original Holder conclusion is certified.

## CPA1. Frozen sources and provenance

I read the entire candidate `critical_pair_common_clock_20261025b.md`,
Git blob `5d64ead10a7ca9b13128567e606938091516ed69`, and the entire
dependency `critical_pair_log_entropy_20261025b.md`, blob
`7a9fb30ddb37dbb6801a362aa4eb556e8505826f`. I independently reconstructed
the Gaussian comparisons, the CPL critical-cusp annular estimate, the
conditional event formula, and the logarithmic density coercivity needed
for this extension.

TTC/LTB and BCK had already been read in full and independently audited.
Their source blobs are respectively
`3b6ece9789691c29829dfffcb14e6fb679b1f8b0`,
`7aa3f460d998b45104addb522d2fe085391c19ee`, and
`8036772ec1bf841ae098536149058ddace8bae69`. The exact original target
was read earlier in checkpoint.md. I did not modify the candidate.
This is not a blind review; the author and parent supplied the proposed
extension and its intended limited use.

## CPA2. CPC1: exact mapped-Gaussian density comparisons

Fix q and all pre-event source information. Global bi-Lipschitz bounds
and oddness give, for z!=0,

    |z|/L<=|T_i^(-1)(z)|<=|z|/l.

The change-of-variables density exists almost everywhere and equals
`G_q(T_i^(-1)(z))/T_i'(T_i^(-1)(z))`. Therefore

    p_i(z)>=(1/L)(2pi q)^(-1/2)exp(-z^2/(2l^2q))
            =(l/L)G_(l^2q)(z),
    p_i(z)<=(1/l)(2pi q)^(-1/2)exp(-z^2/(2L^2q))
            =(L/l)G_(L^2q)(z).

These are exactly CPC1.1, including their prefactors. Oddness of T_i
implies that p_i is even. Independence of the two Gaussian marks at
fixed q and state gives the difference density `p_1*p_2`. Convolving
the nonnegative lower and upper bounds yields CPC1.2 with variances
2l^2q and 2L^2q and squared prefactors. No regularity in the source state
or in q is needed for this pointwise comparison.

For every c>0, the normalized clock mixture satisfies

    integral G_(c^2q)(z)c_sigma q^(-1-sigma/2)dq
       =c^sigma |z|^(-1-sigma).

This follows by setting q'=c^2q. Applying it with c=sqrt(2)l and
c=sqrt(2)L proves exactly the constants lambda_pair and Lambda_pair in
CPC1.3. They are structural and uniform in the LTB baseline cutoff a.
This remains true when the maps switch from linear to tail transport at a.

The resulting scalar difference generator is even and stable comparable.
It is not a single-coordinate decomposition of the two-particle jump
generator. That decomposition is unnecessary for a test of V_1-V_2.
Correlated Gaussian marks would not support the convolution step, and
the candidate correctly excludes that case.

## CPA3. The CPL critical-cusp input reconstructed

For the CPL kernel, the deficit P_e(A)=H_e(0)-H_e(A) is nonnegative.
Extending its z integral to (0,infinity) and setting z=|A|u bounds it
above by C|A|^sigma. The remaining integrand behaves as u^(sigma-1)
at zero and u^(sigma-3) at infinity, so it is integrable precisely in
the required range 0<sigma<2. Restriction to z in [|A|,2|A|] gives the
uniform lower bound c|A|^sigma when e<=|A|<=r_0<=1/2.

Differentiating the regularized integrand gives
`|H_e''(A)|<=C(e+|A|)^(sigma-2)` near the cusp and a uniform bound away
from it. Thus, with r=e+|A| and a structural large M, on
`Mr<=|w|<=r_0/2` both receiving arguments A+w and A-w lie in the
lower-deficit region and have magnitudes comparable to |w|. Choosing M
large enough absorbs 2P_e(A), giving

    H_e(A+w)+H_e(A-w)-2H_e(A)<=-c|w|^sigma.

Integration against the lower stable kernel bound produces the negative
logarithm. The possible positive part on |w|<=r/4 is paid by the
second-derivative bound and the finite integral of w^(1-sigma). On
`r/4<=|w|<=Mr`, the deficit upper bound gives C_M r^sigma, whose stable
integral is bounded. Beyond the fixed outer annular radius, boundedness
of H_e and the finite stable tail suffice. If r is bounded below, a
fixed-radius split gives the same bounded error. This reconstructs CPL3
without imposing a false sign near resonance.

CPL3 is written for the sum of two scalar kernels. To apply it to K_pair,
one may decompose K_pair into two equal halves and apply that statement
with bounds lambda_pair/2 and Lambda_pair/2. The harmless factor two is
absorbed into CPC's unspecified structural c,C. Thus the asserted scalar
negative-log estimate follows with the correct dependence and sign.

## CPA4. CPC2: nonlinear conditional event update and spatial mixing

At a fixed smoothed spatial point, let pi be the pre-event posterior and
m its mass. A full q event does not move positions and therefore preserves
m. Conditional iid means that two independent draws from the post-event
posterior are obtained from two independent pre-event posterior draws and
their independent Gaussian marks at the common q. Substitution into the
quadratic numerator of Phi_e gives CPC2.1 exactly.

This is the finite difference of the nonlinear conditional-law entropy.
It is not its first variation under an unconditional independent-particle
generator. For each fixed pre-event pair, CPC1 supplies a scalar stable
comparable difference kernel, to which the reconstructed CPL3 estimate
applies. Averaging over the pair posterior gives CPC2.2 after clock
compensation.

At fixed e, H_e is a bounded C2 velocity test. The small-q averaged
increment is O(C_e q m), since the difference increment is centered and
has second moment at most 2L^2q. The large-q tail has finite rate and H_e
is bounded. Hence these clock compensator integrals are absolutely
integrable. The conditional pre-event law is adapted to the clock, as in
the actual LTB construction; no raw measurable-process limit is used.

After positive spatial convolution, the posterior includes a latent
original position. Draw that latent position independently for each of
the two source samples. Each sample then uses its own frozen original
map, and all bounds in CPC1 remain uniform. Averaging these positive
comparisons over the latent source states preserves them. This proves
the convolution assertion without moving a coefficient through the
convolution or falsely replacing it by a common unsmoothed value.

Conditional iid here uses the identical own-state/own-path rule and the
independent initial states and marks specified in LTB/BCK. The density
comparison for arbitrary frozen maps by itself would not establish that
product property for a rule depending on the whole ensemble.

## CPA5. CPC3: bounded clock death and the conditional LlogL outcome

BCK kills at the first q>1 clock event. Given the clock, its survival
indicator is deterministic and takes only values zero or one, so the
conditionally surviving law retains the exact product interpretation.
At a full q event both pre- and post-event entropies lie in [0,m/sigma].
Deleting q>1 therefore changes the compensator by at most Q_*m/sigma.
The actual death sends the whole entropy to zero and is favorable.
This is the correct finite-event calculation; no infinitesimal local
mass-normalization formula is being used.

For retained q<=1 events, each increment is centered conditional on its
source state and q. The pair difference therefore has zero mean. The
linear pair test has zero retained collision drift and killing term
-Q_* times the test. The retained second-moment rate is finite because
`integral_0^1 q nu(dq)<infinity` and the maps have Lipschitz bound L.
The BCK pressure estimate consequently applies to these conditional laws.

For completeness, the CPL density interpolation is also sound. The
function `u -> (1/2)log_+(1/u)` is convex, so

    E log_+(1/|V-W|)>=(1/2)log_+(1/(2S_v)).

For m>=1 and small S_v, use
`log m=log(mS_v)+log(1/S_v)<=mS_v+log(1/S_v)`.
For large S_v use m^2S_v, and for m<=1 use m. This yields

    m log(1+m)<=C[m E log_+(1/|V-W|)+m^2S_v+m].

If the expected signed physical transport has the stated uniform upper
bound, bounded entropy endpoints and CPC2.2 bound the integrated regularized
logarithmic source. Monotone convergence as e decreases, followed by the
pressure estimate, proves the conditional-clock averaged LlogL bound.
Jensen for the convex function m log(1+m) gives the same bound for the
unconditional physical spatial density. The standard split at density R
then gives `integral_E m<=R|E|+C/log(1+R)`, a uniform occupation modulus.
Positive spatial smoothing and its removal require the same uniformity
specified in the candidate and the referenced bridge.

Renewal is conditional on uniformity over all admissible restart states,
time offsets, horizons, and actual cutoff families, as made explicit in
BCK. A fresh conditional-iid ensemble may be used at each restart; a
mark-dependent common spatial exit is not inserted into the entropy proof.

The signed physical transport bound remains unproved. CPC validly reduces
the common-clock collision calculation to two copies and a logarithmic
source; it does not supply the missing transport estimate or settle the
original target.
