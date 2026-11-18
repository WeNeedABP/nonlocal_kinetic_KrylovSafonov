# Independent review of bounded-slope prior transport

Reviewed on 18 November 2026. The source is BPT29 v1, Git blob
**8d8c15e56bdb8dc5bcac42842ee35f97585f05f1**. Verdict
**NO_GAP_FOUND** for the complete original-mark inequality (4) and the
positive-floor endpoint comparison (5) on the stated conservative
laws. [Frozen note](../notes/native_bounded_slope_prior_transport.md)

## Tilted derivatives and the full physical source

Let \(b=e^ay\), \(r=b/x\), \(u=b/(x+b)\), and
\(\phi(r)=1-(1+r)^{-\beta}\). The perspective \(x\phi(b/x)\) is
concave and homogeneous. It vanishes continuously on both axes by
\(0\le V\le\min(x,\beta b)\). The derivatives in the tilted density
coordinates are
\[
 V_b=\beta(1-u)^{1+\beta},\qquad
 V_x=1-(1-u)^\beta(1+\beta u).
\]
In particular \(0\le V_x\le1\) since \(\phi(0)=0\) and
\(\phi(r)-r\phi'(r)\ge0\). Conversion to original coordinates gives
\(0\le V_y\le\beta e^a\). Subtraction leaves exactly
\(G(u)=(1+\beta)(1-u)^\beta-1\), while
\(b V_b=\partial_a V=\beta x u(1-u)^\beta\).

At any fixed block mark the two tilted color fluxes have opposite
deviations \((-W^w,W^w)\) from the common row, where
\(W^w=xu(A_1^w-A_0^w)\). Pairing their centered physical generator
with the two gradients gives
\(+\frac12\int W^w\Delta_w^2G\,\nu(dw)\,dz\). This derivation uses
the increment-even row at its own sender and the true receiving
shifts. The structural baseline cancels in the coefficient difference.

With \(s=\log(b/x)\) and \(\psi(s)=(1+e^s)^{-\beta}\),
\[
 \psi'=-\beta u\psi,\qquad
 \psi''=\beta\{\beta u^2-u(1-u)\}\psi .
\]
SKR's first two marked-direction derivatives of \(s\) and bounded
local shift comparisons yield
\(|\Delta^2_wG|\le C_\beta\eta^2(1-u)^\beta\) for \(\eta\le1\).
For an outer receiver with odds \(r'\), the bound \(r'\ge r/D_\eta\)
gives \((1+r)/(1+r')\le D_\eta\) with
\(D_\eta=C(1+\eta)^{2M}\). The constant term in \(G\) disappears from
the second difference. This bounds its outer absolute value by
\(C_\beta(1+\eta)^{2M\beta}(1-u)^\beta\).
The radial integrals are finite because \(\sigma<2\) in the core and
\(2M\beta<\sigma\) in the tail. Dilation contributes \(h^{-1}\).
Consequently the covariance debit in each block is bounded by
\(C_\beta h^{-1}\int\partial_a V\), with the division by the fixed
positive \(\beta\) included in \(C_\beta\).

The common-row receiving tangent term is nonnegative by homogeneous
concavity. FRA's two nonnegative physical oblique productions dominate
the auxiliary derivative because their coefficients are \(\lambda/4\)
and the respective auxiliary coefficients are \(\lambda b_1/4\) and
\(\lambda/4\). This proves (4) after summing the original block axes.
The kernel estimates remain valid on a correlated positive input
because a marked-direction derivative acts in one factor of the
tensor observer. Applying the physical inequality still requires the
actual forward balance. A genuine sink costs its original-density
gradient debit, or its actual secant at a mass atom, with the slopes
already computed.

## Transport sign and endpoint interpretation

With \(A=C_\beta k\), (4) says that
\((\partial_t-\partial_h+(A/h)\partial_a)\mathcal V\ge0\).
On its forward characteristic both \(t+h\) and \(a+A\log h\) are
constant. Thus the final prior is \(a_0+A\log(H/h_0)\), and the
endpoint value is bounded **below** by the initial value in (5).
For the weak form, integrate fixed-prior inequalities over compact
prior intervals and integrate the prior derivative by parts. The
characteristic change of variables has unit Jacobian and converts
the inequality into a nonnegative time derivative. On a positive
floor the conditional densities are \(L^1\)-continuous, the density
slopes are uniform on compact priors, and
\(\partial_a V\le\beta x\). The almost-everywhere line comparison
therefore extends to the stated individual endpoints on the
conservative continuous-marginal strip.

For the endpoint size, the same axis bound gives
\(\int V_{\beta,a_f}\le\max(1,\beta e^{a_f})\int\min(x,y)\).
At \(h_0=e^{-\sigma z}\), the shift can therefore contribute
\(\exp(\sigma C_\beta k z+O(k))\). The stated separated-overlap
hypothesis provides \(C^k e^{-ckz}\) with its own constant \(c\).
Comparing these constants or obtaining a smaller native accumulated
speed is still necessary. A population with actual physical removal
also carries its separate true receiver debit. The unrestricted
classical Hölder problem remains open.

| Input | Source blob | Matching review blob |
| --- | --- | --- |
| TBC29 v2 | 5c0f2fe296957d756381e9d19f37266c2c11f01a | a78b6c1b340de12d27336cfe7a87c47cc455f3fb |
| BRC28 v1 | ea7e5c9007b96aa5216c747a94e20e286222abe1 | 91800df81c7a70cc0e01a22c98bc671728cacfcf |
| SKR28 v2 | d6d1362764f835a282ded962c6af64925e17fe31 | 56258fd69c709bc7d1b853f78785479807c8a7a4 |
| FRA3 and fixed-floor localization | 2f510031b18ab0f23d485fe1b806a6c45185c454 | Use points checked above |
