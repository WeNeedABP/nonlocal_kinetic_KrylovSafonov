# Independent audit of the all-dimensional velocity-moment response

**Audit of AVM31 v1, 18 November 2026.** Reviewer:
\`/root/communication\`. Frozen source:
\`notes/alternative_all_dimensional_velocity_moment_response.md\`,
Git blob \`72a6b97900fd1a065977e2107f039cd38cc7e7b6\`.

**Verdict: NO_GAP_FOUND in AVM1--AVM16 at the stated admissible-row
and imported-entropy scope.** The higher-dimensional Fourier argument
does integrate the transverse variable and never takes an uncontrolled
line trace of an arbitrary \(L^2(\mathbb R^d)\) source. I reconstructed
the operator estimate, cutoff dependence, and matrix covariance
consequence independently. EAD's original phase-entropy theorem remains
an explicitly imported result; this audit does not independently
recertify its upstream entropy proof.

The frozen version explicitly requires the AVM11 multipliers to be
increment-even. Equivalently, \(B_M(t,z,w)=B_M(t,z,-w)\) almost
everywhere. The centered-difference adjoint source uses this
hypothesis, in addition to the displayed bounds. This clarification
is the only change from the first operator draft I reconstructed.

## 1. Whole-kernel L1 estimate

Conditional on the shared positive \(\sigma/2\)-stable subordinator,
the additive isotropic \(d\)-dimensional stable velocity is a Gaussian
process with independent Brownian coordinate directions and the
common random time. Its integrated position and final velocity have
the covariance (AVM4). For vectors \(a,b\in\mathbb R^d\), the two
separated clock intervals give
\[
 (a,b)^T\Sigma(a,b)
 \ge \min(Q_1,Q_2)
 \left[
 \min_{r\in[0,1/4]}|ar+b|^2+
 \min_{r\in[3/4,1]}|ar+b|^2
 \right]
 \ge c\min(Q_1,Q_2)(|a|^2+|b|^2).
\]
The final inequality follows componentwise from the scalar separated
interval inequality; taking each scalar minimum only lowers the
vector minimum. Both clock masses have all negative moments by their
positive stable Laplace transforms. Thus the Gaussian mixture has
every directional second derivative in ordinary \(L^1\), with a
bound uniform over unit directions.

The actual source mark propagated by free transport is \((sw,w)\).
Kinetic scaling makes it \(s^{-1/\sigma}(w,w)\). The \(L^1\)
centered difference is consequently bounded by
\(C\min(1,|w|^2s^{-2/\sigma})\). Projection against a bounded velocity
test has norm at most its supremum. Integrating in \(s\in(0,H)\)
is bounded by the integral over \((0,\infty)\), equal to
\(C_\sigma|w|^\sigma\) because \(0<\sigma<2\). This proves AVM2
in every fixed dimension, with no product or independent-noise
substitution for the joint kinetic kernel.

## 2. Full Fourier-space L2 estimate

For \(N=|\xi|\ge1\), set \(e=\xi/N\), decompose
\(\eta=be+\zeta\), and put \(u=b+sN\). The exact forward additive
semigroup has shifted source frequency \(ue+\zeta\) and damping
\[
 \exp\!\left(-a\int_0^s|\eta+r\xi|^\sigma\,dr\right).
\]
Since the full norm dominates its parallel component, this is at most
\(\exp(-cN^{-1}|u-b|^{1+\sigma})\). The cosine multiplier is bounded
by the sum of
\[
 C\min(|u-b|^2/M^2,1)
 \quad\hbox{and}\quad C(b^2+|\zeta|^2)/M^2
\]
uniformly in the physical mark direction.

Writing \(h=N^{1/(1+\sigma)}\), the resulting one-dimensional
\(u\)-kernel has \(L^2\) norm at most
\[
 C h^{-\sigma-1/2}
       [\min((h/M)^2,1)+(b^2+|\zeta|^2)M^{-2}].
\]
For the first term, multiplication by \(M^\sigma\) and optimization
over \(1\le h\le M\) gives \(M^{-1/2}\) if \(\sigma\le3/2\)
and \(M^{\sigma-2}\) if \(\sigma\ge3/2\). The range \(h\ge M\)
contributes at most \(M^{-1/2}\). The second term is bounded by
\((b^2+|\zeta|^2)M^{\sigma-2}\), since \(h\ge1\).
These are exactly AVM8.

Cauchy--Schwarz along \(u\) gives the actual fiber norm
\[
 F_e(\zeta)=\|\widehat F(\omega,\xi,\cdot e+\zeta)\|_{L^2(\mathbb R)}.
\]
For almost every \((\omega,\xi)\), Fubini identifies its squared
\(L^2(e^\perp)\) norm with the full velocity-frequency norm of
the source. The remaining \(b\)-integral is \(A_e(\zeta)\).
The radial Schwartz bound on \(\widehat\psi\) gives
\[
 A_e(\zeta)\le C_L(1+|\zeta|)^{3-L},
\]
uniformly in \(e\); choosing \(L>3+(d-1)/2\) gives the required
uniform \(L^2(e^\perp)\) bound. The last Cauchy--Schwarz inequality
therefore integrates, rather than evaluates, all transverse
frequencies. The dependence of \(e\) on \(\xi\) is harmless because
the bound is direction-uniform and valid on each full \(L^2\)
frequency fiber.

For \(|\xi|\le1\), direct finite-lag control of the cosine gives
\(C|w|^2(|\eta|+H)^2\). Full \(d\)-dimensional Cauchy--Schwarz
against \(\widehat\psi\), translation of the source frequency, and
integration in \(s\) give \(C_{H,\psi}|w|^2\). The inequality
\(M^{\sigma-2}\le e_\sigma(M)\) closes this part. Ordinary
time/space Plancherel proves AVM3. Approximation is compatible with
the separately established \(L^1\) definition on the common domain.

## 3. Entropy splitting and covariance algebra

For \(f_M\) at the imported EAD scope, the actual centered source is
\(D_w(B_M f_M)\). The low-density truncation at
\(L=e_\sigma(M)^{-1}\) has full phase \(L^2\) norm at most
\(\sqrt{LH}\); the high-density part has \(L^1\) mass at most
\(\mathcal E(f_M)/\log L\). Integrating AVM2--AVM3 over the
annulus costs, respectively, a constant and \(C_dM^\sigma\).
Thus AVM12 follows from the uniform EAD entropy bound.
No multiplier regularity or replacement of the source law enters.

For the compact velocity cutoff supported in \(B_B\),
\(|m|,|m_*|\le B\) and \(\|C_*/A_*\|_{\rm op}\le B^2\).
The identity
\[
 A(m-m_*)=(b-b_*)-(A-A_*)m_*
\]
proves the first AVM14 bound. Expanding \(A(\Sigma-\Sigma_*)\)
and using
\(\|mm^T-m_*m_*^T\|_{\rm op}\le2B|m-m_*|\)
gives the second with coefficient \(3B^2\). On \(A=0\), assign
any bounded convention for the conditional moments; the weighted
inequality is unaffected.

The additive joint kernel is strictly positive, also seen from its
nondegenerate Gaussian mixture. After any common initial probability,
its density is positive at each positive time. Its compactly weighted
conditional covariance is therefore positive definite when the
cutoff is positive on an open ball. Continuity on each compact
interior spacetime set gives the stated positive minimum eigenvalue.
The matrix norm inequality and its finite list of scalar smooth
velocity observations prove AVM15.

## 4. Removing the velocity cutoff

For \(\chi_R(v)=\chi(v/R)\),
\(\widehat{\chi_R}(\eta)=R^d\widehat\chi(R\eta)\).
Changing variables in AVM9 shows that the high-frequency
\(L^2(e^\perp)\) bound grows at most \(R^{(d-1)/2}\).
The low-frequency Cauchy--Schwarz factor grows at most \(R^{d/2}\),
uniformly for \(R\ge1\). The \(L^1\) operator factor is uniform in
\(R\) because the cutoff supremum is uniform.

The common positive entrance moment and the original stable upper
bound give a uniform velocity moment at any smaller exponent
\(0<\beta<\min(1,\sigma)\) allowed by that entrance. The two actual
velocity tails therefore cost \(C_H R^{-\beta}\). This establishes
AVM16. With \(R=e_\sigma(M)^{-1/(4d)}\), the first term is
\(e_\sigma(M)^{3/8}\), the tail is
\(e_\sigma(M)^{\beta/(4d)}\), and the entropy term remains
\(1/\log M\). All tend to zero.

The result is a strong proper-family statement for one arbitrary
shrinking admissible shell. It does not pay the information in an
unrestricted infinite shell collection, and it does not prove a
regular modulus for a conditional covariance plane field.

