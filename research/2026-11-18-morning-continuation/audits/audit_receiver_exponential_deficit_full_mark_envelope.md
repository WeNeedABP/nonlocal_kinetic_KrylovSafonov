# Independent audit of the exponential-deficit mark envelope

**Reviewed source.** XDE29 v1, Git blob b6588dd865ed8237837c41d540ff829030628446. Written reconstruction by /root/audit_receivers, 18 November 2026. [Exponential deficit and the full mark envelope](../notes/receiver_exponential_deficit_full_mark_envelope.md)

**Verdict.** Formulas (1)–(6) check for the indicated positive regular observers, the full continued phase/history law and its two actual feature weights. The scalar minimum is exact over the two upper half-line constraints in the statement. A general observer with zeros requires the unnormalized or limiting interpretation given below. The Gaussian reserve and fine estimate leave the covariance clock open.

## Product rule and sharp constrained minimum

The true stopped hinge is a bounded submartingale, so its complement \(d\) has decomposition \(d=d(0)+M-K\) with \(K\) continuous increasing. A box-exiting jump uses \(d'=r_0\). Afterwards \(d=r_0\) while the phase continues. In a free kinetic chart freeze the observer at the chosen time and let \(u=e^{-Nd}\), \(x=-N\Delta d\). Its jump is \(u(e^x-1)\). The exponential chain formula contributes \(Nu\,dK\) and the jump remainder \(u(e^x-1-x)\). In \(Gu\), add the phase jump term \(u(G_+-G)\) and the product cross term \((G_+-G)u(e^x-1)\). Their sum with \(Gu(e^x-1-x)\) is

\[
u[G_+e^x-G(1+x)] .
\]

The first-order spatial compensation for the observer is odd and cancels upon pairing the two orientations at the same sender. Thus summing this expression and its opposite, with \(q\,\nu(dw)/2\), gives (1) plus the favorable continuous measure \(NGu\,dK\). Multiplication by the actual nonnegative Brier gradient preserves the lower bound. At fixed \(N,j\) the deficit is bounded, its complete expected jump square is finite and the regular observer admits the usual paired small-mark localization. The large-mark observer terms are integrable after integrating over outputs. Features of both indices are taken on the entire declared law.

For \(G,G_\pm>0\), put \(\ell=\log(G_\pm/G)\), \(m=Nd\), and \(\Psi(t)=e^t-1-t\). Then \(e^{\ell+x}-1-x=\ell+\Psi(\ell+x)\). Over \(x\leq m\) the minimum is attained at \(\min(-\ell,m)\) and equals \(\ell+\phi((-\ell-m)_+)\), \(\phi(s)=e^{-s}-1+s\). The two orientations can be minimized separately to give exactly (2) over the declared pair of half-lines. The physical interval also has \(x\geq m-Nr_0\). If both endpoints are imposed, the box minimum adds the nonnegative term \(\Psi((\ell+m-Nr_0)_+)\) per orientation. Dependencies between the two actual receivers could improve either lower envelope. At a positive sender with \(G_\pm=0\), the half-line expression has the finite limit \(-1-m\). At \(G=0\), the unnormalized expression above reduces to the nonnegative incoming term. These conventions matter only for observers with zeros.

The bounded Hessian controls the paired log difference by \(C(\kappa|w|)^2\) near zero. The stretched-exponential potential has a global \(\beta\)-Hölder bound, giving \(C(\kappa|w|)^\beta\) outside, with \(\beta<\sigma\). The Student and the specified SKR directions have the two-sided logarithmic translation bound in that region. The radial integral over both ranges is \(C\kappa^\sigma\). Dropping the two nonnegative clipping remainders gives (3) with \(q_{\rm hi}\) and the true Euler mass \(E\).

## Gaussian reserve and its moments

For the two Gaussian shifts, \(\ell_\pm=-b/2\pm\xi\). Formula (4) follows from (2). By monotonicity of \(\phi\), (4) is at least \(q[\phi((|\xi|-m)_+)-b]\). On \(4n\leq|\xi|\leq5n\), \(n=1+m\), the \(\phi\) term is at least \(3n\). Directly from (1), each exponential is nonnegative and \(x,y\leq m\), so the alternative bound is \(-2qn\). Use the first bound when \(b\leq n\) and the second when \(b>n\), enlarging the adverse constant by at most the reserved band coefficient. This gives the stated \(cq_{\rm lo}n\) band benefit and \(Cq_{\rm hi}\min(b,n)\) cost.

Radial integration along each unit direction \(\omega\) in the band gives a positive constant times \(|a\cdot\omega|^\sigma n^{-\sigma}\). Its angular integral is \(c_{d,\sigma}|a|^\sigma n^{-\sigma}\), also when \(a=0\). For the cost use \(b\leq\kappa^2|w|^2\). Splitting the radial integral at \(\sqrt n/\kappa\) gives \(C_{d,\sigma}\kappa^\sigma n^{1-\sigma/2}\). This yields (5) with the paired factor absorbed into the structural constants. If the mark map vanishes, the mark current and score vanish and the normalized score can be defined as zero.

In the joint exponential moment the factor \(e^m\) cancels the true \(u\). Under the base conditional Gaussian, \(a\) is centered with covariance \(A\), and \(\kappa^2=\operatorname{tr}A\). All eigenvalues of \(A/\kappa^2\) are at most one. The Gaussian determinant formula then gives at most \((1-2c_0)^{-d/2}\) per channel for \(c_0<1/2\). Since \(\beta_i\leq1\), the bound is uniform in \(N,\alpha,\Gamma\). Separately \(\int e^m\,d\omega\leq2\). Jensen first gives \(\int m\,d\omega/E\leq\log(2/E)\), then gives the stated power \(1-\sigma/2\) by concavity. The normalized measure here is the actual Euler measure divided by its mass \(E\).

## Faces and shrinking observers

At the coarse face retain the original own-color component of the full common population. Its weight has conditional mean at least \(\exp[-N(C_H\alpha+o_j(1))]\) by Jensen. A positive fixed kernel has a positive minimum across a compact output ball and the compact anchor sets, giving positive harmonic-mean mass after the fixed-\(\alpha\) limit with \(N=A_*/\alpha\).

On a fine good fiber, if either opposing feature is inactive or has already exited then its own deficit equals \(r_0\). For two active features at nearby phases the barrier bounds give \(W_0\leq d_0\), \(W_1\geq1-d_1\). OCC's same-time modulus then yields \(d_0+d_1\geq c\alpha z\) for small \(\alpha z\), large \(z\) and the stipulated classical limiting order. Hence one channel on this fiber has weight at most \(e^{-cA_*z/2}\) throughout. Its good output subdensity is bounded by this factor times the full ordinary good output density. For the full harmonic mean, add the two bad subdensities and integrate their literal independent noise tails. This proves (6), with the single stable-tail exponent retained for stable observations.

A homothetic observer derivative costs \(C|\epsilon'/\epsilon|(1+\Phi)\) pointwise for the standardized stretched-exponential potential \(\Phi\). A small positive exponential moment of \(\Phi\) exists under the base kernel, and \(u_i,\beta_i\leq1\), so Jensen with \(d\omega/E\) gives the stated \(E[1+\log(C/E)]\) bound. Gaussian covariance contraction instead uses the genuine squared score term. Neither calculation establishes a lower entropy face strong enough to contradict (6).

**Dependencies.** Checked the BSH28 stopped hinge and bracket in 7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3, audit 2e0717261d34640a93379c52ba4ab33c4f29ea4a, and the OCC28 v2 pathwise modulus in 00fbd8098b5e1de5db9ad162782bb52ec5c7c87c, audit aed6ba8c3089654dd3cab09d0b24f8ff94c3d25a. The fixed-rate SBR28 variant uses 9cebeda3f0951d201b2f6ed53ee7a56c8be97306, audit 84a55a28180ad3febf1032cba2d0e2d95837fa20.
