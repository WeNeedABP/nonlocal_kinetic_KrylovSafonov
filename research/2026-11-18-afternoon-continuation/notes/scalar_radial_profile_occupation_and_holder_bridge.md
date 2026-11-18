# HMC30 — Deterministic radial profiles, explicit evolutions, and a restricted Hölder theorem

Date: 2026-11-18. Author: /root/repository_identity.
**Proved deduction from HAO30 and the audited conditional bridge; independent audit requested.**

Sources:
- HAO30, \`root_homogeneous_angular_kernel_occupation_estimate.md\`, blob \`0cb62d1a2a6a0c079fcea5fadec94d11fc82d9a1\`.
- Independent HAO audit SC-HAO30-A1, blob \`c68ea545825407fd904e2f0e9c8b33a9217c6c9b\`.
- CB7, \`research/legacy-root/notes/undated/conditional_holder_bridge.md\`, ledger blob \`2cd23572809bca17986841017590f6810fba2d10\`. The ledger identifies the independently audited whole proof \`a9215b8527295624d8b2de630e715b0af747a5be\` and its audit \`8c1d7e9e0b7f355ff52271a7a02770f720f3e257\`.
- CB7 includes the precise CB2 open-box accessibility, CB3 near-full growth, CB4 scale enlargement, CB5 geometric covering, CB6 oscillation, and its NB2 exterior-tail deduction. These existing implications are used in their stated classical domain.

This note does not replace those inherited growth arguments by the assertion that an occupation bound automatically implies hitting.

## 1. Uniform occupation for one bounded deterministic radial profile

Fix a measurable deterministic function
\[
 0\le b(t,r,\omega)\le1,\qquad b(t,r,-\omega)=b(t,r,\omega).
\]
Let the actual predictable angular feature satisfy
\[
 \lambda\le a_t(\omega)\le\Lambda,\qquad a_t(-\omega)=a_t(\omega).
\]
History dependence is allowed in \(a_t\). Consider an existing kinetic law with actual row
\[
 q_t(r\omega)=\lambda+
       b(t,r,\omega)\,[a_t(\omega)-\lambda].                 \tag{1}
\]
There is no additional velocity drift in the symmetric convention. The fixed bounds \(\lambda\le q\le\Lambda\) are immediate.

**Claim.** The full HAO occupation estimate holds for (1), with the same structural choice of some \(\gamma>1\) and constants independent of \(b\). Thus
\[
 \int_0^T\int\rho_t(z)^\gamma\,dz\,dt
 \le C T^{1-D(\gamma-1)},\qquad D=d(1+2/\sigma),\quad D(\gamma-1)<1.
                                                               \tag{2}
\]

**Proof.** At a fixed physical time and observation amplitude, let \(p\) be the smoothed actual phase law and
\[
 A_\omega(y)
 =\frac{\int K(y,z)\,E[a_t(\omega)1_{Z_t\in dz}]}{p(y)}
 \in[\lambda,\Lambda].
\]
Because \(b(t,r,\omega)\) is deterministic and phase independent, the actual smoothed row at mark \(r\omega\) is exactly
\[
 A_{r,\omega}(y)=\lambda+b(t,r,\omega)[A_\omega(y)-\lambda].
\]
Therefore for any two observation endpoints,
\[
 |A_{r,\omega}(y')-A_{r,\omega}(y)|^2
 \le |A_\omega(y')-A_\omega(y)|^2.                    \tag{3}
\]
Apply HAO(2) to the actual endpoints and the actual row \(A_{r,\omega}\). Its full stable coercive term retains the same \(\lambda/2\) coefficient. Its nonnegative debit is bounded by the full-radius debit for the one angular feature \(A_\omega\), by (3). HAO's finite Bregman bridge, full heat subordination, amplitude cascade, and age telescope now apply to that one feature without change. In particular the proof does not subordinate the masked kernel itself or assert an equality after removing \(b\); it only enlarges a nonnegative debit. This proves (2).

The arbitrary profile \(b\) may depend on time and direction. It is not allowed to carry additional unresolved dependence on the random history or sending phase. Such dependence would prevent the exact factorization preceding (3).

The special profile
\[
 b_\eta(r,\omega)=1_{\{r\ge\eta\}}
\]
gives, uniformly in \(\eta>0\),
\[
 q_\eta(t,x,v,r\omega)
   =\lambda+[a(t,x,v,\omega)-\lambda]1_{\{r\ge\eta\}}.    \tag{4}
\]
This is the precise finite-activity approximation needed below.

## 2. Explicit evolution for the approximating rows

For any measurable \(a(t,x,v,\omega)\in[\lambda,\Lambda]\), use an additive small-jump velocity process with Lévy measure
\(\lambda1_{\{|w|<\eta\}}|w|^{-d-\sigma}dw\).
Independently propose marks \(|w|\ge\eta\) at rate
\(\Lambda|w|^{-d-\sigma}dw\,dt\), with independent uniform acceptance marks. Accept a proposal at the actual prestate with probability \(q_\eta(t,X_{t-},V_{t-},w)/\Lambda\). Between the finitely many proposal times on each finite interval, evolve the additive small jumps and \(X'=V\).

This is exactly the constructive CB7a mechanism. It works for arbitrary measurable state dependence, creates a time-inhomogeneous strong Markov family, retains true receiving states, and has the displayed compensator. Evenness cancels all finite annular truncation drifts. The stable upper bound gives nonexplosion. No martingale uniqueness assertion for the limiting measurable kernel is required.

For a general profile \(b\), replace it by \(b1_{\{r\ge\eta\}}\); the same construction works and the uniform occupation estimate (2) remains valid. Backward characteristics are constructed with \(X'=-V\) and the reversed deterministic time arguments. Time reversal of the coefficient arguments does not reverse a realized stochastic path.

## 3. The precise projected-occupation premise

Let \(\tau\) be exit from a normalized unit position-velocity box, and let \(B\) be a Borel set of time and position. Before \(\tau\), velocity lies in the fixed unit ball \(U\). For any constructed global law and \(0<\theta\le1\),
\[
 \begin{aligned}
 E\int_0^{\theta\wedge\tau}1_B(t,X_t)\,dt
 &\le E\int_0^\theta 1_{B\times U}(t,X_t,V_t)\,dt\\
 &\le C\,\theta^{[1-D(\gamma-1)]/\gamma}
                     (|U|\,|B|)^{(\gamma-1)/\gamma}\\
 &\le C_0 |B|^{(\gamma-1)/\gamma}.                    \tag{5}
 \end{aligned}
\]
The first inequality uses domination of the true pre-exit occupation by the unrestricted actual law. No killed generator or receiver replacement is introduced.

Together with the trivial horizon bound, (5) supplies CB1's PO with
\[
 \Omega(s)=\min\{1,C_0s^{(\gamma-1)/\gamma}\}.
\]
It is uniform in the start, in \(\eta\), and in the deterministic profile \(b\). Conditional restarting is legitimate for the explicit Markov families. Translations, Galilean changes, backward orientation, and kinetic scaling preserve the profile class; rescaling sends \(b(t,r,\omega)\) to the correspondingly rescaled deterministic function and leaves all structural constants unchanged.

This is stronger than merely showing that spatial occupation is absolutely continuous. It is the quantitative modulus used in CB3, together with CB2's separate open-box accessibility construction.

## 4. A class-preserving selector for the homogeneous angular equation

First take \(b\equiv1\). Let the equation have arbitrary measurable angular coefficient \(a(t,x,v,\omega)\in[\lambda,\Lambda]\), even in \(\omega\), with no jump-radius dependence.

Follow the exact normalization, essential-norm clipping, and nonnegative velocity cutoff in CB7b. Thus on the fixed compact comparison region,
\(G=\chi g\) is nonnegative, equals the desired supersolution \(g\), has its velocity support inside the classical region, and satisfies
\[
 TG\ge L_aG\quad\hbox{almost everywhere}. 
\]
Write
\[
 J_\omega G(t,x,v)
   =\frac12\int_0^\infty
      [G(t,x,v+r\omega)+G(t,x,v-r\omega)-2G(t,x,v)]
                         r^{-1-\sigma}\,dr.             \tag{6}
\]
Polar coordinates give \(L_aG=\int_{\mathbb S^{d-1}}a(\omega)J_\omega G\,d\omega\), with the same normalization as the original generator.

The infimum within this angular class is
\[
 {\cal M}_{\rm ang}^-G
 =\int_{\mathbb S^{d-1}}
       [\lambda(J_\omega G)_+-\Lambda(J_\omega G)_-]\,d\omega.
                                                               \tag{7}
\]
The paired small-mark bound and bounded receiving tails justify (6), its joint measurability, and continuity of (7) in the comparison variables. The same compact dominating function as in CB7b suffices. Hence \(TG\ge{\cal M}_{\rm ang}^-G\) everywhere on the comparison region, after the same essential-source representative repair.

An exact measurable even minimizing angular row is
\[
 a_{\min}(\omega)=
 \begin{cases}
 \lambda,&J_\omega G\ge0,\\
 \Lambda,&J_\omega G<0.
 \end{cases}                                             \tag{8}
\]
Evenness follows because \(J_{-\omega}G=J_\omega G\). Restore \(\lambda\) below \(\eta\), obtaining (4). The modification satisfies
\[
 |L_{q_\eta}G-{\cal M}_{\rm ang}^-G|
 \le C(\Lambda-\lambda)\|D_v^2G\|_{L^\infty(K')}
                                      \eta^{2-\sigma}
 =:\varepsilon_\eta\longrightarrow0                    \tag{9}
\]
on the comparison compact. The sign of this error is unnecessary; its upper bound suffices. Under CB7's more general classical domain, use the uniform absolute small-increment integral in place of the displayed Hessian bound.

Then \(G+\varepsilon_\eta(t+1)\) is a nonnegative supersolution for the actual explicitly constructed \(q_\eta\)-law. It has PO by (5), uniformly in \(\eta\). All true exits and exterior values are retained exactly as in CB7.

## 5. Deterministic-profile equations and the same selector

For an original equation with
\[
 q(t,x,v,r\omega)=\lambda+
 b(t,r,\omega)[a(t,x,v,\omega)-\lambda],
                                                               \tag{10}
\]
define \(J_{b,\omega}G\) by inserting \(b(t,r,\omega)\) inside (6). Then
\[
 L_qG=\lambda L_1G+
       \int_{\mathbb S^{d-1}}[a(\omega)-\lambda]J_{b,\omega}G\,d\omega.
\]
Choose \(a_{\min}=\lambda\) when \(J_{b,\omega}G\ge0\), and \(\Lambda\) otherwise. This minimizes the tested generator over the same profile class. The selector is measurable and even; truncating the profile below \(\eta\) gives the same error bound (9).

If \(b\) is only time measurable, joint continuity in time of the class infimum is not asserted. Instead, for almost every fixed time, Fubini gives the supersolution inequality at almost every phase point; the class infimum and the classical kinetic derivative are continuous in phase there, so the inequality holds at every required phase point at those times. The exceptional set is a single deterministic null set of times and contributes zero to every stopped Dynkin integral. This is the same time-measurable selector repair explicitly used in TWK29, \`geometry_temporal_quadratic_windows_krylov_and_holder.md\`, blob \`2935c517ecc445e2ff44bf8a5835468821201f91\`, Section 3.

Thus every process used in the comparison is both explicitly constructible and covered by (2)--(5).

## 6. Restricted Hölder conclusion and its logical dependencies

Apply the inherited CB2--CB7 proof to the constructed supersolution laws:

1. CB2 supplies positive-probability access to an open inner box through the original genuine residual dynamics.
2. CB3 combines that accessibility with the uniform projected-occupation modulus (5) to turn a nearly full high-value cylinder into a positive forward stack.
3. CB4 and the audited CB5 kinetic covering argument give the half-measure-to-point growth statement.
4. CB6 gives one-scale oscillation reduction. The approximation error (9) is sent to zero for each fixed classical solution before claiming a structural estimate.
5. The audited NB2 tail clipping and kinetic scaling iteration gives the target's Euclidean interior Hölder norm estimate for this restricted coefficient class.

Consequently the repository's requested classical interior Hölder estimate holds for every equation of form (10), with constants and positive exponent depending only on \(d,\sigma,\lambda,\Lambda\), uniformly over the deterministic measurable profile \(b\) and the measurable angular feature \(a\). The homogeneous angular class is the special case \(b\equiv1\).

The inherited classical-domain qualification remains: local \(C^1\) kinetic regularity and local \(C^2\) velocity regularity suffice; the more general uniformly absolutely integrable second-difference domain stated in CB7 also suffices. No extension to a merely conditionally convergent principal-value interpretation is asserted here.

## 7. Scope boundary

The selector in (8) depends on the complete radial integral of the test along a direction. It is not the unrestricted pointwise-in-mark extremal selector, which can oscillate arbitrarily in radius. The radius dependence allowed in (10) is one fixed deterministic profile shared by all sending phases. The original unrestricted target permits independent phase-dependent radial oscillations and is not covered.

The main folded research law generally has a selector depending on \(\delta_w^2W\) at each mark radius; it cannot be inserted into this theorem merely because its row is bounded and even. Neither a general phase occupation estimate nor a general Hölder resolution is claimed.
