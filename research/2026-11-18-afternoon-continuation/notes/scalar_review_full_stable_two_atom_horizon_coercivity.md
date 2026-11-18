# SC-FHK30-A1 — Review of full stable-mark two-atom horizon coercivity

Date: 2026-11-18 UTC. Reviewer: /root/repository_identity.

Reviewed source: FHK30 v1 `ee233e57159a010da309ca588757cce51fe0bd01`, intended path `research/2026-11-18-afternoon-continuation/notes/forecast_full_stable_two_atom_horizon_coercivity.md`.

**Result: NO_GAP_FOUND in the stated un-killed, pure-Gaussian, two-complete-atom theorem, including all stable marks, arbitrary phase separation, and the last partial age band.** The restrictions to this experiment remain essential.

## 1. Exact native tangent and the common-age minimization

For geometric Gaussian overlap, integrating the receiving Gaussian ratio gives exactly \(e^{c_i d_r\cdot w}\), with \(c_0=p,c_1=-(1-p)\). The true exponential height multiplier is \(e^{u_i(w)}\), and the material tangent subtracts \(u_i(w)\). Original row evenness cancels the remaining linear \(c_i d_r\cdot w\) in the symmetric pair. Thus the displayed \(\psi\)-reserve (7) has the correct sign and the factor \(1/2\), and includes every original mark.

The lower bound by the height clock is favorable only under the declared source-free decreasing-height convention. True removals are not included in this theorem.

At a fixed physical time, each true \(u_i(w)\), \(u_i(-w)\), and row \(q_i(w)\) is independent of the prospective age. Therefore it is legitimate to minimize the age-integrated scalar expression:
\[
\inf_u E\psi(u+S)=\log Ee^S-ES.
\]
Adding the two orientations gives the logarithm of the product of exponential moments. For independent \(S,S'\),
\[
Ee^S Ee^{-S}=E\cosh(S-S')\ge1+\operatorname{Var}(S).
\]
This verifies the covariance lower bound without assigning a new receiver to the actual law.

The full stable integral of \(\log(1+w^\top Cw)\) is finite for finite \(C\succeq0\): it is quadratic near zero and logarithmic at infinity. Its homogeneity and a fixed cone around a largest-eigenvalue direction give a structural lower bound by \((\operatorname{tr}C)^{\sigma/2}\). This proves (8), with the stated \(\Xi_{p,\sigma}\) factor after rescaling. Nonnegative Tonelli is the correct full-mark passage.

## 2. Kinetic matrices and copy monotonicity

Direct inversion gives
\[
d_r=\frac{a+1}{2\theta}r^{-a}[(a+2)x/r+2v].
\]
The quadratic form defining \(B_R\) is uniformly comparable, for fixed \(a=2/\sigma\), to
\[
A_R=\frac{p(1-p)}{\theta}R^{-a}(|x|^2/R^2+|v|^2).
\]
The dyadic scale inequalities in (11) follow directly.

The matrix
\[
Q_r=\Omega'_r-N\Omega_r-\Omega_rN^\top
\]
has the displayed coefficients. After removing the diagonal \(r\)-scaling, its determinant is \((a-1)/[a^2(a+1)]>0\). The sharp rank-one comparison factor for \(\Omega'_r\preceq C Q_r\) is \(C=2a/(a-1)=4/(2-\sigma)\).

Since \(L'_r=NL_r\), differentiation gives the positive derivative of \(E_r\) in (13), and the actual covariance debit is at most this fixed multiple of \(E'_r\). Hence the full copy integral is finite and bounded by \(C_\sigma E_R\). Distinct phase records have \(E_r\to0\) at zero age; coincident phases have zero copy and need no coercivity argument.

## 3. Polynomial top-layer observability

On the layer \([R(1-\delta_X),R]\), with \(\delta_X=c_a/(1+X)\), the exponent varies by at most a structural constant when \(A_R\le X\). The normalized age weight is therefore comparable to uniform.

For the two basis functions \(u^{-a-1}\) and \(u^{-a}\), the linear and quadratic Taylor coefficient matrix is invertible, with determinant \(a(a+1)/2\). The centered Gram matrix on a layer of length \(\delta\) controls the coefficient norm by \(c_a\delta^4\). The cubic remainder has norm \(O(\delta^3)\), smaller than the \(O(\delta^2)\) lower bound on the centered norm for a sufficiently small fixed layer cap. Comparable density preserves covariance through its infimum-over-constants characterization. This verifies (16)--(17), including arbitrary cancellation between \(x\) and \(v\).

Combining the layer mass, covariance power, and the stable integral gives (18):
\[
c\lambda\theta^{-\sigma/2}\Xi_{p,\sigma}
E_R\delta_X^{1+2\sigma}A_R^{\sigma/2}.
\]
The powers of \(R\) cancel because \(a\sigma=2\). Comparing with \(C E_R A_R\) yields the exponent \(2+3\sigma/2\) in (19).

The uncentered value/first-derivative matrix is also invertible. Its integrated layer Gram bound is \(c R\delta_X^3\), which gives the lower copy bound (20). This remains valid when \(d_R=0\) at the top endpoint; only identically coincident phase records give zero energy.

## 4. The last complete band pays the remaining ages

Moderate complete dyadic bands form an initial segment. If a subsequent complete band is nonmoderate, the last moderate \(A_{R_J}\) is at least \(2^{-(a+2)}X\). The total remaining copy is at most \(C E_{R_J}\), while the last moderate band's copy is at least
\(cE_{R_J}A_{R_J}(1+X)^{-3}\). This gives the declared polynomial comparison.

If every complete band is moderate, the remaining partial band lies in \([R_J/4,R_J/2]\). Its copy is bounded by \(C E_{R_J}A_{R_J}\), so the same comparison follows without dividing by a small separation. This checks the potentially delicate final-band case. The assumption \(r_0\le R/2\) supplies at least one complete band.

The condition on \(\theta\) in (5) is exactly strong enough:
\[
\theta^{-\sigma/2}\lambda\Xi_{p,\sigma}
\gtrsim(1+X)^{5+3\sigma/2}.
\]
After the \((1+X)^{-(2+3\sigma/2)}\) loss in (19), a factor \((1+X)^3\) remains to pay the last-band comparison. The far case uses the absolute \(E_*e^{-cX}\) copy bound; enlarging its harmless constant accounts for both sides of (6).

## 5. Scope and finite-current meaning

The full native reserve may be positive infinite for a pure Gaussian and actual heavy receiving tails. The theorem defines its common nonnegative annular limit and never subtracts two independent infinities. In a concrete native application, the pure-Gaussian finite upper current and the heavy-tail replacement remain separate issues.

The proof uses two complete atoms and an exact Gaussian exponential ratio. A general actual prior or a hidden independent seed changes that ratio into a conditional mixture. No such transfer is contained here. Likewise, genuine stopping removals must be paid separately.

Within these limits, this is a valid full-stable same-horizon-law coercivity result with explicit polynomial cutoff dependence and no adverse age clock. It is compatible with TNC's instantaneous tapered-loss obstruction and does not resolve the unrestricted target.
