# Independent audit of union-costate concavity and spatial averaging

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Candidate: `notes/duality_union_costate_velocity_concavity_and_spatial_average.md`,
exact Git blob **fcca89154a3e20d23530560847576b2d00263626**.
Verdict: **NO_GAP_FOUND in the stated fixed-data union-value and
uniform-sublinear large-box scope**.

I read the complete candidate, UCO and FPO, and authored GOC/CHR
and the single-split observation. This review independently checks
the written dynamic-continuation and kinetic-flight combination,
not those earlier shared observations as separate discoveries.

## 1. Fixed finite continuation and midpoint concavity

At fixed upper rate, annulus and classical box, the Bellman
Hamiltonian and running source are bounded. The backward mild
equation gives interior continuity: its short initial-age part
has bounded cost tending to zero; replacing the killed baseline
by the free one during that short interval loses at most its
bounded value times the small exit probability from an interior
compact. The remaining positive-age free convolution is
continuous. The same common-future-time representation handles
time continuity even for bounded measurable running time data.
No modulus uniform in the finite upper rate is claimed.

One first-accepted symmetric bump split followed by two separately
chosen finite continuations belongs to one finite history class.
Their maxima of rates and union of annuli suffice. The continuations
are fixed before shrinking the bumps and increasing the split
rate. Their continuity and the literal full-height telescope
therefore give V2. The values then increase to the same fixed-data
union value; no newly optimized reward enters this passage.
Local bounded midpoint concavity is ordinary concavity on each
convex interior velocity fibre.

## 2. Large-box slope and genuine baseline flight

Under V3, the concave function's two endpoint secants at distance
comparable to R bound every interior supergradient by
C R^(beta-1). This proves V4 for all indicated pairs, without
a native height derivative estimate.

The baseline kinetic process has V_h=v+L_h and
X_h=x+h v+int_0^h L_s ds. Its subcritical moment bounds give V5
with the correct factor h|v|^beta. When the source box contains
the radius-R phase box, an actual exit requires a stable maximal
excursion of order R from each fixed starting compact. Integrating
its sigma-tail at exponent beta yields the stated
C_h R^(beta-sigma), paying both the true exit receiver and the
subsequent free endpoint. No killed/free identification is made
without this error.

On the safe endpoint event V4 permits replacing V_h by v_0.
The complementary event has the same subcritical tail price.
The remaining truncated first moment has the three displayed
forms at sigma>1, sigma=1 and sigma<1. Multiplication by
R^(beta-1) sends every one to zero because beta<min(1,sigma).
Thus V6 is valid also when the untruncated first velocity moment
is infinite.

## 3. The spatial kernel and scope

After velocity replacement, only the marginal of int_0^h L_s ds
remains. Its characteristic exponent is the velocity stable
exponent times h^(sigma+1)/(sigma+1), giving the displayed
spatial scale. Setting v=(x'-x)/h converts the running source
price exactly into
h(1+|x|^beta)+|x'-x|^beta h^(1-beta).
At each fixed h this cruise velocity is bounded before R grows.
This verifies V7 and the stated order of limits.

Averaging over h in a compact positive interval produces a true
space-time smoothing kernel, so weak convergence can be used for
the lower bound. The direction remains one-sided. The note does
not provide an upper anchor trace, remove the running height
price, or identify the additive reference with the changing
native occupation. Those limitations are mathematically real
and explicitly retained.
