# A common count dominator permits a varying-age logarithmic fine budget

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: **VCF**.
Status: proved auxiliary same-law bridge under the explicitly cited native
CWF interfaces; independent audit requested. No heterogeneous-current
bound or resolution of the target is claimed.

LFB restricted its integrated logarithmic fine budget to a fixed source
age because changing that age changes the prior. CWF supplies a stronger
input than a separate uniform bound for each age: all the actual mixture
weights are dominated by ONE count-weighted original path measure.
Keeping that dominator inside the layer-cake argument permits a varying
source age. This joins LFB/GAC to BSC's paid source cancellation.

## 1. One dominating path population

Use exactly CWF's natural product-start law, original immutable bit I,
original observed birth coordinate s, true stopped live field F_c,
un-stopped phase continuation, and the same common birth restriction used
for the coarse face. Let N_c count its genuine constant-rate a resets.
The source-age h mixture has the actual path weight

\[
 W_h(c)=1-h+h e^{-c/h}
       +a^{-1}\sum_{S\le c}e^{-(c-S)/h},\qquad 0<h\le1/2 .
 \tag{VCF1}
\]

The deterministic bound is

\[
 0\le W_h(c)\le W_*(c):=1+N_c/a .
 \tag{VCF2}
\]

The domination is on the unchanged original path space. It neither
conditions the physical law on its count nor substitutes a new reset
process. The measure with weight W_* is used only for nonnegative
bounds; it need not solve the mixture's source equation.

CWF12 and CWF14, combined with their unweighted counterparts, give

\[
 \int_0^A E^g\!\left[W_*(c)
       |\theta_\alpha(s+c,X_c)-I|\right]dc\le C\alpha ,
 \quad
 \int_0^A E^g[W_*(c)|F_c-I|]dc\le C\alpha .
 \tag{VCF3}
\]

These are stronger statements than merely taking a supremum over fixed
h after an integral. They follow directly by expanding W_*=1+N_c/a.
The original classical and true-exit errors remain until their prescribed
fixed-alpha passage. In particular the extension of N beyond the true
exit has exactly CWF's vanishing count-weighted exit error.

Retain the common deterministic normalized spatial modulus

\[
 |\theta_\alpha(t,x)-\theta_\alpha(t,y)|
 \le e^{C_1\alpha}|x-y|^{\alpha/(1+\sigma)}.
 \tag{VCF4}
\]

The same fixed count moments and natural endpoint velocity moments used
in CWF give, for some fixed beta>0,

\[
 \sup_{0\le c\le A}E^g[W_*(c)|V_c|^\beta]\le C,\qquad
 \sup_c E^g W_*(c)\le C .
 \tag{VCF5}
\]

For example choose any 1<p<d+sigma and apply Holder with a count moment
large enough that the required velocity moment is still below d+sigma.
Here d+sigma>1. The TBC copy has a positive beta moment with
E|W_tau^copy|^beta <= C tau^beta for tau<=1. Thus the correlated
ballistic displacement bound remains uniform under every W_h<=W_*.

## 2. Layer cake with an arbitrary deterministic varying age

Fix L in [L0,2L0], 2L0<=A, and c=L-tau. Let h=h_alpha(L,tau)
be ANY measurable deterministic choice in (0,1/2]. Its dependence on L
and tau is allowed; no path-dependent selection is made. At this exact
prior observe

\[
 (s,O),\qquad O=X_c+\tau V_c+W_\tau^{copy}.
\]

Define the homogeneous immutable and live Brier risks B^I_h and B^F_h
using the posterior under that actual weight W_h(c). Their dependence on
L and tau is suppressed below. No mass or birth fiber is divided out.

Let tau=e^{-z}, z0<=z<=c_*/alpha, and use LFB's two theta level sets at
heights epsilon_z=alpha z/[16(1+sigma)] and 1-epsilon_z. Their separation
is at least C e^{-z/4}. The nearer-set classifier therefore gives

\[
 \begin{split}
 \overline B^I_h(e^{-z})
 &\le C\int_{L0}^{2L0}
    E^g\!\left[
      W_{h_\alpha(L,e^{-z})}(L-e^{-z})
      1_{\{|\theta_\alpha(s+L-e^{-z},X_{L-e^{-z}})-I|
                    >b\alpha z\}}\right]dL
       +C e^{-b_1z}.
 \end{split}
 \tag{VCF6}
\]

The displacement estimate uses VCF5 on the same correlated latent law.
The varying prior is still present in VCF6. Apply VCF2 BEFORE Tonelli,
then change variables c=L-e^{-z}. The age interval is contained in
[L0/2,2L0]. The entire bad-level integral is at most

\[
 \begin{split}
 &C\int_{L0/2}^{2L0}
 E^g\!\left[
 W_*(c)\int_{z0}^{c_*/\alpha}
    1_{\{|\theta_\alpha(s+c,X_c)-I|>b\alpha z\}}dz\right]dc\\
 &\qquad\le {C\over\alpha}\int_{L0/2}^{2L0}
 E^g[W_*(c)|\theta_\alpha(s+c,X_c)-I|]dc\le C .
 \end{split}
 \tag{VCF7}
\]

Every term under Tonelli now belongs to ONE h-independent path measure.
Consequently

\[
 \boxed{\displaystyle
 \int_{z0}^{c_*/\alpha}
       \overline B^I_{h_\alpha(\cdot,e^{-z})}(e^{-z})\,dz\le C.}
 \tag{VCF8}
\]

The same follows for B^F. Indeed conditional expectation on each actual
prior and the 1-Lipschitz property of u(1-u) give

\[
 |B^F_h-B^I_h|\le E^g[W_h(c)|F_c-I|].
\]

Its z integral is bounded, using VCF2--3 and the common physical strip,
by C alpha(c_*/alpha). Thus

\[
 \boxed{\displaystyle
 \int_{z0}^{c_*/\alpha}
       \overline B^F_{h_\alpha(\cdot,e^{-z})}(e^{-z})\,dz\le C.}
 \tag{VCF9}
\]

This does not derive a time derivative of a varying-age population.
It is only its integrated fine-face estimate. Its exact dynamics must
still be taken from BSC or established separately.

## 3. The immutable-bit current joins BSC without a source amplifier

For the current use the immutable bit I, so BSC's exact colored
birth/death cancellation applies directly. This choice avoids claiming
that its source estimate automatically holds for the live-field colors.

Set, for fixed M>=1,

\[
 h_\alpha(\tau)=\varepsilon_\alpha\tau^M,\qquad
 0<\varepsilon_\alpha\le1/2,\quad 0<\tau\le L\le1 .
 \tag{VCF10}
\]

Let T^I_h denote the COMPLETE passive Brier current of the actual
natural physical row minus the actual TBC copy row, evaluated under this
current mixture prior. All physical reset marks remain in that row.
BSC22--25 give the exact current with additional source/age terms
S_h+h' partial_h B_h, whose absolute value is at most

\[
 C h_\alpha(\tau)/\tau+2|h_\alpha'(\tau)|
       \le C_M\varepsilon_\alpha\tau^{M-1}.
 \tag{VCF11}
\]

The birth vector is the TRUE ordinary-law spatial/tag marginal times
the reset receiver eta. It is not the mixture's spatial marginal.
Both the auxiliary birth and death terms are present. The estimate
uses their observed cancellation and the same current posterior.
There is no B_h/h clock.

If D_common^I is BRCI's structural common square, put

\[
 H_h^I=T_h^I+\tfrac12D_{common}^I.
\]

This is exactly the retained-half Brier residual for the immutable
field. The other half remains favorable. Therefore

\[
 dB_h^I\le
   [H_h^I+C_M\varepsilon_\alpha\tau^{M-1}]\,d\tau .
 \tag{VCF12}
\]

At a classical prelimit retain every additional original approximation
and exit term, then remove it at the fixed positive minimum copy floor
and fixed epsilon_alpha. VCF12 introduces no derivative of q or theta.
There is no live-field cross in this immutable-bit identity.

At c=0 the exact weight W_h(0)=1. Hence the positive product-birth coarse
risk is exactly unchanged for EVERY h_alpha(L), including ages tending
to zero with alpha. The estimates above do not claim that h-dependent
covariances equal source covariances or ordinary-law covariances.

## 4. Exact conditional GAC interface on the varying mixture

Suppose a NEW same-prior estimate proves

\[
 H^I_{\alpha,L}(\tau)d\tau
 \le[A_{\alpha,L}(\tau)+\Gamma(\tau)]
                B^I_{\alpha,L}(\tau)d\tau+de_{\alpha,L}(\tau),
 \tag{VCF13}
\]

where A>=0 has uniformly bounded or uniformly tight total horizon
clocks, e is nonnegative, and all posteriors and senders are those of
VCF10. This inequality is OPEN.

Use GAC's nondecreasing amplification
G(z)=exp(int_{e^{-z}}^{tau0} Gamma(tau)dtau), extended by a fixed
bounded value on the coarse strip, with

\[
 \int^\infty {dz\over G(z)}=\infty.
\]

Take its deterministic cap

\[
 Z_\alpha=\min\{\alpha^{-1/2},
       \inf\{z:G(z)\ge\alpha^{-1/4}\}\},\quad
 \tau_{\min}=e^{-Z_\alpha},
 \quad \varepsilon_\alpha=\sqrt\alpha .
 \tag{VCF14}
\]

A harmless endpoint adjustment or the equivalent cap stated in GAC
keeps G(Z_alpha)<=alpha^{-1/4}; G is continuous when Gamma is locally
integrable. In particular Z_alpha tends to infinity. Fix all these
parameters before the classical/exit limit.

The full location-weighted source/age payment on [tau_min,L] is

\[
 \begin{split}
 \int_{L0}^{2L0}\int_{\tau_{\min}}^L
 G(\log(1/\tau))\,C_M\varepsilon_\alpha\tau^{M-1}d\tau\,dL
 &\le C_M\varepsilon_\alpha G(Z_\alpha)
 \le C_M\alpha^{1/4}\longrightarrow0 .
 \end{split}
 \tag{VCF15}
\]

No assumption about an unweighted error's survival through comparison
is made. The remaining required error premise is exactly
int_L int G(log(1/tau)) de ->0.

Now VCF8 replaces LFB's fixed-age budget in GAC's reciprocal-weight
averaging proof. That proof forces the positive coarse face to zero
under VCF13 and its error premise. Tight A clocks are handled by its
ONE good horizon set, chosen above the common minimum floor, without
conditioning the physical law. In the specific coefficient-one case
Gamma=1/[tau log(e tau_*/tau)], this is the corresponding LFB endpoint
criterion with a fully paid varying-age source.

Thus the fixed-age restriction of the logarithmic fine budget is removed
for this specified family. The unpaid native heterogeneous current in
VCF13 remains. Since Xi_h approaches the ordinary population as h
decreases, this bridge does not assert that a short age itself improves
that current.

## Exact sources and audit scope

All sources below are from initial main commit
0694a20196ec0978d1de913310c95913aa6f8861.

- CWF: notes/native_count_weighted_fold_and_uniform_mixture_fidelity.md,
  41e902b8db9f8a77f6255e2abbb16c97e4156c9e; its audit
  audits/transport_audit_native_count_weighted_fold.md,
  c069203ce56402fc11bf375d545d49fe03fa2772. Both are under
  research/2026-11-10-transport/. The audit explicitly checks the
  h-independent count domination; VCF uses its original count-weighted
  interfaces, including the sharp CPB overshoot premise.
- LFB: integrated_logarithmic_fine_budget_and_critical_clock.md,
  c70dd6a3dca90da8b3718f11048982872a779bbe.
- GAC: integrated_fine_budget_and_general_amplification_criterion.md,
  369338011ea2f0a62edd4920776cbb9245f73264.
- BSC: ballistic_recent_source_cancellation_and_full_mixture_current.md,
  88882729ae4723847f06e644d59d3a4c33dbae9e.
- BRCI: bounded_reference_exact_current_and_native_closing_interface.md,
  f2cdcb0798bb547a06b8761f67ddaaaa61b6386a.
- CBF: correlated_ballistic_log_trace_and_polynomial_fine_floor.md,
  938529b7a5bb5f0cd8a5a514b8c591de0e652fa2.
  These five note paths have the same research/2026-11-10-transport/notes/
  prefix. TBC's original copy and all full natural-row tails are retained.

VCF does not re-prove CPB's native inputs. If their construction changes,
VCF3--5 and the fixed normalized spatial modulus are the precise premises
to recheck. The new argument is common domination before logarithmic
layer cake and its exact source-amplified combination with BSC/GAC.
