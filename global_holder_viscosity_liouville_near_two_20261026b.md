# Global Hölder viscosity Liouville near order two, and openness in the order

Status: complete candidate proof, awaiting independent review. This extends the compactness argument to its exact limiting viscosity class. It neither proves a Hölder estimate for every continuous viscosity function nor continues regularity to all nonlocal orders.

Provenance: the parent agent proposed the global-seminorm formulation. This note independently reconstructs it, including fixed-order stability and the precise open-set consequence.

## GVL1. Class and statement

Use the symmetric Galilean quasi-distance
\[
 d_\sigma(z,z')=\max\left\{
 |t-t'|^{1/\sigma},|v-v'|,
 \left|x-x'-\frac{t-t'}2(v+v')\right|^{1/(1+\sigma)}
 \right\}.
\]
It is homogeneous under the kinetic dilation of order \(\sigma\) and invariant under left Galilean translations. On every compact subinterval of \(0<\sigma<2\), its quasi-triangle constants and its Euclidean moduli on bounded sets can be chosen uniformly.

Let
\[
 \mathcal M^+_\sigma u
 =\frac{2-\sigma}{2}\int_{\mathbb R^d}
 \frac{\Lambda(\delta_w^2u)^+-\lambda(\delta_w^2u)^-}
 {|w|^{d+\sigma}}\,dw
\]
and let \(\mathcal M^-_\sigma\) exchange \(\lambda,\Lambda\). The viscosity class is
\[
 \mathcal M^-_\sigma u\le Tu\le\mathcal M^+_\sigma u,
 \qquad T=\partial_t+v\cdot\nabla_x,
 \tag{GVL1.1}
\]
on the ancient whole phase space, with tests patched into a small velocity ball and the original function retained outside. Fix
\[
 0<\alpha<\min\{1,\alpha_0\},
\]
where \(\alpha_0\) is the one-sided local Pucci Liouville exponent established in local_kinetic_viscosity_pucci_bridge_20261026b.md, frozen Git 04ffb067a9eeee263f6c70ec7e6af0c090d9b868. Its local matrix ellipticity parameters here are
\[
 \lambda_*=\frac{|S^{d-1}|}{2d}\lambda,\qquad
 \Lambda_*=\frac{|S^{d-1}|}{2d}\Lambda.
\]

There exists \(\bar\sigma<2\), depending only on these structural data, such that for every \(\sigma\in(\bar\sigma,2)\), every continuous solution of (GVL1.1) on \((-\infty,0)\times\mathbb R^{2d}\), continuous at the cap, with
\[
 [u]_{C^\alpha_{\ell,\sigma}((-\infty,0]\times\mathbb R^{2d})}<\infty
 \tag{GVL1.2}
\]
is constant. We choose \(\bar\sigma>\alpha\). The finite seminorm is an assumption on this global Liouville class, not an estimate smuggled into a theorem about arbitrary continuous functions.

## GVL2. Pair normalization requires no derivatives

Suppose the assertion fails along \(\sigma_n\to2\), with nonconstant \(u_n\). Let \(H_n\in(0,\infty)\) be their global seminorms. Choose a pair \(z_n,z'_n\), ordered with \(z_n\) later in time, such that
\[
 A_n:=|u_n(z_n)-u_n(z'_n)|
 \ge \frac12 H_n r_n^\alpha,\qquad
 r_n=d_{\sigma_n}(z_n,z'_n)>0.
\]
Subtract the value at \(z_n\), divide by \(A_n\), and apply the Galilean dilation
\[
 \widetilde u_n(z)
 =A_n^{-1}\bigl[u_n(z_n\circ\delta_{r_n}^{\sigma_n}z)-u_n(z_n)\bigr].
 \tag{GVL2.1}
\]
The ancient domain contains all \(t\le0\) after this transformation. The equation remains (GVL1.1), with the same order and ellipticity constants. Moreover
\[
 \widetilde u_n(0)=0,\qquad
 [\widetilde u_n]_{C^\alpha_{\ell,\sigma_n}}\le2,\qquad
 |\widetilde u_n(z)|\le2d_{\sigma_n}(0,z)^\alpha.
 \tag{GVL2.2}
\]
The transformed second point has distance one from zero, time in \([-1,0]\), bounded phase coordinates, and absolute function value one.

Uniform compact equicontinuity follows directly from (GVL2.2), despite the changing order. A subsequence converges locally uniformly on the ancient closed halfspace to a function \(u_\infty\) with \(u_\infty(0)=0\) and absolute value one at a limiting point of distance one. In particular the limit is nonconstant. Its global growth on local kinetic cylinders is \(O(R^\alpha)\).

## GVL3. Near-local viscosity limit

For a center in a fixed compact set, (GVL2.2) gives
\[
 |\delta_w^2\widetilde u_n|\le C(1+|w|^\alpha).
\]
Thus for every fixed \(\eta>0\), and every \(\sigma_*\in(\alpha,2)\) below all sufficiently late \(\sigma_n\),
\[
 (2-\sigma_n)\int_{|w|>\eta}
 \frac{|\delta_w^2\widetilde u_n|}{|w|^{d+\sigma_n}}\,dw
 \le C_\eta(2-\sigma_n)\longrightarrow0.
 \tag{GVL3.1}
\]
There is no outer-domain tail here: the growth estimate is global.

At a smooth strict upper or lower contact, local uniform convergence gives nearby contacts for \(\widetilde u_n\). The patched smooth test has second difference \(w^THw+o(|w|^2)\), \(H=D_v^2\phi\). The radial identity
\[
 (2-\sigma_n)\int_0^\eta r^{1-\sigma_n}\,dr
 =\eta^{2-\sigma_n}
\]
and (GVL3.1) give the angular local extremals
\[
 \mathcal A^+(H)=\frac12\int_{S^{d-1}}
 [\Lambda(\theta^TH\theta)^+-\lambda(\theta^TH\theta)^-]\,d\theta,
\]
and the analogous lower extremal. Each underlying angular matrix lies between \(\lambda_*I\) and \(\Lambda_*I\). Therefore the limit satisfies
\[
 \mathcal P^-_{\lambda_*,\Lambda_*}(D_v^2u_\infty)
 \le Tu_\infty\le
 \mathcal P^+_{\lambda_*,\Lambda_*}(D_v^2u_\infty)
\]
in the continuous viscosity sense.

The audited one-sided local Liouville theorem makes this limit constant, contradicting the normalized pair. This proves GVL1 for the global \(C^\alpha\) viscosity class. No smooth approximants, individual \(C^\beta\) bounds with \(\beta>\alpha\), or representation by one linear kernel were used.

## GVL4. Fixed positive-order stability and the exact openness consequence

For fixed \(\alpha\in(0,1)\), define \(G_\alpha\subset(\alpha,2)\) to be the set of orders at which every ancient global \(C^\alpha_{\ell,\sigma}\) viscosity solution of (GVL1.1) is constant.

Then \(G_\alpha\) is open in \((\alpha,2)\). To prove this, suppose bad orders \(\sigma_n\notin G_\alpha\) converge to \(\sigma_\infty\in(\alpha,2)\). Normalize their nonconstant witnesses exactly as in GVL2. Compact convergence and the nonconstant pair are unchanged.

Choose \(\alpha<\sigma_-<\sigma_\infty<\sigma_+<2\). Outside a fixed test ball, the second differences are dominated by
\[
 C(1+|w|^\alpha)|w|^{-d-\sigma_-}
 \quad\text{for }|w|\ge1,
\]
while on every annulus away from zero local uniform convergence suffices. Inside the patched test ball the smooth second differences are bounded by \(C|w|^2\), integrable uniformly for orders at most \(\sigma_+<2\). Dominated convergence therefore passes both extremals to order \(\sigma_\infty\). The limit is a nonconstant global \(C^\alpha_{\ell,\sigma_\infty}\) viscosity witness. Hence the bad-order set is closed, and \(G_\alpha\) is open.

GVL1 proves that \(G_\alpha\) contains a neighborhood of two. Openness alone does not imply \(G_\alpha=(\alpha,2)\): the component containing two may have a lower endpoint \(\sigma_c>\alpha\), and the compactness argument would then produce an actual global \(C^\alpha\) viscosity witness at that endpoint rather than a contradiction. A closedness theorem for the good set, or another exclusion of such critical-order witnesses, remains an additional obligation.

## GVL5. Relation to local estimates and the continuous-viscosity gap

The weighted local blowup in near_local_weighted_holder_blowup_20261026b.md also applies to viscosity functions whose individual \(C^\alpha\) seminorms on compact sets are finite. Classical derivatives there were used only to establish this finiteness. If the varying orders stay in a compact subset of \(G_\alpha\), GVL4's fixed-order stability and the same outer-tail estimate give a uniform local \(C^\alpha\) bound for this class.

This does not yet cover an arbitrary continuous viscosity function. A truncated seminorm may be maximized at its truncation scale, leaving no uniform modulus below the rescaled cutoff. Concretely, the continuous scalar function
\[
 g(0)=0,\qquad g(r)=1/\log(e/|r|)
\]
near zero has normalized profiles \(g(r_n x)/g(r_n)\) tending to one for every fixed \(x\ne0\), while remaining zero at \(x=0\). Thus continuity and coarse-scale normalization alone do not give the compactness in GVL2. This example diagnoses the selection argument only; it is not asserted to solve any kinetic Pucci equation.

Similarly, sup- and inf-convolutions preserve their corresponding one-sided viscosity inequalities, not automatically both. No theorem about classical or smooth Isaacs approximation is claimed here. The positive new result is the global \(C^\alpha\) viscosity Liouville theorem and its precise order-openness statement, which match the compactness class arising from classical weighted blowups.

