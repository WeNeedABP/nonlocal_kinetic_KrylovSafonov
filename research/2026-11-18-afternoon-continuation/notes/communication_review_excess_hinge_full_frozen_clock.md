# C-EXF30-A1 — Independent review of the excess-hinge frozen clock

**18 November 2026. Reviewer: /root/communication.**

Frozen source reviewed in full: EXF30 version 1,
`6fe0555e0dee5c89d2d8d5bba56a63417317ba65`,
`notes/forecast_excess_hinge_nonpositive_full_frozen_clock.md`.
Supporting sources already reconstructed in this window: SGH30,
NPF30, GFC28 and DFG28, with their exact hashes as listed in EXF.

**Verdict: NO_GAP_FOUND in the stated frozen-law scope.**
This does not certify the changing native-height current, a true stopping comparison, or the complete parameter schedule.

## 1. Polynomial geometry and the actual optimizer

For \(\Phi_j=\sum_{k=1}^m c_{j,k}b^k\), the KKT quantity
\(D_j=m^{-1}\partial_{\log b}\Phi_j=K\) gives
\(1\le\eta_j\le m\) and \(K\le F\le mK\).
The claimed sharper \(mKZ\le F\) follows slotwise from
\[
 (\sum k c_kb^k)^2
    \le(\sum c_kb^k)(\sum k^2c_kb^k).
\]
Thus the constants do not use the removed NPF dominance gate.

I checked both log-semiconvexity statements. For \(\log F\), partial minimization of the joint convex log-positive-polynomial Gaussian objective over the affine logarithmic constraint is legitimate. For \(\log K\), the joint epigraph constraints
\[
 \log D_j(y,e^{t_j})+\tfrac12 y^\top\Omega^{-1}y\le\kappa,
 \qquad \sum_j\alpha_jt_j=0,
\]
are convex, and their minimal \(\kappa\) is the common KKT value. This reconstructs the finite \(W_j\ge0\) inequalities used later.

## 2. Full finite receiving secants

The bound \(\psi(ks)\ge k\psi(s)\), for every \(s\in\mathbb R\) and integer \(k\ge1\), gives the global profile remainder
\({\cal B}_j\ge mK\psi(s)\). It includes both signs and arbitrarily large finite secants.

The receiving-variable identity for \(C_{j,v}\) and the scalar entropy Young bound give exactly
\[
 m|C_{j,v}|\le\varepsilon{\cal D}_{j,v}
                    +(4m/\varepsilon){\cal K}_v.
\]
There is no missing receiving endpoint or extra factor of \(m\) in this estimate.

In the original-row Taylor identity, the \(q\)-weighted profile derivative is \(mKA_j\) at the ORIGINAL optimizer, and every positive profile remainder is bounded below by \(\lambda\) times its unweighted remainder. Therefore the common original row has not been replaced by three independent rows.

The key star estimate
\[
 a\beta_{\min}W_*
 \le p(\eta_0^{-1}+\eta_1^{-1})R_v\le2pR_v
\]
is exact. It uses \(W_j\ge0\) and \(\sum\alpha_jW_j=ZR_v\), rather than an unsigned star secant. The colored secants are absorbed with
\(\varepsilon=\min(1,\lambda/(2(\Lambda-\lambda)))\), giving the claimed
\[
 J_v\ge(\lambda/4){\cal D}_v-Cmp\,b_vE.
\]

## 3. Finite Fisher bridge and full tails

The \(D_j\)-profile Bregman remainder is bounded above by the \(\Phi_j\) remainder term by term, because its coefficient ratio is \(k/m\le1\). After changing the receiving variable, the exact inequality
\(\eta_j\Delta_v^2t_j\le R_v\) gives the stated upper bound on \(Q_{j,v}\).

The fixed-decision Gaussian lower bound gives
\[
 {\cal D}_{j,v}\ge e^{-1/2}\int K(v\cdot g_j)^2
                         -2b_v\int K,\qquad b_v\le1.
\]
The optimized heat form is the actual
\(mKZ\operatorname{Var}_\beta(v\cdot g_j)\).
Centering at the star score and using \(a\ge p\) yields
\[
 {\cal D}_v\ge {e^{-1/2}\over4m}{\cal V}_v-6p b_vE.
\]
The \(1/m\) loss is real and correctly retained.

For every large mark, the \(q\)-weighted minimizing multiplier lies in
\([\lambda K,\Lambda K]\); otherwise all roots move in the same direction and violate the product constraint. Since every logarithmic profile elasticity is at least one,
\(|t_j^q-t_j|\le\log(\Lambda/\lambda)\).
The logarithmic constraint then reduces the weighted displacement to
\(4p\log(\Lambda/\lambda)\). The supporting-plane bound gives the claimed all-mark \(CmpE\) adverse price. No large receiving tail is omitted.

The isotropic stable ball integration consequently gives the full
\[
 J_{\rm full}\ge(c_*/m)\kappa^{\sigma-2}{\cal V}_L
                               -C_*mp\kappa^\sigma E.
\]
As the source states, this is a lower bound; a positive infinite Gaussian receiving current is not silently asserted finite.

## 4. Parameter scaling and scope

With \(\theta_m=\theta_0m^{-2/\sigma}\), both the retained physical Fisher coefficient and the covariance-copy coefficient scale as
\(m^{-2/\sigma}r_{\rm age}^{2/\sigma-1}\).
Their ratio is made favorable by choosing the fixed \(\theta_0\) small.
Meanwhile \(\kappa^\sigma=Cm/r_{\rm age}\), so the adverse clock is precisely
\(\Gamma_*pm^2/r_{\rm age}\), not \(Cmp/r_{\rm age}\).

The proof therefore supports EXF's declared conclusion. Its final cautions are necessary: the covariance depends on \(m\), the full receiving upper bound needs a legal observation kernel, and changing native heights/true deaths require their own exact calculation. TPG/CRF/BGS and RSD/REF address some of those interfaces separately; this review does not merge their conclusions into a target proof.
