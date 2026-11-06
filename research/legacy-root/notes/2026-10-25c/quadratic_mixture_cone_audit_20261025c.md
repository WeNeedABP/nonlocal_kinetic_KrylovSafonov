# Independent audit of the fixed quadratic-mixture obstruction

Date: 2026-10-25. Auditor: /root/phase_selection/audit_pas/audit_cantor.
Verdict: **NO GAP FOUND in the stated smooth instantaneous scope.**
The same fixed contrast, posterior sequence, and scalar source-rate
sequence defeat every fixed nonzero mixture in the stated
transport-dissipative cone. This does not address arbitrary functionals,
time-integrated estimates, or the target regularity theorem.

## 1. Frozen source and provenance

The author confirmed the following file was frozen before review:

| Source | SHA256 | Git blob |
|---|---|---|
| quadratic_mixture_cone_obstruction_20261025c.md (QMC) | f931d9cdc72c37b5f07609bba37aed889f43ee0a57340af1deaaadc46ceb402a | c2e892192f2a854c8d08bf4e9470df8b5198d63e |

I read the complete source and checked that its local bytes have those
hashes. The exact dependencies were also read and reconstructed:

| Dependency | SHA256 |
|---|---|
| full_quadrant_bounded_jump_identity_20261025c.md (FQB) | 28c35e17b4fc26a7a8202bd195427cde969b734a1394624ccb0c06e41645681b |
| full_quadrant_modulation_obstruction_20261025c.md (FQM) | d9ea8ece086f39ba223d3e5b74c543d58e1a284b3b87aa2c2ca004bff0d0766a |

Their detailed independent audit is
full_quadrant_modulation_audit_20261025c.md. That audit reconstructs the
critical constants, full spatial zero mode, signed odd-tail identity,
moment-paid bounded-jump remainder, real-velocity localization, uniform
logarithmic asymptotics, shape bound, and rescaling. The present audit
checks the additional all-mixture quantifiers, cone characterization,
and common contrast threshold. No numerical probe is used as a proof,
and no source or checkpoint file was edited.

The scope is \(d=1\), \(0<\sigma<1\), smooth compact-velocity posterior
fields on a periodic mass-label circle, constant mass and mean at the
transport instant, and a scalar source rate multiplying the fixed
bounded-jump symmetric generator. The example uses \(M=2\pi\), \(m=1\),
and conditional mean zero. Mixture coefficients can depend on the
previously fixed contrast and on \(\sigma\), but are fixed as
\(N\to\infty\).

## 2. Physical transport formula and sufficiency of the cone

Let \(E_{\rm even}\) and \(E_{\rm odd}\) have precisely the physical
normalizations in FQB:

\[
 E_{\rm even}=-\frac1{C_e}\int da\,dv\,dw\,
                   \pi_a(v)\pi_a(w)|v-w|^\sigma,
 \qquad
 E_{\rm odd}=\frac1{C_o}\int \pi\,H_a(h*\pi).
\]

The Fourier multiplier of
\(E_{\alpha,\beta}=\alpha E_{\rm even}+\beta E_{\rm odd}\) on nonzero
spatial modes is
\((\alpha-\beta\operatorname{sgn}n\operatorname{sgn}\xi)
|\xi|^{-1-\sigma}\).
For circumference \(M\), normalized spatial coefficients, and inverse
velocity Fourier factor \(1/(2\pi)\), the physical energy prefactor is
\(M/(2\pi)\) and transport gives
\(\partial_\tau\Pi_n=m(2\pi n/M)\partial_\xi\Pi_n\).
Their cancellation yields exactly

\[
 (E_{\alpha,\beta})'_{\rm tr}
 =-m(1+\sigma)\sum_{n\ne0}|n|\int
 [\beta-\alpha\operatorname{sgn}n\operatorname{sgn}\xi]\,
 |\Pi_n(\xi)|^2|\xi|^{-2-\sigma}\,d\xi .
\]

The zero spatial mode has zero transport tangent, while its physical
energy is retained for collisions. The boundary at \(\xi=0\) vanishes
because nonzero spatial modes have zero velocity mass and a finite
first moment; exact constant conditional mean in fact gives an additional
order of cancellation for the example. Smoothness and compact support
justify the high-frequency integration and mode summation.

For \(\beta\ge\alpha\ge0\), the two quadrant coefficients are
\(\beta-\alpha\) and \(\beta+\alpha\), both nonnegative. Thus the formula
has the favorable sign. This checks the formula itself, including its
coefficient, rather than only the sign.

## 3. A concrete smooth centered test proves necessity

QMC's necessity assertion can be made explicit without using a function
that is simultaneously compactly supported in velocity and Fourier
frequency. Suppose \(\alpha\ge0\) and \(\beta<\alpha\).
Choose a nonzero real smooth compactly supported \(g\) in \((-1,1)\),
and for \(K\ge1\) define the complex velocity profile

\[
 \psi_K(v)=K^{-2}\partial_v^2[g(v)e^{iKv}].
\]

It satisfies
\(\int\psi_K\,dv=\int v\psi_K(v)\,dv=0\) exactly, by integration by
parts, and its supremum norm is bounded independently of \(K\).
Choose a fixed centered smooth probability density \(\pi_0\), compactly
supported in \((-2,2)\), that is strictly positive on \([-1,1]\).
For a sufficiently small fixed \(\varepsilon>0\),

\[
 \pi_a(v)=\pi_0(v)+\varepsilon
                  \operatorname{Re}[e^{ia}\psi_K(v)]
\]

is a nonnegative smooth posterior field with mass one and mean zero for
every label. Only the spatial modes \(n=1,-1\) vary. The velocity
transform of the \(n=1\) profile is

\[
 \widehat\psi_K(\xi)=-(\xi/K)^2\widehat g(\xi-K).
\]

Write

\[
 I_+(K)=\int_{\xi>0}|\widehat\psi_K(\xi)|^2
                              \xi^{-2-\sigma}\,d\xi,\qquad
 I_-(K)=\int_{\xi<0}|\widehat\psi_K(\xi)|^2
                              |\xi|^{-2-\sigma}\,d\xi .
\]

A fixed interval where \(\widehat g\) is nonzero, translated to frequency
\(K\), gives \(I_+(K)\ge cK^{-2-\sigma}\) for large \(K\).
For every sufficiently large fixed integer \(L\), Schwartz decay gives

\[
 I_-(K)
 \le C_LK^{-4}\int_0^\infty
                u^{2-\sigma}(K+u)^{-2L}\,du
 \le C_LK^{-1-\sigma-2L}
 =o(K^{-2-\sigma}).
\]

The reality-related \(n=-1\) mode supplies the identical reflected
contribution. Hence the bracketed transport integral, up to a positive
constant, is

\[
 (\beta-\alpha)I_+(K)+(\beta+\alpha)I_-(K)<0
\]

for all sufficiently large \(K\). The overall transport derivative is
strictly positive. This also covers negative \(\beta\): the fixed
opposite-quadrant coefficient cannot overcome the vanishing relative
leakage. Thus, among mixtures with \(\alpha\ge0\), the all-profile
transport sign requires \(\beta\ge\alpha\).
The zero mixture is harmless but expressly excluded from the later
obstruction. This establishes exactly the claimed cone, not a necessity
statement about other types of functionals.

## 4. The scaled FQM sequence makes every fixed transport term small

FQM's direct characteristic-function estimate proves the stronger bound
without any quadrant multiplier:

\[
 S_\sigma(\pi^N)=\sum_{n\ne0}|n|
       \int|\Pi_{N,n}(\xi)|^2|\xi|^{-2-\sigma}d\xi
 \le C_\sigma N .
\]

This follows from
\(\sum |n||\Pi_{N,n}|^2\le CN|\xi|^4\) below unit velocity frequency
and \(C(N+|\xi|)\) above it. The latter is integrable against
\(|\xi|^{-2-\sigma}\) because \(\sigma>0\); no frequency tail has
been discarded.

For the rescaled field
\(\widetilde\pi^N(v)=r_N^{-1}\pi^N(v/r_N)\),
\(r_N=N^{-\kappa}\), where
\[
 \frac1{1+\sigma}<\kappa<D=\bar f-f_{\min},
\]
one has
\[
 S_\sigma(\widetilde\pi^N)
       =r_N^{1+\sigma}S_\sigma(\pi^N)
       \le CN^{1-\kappa(1+\sigma)}\longrightarrow0.
\]
Consequently, for every fixed cone coefficient pair,
\[
 |(E_{\alpha,\beta})'_{\rm tr}|
       \le C(\alpha+\beta)N^{1-\kappa(1+\sigma)}
       \longrightarrow0.
\]
The estimate holds simultaneously for the same fields; the constant
depends linearly on the chosen coefficients. The claim does not require
a rate of convergence uniform over unbounded coefficient pairs.

## 5. Collision potential and the common contrast

Applying FQB's two component calculations separately gives
\[
 (E_{\alpha,\beta})'_{\rm coll}
 =-2c_\sigma\int a\pi U_{\alpha,\beta}+R_{\alpha,\beta},
 \qquad U_{\alpha,\beta}=\alpha L_a/\pi+\beta H_aF_a,
\]
\[
 |R_{\alpha,\beta}|
 \le C_{\sigma,\kappa_L}(\alpha+\beta)\Lambda(M+M_2).
\]
Here \(\pi\) in the denominator is the number pi, while \(\pi_a\)
denotes a posterior density. The kernel intensity \(\kappa_L\) is
fixed and distinct from the rescaling exponent \(\kappa\).

On the selected scaled central low plateau, the local logarithmic
coefficient is \(f_{\min}+\kappa\) and the Hilbert coefficient is
\(-\bar f\). Hence
\[
 U_{\alpha,\beta}
 =\frac{\alpha(f_{\min}+\kappa)-\beta\bar f}{\pi}
          \log N+O_{\alpha,\beta}(1).
\]
The coefficient is strictly negative for every nonzero cone mixture:
for \(\alpha>0\) it is at most \(-\alpha(D-\kappa)\), and for
\(\alpha=0,\beta>0\) it is \(-\beta\bar f\).

On the full posterior support, the uniform upper coefficient is
\(\alpha(\kappa+1)+\beta\), by the separate bounds
\(\widetilde L_a\le(\kappa+1)\log N+C\) and
\(|H_aF_a|\le\log N/\pi+C\).
The latter Hilbert bound uses CDF values in \([0,1]\) and spatial
Lipschitz constant \(CN\); its coefficient is \(1/\pi\), not \(2/\pi\).

Use exactly FQM's fixed cutoffs and rates, and write
\[
 A=\left(\int\chi\,da\right)
       \left(\frac1{2\pi}\int\psi\,d\theta\right)>0.
\]
The added rate selects the entire central bump and no side bump for
large \(N\). The quantitative averaging error is \(O(1/N)\), so all
logarithmic coefficients below have uniform \(O(1)\) errors. Thus
\[
 \begin{split}
 \int a_N\widetilde\pi^N U_{\alpha,\beta}
 \le \frac{\log N}{\pi}\big\{
 &\lambda M[\alpha(\kappa+1)+\beta]\\
 &-(\Lambda-\lambda)f_{\min}A
             [\beta\bar f-\alpha(f_{\min}+\kappa)]
 \big\}+O_{\alpha,\beta}(1).
 \end{split}
\]

For \(\alpha>0\), set \(t=\beta/\alpha\ge1\). The relevant ratio is
\[
 R(t)=\frac{\kappa+1+t}{t\bar f-f_{\min}-\kappa}.
\]
Its denominator is positive for all \(t\ge1\), and
\[
 R'(t)=
 \frac{-f_{\min}-\kappa-\bar f(\kappa+1)}
 {(t\bar f-f_{\min}-\kappa)^2}<0.
\]
It is maximized at \(t=1\), where
\(R(1)=(\kappa+2)/(D-\kappa)\). For \(\alpha=0,\beta>0\), the
corresponding ratio is \(1/\bar f=\lim_{t\to\infty}R(t)\), which is
smaller. Therefore the single sufficient condition
\[
 \frac\Lambda\lambda>
 1+\frac{M(\kappa+2)}
          {f_{\min}A(\bar f-f_{\min}-\kappa)}
\]
makes the displayed weighted integral negative of order \(\log N\)
for every fixed nonzero mixture in the cone. This is exactly FQM5's
contrast, since \(C_{\rm sel}=f_{\min}(D-\kappa)A/\pi\).
The same posterior fields and the same rates work for all mixtures;
one does not select new rates after seeing \((\alpha,\beta)\).

Second moments tend to zero, so the remainder is uniformly bounded
for each fixed mixture. Multiplication by \(-2c_\sigma<0\) gives
\[
 (E_{\alpha,\beta})'_{\rm coll}\ge c_{\alpha,\beta}\log N
                                      -C_{\alpha,\beta}
             \longrightarrow+\infty,
\]
where \(c_{\alpha,\beta}>0\). The transport contribution tends to zero
by Section 4, and the physical endpoints stay bounded by
\(C(\alpha+\beta)(M+\sqrt{MM_2})\).

## 6. Verdict and quantifier limits

The frozen QMC assertion is valid. There is one fixed finite contrast
and one smooth centered sequence, with associated smooth scalar rates,
such that every fixed nonzero cone mixture has unbounded positive
combined instantaneous derivative and bounded moment endpoints.
Allowing the coefficients to depend on that already fixed contrast
does not avoid the result, because they still remain fixed in \(N\).
Coefficients tending to zero with \(N\), general nonquadratic or
nonlocal-in-time functionals, and additional unproved inverse-spread
terms are outside this claim.

No source repair was needed. The explicit localized perturbation in
Section 3 fills out the source's short necessity argument and checks
that positivity, centering, and real compact velocity support can all
be retained. All collision conclusions retain FQB's bounded-jump
scalar-rate scope. The example has no proved temporal persistence and
therefore supplies no time-integrated obstruction or counterexample
to the exact research target.
