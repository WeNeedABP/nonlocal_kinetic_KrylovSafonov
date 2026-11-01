# Independent audit of the terminal graph occupation entropy budget

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Source: `stable_diagnostic_terminal_graph_occupation_entropy.md`.
Verdict: NO_GAP_FOUND in TGE1--4 for the one constructed JFG law.
The entropy claims are correctly limited to wrapped focal marginals.

## Finite stages and their sum

Positivity of the exact JFG density and the additive L-infinity
contraction give ||rho_t||_infinity<=(1+epsilon)^n on stage n.
A probability density against normalized Haar measure has relative
entropy between zero and the logarithm of its supremum, so TGE2
follows without any comparison of negative entropy integrands.

The finite summation identity is

    sum_(n=1)^N n(h_n-h_(n+1))
       =sum_(n=1)^N h_n-N h_(N+1).

The geometric schedule makes the last term tend to zero and
sum h_n<=2h_1. This proves the stated frequency-independent
time-integrated entropy bound.

CTG bounds every initial-point law at the end of the additive wait
by C times Haar. The same actual future kernel preserves that
domination, so its stage density is bounded above by
C(1+epsilon)^n. Taking the logarithm of this supremum gives TGE4.
No unproved entropy contraction against a changing reference is used.

## Additive continuation

After T, the focal coordinate is Y=X-(t-T)V. Its independent additive
increment has the displayed multiplier with line direction (-r,1).
For the two parameters (l,uk), the integral
integral_0^1|l-zuk|^sigma dz is a positive continuous homogeneous
function away from the origin. Compactness gives the claimed
comparison with |l|^sigma+|uk|^sigma, including cancellation
directions.

The resulting Fourier bound separates the sums over l and k.
They cost u^(-1/sigma) and u^(-(1+sigma)/sigma), respectively,
giving the exponent 1+2/sigma exactly. Convolution with any
terminal probability preserves the supremum bound. The logarithmic
entropy bound is therefore integrable down to u=0, although the
density at u=0 itself is singular.

## Occupation and scope

At every deterministic t>0 except T, the wrapped focal distribution
is absolutely continuous. A null set in the real plane has a null
image modulo the lattice after splitting into countably many
fundamental cells. Thus wrapped absolute continuity implies
absolute continuity of the actual real joint law at those times.
The physical coordinate change has determinant one. Fubini then
gives full phase occupation absolute continuity, since {T} has zero
time measure.

This excludes every Borel velocity graph or nondegenerate receiving
velocity hyperplane from positive occupation for this particular
law. It does not extend to arbitrary stable-comparable laws and
does not control conditional source-label entropy. The distinction
from ISP's fixed unbounded time-density information separation is
correct: finite averaged marginal entropy alone is no such
conditional information cap.

