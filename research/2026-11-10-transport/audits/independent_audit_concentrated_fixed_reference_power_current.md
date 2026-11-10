# Independent audit of the concentrated fixed-reference power current

Date: 2026-11-10 UTC. Auditor: /root/old_prior_current.
Verdict: **NO_GAP_FOUND in the stated frozen-current scope**.

Exact audited source:
notes/concentrated_fixed_reference_power_current_diagnostic.md,
blob 36c0e1aa2777178d787ba37574583f1f8332a8d8 (**CRD**).

The complete CRD source was read. The complete SFR v2
0f7147e2882bfee47f10c80b645d672b03ada6af and BRP
eac97c5503aef4ae3a4c8e34e9c179c865c9896e were read; the
TBC source f23d3bc7796fb18dc49b423d1a43ad40fd456cfc was
re-read in this audit sequence. The checks below reconstruct the
full tangent and all-mark limit. No numerical computation was used.

## 1. Exact frozen physical/copy tangent

At incoming V=0 the natural ratio is exactly
g(w)/g(0)=ell(w). Since the literal immutable bit is I(X) and
the common row is q_0+(q_1-q_0)I(X), every incoming state of
color i has coefficient q_i. A velocity jump changes the copied
output by tau w without changing the bit. Thus its reverse
physical density tangent is -q_i L_tau P_i; TBC's independent
copy contributes +A_0 L_tau P_i. This proves CRD1 with the
whole physical tail retained.

This is one common measurable increment-even original row.
Its dependence on the deterministic spatial bit does not mean
the law is selected separately by the hidden tag. No actual
positive-age history is claimed.

## 2. The reference tangent is complete

For r=Q/P, BRP gives
partial_(P_i)Psi=h_i f-H_eta r f' and
partial_Q Psi=H_eta f'. The literal reference is
Q=cP+(1-c)K*P, hence dotQ=c dotP+(1-c)K*dotP.
Combining c dotP with the raw color variations gives precisely
h_i f-H_eta(r-c)f' in CRD3, plus its displayed convolution
reference term. The c dotP contribution is not lost.

For each fixed eta>0 all raw color derivatives are bounded.
The independent reference coefficient H_eta f' is bounded
uniformly even as eta tends to zero, since H_eta<=4^(-p),
r>=c, and f'=gamma a r^(-a-1).
These are the exact bounds used later.

## 3. General-H first-order SFR coefficient

Writing P_1=P/2+epsilon Pg, P_0=P/2-epsilon Pg,
and qbar=(q_0+q_1)/2, direct algebra gives
dotP=(A_0-qbar)L_*P-Delta epsilon L_*(Pg), and
dotP_1-u dotP=-Delta L_*P/4+O(epsilon).
For the color entropy,
d int P H(u)=int H(u)dotP+H'(u)(dotP_1-u dotP).
The zeroth mass term integrates to zero and H_eta'(1/2)=0.
Consequently its first-order term is
-Delta H_eta''(1/2)epsilon int g L_*P/4.

With P=1+B cos x and g=-cos x,
L_*P=-kappa_sigma B cos x, so the normalized circle integral
int g L_*P=B kappa_sigma/2. This yields exactly CRD5:
-H_eta''(1/2)Delta B kappa_sigma epsilon/8>0.
The derivative
-H_eta''(1/2)=2p(1-eta)^2 4^(1-p)
has the stated value and a positive lower bound for
0<=eta<=1/2. The complete density tangent, including its
negative concavity defect, was differentiated; no square
was omitted to obtain this sign.

On a compact neighborhood of u=1/2 the needed H_eta
derivatives are bounded uniformly for 0<=eta<=1/2.
Therefore the O(epsilon^2) remainder can be made uniform
on that eta range.

## 4. Compact literal-bit prototype

SFR Section 7's long-interval argument applies to the fixed
stable kernel k_* and its generator. Its relative derivatives
follow from the same bounded-jump plus smooth finite-jump
decomposition used in TBC: the stable tail itself has bounded
relative derivatives, the bounded-jump density has exponentially
decaying derivatives, and the one-jump term supplies a positive
polynomial lower bound.

The fractional duty cycle is uniformly between 1/4 and 3/4.
After convolution its posterior remains in that interval on
the WHOLE real line, including the tails. The weighted-cell
binary replacement has a zero integral in each cell.
Subtracting one translated kernel value per cell and using
relative derivatives bounds the discrepancy through two
derivatives by C(mesh) P globally. Thus the literal posterior
remains in one fixed interior interval.

The finite interval can first be chosen from the positive
linear coefficient, uniformly in eta. Epsilon can then be
chosen uniformly small, and finally the binary mesh.
This gives one fixed compact prototype with CRD6 and no
eta-dependent loss of its positive j_0. Initial densities
need not be smooth for this convolution-current calculation.

## 5. Exact finite missing Levy measure and signed inverse

The scaled tempered noise has Levy measure
A_0 int_0^1 (z -> sz)_#[ell(tau^(1/sigma)z)nu(dz)] ds.
The stable limiting noise replaces ell by one. Their difference
D_tau is a nonnegative FINITE measure. Its total mass is
A_0 int_0^1 ds int[1-ell(tau^(1/sigma)z)]nu(dz)
=C tau, because the pushforward by s does not change total mass.
The integrand is O(|z|^2) near zero before scaling and the stable
tail is integrable. This verifies CRD8, including its factor.

The exponent difference is exactly that of the compound-Poisson
law exp_*(D_tau). Consequently
k_*=tilde k_tau * CP(D_tau).
The series
M_tau=e^(lambda_tau) sum_(n>=0)(-1)^n D_tau^(*n)/n!
is a finite signed measure, and Fourier transforms or the
convolution exponential show
CP(D_tau)*M_tau=delta_0.
Its total variation difference from delta_0 is at most
e^(2lambda_tau)-1=O(tau).
This proves CRD9 without incorrectly treating M_tau as positive.

Stable k_* and its fixed derivatives are in L1 and bounded.
L_*k_* is in L1 by the small-mark second-derivative and
large-mark mass split. Hence convolution with M_tau gives
the asserted strong kernel convergence, including after L_*.

Independently,
(Lscr_tau-L_*) is the finite signed jump operator of
[1-ell(tau^(1/sigma)z)]nu(dz), of total mass O(tau).
Its L1 operator norm is at most twice that mass. Combining
these two estimates proves the O(tau) L1 convergence of
the ENTIRE signed density tangent in CRD10. No receiving
annulus is dropped.

## 6. Scaling, background, and full-reference limits

Changing w=tau^(1/sigma)z gives the factor tau^(-1)
in the generator. With output scale a_tau this is exactly
the prefactor (a_tau tau)^(-1) in CRD7.

For a fixed smooth background beta_i,
translation of its second derivative gives
||L_tau beta_i||_1<=C int min(tau^2|w|^2,1)nu(dw)
=C tau^sigma. Convolution cannot increase this norm.
The same argument applies to the fixed smooth K, proving
CRD12 and CRD13. Thus the full independent reference tangent
is O(tau^sigma), not an unrecorded singular remainder.

At active output y=a_tau z, the background contribution
after multiplication by a_tau/m_tau tends to zero, while
S=K*P is bounded by ||K||_infinity. Positivity of p^*(z)
therefore gives r_tau(a_tau z)->c and
u_tau(a_tau z)->u^*(z) at every fixed z.

For fixed eta, the full local derivative coefficient in CRD3
is bounded and converges to f(c)h_i(u^*).
Pair it with the L1-convergent signed tangent from CRD10:
first remove the L1 error, then use dominated convergence
against |L_*p_i^*|. This is a valid whole-space argument.
It proves CRD15 while retaining far receiving outputs and
their interaction with the backgrounds.

The backgrounds and independent reference vanish after
multiplication by tau/m_tau. Hence the resulting positive
limit is the COMPLETE signed potential tangent, with all
reference terms and the physical/copy subtraction included.

## 7. Quantifiers and native limitation

CRD15 is proved for every fixed eta>0. Its subsequent
eta_n down to zero, then tau_n sufficiently small diagonal
is legitimate because CRD6 is uniform in eta.
It does not prove a prescribed quantitative eta(tau) rate,
and the source explicitly makes no such claim.

The derivative is a tangent at each separately selected
frozen prior. It is not the derivative of the family of
snapshots, so the nonintegrable positive scale does not
contradict boundedness of the potential along an actual path.

The single block violates the actual positive-age power
concentration theorem PTC. The source states this explicitly.
The small-ball transfer through GSR and the count-weighted
mixture uses bounded product-start likelihood and Holder,
rather than applying the original even-row theorem directly
to the transformed non-even law.

Accordingly the verdict certifies the frozen fixed-reference
diagnostic and its stated exclusion of a universal pointwise
current bound. It does not certify a native counterexample,
a prescribed regularizer rate, or any target resolution.

HSR's v1 source cited by CRD has since been preserved and
clarified as v2 ac8b718cba3b10c30a065b11cb26356039796d72.
That revision only distinguishes the birth-moment exponent
from the reference-tail exponent. CRD13 is proved independently
in CRD, so no result here depends on that notation clarification.
