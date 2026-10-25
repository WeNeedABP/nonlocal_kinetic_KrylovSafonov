# Whole-note audit: critical spread-gradient budgets

CANDIDATE_VERSION: `critical_spread_gradient_budget_20261025b.md`, final Git blob `f76c2bd1fa4ae7db4f19f6b78f24730be109136c`, SHA-256 `1f5ef6d9dbf760542041718cd783a6e84f9c429a1da940f0ff3563de0997e801`.

DEPENDENCIES_READ: the complete SRE candidate, initially at `2264d906f9514d3d1a91805f562e2ebf096a6f0f` and with its final normalization/centering qualifications at `2b9fb9bd69e49b34526f83cd1d95281696cc6c79`; and `convex_tail_transfer_20261025b.md`, blob `b5fb3458775d94d1efb9260465f422541f965eb6`. SRE received a separate whole-note audit from `/root/extremal_profiles`; the specific Gaussian-product and weighted-row steps used here were also reconstructed directly.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent whole-note reconstruction by `/root/extremal_profiles/audit_profile_numerics`. The initial CSG candidate was read at blob `e03f8174f270d83b6ff32e1d178ce585e0dd678d`. The reviewer found a boundary-case misclassification at \(\sigma=1\), and requested an initial-moment qualification for bounded-jump reference laws. The author repaired both; the final text was checked. Replacing only that endpoint paragraph with its original wording exactly recovers the initial Git blob, verifying that the remaining proof bytes are unchanged. Only this audit was written by the reviewer. This is mathematical scrutiny, not formal verification.

VERDICT: **NO_GAP_FOUND** in final CSG1–CSG3 within the stated coordinate-jump, iid-posterior and smooth-transport scopes. In particular, the grouped cross-derivative identity and its additive-test cancellation are correct. No missing compensating primitive or physical transport estimate is supplied.

## 1. Coordinate-jump generator and the receiving cusp

Let (P\) be orthogonal projection onto the zero-sum subspace, so (U=PV\). A coordinate-(j\) jump changes (U\) by (p_jw\), where \(p_j=Pe_j\) and \(|p_j|=a_N=\sqrt{1-1/N}>0\). Write \(R=(e^2+|U|^2)^{1/2}\). Differentiating \(G_i=\sigma U_iR^{\sigma-2}\) twice gives bounds of order \(R^{\sigma-3}\), uniformly in (e>0\), with structural (N,\sigma\) constants.

For \(a_N|w|\le R/4\), every intermediate regularized radius is at least (3R/4\), since \((e,U)\) changes by a vector of norm (a_N|w|\). Thus

\[
|G_i(V+e_jw)+G_i(V-e_jw)-2G_i(V)|
\le C R^{\sigma-3}|w|^2.
\]

Its stable integral is bounded by \(CR^{\sigma-3}R^{2-\sigma}=C/R\).

In the middle region, put \(\rho=|U|\) and \(t=a_N|w|/R\in[1/4,4]\). When \(\sigma\ge1\), receiving radii are at most (5R\), giving \(|G_i(V\pm e_jw)|\le CR^{\sigma-1}\). When \(0<\sigma<1\), use

\[
|G_i(V\pm e_jw)|\le C R_{\rm rec}^{\sigma-1},
\qquad R_{\rm rec}\ge R|t-\rho/R|.
\]

The negative exponent has the correct inequality direction. Consequently the candidate's cusp majorant is valid. Uniformly for \(\rho/R\in[0,1]\),
\(\int_{1/4}^4|t-\rho/R|^{\sigma-1}\,dt< C_\sigma\), precisely because \(\sigma>0\). The stable weight is bounded on this middle (t\)-interval, and rescaling supplies the remaining factor (R^{-\sigma}\). The central term is bounded by (CR^{\sigma-1}\), so the whole middle integral is (O(R^{-1})\).

For \(a_N|w|\ge4R\), receiving radii are comparable to \(|w|\). Receiving terms integrate as \(\int_{cR}^\infty w^{-2}\,dw\); the central term contributes \(R^{\sigma-1}\int_{cR}^\infty w^{-1-\sigma}\,dw\). Both are (O(R^{-1})\).

These estimates bound the **absolute centered-increment integral**, not an absolute first-difference integral, which need not converge when \(\sigma\ge1\). Sourcewise evenness permits the generator to be written as one half of the centered integral. Summing coordinates proves CSG1.1. Arbitrary full-configuration dependence of the source kernels introduces no derivatives of those kernels. This argument does not cover simultaneous multi-coordinate clock jumps.

## 2. Weighted mixed collision cost and conditional absorption

The spread normalization is \(R_N^2=\sum_i(V_i-\bar V)^2\). The identity

\[
e^{-tR_N^2}=\sqrt{Nt/\pi}\int_{\mathbb R}
 \prod_i e^{-t(V_i-z)^2}\,dz
\]

and the positive Laplace representation of a negative power turn a mixed-posterior inverse spread into a positive integral of \(Q_a^kQ_c^{N-k}\). Weighted Young bounds this by \((k/N)Q_a^N+(1-k/N)Q_c^N\). Therefore CSG1 reduces the weighted collision integral to at most a constant times \(\int W_h(a)F_a\,da\), where \(F_a=\mathbb E_{\pi_a^N}R_e^{-1}\).

For (q>1\), let \(D_a=\mathbb E_{\pi_a^N}R_e^{-q}\). Jensen gives \(F_a\le D_a^{1/q}\), and
\(F_a\log(1+F_a)\le C_q(1+D_a)\). SRE's exponential row estimate and entropy Young inequality hence give exactly CSG2.1. Constants may depend on (N,\sigma,\Lambda,q\), but not on (e,h\) or the posterior laws. A selected inverse pair difference has not replaced the whole-(N\) spread.

Absorption is conditional on an actual entropy identity carrying a positive multiple of this same-base (q\)-power dissipation. CTT supplies collision-side powers (q=\beta+\sigma\) for \(\beta>0\) and sufficiently many iid copies; one can choose \(\beta>\max(0,1-\sigma)\). Its operator uses the original own-state kernel frozen at the current posterior. Neither arbitrary rank-selected samples nor a general full-configuration collision law automatically satisfies that CTT premise. A small fixed (h\) then absorbs the displayed collision term, with an (O(hM)\) additive budget; transport remains separate.

## 3. Endpoint moment cases

For \(1<\sigma<2\), put (p=\sigma-1\in(0,1)\). Since \(\sigma-2<0\),
\(|G_i|\le C|U|^p\le C_N\sum_j|V_j|^p\), independently of (e\). Applying SRE2 to the resulting first-posterior moment proves the displayed endpoint bound. For every \(p'>p\), conditional Jensen and elementary power domination give
\((\mathbb E|V|^p)\log(2+\mathbb E|V|^p)\le C_{p,p'}(1+\mathbb E|V|^{p'})\). Thus the stated slightly higher **global** moment suffices.

At \(\sigma=1\), \(|G_i|=|U_i|/R_e\le1\), so the endpoint is directly (O(hM)\), with no velocity moment. For \(0<\sigma<1\), the available uniform bound is inverse-spread in nature, and no uniform initial endpoint estimate is asserted. The initial text incorrectly grouped \(\sigma=1\) with this latter case; the final version repairs it. The bounded-jump reference remark now explicitly starts from bounded initial velocities, correctly avoiding a claim that bounded jumps create missing initial moments.

## 4. Grouped transport and the cross derivatives

Work in the stated smooth, normalized setting, with all displayed integrals and differentiations justified. Put \(\pi_i=\pi_a(v_i)\), \(c_i=c_a(v_i)\), and \(P=\prod_i\pi_i\). Ignoring collision terms,

\[
\partial_tP=-P\sum_i\partial_ac_i
 -\sum_i c_i(\partial_a\pi_i)\prod_{\ell\ne i}\pi_\ell,
\]

whereas

\[
\partial_a(CP)=P\sum_i\partial_ac_i
 +\sum_{i,j}c_i(\partial_a\pi_j)\prod_{\ell\ne j}\pi_\ell.
\]

The derivatives of (c_i\) cancel exactly, as do the diagonal (i=j\) terms. The remaining sum is precisely CSG3.1. Where a score exists, division by (\pi_j\) gives CSG3.2. A measure-valued formulation retains the same tensor-product calculation only where the corresponding product rule is justified; the stated smooth scope does not assert a new product rule for arbitrary distributional derivatives in (a\).

For an additive test \(\sum_\ell\phi_\ell(v_\ell)\), inspect one term (i\ne j\). If \(\ell=i\), the pairing contains \(\int\partial_a\pi=0\). If \(\ell=j\), it contains \(\mathbb E_\pi c=0\). For any other \(\ell\), both factors occur. Thus its pairing with the defect is zero. This does **not** use the generally false simplification \(\partial_a\mathbb E c=\int c\,\partial_a\pi\); the correct differentiated identity includes \(\mathbb E\partial_ac\).

A coupled test has no such factorization. For example, with two samples and test (v_1v_2\), the defect pairing is \(2m\operatorname{Var}_\pi(V)\partial_ab\), when the indicated moments exist, and can be nonzero. The grouped primitive must therefore retain its internal posterior-circulation terms. Centering posteriors additionally requires the moving-center derivatives; CSG correctly leaves those obligations unresolved.

ISSUES_AND_SCOPE: the \(\sigma=1\) endpoint and reference initial-moment qualifications were repaired. No remaining material gap was found. The estimates pay a specific critical coordinate-collision cost and certain endpoints; they neither construct a compensating primitive nor control its full physical transport or prove the target theorem.
