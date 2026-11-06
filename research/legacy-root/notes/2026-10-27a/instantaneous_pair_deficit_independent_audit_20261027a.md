# Independent check of the instantaneous weighted pair deficit

Date: 2026-10-27. Reviewer: `/root/direct_hitting`.
Candidate: `instantaneous_weighted_pair_deficit_20261027a.md` (IWD),
read in full; input WCE corrected blob
`c0c859ddf264be2b9fe48f83773e48a128f152c9` was separately reconstructed
in `weighted_characteristic_pair_envelope_direct_audit_20261027a.md`.

**Verdict: NO_GAP_FOUND in IWD1--IWD2.** This audit concerns the stated
auxiliary estimate, not a physical-fibre or target-regularity conclusion.

At a global zero of the nonnegative continuous envelope deficit, the
constant zero is an admissible lower test. After a radius-r patch, every
centered increment is nonnegative. With the convention
`(1/2) integral(delta_h^2 G) J(h) dh`, evenness and change of variable
give exactly

\[
 \mathcal M^-_*G_r(\widehat t,\widehat V)
 =\lambda_*\int_{|h|>r}G(\widehat t,\widehat V+h)
                         |h|^{-2d-\sigma}\,dh.
\]

The supersolution inequality has the correct sign to bound this integral
above by the source. Monotone convergence removes the patch radius;
the integrand is nonnegative, so no principal-value cancellation is
being inferred. At a terminal cap the lower test displacement
`phi - epsilon/(-t)` has additional time derivative `-epsilon/t^2`.
Removing that negative term improves the lower inequality. For each
fixed patch radius, local continuity and WCE's uniform bounded-time
stable tail bound pass to the limiting contact. Thus the cap argument
does not use an equation at future times.

Separability is also exact. At the zero velocity pair, global
nonnegativity with one velocity held fixed implies separately that
`H(v_hat)-H(v)` and `L(w)-L(w_hat)` are nonnegative. Their sum is G
on that time slice. Tonelli and the elementary stable projection

\[
 \int_{\mathbb R^d}(|h|^2+|k|^2)^{-(2d+\sigma)/2}\,dk
   =c_{d,\sigma}|h|^{-d-\sigma}
\]

give the two weighted marginal bounds, with a finite structural
constant. The annular ordinary-L1 corollary follows by bounding the
stable weight below by its value at the outer radius.

The candidate correctly retains the scope limitation: these are
deficits of spatial suprema and infima. Their maximizing/minimizing
positions may change with velocity. Neither fixed physical-fibre
purity nor overlap of physical occupation measures follows from IWD.
