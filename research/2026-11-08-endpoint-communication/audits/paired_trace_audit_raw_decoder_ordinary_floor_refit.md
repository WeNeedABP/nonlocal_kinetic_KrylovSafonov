# Independent audit of the ordinary-floor physical refit

Date: 2026-11-09. Reviewer: /root/paired_trace.

CANDIDATE_VERSION: `../notes/raw_decoder_ordinary_floor_refit.md`,
Git blob `a835a7cfc77c27b65f89a61573fdab672f12a373`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent reconstruction from
actual source weights, componentwise measure domination, conditional
least squares, and the full four-face perspective identity. The complete
candidate was read and its hash checked. RTC was reread at
`63823e2abd360d50e506a018ab3124928fd72626`. The complete inherited BCM,
DCP and RSC sources were read at, respectively,
`207d3b3f9874271190e66aa64703f9c5b06465f9`,
`6c88008f3d3a873267e05a65e0797b460d89b969`, and
`b3e36907824075263398e3104cde262d2a70e309`.

SCOPE_CHECKED_AND_NOT_CHECKED: RPF1--RPF12 as actual-population identities,
the physical posterior-refit estimate, its explicit parameter diagonal,
and the stated inherited reset/current consequences. This audit does not
prove a copied decoder, remove the positive copy-information term, or
supply a target solution. The current identities retain RSC's admitted
local signed-flux realization when a full first moment is unavailable.

VERDICT: NO_GAP_FOUND in the stated auxiliary scope.

## 1. The floor preserves the actual paths and both source signs

Write the normalized exponential cohort weight as
\[
 Z_h(t)=e^{-t/h}+(\kappa h)^{-1}
                     \sum_{s\le t,\ \mathrm{source}}e^{-(t-s)/h}.
\]
Its exact differential is
\(dZ_h=-Z_hdt/h+dN/(\kappa h)\). Hence the mixture weight
\(W=\theta+(1-\theta)Z_h\) has continuous death
\(-(1-\theta)Z_hdt/h\) and a simultaneous age/velocity source increment
\((1-\theta)dN/(\kappa h)\). In a product with a phase test the last
increment multiplies the TRUE postarrival test value. This proves
RPF2, with neither source sign deleted. The common source total rate
\(\kappa\), even when its mark law depends on the incoming history,
preserves total and tag masses by predictable compensation.

At a velocity source \(X\) and the immutable tag do not jump. The spatial
birth measure is therefore exactly the old spatial measure. With
\(a=1-\theta\) and \(\rho=\theta\mu+a\nu_h\),
\[
 \frac a h(\mu-\nu_h)=\frac1h(\mu-\rho).
\]
This verifies the reaction coefficient in RPF3. It is \(1/h\), not
\(a/h\) when expressed in terms of \(\mu-\rho\). The phase source still
has each sign of mass \(aT/h\); only BCM's choice \(a=h\) makes that
clock uniformly finite. Holding \(\theta\) fixed in physical time and
copy horizon is necessary, as the candidate states.

## 2. Componentwise domination pays the old-weighted refit

The inequality \(\rho_i\ge\theta\mu_i\), for BOTH tags, gives a joint
measure domination on position and tag. The two posterior probabilities
are Radon--Nikodym derivatives, so no spatial density is needed. The
floor also makes the new posterior \(B\) defined \(\mu\)-almost everywhere.
For the old posterior \(b=E_\mu[I\mid X]\), conditional orthogonality gives
\[
 E_\mu[(B(X)-I)^2]
       =\int(B-b)^2d\mu+\operatorname{Risk}(\mu).
\]
Joint domination bounds this by
\(\theta^{-1}E_\rho[(B(X)-I)^2]
=\theta^{-1}\operatorname{Risk}(\rho)\). This is exactly RPF4.

For one common binary readout \(A_R\), squared loss equals classification
error. Its error under \(\rho\) is
\(\theta e_\mu+a e_\nu\), and the posterior minimizes squared loss.
Dropping the nonnegative old risk proves RPF5. The equal tag masses give
\(\mathcal E=\pi_1-\operatorname{Risk}\); therefore
\[
 |\mathcal E(\rho)-\mathcal E(\mu)|
       \le (1+\theta)e_\mu+a e_\nu.
\]
Time integration gives RPF6 with precisely the displayed factor
\(\theta^{-1}\). No original kernel or conditional physical row has
been reassigned in this argument.

RTC supplies \(e\le C(\alpha/h)^{1/2}\) at the chosen receiving radius.
For \(h=\alpha^r\), \(\theta=\alpha^u\), one has
\[
              \frac e{h\theta}
                    \le C\alpha^{(1-3r)/2-u}.
\]
This tends to zero for \(u<(1-3r)/2\). The additional requirement
\(\theta=o(h)\) is \(u>r\), possible exactly for \(r<1/5\). The example
\(r=1/10,u=1/5\) gives exponent \(3/20\), as stated. The total variation
comparison after any common observation follows from contraction of
colored total variation, but it does not control a nonlinear current.

## 3. The observed reaction and every face have the stated signs

For positive-copy observed densities, let \(p,p_1\) denote the old total
and tag-one densities, and \(P,P_1\) the mixture densities. Put
\(b=p_1/p\), \(B=P_1/P\). The reaction derivative of \(\int P_1^2/P\) is
\[
 \frac1h\int\{2B(p_1-P_1)-B^2(p-P)\}
     =\frac1h\{E-E_\theta-\int p(B-b)^2\}.
\]
It is therefore \(-(d_\theta+R_\theta)/h\), verifying RPF7. The copy
current is part of the genuine observed current and has not disappeared.

For \(\mathscr D=\partial_t-\partial_\tau\) and
\(w=e^{-\lambda_w(t+\tau)}\), \(\mathscr Dw=0\). Integrating
\(\mathscr Dd_\theta\) gives the physical final face minus the physical
initial face, minus the upper-copy face plus the lower-copy face. These
are exactly the four signs in RPF8. The seeded initial physical face
vanishes. The physical time-integrated estimate from Section 2 supplies
no estimate at the remaining arbitrary positive-copy faces.

At a common observation,
\[
 B_\theta-b=\frac{a n}{\theta p+a n}(B_h-b),
\]
so the multiplier lies in \([0,1]\) and \(R_\theta\le R_h\) with the SAME
old weight \(p\). The quadratic perspective is 1-Lipschitz in the colored
\(\ell^1\) mass: each of its two partial derivatives has magnitude at
most one. Thus \(|E_\theta-E_h|\le2\theta\). Subtracting the two exact
rectangle identities, retaining
\(h^{-1}\int w(R_\theta-R_h)\le0\), proves the one-sided RPF9 estimate
uniformly in the lower-copy face. Reversing that comparison would be an
unjustified removal of the refit difference; the candidate makes no such
claim.

## 4. The reset consequence has the correct mixture coefficient

RSC7 gives the normalized cohort expansion
\(n_i=p_i-a_h\operatorname{div}j_m^i+r_i\). Consequently the actual
mixture is
\[
 P_i=p_i-a\,a_h\operatorname{div}j_m^i+a r_i.
\]
Its first variation of information is \(a\) times RSC's variation.
The inherited positive comparison density and remainder estimate apply
uniformly for \(0\le a\le1\), because the perturbation is smaller than
the original normalized cohort perturbation. Inserting it into the
full rectangle identity gives RPF10 with coefficient \(a\), at a fixed
positive-copy rectangle or under the cited quantitative diagonal.

For \(m_{L,a}=-a^{-1}\chi(v/L)v\), the product \(a\mathcal W_m\) is
exactly \(-\mathcal W_{\chi_LV}\). At fixed \(a>0,L\), the mark support
and density are bounded, so a sufficiently small positive source rate
fits below the ACTUAL lower floor of the TSC law. For a vanishing ordinary
floor, \(a\ge1/2\) eventually; a single dominating bump and admissible
rate then work at each fixed \(L\). Their \(L\) dependence remains.

RSC's subsequent velocity-tail removal uses \(\sigma>1\) and yields
only the physical-current cancellation. The residual is
\(-\partial_\tau E\ge0\), because an extra independent stable spatial
convolution cannot increase binary information. No full first velocity
moment is inserted at \(\sigma\le1\), and no copied decoder is inferred.

## 5. The final diagnostic and the exact improvement

For a unit Cauchy observation at output \(y=2\), the old atom pair at
\(-1,1\) has posterior \((1/2)/(1/2+1/10)=5/6\). The second pair at
\(-2,2\) has posterior \(1/(1+1/17)=17/18\). Their mixture posterior is
a strict positive-density weighted average of these two distinct values.
It consequently differs from the old one on an open output interval.
The copied old-weighted refit is positive although the same physical
sign decoder is perfect for both input measures. This confirms exactly
the claimed measure/channel diagnostic; it is not an actual kinetic
counterexample.

The supported improvement is the payment of
\(h^{-1}\int R_\theta^{\rm phys}dt\) by the RTC raw physical decoder
and an ordinary-population floor. The missing step is still a paid
physical-to-copied current interface, or a communication argument that
uses the uncopied refit directly. The age death, source postvalues,
rectangle faces and positive copy-information term all remain visible.
