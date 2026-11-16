# Actual receiving energy under a strictly lower-order residual moment

Date: 2026-11-16 UTC. Author: /root/challenge_geometry.
Identifier: LOR26, version 1.
Status: complete proper-class candidate; independent audit requested.
The theorem concerns the SAME native smooth classical stages and actual
natural propagator. No new Borel-row existence or uniqueness theorem is
asserted. The unrestricted principal-order coefficient remains outside
the additional hypothesis.

## 1. Additional hypothesis and conclusions

Fix \(d\geq1\), \(0<\sigma<2\), and one constant \(a_0>0\).
At each native classical stage let the ORIGINAL row be
\[
 q(t,x,v,w)=a_0+b(t,x,v,w),\qquad
 \lambda\leq q\leq\Lambda,\qquad q(z,w)=q(z,-w).
\]
Assume that for some FIXED \(0\leq\vartheta<\sigma\),
\[
 K_\vartheta=
 \sup_{t,x,v}\int_{0<|w|\leq1}
          |w|^\vartheta |b(t,x,v,w)|\,|w|^{-d-\sigma}dw
 <\infty.                                                     \tag{LOR1}
\]
All constants below are uniform only when this moment is uniform in
the native classical index. Its absolute residual activity may be
infinite. The residual can be signed, and no regularity of its
dependence on \(t,x,v\) enters a quantitative constant.

Keep the native ground, receiver and FULL natural row:
\[
 m=d+\sigma,\quad g(v)=c_g\langle v\rangle^{-m},\quad
 Z=\int g^2,\quad\eta(v)=g(v)^2/Z,\quad
 Q_g(z,w)=q(z,w)\frac{g(v+w)}{g(v)}.                            \tag{LOR2}
\]
The natural canonical drift is retained through the exact ground
identity. Let \(U\in[0,1]\) be NLA's SAME actual harmonic adjoint of
its fixed later reward. Let \(d{\cal S}\) be the actual nonnegative
finite source measure, with its original parent positions \(X_s\),
immutable bit \(I\), and a bounded gate independent of the fresh
receiver. Put
\[
 M=\int d{\cal S},\qquad
 \delta=\int d{\cal S}\int\eta(v)|U(s,X_s,v)-I|\,dv.
\]
Every source time has a fixed buffer \(\Delta>0\) before the end of
the harmonic strip. The actual receiving work is
\[
 {\cal E}_{\rm src}=
 \int d{\cal S}\int\eta(v)Q_g(s,X_s,v,w)
                |\Delta_w U(s,X_s,v)|^2\,dv\,\nu_\sigma(dw).    \tag{LOR3}
\]

Set
\[
 \chi=2-\frac d m=\frac{d+2\sigma}{d+\sigma}\in(1,2).
\]
Choose once and for all
\[
 \max\{\vartheta,\sigma/\chi\}<\beta<\sigma,\qquad
 \frac{\sigma}{2}<\beta'<\frac{\beta\chi}{2}.                   \tag{LOR4}
\]
These choices are possible because \(\chi>1\) and
\(\vartheta<\sigma\). Define
\[
 p=1-\frac{\sigma}{2\beta'}>0,\qquad
 r=\frac{\beta\chi}{2\beta'}>1,\qquad
 a=\frac{\beta\chi}{2\sigma}\in(1/2,1).                        \tag{LOR5}
\]
There is a structural \(c>0\), depending on the displayed exponents,
such that for
\[
 \ell_0=\min\left\{1,
          \left(\frac{c}{1+K_\vartheta}\right)^{
                         \sigma/(\sigma-\beta)}\right\},
 \qquad \ell=\min(\Delta,\ell_0),                              \tag{LOR6}
\]
one has
\[
 \boxed{\quad
 {\cal E}_{\rm src}\leq C\ell^{-r}M^{1-p}\delta^p .
 \quad}                                                       \tag{LOR7}
\]
For \(M=0\) the conclusion is zero. For \(\delta=0\) it is zero
without any limiting convention beyond continuity.

The SAME actual causal cross propagation has a full-phase total
variation bound. If
\[
 \langle C_B^U,\phi\rangle
  =\int \alpha_s\,dm_s(x)\int\eta(v)Q_g
                          \Delta U\,\Delta\phi\,dv\,\nu_\sigma(dw)
\]
is the literal source from this same \(d{\cal S}\), then on a fixed
output interval \([0,H]\)
\[
 Z_U(t)=\int_0^t(P^g_{s,t})^*(C_B^U)_s\,ds
\]
is a finite signed spacetime/phase measure satisfying
\[
 \|Z_U\|_{\rm TV}\leq C_{K_\vartheta,H}
                                      \sqrt{M{\cal E}_{\rm src}}.       \tag{LOR8}
\]
For its exponentially killed version \(Z_{U,k}\), \(k\geq1\),
\[
 \boxed{\quad
 \|k Z_{U,k}\|_{\rm TV}
       \leq C_{K_\vartheta,H}k^a
                               \sqrt{M{\cal E}_{\rm src}} .
 \quad}                                                       \tag{LOR9}
\]
The power \(a<1\) comes from an integrable actual backward-test energy
trace. Neither result identifies the ordinary law with a reference law.

## 2. Pointwise kinetic reference smoothing

Let \(S_h\) be the constant kinetic \(a_0\)-stable semigroup. For a
bounded phase function \(F\), define its velocity second-difference
seminorm at fixed INITIAL position by
\[
 [F]_{\beta,v,\infty}
 =\sup_{x,v,\,0<|w|\leq1}
                 \frac{|\delta_w^2F(x,v)|}{|w|^\beta},
 \qquad
 \delta_w^2F=F(x,v+w)+F(x,v-w)-2F(x,v).
\]
For every \(0<\beta<2\), \(0<h\leq1\),
\[
 [S_hF]_{\beta,v,\infty}
             \leq C_\beta h^{-\beta/\sigma}\|F\|_\infty.      \tag{LOR10}
\]
There is no regularity requirement on the spatial argument of \(F\).

Here is the pointwise form of the Gaussian-score argument in FNT.
Realize the isotropic stable velocity as Brownian motion subordinated
by an independent \(\sigma/2\)-stable subordinator with Laplace exponent
\(\kappa_0 u^{\sigma/2}\), where \(\kappa_0=c_{d,\sigma}a_0\) is the
Fourier coefficient for the declared raw stable mark normalization.
Conditional on the
subordinator, the phase increment
\[
 \left(\int_0^h(h-r)dL_r,\ L_h\right)
\]
is Gaussian. Differentiating initial \(v_j\) translates this Gaussian
in direction \((he_j,e_j)\), including the kinetic shear. The rescaled
covariance dominates
\[
 c\min\{S([h/8,h/4]),S([3h/4,7h/8])\} I_{2d}.
\]
Indeed the two scalar coefficients of the position component belong
to separated compact intervals; the two resulting linear forms have
a uniformly bounded inverse. The subordinator masses have all
negative moments, with
\[
 E S_t^{-q}
   =\frac{\Gamma(q/(\sigma/2))}
           {(\sigma/2)\Gamma(q)}
               (\kappa_0t)^{-q/(\sigma/2)},\qquad q>0.
\]
The squared Gaussian translation score of order two consequently
has expectation at most \(C h^{-4/\sigma}\). Cauchy--Schwarz yields
\[
 \|\partial_{v_j}^2 S_hF\|_\infty
                           \leq C h^{-2/\sigma}\|F\|_\infty.
\]
The same bound for an arbitrary unit direction follows by rotation
or the corresponding directional score. Interpolate the elementary
bounds
\[
 |\delta_w^2S_hF|
       \leq\min\{4\|F\|_\infty,
                    C|w|^2h^{-2/\sigma}\|F\|_\infty\}
\]
to obtain LOR10. In particular this is an all-initial-state estimate,
not an almost-everywhere \(x\) bound that would lose an atomic parent.

## 3. The residual moment is a lower-order velocity forcing

For every bounded smooth \(F\), ORIGINAL increment evenness gives
\[
 L_bF(z)
    =\frac12\int b(z,w)\delta_w^2F(z)\,\nu_\sigma(dw).           \tag{LOR11}
\]
For \(|w|\leq1\), \(\beta>\vartheta\) implies
\(|w|^\beta\leq|w|^\vartheta\). For \(|w|>1\), the row difference
is bounded and the stable mark mass is finite. Therefore
\[
 \|L_bF\|_\infty
   \leq\frac12K_\vartheta[F]_{\beta,v,\infty}
                                    +C\|F\|_\infty.          \tag{LOR12}
\]
No derivative of \(b\) has been taken, and no sender/receiver symmetry
is asserted. Formula LOR11 also preserves the principal-value drift
convention: the ORIGINAL residual is even. The natural row is handled
by conjugation below and is generally not even.

For the native Student ground,
\[
 A^gF=g^{-1}A_q(gF)-V_gF,\qquad
 A_q=v\cdot\nabla_x+L_q,\qquad V_g=L_qg/g,\qquad |V_g|\leq C.
                                                                  \tag{LOR13}
\]
The complete-tail Student bound follows from its relative second
derivatives on small marks and the stable/Student convolution estimate
on large marks; it is uniform over the original even rows.

For either FIXED \(i=0,1\), put
\[
 F_i=g|U-i|.
\]
The absolute value is affine because \(U\in[0,1]\). Thus the SAME
actual harmonic equation implies
\[
 (\partial_s+A_q-V_g)F_i=0,\qquad 0\leq F_i\leq g.               \tag{LOR14}
\]
The reference is used only to estimate this actual function.

## 4. Short-interval Volterra absorption, with the exact native order

Work at a fixed native smooth classical index. NLA4 constructs its
actual smooth flow and its backward fields for every initial phase
point. In particular the individual global phase derivative norms
needed for the following classical identities are finite. They are
NOT retained in any final constant.

At a source time \(s\), choose \(0<\ell\leq\Delta\), and set
\[
 f(a)=F_i(s+\ell-a),\qquad 0\leq a\leq\ell .
\]
Variation of constants, or Dynkin for the constant \(A_0\) process
applied to this already existing classical function, gives POINTWISE
\[
 f(a)=S_af(0)+\int_0^a S_{a-u}
       [(L_b-V_g)F_i](s+\ell-u)\,du.                           \tag{LOR15}
\]
The source at the fixed classical stage is bounded by LOR12 and
the individual smooth seminorm. Also \(v g(v)\) is bounded because
\(m=d+\sigma>1\). Localization of the kinetic drift therefore gives
the same global identity without a spatial density premise.

Write \(q_*=\beta/\sigma\in(0,1)\) and
\(N(a)=[f(a)]_{\beta,v,\infty}\). By LOR10--14, for \(a\leq1\),
\[
 N(a)\leq C a^{-q_*}
    +C(1+K_\vartheta)
        \int_0^a(a-u)^{-q_*}N(u)\,du.                       \tag{LOR16}
\]
The bounded zero-order forcing contributes \(Ca^{1-q_*}\), already
absorbed in \(Ca^{-q_*}\) for \(a\leq1\); its constant contains no
\(K_\vartheta\). Define
\[
 {\cal M}=\sup_{0<a\leq\ell}a^{q_*}N(a).
\]
It is finite at each classical stage; this follows from its
individual derivative bounds, not from the desired estimate.
The beta integral yields
\[
 \sup_{a\leq\ell}a^{q_*}
       \int_0^a(a-u)^{-q_*}u^{-q_*}du
 =B(1-q_*,1-q_*)\ell^{1-q_*}.
\]
Consequently
\[
 {\cal M}\leq C+
       C(1+K_\vartheta)B(1-q_*,1-q_*)
                        \ell^{1-q_*}{\cal M}.
\]
Choose \(c\) in LOR6 so the last coefficient is at most one half.
Then
\[
 \sup_x[F_i(s,x,\cdot)]_{\beta,\infty}
                  \leq C\ell^{-\beta/\sigma}.                \tag{LOR17}
\]
All sources use the same declared \(\ell\); this choice precedes
the native classical/exit passage.

Exactly the same proof applies to \(F=gP^g_{s,t}f_t\) for smooth
bounded terminal \(f_t\), with the right side multiplied by
\(\|f_t\|_\infty\), and with \(\ell=\min(t-s,\ell_0)\).
NLA4 supplies the required actual smooth backward field for each
such test. No Borel terminal smoothing or separate Borel-row
martingale problem is needed for that scoped assertion.

## 5. The Student envelope supplies a higher velocity Sobolev norm

The key tail step uses SECOND differences. It does not impose
\(\beta\leq1\). If \(|F(x,v)|\leq A g(v)\) and
\([F]_{\beta,v,\infty}\leq A L\), with \(L\geq1\), then for
\(0<|w|\leq1\)
\[
 |\delta_w^2F(x,v)|
       \leq C A\min\{g(v),L|w|^\beta\}.                        \tag{LOR18}
\]
Here \(g(v\pm w)\leq Cg(v)\) on bounded shifts.

For every \(u>0\), direct splitting at
\(\langle v\rangle\asymp u^{-1/m}\) gives
\[
 \int_{\mathbb R^d}\min\{g(v)^2,u^2\}\,dv
                                      \leq C u^\chi.         \tag{LOR19}
\]
For \(u\geq1\) this also follows from the finite \(L^2\) mass of \(g\).
Therefore
\[
 \|\delta_w^2F(x,\cdot)\|_2^2
                         \leq C A^2 L^\chi |w|^{\beta\chi}.  \tag{LOR20}
\]
The Fourier second-difference characterization for \(0<\beta'<2\)
now implies, whenever \(2\beta'<\beta\chi\),
\[
 \sup_x\||D_v|^{\beta'}F(x,\cdot)\|_2^2
  \leq C A^2\left(1+
           \frac{L^\chi}{\beta\chi-2\beta'}\right).            \tag{LOR21}
\]
For completeness this characterization follows by Plancherel:
the full \(w\)-integral of
\(|2\cos(w\cdot\xi)-2|^2|w|^{-d-2\beta'}\)
is a positive finite constant times \(|\xi|^{2\beta'}\).
At \(|w|>1\) use \(\|\delta_w^2F\|_2\leq4\|F\|_2\).
Thus all receiving velocities, not only a fixed compact set, have
been included.

Apply this with \(A=1\), \(L=C\ell^{-\beta/\sigma}\) to LOR17:
\[
 \sup_x\||D_v|^{\beta'}F_i(s,x,\cdot)\|_2^2
                                  \leq C\ell^{-\beta\chi/\sigma}.
                                                                  \tag{LOR22}
\]
The decisive condition \(\beta\chi>\sigma\) in LOR4 ensures a choice
of \(\beta'>\sigma/2\). A mere local Hölder bound without the
Student-envelope calculation would not justify this step.

## 6. Interpolation pays the literal full receiving trace

At a fixed actual source point and fixed bit let
\[
 \varepsilon_i(s,x)=\int\eta(v)|U(s,x,v)-i|\,dv .
\]
Since \(|U-i|^2\leq|U-i|\),
\[
 \|F_i(s,x,\cdot)\|_2^2\leq Z\varepsilon_i(s,x).
\]
Fourier interpolation between this norm and LOR22 gives
\[
 \||D_v|^{\sigma/2}F_i\|_2^2
 \leq \|F_i\|_2^{2(1-\sigma/(2\beta'))}
       \||D_v|^{\beta'}F_i\|_2^{\sigma/\beta'}
 \leq C\ell^{-r}\varepsilon_i^p.                             \tag{LOR23}
\]
The exponents are exactly those in LOR5.

For \(e=|U-i|\) and \(F=ge\), the full constant-reference ground
identity is
\[
 \begin{split}
 &\int g(v)g(v+w)[e(v+w)-e(v)]^2\,dv\,\nu_\sigma(dw)\\
 &\qquad=\int[F(v+w)-F(v)]^2\,dv\,\nu_\sigma(dw)
             +2\int\frac{L_0g(v)}{g(v)}F(v)^2\,dv .           \tag{LOR24}
 \end{split}
\]
Its potential sign is PLUS. At symmetric finite mark annuli the
identity follows by expanding both squares and exchanging sender
and receiver in the constant-reference form. The truncated
\(L_0g/g\) ratios are uniformly bounded. LOR23 gives a finite
unweighted \(F\) energy, so monotone convergence on the positive
left side and dominated convergence of the potential prove the
complete identity.

Since \(\eta Q_g=Z^{-1}q\,g(v)g(v+w)\) and \(q\leq\Lambda\),
LOR23--24 and \(\varepsilon_i\leq\varepsilon_i^p\) imply
\[
 \int\eta(v)Q_g(s,x,v,w)|\Delta_w U|^2\,dv\,\nu_\sigma(dw)
                 \leq C\ell^{-r}\varepsilon_i(s,x)^p.        \tag{LOR25}
\]
This holds at EVERY actual source point, including atoms of the
parent spatial law. Integrating the same \(d{\cal S}\) and applying
Jensen on its finite mass proves LOR7.

Only the constant-reference energy was symmetrized in LOR24.
The actual \(q\) was bounded above first. No false receiver symmetry
of the original nondivergence row is used.

## 7. The actual full-phase backward test is integrable at short age

Let \(f(t,x,v)\) be smooth and compactly supported in time and full
phase, and use its ACTUAL backward potential
\[
 \psi_f(s,z)=\int_s^H P^g_{s,t}f_t(z)\,dt .
\]
For each \(t>s\), NLA4 supplies the actual classical field
\(u_{s,t}=P^g_{s,t}f_t\). It has \(|u_{s,t}|\leq\|f\|_\infty\).
LOR17 and the direct LOR20--21 estimate at
\(\beta'=\sigma/2\) therefore give
\[
 \sup_x\||D_v|^{\sigma/2}[g u_{s,t}](x,\cdot)\|_2
       \leq C_{K_\vartheta,H}\|f\|_\infty(t-s)^{-a},\qquad
 a=\frac{\beta\chi}{2\sigma}<1.                               \tag{LOR26}
\]
The zero-order weighted \(L^2\) norm is at most
\(\|g\|_2\|f\|_\infty\). This direct estimate needs
\(\beta\chi>\sigma\), already ensured by LOR4.
It does not claim the sharper finite-activity exponent \(1/2\).

Minkowski in \(t\), followed by LOR24, gives
\[
 \sup_{s,x}\int\eta(v)Q_g(s,x,v,w)
                         |\Delta_w\psi_f(s,x,v)|^2
                           \,dv\,\nu_\sigma(dw)
                         \leq C_{K_\vartheta,H}\|f\|_\infty^2.          \tag{LOR27}
\]
Every tail and the canonical drift have been retained. The time
singularity in LOR26 is integrable precisely because \(a<1\).

For finite mark annuli, the actual propagated cross is an ordinary
finite signed measure. Duality with this smooth full-phase \(f\)
and one Cauchy--Schwarz in the actual source/mark measure yield
\[
 \left|\int_0^H\langle Z_U(t),f_t\rangle dt\right|
      \leq C_{K_\vartheta,H}
              \sqrt{M{\cal E}_{\rm src}}\|f\|_\infty.          \tag{LOR28}
\]
The same estimate for differences of annuli uses only the omitted
\({\cal E}_{\rm src}\), which tends to zero by LOR7. Thus these
ACTUAL signed measures converge strongly in total variation.
Smooth compact tests suffice to identify their total variation
bounds by the usual Radon-measure duality; the limit then acts on
all bounded measurable full-phase tests. This proves LOR8.

This argument never assumes that \(P^g f\) is classical for an
arbitrary Borel terminal \(f\). It first works with NLA's actual
smooth terminal tests and finite mark annuli, then extends the
resulting measure. No replacement of an atomic actual parent by
Lebesgue measure occurs.

With killing \(e^{-k(t-s)}\), LOR26 gives
\[
 \int_0^H e^{-kh}h^{-a}\,dh
                         \leq\Gamma(1-a)k^{a-1}.
\]
The zero-order term has the stronger \(k^{-1}\) bound.
The same duality consequently gives
\[
 \|Z_{U,k}\|_{\rm TV}\leq
 C_{K_\vartheta,H} k^{a-1}\sqrt{M{\cal E}_{\rm src}},
\]
which proves LOR9.

For native \(\delta\leq Cd\), fixed \(M,\Delta,K_\vartheta\), the
recent prefactor is at most \(C h^{-a}d^{p/2}\).
A polynomial width \(h=d^b\) with \(0<b<p/(2a)\), together with a
sufficiently slower logarithmic copy floor and amplification cap,
fits the PRS26 schedule. This is a payment for this actual cross
leg. HBT26 still leaves the distinct immutable-bit main source.

## 8. Strict extension beyond finite activity, and exact limitations

For any \(0<\gamma\leq\sigma\), take
\[
 b(t,x,v,w)=\varepsilon A(t,x,v)
             |w|^\gamma 1_{\{|w|\leq1\}},\qquad |A|\leq1,
\]
with \(\varepsilon\) small enough to keep fixed \(\lambda,\Lambda\).
At any state with \(A\ne0\), the absolute residual activity
\(\int|b|\nu_\sigma\) is infinite. Yet LOR1 holds for every
\(\vartheta<\sigma\) satisfying \(\vartheta+\gamma>\sigma\).
Thus LOR7--9 cover genuine infinite-activity perturbations.
The complete large row in this example is exactly \(a_0\).

More generally, a uniform finite squared residual integral
\[
 \sup_z\int_{|w|\leq1}|b(z,w)|^2\nu_\sigma(dw)<\infty
\]
implies LOR1 for any \(\sigma/2<\vartheta<\sigma\), by
Cauchy--Schwarz and
\(\int_{|w|\leq1}|w|^{2\vartheta}\nu_\sigma(dw)<\infty\).
No path-change-of-measure argument is needed for the conclusions.

However a full principal-order contrast persisting on a positive
angular proportion of every sufficiently small annulus typically
makes \(K_\vartheta=\infty\) for EVERY \(\vartheta<\sigma\).
The target's \(\lambda,\Lambda\) bounds do not imply LOR1.
Allowing the comparator \(a_0\) to depend on the current state
would destroy the constant reference used here and is not an
unannounced extension of the theorem.

At each native smooth stage all identities are for the same actual
law and reward; their derivative norms disappear from the constants.
A passage to a native limiting sequence requires a UNIFORM
\(K_\vartheta\), fixed \(\vartheta<\sigma\), fixed reward gap and the
original limit order. This note proves no general Borel-row
martingale-problem construction. It also pays no sign for HBT21's
remaining immutable source, and therefore claims no target closure.

## Exact source bindings

- NLA v2:
  research/2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md,
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
  Section NLA4 was reopened completely here: its all-initial-state
  smooth actual flow and bounded-smooth terminal evolution justify
  the fixed-stage pointwise interface used in LOR15 and LOR26.
- FNT26 v1:
  notes/native_finite_activity_harmonic_receiving_trace_and_actual_cross_leg.md,
  0c1c46dc1dd1b63c21fe780f75d33a5ee41aed2e, read completely.
  The Gaussian covariance geometry, exact ground identity and
  source/cross organization are inherited. The residual moment,
  Zygmund Volterra absorption, envelope-to-Sobolev step and exponent
  \(a<1\) are the additional arguments in this note.
- BAT26 v1:
  notes/challenge_exact_native_receiving_age_bracket_measure.md,
  8d6da52bcd740099d1f77f54789e406553136dbf.
- HBT26 v1:
  notes/challenge_harmonic_source_square_transfer_to_immutable_risk.md,
  a5ea5d5688beadd69fbd916179c24752334d5463; independently audited in
  root_audit_harmonic_source_square_transfer.md,
  969d90cb8b2bd1f2f77553a542c5df97d2afdcba.
- PRS26 v1:
  notes/native_polynomial_recent_width_and_logarithmic_floor_schedule.md,
  f795b041744fb99fed787de03aaf71b4697ff87d.

The broader historical corpus has not been exhaustively searched for
this proper-class extension. No unrestricted novelty claim is made.
