# Independent audit of the local dyadic additive Holder upgrade

Date: 2026-11-03. Auditor: /root/communication.
Verdict: **NO_GAP_FOUND in the stated local approximation scope.**

Audited in full:
root_local_dyadic_additive_holder_upgrade.md,
d9d72ba92d94f6f17b1a8e6c1a011084a4dd6b5c.
QHT was previously audited independently in
6271a236199587abe9b19985e4d8fc89f0e492a2.

This audit specifically checks the localization debt that prevents
an unqualified whole-space semigroup argument from being used on
the original local cylinder.

## ADH1. Weighted absolute derivative tails are actually proved

QHT's normalized small-mark density has uniform Schwartz seminorms.
The normalized large-mark endpoint is a compound Poisson sum of
marks (-r w,w), r in [0,1]. Its p-th moment is uniformly finite
for each 0<p<sigma. For p<=1 use subadditivity; for p>1 use the
displayed power-of-count inequality and the finite Poisson moments.
This applies to the deterministic time-dependent mark distribution.

Convolution gives
\[
 \int(1+|y|^p)|\nabla(p_{\rm small}*\mu_{\rm large})(y)|dy
 \le C_p\left[
     \int(1+|y|^p)|\nabla p_{\rm small}(y)|dy
       +E|Y_{\rm large}|^p\|\nabla p_{\rm small}\|_1
 \right].
\]
Thus QHD5 is a bound on ABSOLUTE density derivatives, not merely
on endpoint probability tails. It needs no physical first moment
when sigma<=1.

For incoming phase in U_0 and endpoint outside U_1, the fixed
velocity margin, or the fixed position margin after subtracting
the small ballistic shift, makes the normalized displacement at
least c h^(-1/sigma). The weighted derivative integral therefore
gives the exact extra h^(p/sigma) factor in QHD6.

An incoming velocity change differentiates the payoff in the
direction partial_v minus h partial_x. Equivalently, the derivative
of its transition DENSITY is the negative of that terminal
differential. The sign is immaterial to QHD6's absolute bound;
both terms scale as h^(-1/sigma).

## ADH2. The local error is smoothed using the exact absolute-time evolution

The composition law for the same measurable-time additive reference
gives exactly
\[
 F_h(t)-F_{2h}(t)=R_{t,h}
   [G(t-h)-R_{t-h,h}G(t-2h)].
\]
No derivative of the time-dependent coefficient is taken.

The bracketed error is O(A h^delta) on U_1 and only O(M) globally.
Differentiating the outer kernel is legitimate for a bounded
Borel error. On U_1 its L1 derivative norm pays the small error.
Outside U_1 the weighted absolute derivative tail from ADH1 pays
the bounded error. Choosing delta sigma<p<sigma gives
\[
 |\nabla_v(F_h-F_{2h})|\le C A h^{delta-1/sigma},
\quad
 |\nabla_x(F_h-F_{2h})|\le C A h^{delta-1-1/sigma}
\]
on U_0. No derivative of u, G, or the error is used.

The local value bound follows separately from the two approximation
errors. QHT's comparison remains valid on the stated slightly
larger time buffer, so all adjacent intervals in this composition
stay inside the actual equation region.

## ADH3. The dyadic summation has no endpoint exponent loss

The approximation makes F_(h_j) converge uniformly to u locally.
For either coordinate direction, with kernel derivative exponent
kappa, each dyadic difference contributes at most
\[
              C A\min(h_j^\delta,r h_j^{\delta-\kappa}).
\]
Here kappa>delta: sigma<2 and delta<=1/2 give the strict inequality
even for the velocity direction. Splitting at h_j comparable to
r^(1/kappa), the fine size sum and coarse derivative sum both
give C A r^(delta/kappa). The coarse initial term has a fixed
structural gradient and is absorbed by the resulting exponent
less than one.

The product phase balls and intermediate point (x',v) preserve
the retained margins. This proves exactly beta_v=delta sigma and
beta_x=delta sigma/(1+sigma), without a logarithmic loss.

## ADH4. Time increments retain the genuine ballistic term

The one-step local approximation is used again at the actual
reference endpoint. Except on an event of probability C h, that
endpoint lies in U_0, where the equal-time estimates apply.
The complement is paid by boundedness.

Both exponents are below sigma. The actual additive moment
bounds give h^delta for the velocity noise and for the integrated
position noise. The bounded incoming velocity separately contributes
h^beta_x. Since beta_x<delta, this ballistic term determines the
claimed Euclidean time exponent. It has not been removed by an
unannounced change of coordinates.

All required times and phases lie inside the explicitly enlarged
buffers. No global equation or artificial postexit solution is used.

## ADH5. Consequences and limitations

For QHT the input is delta=1/2 and
A=C(1+sqrt B)(M+H). The strengthened Euclidean exponent is
sigma/[2(1+sigma)], and the equal-time velocity exponent is sigma/2.
The constants retain only the structural data and the stated
quadratic budget.

The abstract local principle is valid for any separately established
error A h^delta, 0<delta<=1/2. It does not supply such an approximation
for a general measurable original row. In particular, applying it to
a reference-Kato law still requires the uniform-in-start likelihood
and local comparison proved in KQH.

No gap was found in the local tail, semigroup, summation or time
steps. The unrestricted target remains outside the theorem's
additional coefficient premise.

