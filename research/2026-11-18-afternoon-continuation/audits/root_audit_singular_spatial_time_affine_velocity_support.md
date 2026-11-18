# Independent review of singular spatial-time affine velocity support

**MSR30 root audit, 18 November 2026.**

- **CANDIDATE_VERSION:** MSR30 v2, Git blob `c73d1479cb398b7fe8df555833008096a61c56a4`, at `notes/scalar_singular_spatial_time_affine_velocity_support.md`.
- **REVIEW_MODE_AND_ACTUAL_PROVENANCE:** complete candidate read and direct reconstruction by `/root`, independently of its writing agent. The author-hosted De Philippis--Rindler manuscript was opened independently and its Corollary 1.13 inspected on printed page 5. This is written mathematical scrutiny, not formal verification.
- **VERDICT:** **NO_GAP_FOUND** for the structural theorem under its declared actual-law hypotheses.
- **SCOPE:** arbitrary predictable increment-even stable upper bounds, finite time interval, and genuine conservative kinetic semimartingale. Lower ellipticity is not used. No absolute-continuity or quantitative density conclusion is audited because none is proved.

## Recovered-result attribution

After the independent reconstruction, targeted source recovery identified this structural theorem in the inherited PSH note, Git blob `cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07`, and PWI interface, Git blob `1d762b3b0f152ea96e8d4ef8a0125599f144223c`. Candidate v2 explicitly records that attribution. This audit is a new review of a recovered interface, not a claim of a new mathematical theorem.

## The divergence interface

With \(a(v)=(1,v)\), \(\chi(v)=e^{-|v|^2}\), and \(\psi_j=\chi a_j\), each \(\psi_j\), its two needed velocity derivatives, and every \(v_k\psi_j\) are bounded. Thus the paired small-mark generator is bounded by the Hessian times the finite integral of \(|w|^2|w|^{-d-\sigma}\) over the unit ball, and the large-mark part by boundedness times its finite intensity. The full generator bound holds uniformly over the original predictable row and requires no velocity moment.

The product test \(\phi(t,X_t)\psi_j(V_t)\) is therefore legitimate after standard localization. Its time and transport terms are integrable directly. Compact time support removes endpoint terms. In distributional sign convention,
\[
 \operatorname{Div}M=B,\qquad
 M=\int \chi(v)a(v)\otimes a(v)\,\mu(dv),
 \quad B_j=dt\,\mathbb E[L_q\psi_j(V_t)\delta_{X_t}],
\]
because the martingale identity is \(\int M:\nabla\phi+\int\phi\,dB=0\).
The signed source satisfies \(|B_j|\le C_j\rho\). Predictable history dependence is kept inside the expectation and does not require a Markov representation.

## The rank deduction

Disintegration gives \(M=A\rho\), with \(A\) positive semidefinite and \(A_{00}=\int\chi\,d\nu>0\). Since \(\chi(1+|v|^2)\) is bounded, \(A\) is finite. Its strictly positive norm implies that \(|M|\) and \(\rho\) have exactly the same null sets, including on their Lebesgue singular parts.

De Philippis--Rindler, *On the structure of A-free measures and applications*, Corollary 1.13, applies to a matrix measure with measure-valued row divergence. In ambient dimension \(d+1\), the singular polar has rank at most \(d\). This is exactly the matrix and differential operator above, not a fractional-operator analogy.

At a singular point choose a nonzero null vector \((c,b)\). Then
\[
 0=\int\chi(v)(c+b\cdot v)^2\,\nu(dv).
\]
Strict positivity of the Gaussian gives support on the whole affine hyperplane \(c+b\cdot v=0\). The case \(b=0\) would force \(c=0\), so the hyperplane is proper. The single positive Gaussian avoids compatibility issues between different compact velocity cutoffs. In dimension one the rank is exactly one and the conditional law is a Dirac measure with the displayed measurable Gaussian moment ratio.

## The precise remaining gap

This is qualitative structure only. Diffuse receiving velocities at jump times do not automatically become an ordinary-time conditional density. The supplied finite-rate calibration correctly demonstrates why an instantaneous jump-source argument is insufficient, while explicitly failing the original infinite-activity lower bound. Nor does the theorem contradict the repository's singular full-phase occupation examples: it constrains only the spatial-time projection.

An additional actual-law rigidity theorem would have to exclude this affine conditional support using the full lower jump intensity, or establish a sufficiently strong density/integrability bound. That obligation remains open.

Primary source inspected: https://cvgmt.sns.it/media/doc/paper/2912/AfreeMeasures.pdf, printed page 5, Corollary 1.13; printed page 2, Remark 1.3.
