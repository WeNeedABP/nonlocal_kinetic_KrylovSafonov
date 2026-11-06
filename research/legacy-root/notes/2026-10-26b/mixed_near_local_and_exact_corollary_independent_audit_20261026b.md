# Independent audit: mixed velocity diffusion and the exact-target near-local corollary

Audited complete sources:

- near_local_mixed_diffusion_blowup_20261026b.md, Git fc2e2908f2def039375033fadfd061475670adbb.
- near_local_exact_target_corollary_20261026b.md, Git bb2b49a6f8421da2b1f8f40affb84e95fa748009.

Verdict: **NO_GAP_FOUND in either source.** The first is a uniform classical auxiliary estimate with an added velocity Laplacian. The second gives the exact saved estimate for an existential structural band \(s\in(\bar s,1)\), in every dimension and at arbitrary ellipticity contrast. Neither resolves every \(s\in(0,1)\).

Provenance: this reviewer authored the weighted pure-nonlocal blowup and separately audited the local viscosity bridge. The present audit independently checks the new mixed scaling and the exact-domain conversion, with that source overlap disclosed.

## AMN1. Mixed geometry and normalization

For \(a(r)=(r^{-\sigma}+\epsilon r^{-2})^{-1}\), both \(a\) and \(ra\) are strictly increasing. The least-radius definition is therefore unambiguous. Its time and central-space constraints behave under composition as claimed: the new central increment is a sum of the old ones and products of time and velocity increments. The bounds
\[
 L^\sigma\le a(Lr)/a(r)\le L^2,\qquad L\ge1,
\]
give a uniform quasi-triangle constant for \(\sigma\) bounded below by a number greater than one.

The local comparison \(a(r)\ge r^2/2\) for \(r\le1\), \(\epsilon\le1\), implies \(d_{\sigma,\epsilon}\le C d_2\) after increasing the radius by a fixed factor. The direction of this comparison is correct for passing a mixed Hölder estimate to a \(d_2\) estimate. It does not give a uniform original \(d_\sigma\) estimate when \(\epsilon>0\).

Under the proposed scale, the equation's coefficients are exactly
\[
 q=a(r)r^{-\sigma},\qquad b=\epsilon a(r)r^{-2},\qquad q+b=1.
\]
The rescaled time function is
\[
 a(rR)/a(r)=(qR^{-\sigma}+bR^{-2})^{-1}.
\]
Thus the metric transforms exactly with the equation, rather than only up to a scale-dependent constant. As \(\sigma\to2\), these normalized time functions and their induced distances converge locally to the order-two geometry uniformly over \(q,b\). The endpoints \(q=0\) and \(b=0\) cause no problem.

## AMN2. Selection, tails, and limiting ellipticity

The weighted seminorm is finite for each classical function on the compact inner domain. This follows from the local derivative bound and \(a(r)\le r^\sigma\) with \(\sigma>1\); no structural derivative bound is used. The boundary weight has a positive uniform core lower bound because the fixed margins cannot be crossed by arbitrarily small mixed balls.

The actual half-maximizing pair gives exactly the same amplitude and expanding-domain bounds as in the pure case. The source estimate
\[
 a(r_n)/A_n\le r_n^{\sigma_n}/A_n\le2/M_n
\]
has the correct sign and uses only the stated restrictions.

For bounded centers and large velocity increments, the normalized mixed distance is at most \(C(1+|w|)\). This follows from the lower scale bound \(a_{\rm norm}(R)\ge R^\sigma\) for \(R\ge1\). Hence the intermediate velocity tail has the needed \(O(1+|w|^\alpha)\) bound; the outer tail is controlled by the original whole-velocity bound and the selected amplitude. Multiplication by \(q_n\le1\) only improves those bounds.

At an upper contact, the local Hessian inequality bounds \(b_n\Delta_vu_n\) above by \(b_n\Delta_v\phi\), and the lower contact gives the reverse. Subsequential limits \(q,b\) produce matrices \(qA+bI\), where \(A\) is an admissible angular local matrix. Their eigenvalues lie in the stated fixed interval
\[
 [\min\{c_d\lambda,1\},\max\{c_d\Lambda,1\}],
 \qquad c_d=|S^{d-1}|/(2d).
\]
The local viscosity Liouville theorem therefore applies uniformly, including the pure-local limiting case. This avoids the unjustified assumption that \(\epsilon_nr_n^{\sigma_n-2}\) stays bounded under the old scale.

The final approximation caveat is necessary and correctly retained: an added Laplacian does not alone construct classical approximants for a nonconvex kinetic Isaacs equation.

## ANC1. Exact original normalization

Let \(\sigma=2s>1\), \(\rho=1/16\), and \(a=(2-\sigma)\rho^\sigma\). The proposed map gives
\[
 T g=a\,T f,\qquad
 a\rho^{-\sigma}=2-\sigma.
\]
Changing velocity increment \(w=\rho\zeta\) yields precisely the displayed dimensionless coefficient
\[
 \widetilde k=\rho^{d+\sigma}|\zeta|^{d+\sigma}
 K(t,x,v,v+\rho\zeta)\in[\lambda,\Lambda].
\]
Increment evenness is retained. The transport term matches because the spatial scale is \(a\rho\), while the center follows velocity \(v_0\).

The claimed domain margins hold: \(a<1/16\), the earliest physical time is positive, the spatial displacement is at most \(3a|v_0|+3a\rho\), and the velocity displacement inside the equation box is at most \(3\rho\). For arbitrary transformed velocity the time and space remain within the original bounded strip. No exterior-in-space values are used.

## ANC2. Pair conversion and scope

Choosing the later physical point as center puts both sufficiently close points in the required backward core. Their transformed central spatial increment is exactly
\[
 \frac{\Delta x-\tfrac12\Delta t(v+v')}{a\rho},
\]
so the conversion to Euclidean exponent \(\alpha/(1+\sigma)\) is correct. Since \(\sigma<2\), the smaller exponent \(\alpha/3\) also works. Larger separations are paid by the supremum norm. All constants introduced by the conversion may depend on \(s\), as the saved problem permits.

Each center lies strictly before the original final time; the compact derivative bounds used for finiteness are therefore available individually. No constant depends on a future margin, so increasing caps covers the full requested open interval.

The conclusion is the requested all-kernel estimate on exactly the saved interior set for \(s>\bar s(d,\lambda,\Lambda)\). The threshold is not quantified, may depend on the full contrast, and leaves the lower-order range unresolved. Its external mathematical inputs remain the explicitly identified local diffusion and geometric estimates behind the audited viscosity bridge.

