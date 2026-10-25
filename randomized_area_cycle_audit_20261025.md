# Audit of the randomized reset/doubling area cycle

Date: 2026-10-25. Reviewer: `/root/signed_flux`.
SOURCE: `randomized_area_cycle_20261025.md`
SOURCE_HASH: `8432b34cfa35d673fd4af5e20127168239548e27`
SCOPE: Whole RA1–RA4 auxiliary calculation, including bounded launch
randomization, logarithmic limit, full overshoots, fractional moments,
and inward/outward sign mixture. No full kinetic coupling or target
Holder claim is reviewed.
VERDICT: **NO_GAP_FOUND within the stated isolated-chain scope.**

## Reconstruction and normalization

At velocity 2^j u the total rate is 2kappa(2^j u)^(-sigma), so its
holding time is (2^j u)^sigma E_j with E_j exponential of rate 2kappa.
The type of the departing event is an independent fair reset/doubling
coin. Thus N has mass 2^(-n-1), is independent of the holding variables,
and the area is u^(1+sigma) sum_(j=0)^N c^j E_j, c=2^(1+sigma).
Reversing a finite iid list yields the mixture with W_n exactly; no
replacement by an asymptotic tail law is needed. The number of jumps
and absorption time are almost surely finite, although the area has
infinite first moment because c/2=2^sigma>1.

With p=1/(1+sigma), c^p=2. The proposed density of H integrates to
2(1-c^(-p))=1. At epsilon_m=c^(-m), multiplication by epsilon_m^(-p)
and reindexing n=m+k gives exactly the factor p 2^(-k) in RA2.3:
the factor 1/2 from the geometric law cancels the factor 2 in the H
density. Under t=h c^k, one has

    2^(-k) h^(-1-p) dh = t^(-1-p) dt,

so the intervals [c^k,c^(k+1)] tile (0,infinity) with no missing scale
factor. This verifies the bounded-randomization mechanism and the
coefficient in RA2.2.

## Integrability and limit exchange

Each W_n contains E_0 independently of the remainder and hence has
density at most 2kappa. In fact for 0<b<2kappa,

    density(W_n)(w) <= 2kappa exp(-b w)
                         E exp(b sum_(j=1)^n c^(-j)E_j),

and the last expectations are uniformly bounded by the convergent
product of exponential moment generating functions. This verifies the
uniform exponential density bound used around w=1/z. W has the same
bounds by the corresponding infinite convolution limit.

For small z, the split at W_n=1/(2z) yields O(z) on its lower side.
On its upper side the exponential density bound makes the transformed
logarithmic singularity integrable and exponentially small in 1/z;
in particular it is O(z). For z>=1, the interval around W_n=1/z has
bounded-density mass O(1/z), while outside that interval the logarithm
is bounded by a constant plus log z plus |log W_n|. The latter moments
are uniformly bounded: negative logarithms are controlled by W_n>=E_0,
and positive logarithms by the uniform first moment of W_n.

These bounds justify both the fixed-k limit W_(m+k)->W and the two
summable tails in k. The negative tail has ratio c^(1-p)>1 when k
increases, and therefore decays as k tends to minus infinity; the
positive tail is bounded by 2^(-k)(1+k). After summing, absolute
integrability of |log|1-z|| z^(-1-p) near zero, one, and infinity,
together with E W^p<infinity, justifies both substitutions and Fubini.
No overshoot event has been removed.

## Independent sign calculation

Let J_p=integral_0^infinity log|1-z| z^(-1-p)dz. Integration by parts
with a symmetric deletion about z=1 produces

    J_p=(1/p) PV integral_0^infinity z^(-p)/(z-1)dz.

The two deleted-boundary terms have difference O(delta |log delta|)
and vanish. Transforming the part above one by z=1/y gives

    PV integral_0^infinity z^(-p)/(z-1)dz
       = integral_0^1 [y^(p-1)-y^(-p)]/(1-y)dy
       = sum_(n>=0)[1/(n+p)-1/(n+1-p)]
       = pi cot(pi p).

Thus the sign is positive for p<1/2, zero for p=1/2, and negative for
p>1/2. Since p=1/(1+sigma), this agrees with the source's adverse
positive logarithmic drift for sigma>1 and favorable drift for sigma<1.
The sign is not reversed by the integration-by-parts convention.

For phi_beta(z)=|1-z|^beta-1, beta<p gives integrability at infinity
and summability of c^((beta-p)k). At zero its magnitude is O(z).
Differentiation at beta=0 is dominated by an integrable logarithm times
(1+z^beta0) for any fixed beta0<p. Hence the sufficiently small positive
beta sign assertion in RA3 follows. The critical sigma=1 case remains
only a zero leading logarithmic coefficient, as stated; no contraction
is inferred there.

The outward integral is pi/[p sin(pi p)]. Mixing with probability
theta therefore gives the exact numerator 1-theta+theta cos(pi p).
For theta=1/2 this is (1+cos(pi p))/2 and yields the strictly positive
coefficient (pi/2) E[W^p] cot(pi p/2). The stated threshold
1/(1-cos(pi p)) is consequently correct. It lies below one exactly
when p>1/2, equivalently sigma<1.

## Provenance and limitations

The reviewer had discussed velocity-return coupling obstacles and
negative velocity energies with the author, but did not participate
in deriving the perpetuity, randomized launch law, or cotangent limit.
This review independently reconstructed the entire displayed auxiliary
calculation from its frozen source. A numerical quadrature check was
attempted but its optional mpmath dependency was unavailable; no
numerical evidence is used in the verdict.

The initial inward launch, its budget and probability, unmatched
state-dependent residual jumps, confinement, and a full-state capture
construction remain excluded. The pure one-sided area law cannot be
silently substituted for an arbitrary-contrast target coupling. The
source states all of these exclusions explicitly. This audit supplies
no target-level resolution and no obstruction to noncoadapted terminal
overlap.
