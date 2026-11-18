# FOS30 — A fixed-power common-field snapshot with negative complete native current

**18 November 2026, version 2. Status: proved auxiliary snapshot counter-calibration.** This note shows that complementary own heights, the prescribed smooth own-tag selectors, the actual extremal comparison-row clock, a bounded smooth field with a global kinetic Hölder upper modulus, and a bounded material PDE time jet do not imply an instantaneous zero-clock native coercivity estimate. The example has genuine finite Euclidean probability priors, keeps every stable mark and every true receiver, and uses the same field and rows throughout a nontrivial band of observation ages.

It is **not** an evolved OHE population from the prescribed initial anchors, a full-future solution, or a counterexample to the repository target. Exact two-anchor saturation is not imposed. In particular it does not refute OMC30's actual physical-time integrated premise.

Sources: AOC30 `55ed9f562ff7b41afd73b2e3ff9a4a92f7cf7bf7`; OHE30 `22396f724ac817ea087d852d3bdc975b38d33e93`; TLB30 `708bd7a5e10f52a39c3a62922daca86c32b8a112`; OMC30 `60c6a006114ce2baba946160c0ee4ba83b4ed126`. The fixed-\(p\) linearization and the extremal-row embedding were proposed by /root. The periodic coefficient was independently reconstructed by /root/forecast_energy. The global finite-prior embedding and complete current argument are given here. Version 2 adds the actual small-RPG-seed extension suggested by /root and the common-folded-row corollary identified by /root/repository_identity; the preceding proof is preserved.

## 1. Conventions and the complete periodic current

Work in one velocity dimension, with \(0<\sigma<2\), and write
\[
 L_\sigma h(v)=\frac12\int_{\mathbb R}\delta_w^2h(v)
                    |w|^{-1-\sigma}\,dw,\qquad
 L_\sigma\cos v=-c_\sigma\cos v,
\]
\[
 A_h(v)=\int_{\mathbb R}|\delta_w^2h(v)|\,|w|^{-1-\sigma}dw,
 \qquad c_\sigma=\int_{\mathbb R}(1-\cos w)|w|^{-1-\sigma}dw .
 \tag{1}
\]
All periodic functions are evaluated on the entire real mark line. Circle Lebesgue measure \(dm=dv/(2\pi)\) is a probability measure. In particular
\[
 A_{\cos}(v)=2c_\sigma|\cos v|,\qquad
 \int A_{\cos}\,dm=\frac{4c_\sigma}{\pi}.                 \tag{2}
\]

Fix \(p=1/4\), \(\lambda=1,\Lambda=4\), and put
\(m_0=(\Lambda+\lambda)/2,\ \Delta=\Lambda-\lambda\).
More generally the argument works whenever
\[
 \lambda<\Lambda(1-p)e^{-p\tau_+}.                       \tag{3}
\]
Let \(f(v)=a\cos v\), with \(a>0\) sufficiently small, and let the two original periodic priors both be \(dm\). Use a **common** exponential scale \(\delta=c\alpha\):
\[
 Y_0=G\alpha,\qquad
 Y_1=G\alpha+\frac{c\alpha}{p}(a-f),\qquad
 g_0=e^{-G/c},\quad g_1=e^{-G/c}e^{(f-a)/p}.              \tag{4}
\]
The common factor \(e^{-G/c}\) can be removed from this periodic calculation by homogeneity. Unlike AOC's original notation, the factor \(1/p\) is in \(Y_1\), not in the exponential scale.

Let \(P_s\) denote Gaussian convolution of variance \(s\), and take observation variance \(p\tau\), where
\(0<\tau_-\le\tau\le\tau_+=1\). Set
\[
 Q_0=1,\quad Q_1=P_{p\tau}e^{(f-a)/p},\quad
 b_0=Q_1^p,\quad b_1=Q_1^{p-1},\quad C_i=P_{p\tau}b_i,
 \quad B=e^{(f-a)/p}C_1.                                \tag{5}
\]
These are the actual optimized first variations of
\(F(Q_0,Q_1)=Q_0^{1-p}Q_1^p\), with the slot weights
\(\omega_0=1-p,\omega_1=p\) kept outside \(b_i\).

Choose the minority row and the original comparison row
\[
 q_1=m_0+\frac{\Lambda}{2}\operatorname{sgn}(\delta_w^2f),
 \qquad
 k^*=m_0+\frac{\Lambda-\lambda}{2}
                        \operatorname{sgn}(\delta_w^2f).
 \tag{6}
\]
The majority row is \(q_0=m_0\). The comparison row lies in
\([\lambda,\Lambda]\), whereas \(q_1\) has the OHE bounds
\([\lambda/2,\Lambda+\lambda/2]\).

Prescribe the material jet \(TY_1=-L_{k^*}Y_1\). The genuine selected-law height drift is then \(-K_1\), with
\[
 K_1=\frac{\lambda c\alpha}{4p}A_f.
 \tag{7}
\]
Consequently its normalized positive exponential clock is
\((p/\delta)BK_1=\lambda BA_f/4\).
The actual receiving ratio is \(e^{u_1}=e^{\Delta_w f/p}\).
Keeping this receiver, its tangent, and (7), the complete minority native current is exactly
\[
 \begin{split}
 {\cal N}_1
 &=p\int L_{q_1}B\,dm-\int B L_{q_1}f\,dm
                                    +\frac{\lambda}{4}\int BA_f\,dm\\
 &=p\int L_{q_1}B\,dm-\int B L_{k^*}f\,dm\\
 &=p\int L_{q_1}B\,dm-m_0\int B L_\sigma f\,dm
                              -\frac{\Delta}{4}\int BA_f\,dm .
 \end{split}                                                   \tag{8}
\]
This is a complete current, not a subtraction of two infinite currents.
The majority current is zero by translation invariance.

At fixed \(p\), uniformly for \(\tau\in[\tau_-,1]\), Taylor expansion gives
\[
 B=1-a+\frac ap[1-(1-p)e^{-p\tau}]\cos v+O_{C^2}(a^2).
 \tag{9}
\]
Indeed the two successive Gaussian convolutions each contribute
\(e^{-p\tau/2}\). Since
\(\operatorname{sgn}(\delta_w^2 f)=-\operatorname{sgn}(\cos v)\)
away from null sets, (8) yields
\[
 {\cal N}_1
 =\frac a4[\lambda-\Lambda(1-p)e^{-p\tau}]
                        \int A_{\cos}\,dm+O(a^2).
 \tag{10}
\]
The error is uniform on the compact age band and in the full stable integral:
the \(C^2\) remainder pays small marks, and its supremum pays large marks.
For the fixed tuple above, choose \(a>0\) so small that
\[
 {\cal N}_1\le-\eta_*a<0
       \quad\hbox{for every }\tau\in[\tau_-,1].             \tag{11}
\]
The Gaussian copy current is nonnegative; subtracting it only strengthens
the negative upper bound.

The extremal comparison row in (6) is essential. Replacing it by \(m_0\)
changes the actual clock and removes the negative first-order term
\(-\Delta A_f/4\) in the last line of (8).

## 2. A bounded common field on disjoint spatial plateaus

Let \(\chi\) be a smooth one-periodic function with values in \([0,1]\)
and with nonempty open flat regions on which it is respectively zero and
one. Choose nonnegative smooth one-periodic functions \(A_0,A_1\), each
of period mean one, whose supports lie strictly inside the corresponding
flat regions.

Let \(\kappa\to\infty\), choose a stripe period
\(\epsilon=\kappa^{-3}\), and define
\[
 W_{\alpha,\kappa}(x,v)
 =G_\kappa\alpha+
 \chi(x/\epsilon)
 \left[1-2G_\kappa\alpha
       -\frac{c\alpha}{p}(a-a\cos(\kappa v))\right].
 \tag{12}
\]
For each fixed \(\kappa\), take \(\alpha\) sufficiently small. Then
\[
 G_\kappa\alpha\le W_{\alpha,\kappa}\le1-G_\kappa\alpha,
 \quad Y_0=W_{\alpha,\kappa},\quad Y_1=1-W_{\alpha,\kappa},
 \quad Y_0+Y_1=1.                                        \tag{13}
\]
On a tag-0 plateau \(Y_0=G_\kappa\alpha\); on a tag-1 plateau
\(Y_1=G_\kappa\alpha+(c\alpha/p)(a-a\cos\kappa v)\).
Velocity jumps leave \(x\) unchanged. Thus **every true receiver**, at every
mark size, stays on the same plateau. Complementarity at a common phase
is nevertheless exact globally.

Here is a convenient explicit global modulus. Write
\[
 d_{\rm kin}(z,z')=\max\{|v-v'|,\ |x-x'|^{1/(1+\sigma)}\}.
\]
For \(d_{\rm kin}\le1\), the ordinary Euclidean Lipschitz constant gives
\[
 |W(z)-W(z')|\le
 \min\{1-2G_\kappa\alpha,\ L_\kappa d_{\rm kin}(z,z')\},
 \quad L_\kappa\le C(\epsilon^{-1}+\kappa+1).
\]
Choose \(G_\kappa\ge1+\log L_\kappa\), increasing it by a fixed constant if
needed. Since
\[
 \min\{A,Lr\}\le A^{1-\alpha}L^\alpha r^\alpha,\qquad
 (1-\alpha)\log(1-2G_\kappa\alpha)+\alpha\log L_\kappa\le0
\]
for sufficiently small \(\alpha\), one obtains
\[
 |W(z)-W(z')|\le d_{\rm kin}(z,z')^\alpha
                         \quad\hbox{for all }z,z'.        \tag{14}
\]
For distances at least one this follows from the oscillation bound.
In particular \(G_\kappa=O(\log\kappa)\) suffices. Fixed equivalent kinetic
gauges are handled by absorbing their comparison constant into \(L_\kappa\).
Equation (14) is an upper modulus. No claim of exact contact between a
specified pair of unit-gap anchors is made.

## 3. Smooth selectors and the actual material jet

Let \(r_0(w)=\min(w^2,1)\), and fix a smooth odd function \(\psi\) with
\(|\psi|\le1\), \(s\psi(s)\ge0\), and
\(|s|-s\psi(s)\le C\). Put \(D=\delta_w^2W_{\alpha,\kappa}\), and define
\[
 q_i=m_0-e_i\frac{\Lambda}{2}
                 \psi\!\left(\frac{D}{\alpha^2r_0(w)}\right),
 \quad e_0=1,\ e_1=-1,
\]
\[
 k^*=m_0+\frac{\Lambda-\lambda}{2}
                 \psi\!\left(\frac{D}{\alpha^2r_0(w)}\right).
 \tag{15}
\]
These are genuine even original-mark rows with the bounds stated above.
Prescribe at the selected physical time \(t_*\)
\[
 TW_{\alpha,\kappa}=-L_{k^*}W_{\alpha,\kappa}.             \tag{16}
\]
This is the exact original comparison equation at that instant.

The own heights then have nonpositive selected-law drifts. On actual
tag-0 senders the drift is zero. On actual tag-1 senders,
\[
 K_1=\frac{\lambda}{4}
       \int D\,\psi\!\left(\frac{D}{\alpha^2r_0(w)}\right)
                       |w|^{-1-\sigma}dw
 \ge \frac{\lambda}{4}A_W-C\alpha^2 .                    \tag{17}
\]
The exact left side is nonnegative. The difference from the ideal
\(\lambda A_W/4\) costs at most \(C\alpha^2\), hence only \(O(\alpha)\)
after normalization by \(c\alpha\). For every fixed \(\kappa\),
dominated convergence as \(\alpha\downarrow0\) gives the sign rows (6)
on the actual tag-1 population. No derivative of a measurable row is used.

A smooth bounded material jet realizing (16) can be written in free-flight
coordinates. If \(a_*(x,v)=-L_{k^*}W_{\alpha,\kappa}(x,v)\), set locally
\[
 W(t,x,v)=W_{\alpha,\kappa}(x-(t-t_*)v,v)
              +(t-t_*)a_*(x-(t-t_*)v,v).
 \tag{18}
\]
The material derivative at \(t_*\) is \(a_*\); \(a_*\) is bounded and smooth
for fixed parameters. This realizes an instantaneous classical material
jet. Equation (16), the modulus (14), and any prescribed global bound on
a longer time strip are **not** asserted away from \(t_*\).

## 4. Genuine Euclidean priors and the barrier envelope

Take a strictly positive smooth product Student probability density
\(\rho(x,v)=\rho_x(x)\rho_v(v)\), with tail exponents large enough for all
fixed moments used below. Its logarithmic derivatives of every fixed
order are bounded. Define genuine Euclidean original priors
\[
 d\mu_i=Z_{i,\epsilon}^{-1}\rho(x,v)A_i(x/\epsilon)\,dx\,dv,
 \qquad Z_{i,\epsilon}\longrightarrow1.                  \tag{19}
\]
They have disjoint spatial supports and finite total mass one.

Use the same TLB barrier \(B(t,z)\) and deterministic source subtraction
\(E(t)\) for both tags, at fixed \(t_*\), with
\[
 \widehat Y_i=Y_i+B-E,\qquad
 g_i=e^{-\widehat Y_i/(c\alpha)}.
\]
The \(O(\alpha^2)\) error in (17) can be included in \(E'\).
Write
\[
 Z_\kappa=e^{E(t_*)/(c\alpha)-G_\kappa/c},\quad
 h(z)=\rho(z)e^{-B(t_*,z)/(c\alpha)},\quad
 {\cal H}=\int h(z)\,dz>0.                               \tag{20}
\]
For fixed \(c,t_*\), \(h\) is independent of \(\alpha,\kappa\) apart from
an inessential vanishing deterministic source correction. It is positive,
integrable, and has bounded logarithmic derivatives of every fixed order.
The last fact uses the fixed barrier exponent \(0<\beta<\min(1,\sigma)\).

On the actual supports in (19),
\[
 d\nu_0=Z_\kappa h(z)A_0(x/\epsilon)\,dz/Z_{0,\epsilon},
\]
\[
 d\nu_1=Z_\kappa h(z)A_1(x/\epsilon)
           e^{(a\cos(\kappa v)-a)/p}\,dz/Z_{1,\epsilon}.
 \tag{21}
\]
The complete source-free barrier clock is kept. Its additional contribution
to the integrated native current is \(O(Z_\kappa)\): the paired barrier
generator is \(O(\alpha)\), and
\(|TB|/\alpha\le C(1+R_{t_*}^{\beta})\), whose integral against
\(\rho e^{-B/(c\alpha)}\) is finite. This estimate is an integrated estimate,
not a false pointwise bound on the negative part of \(TB\).

## 5. Compatible Gaussian observations and a global ratio lemma

For \(r\in[1,2]\), use the kinetic mean \(M_r(x,v)=(x+rv,v)\) and the
compatible Gaussian covariance \(2\theta_\kappa\Gamma_r\), where
\[
 \theta_\kappa=\frac{p}{\sigma\,2^{2/\sigma}\kappa^2}.
 \tag{22}
\]
Its velocity variance is
\(\theta_\kappa\sigma r^{2/\sigma}\), so the rescaled velocity variance is
\(p\tau(r)\), with
\[
 \tau(r)=r^{2/\sigma}/2^{2/\sigma}\in[2^{-2/\sigma},1].
\]
On this compact age band, the full covariance and its free-coordinate
transform are uniformly comparable to \(\kappa^{-2}I\).

Let \(Q_i\) be the actual convolution of (21). Uniformly over **all**
outputs \(y\), and uniformly for \(r\in[1,2]\),
\[
 Q_i(y)=Z_\kappa h(M_r^{-1}y)
          Q^{\rm per}_{i,\tau(r)}(\kappa y_v)
               [1+o_\kappa(1)],                         \tag{23}
\]
where \(Q_0^{\rm per}=1\),
\(Q_1^{\rm per}=P_{p\tau}e^{(a\cos-a)/p}\).
The relative error and its first two derivatives in rescaled physical
velocity directions tend to zero. In particular
\[
 0<c_{p,a}\le Q_1(y)/Q_0(y)\le C_{p,a}<\infty             \tag{24}
\]
globally, for sufficiently large \(\kappa\), independently of \(y,\alpha,r\).

For clarity, the proof of this global statement does not appeal to a
compact-output approximation.

1. Condition on the Gaussian velocity coordinate and integrate the
   spatial coordinate. A bounded periodic primitive of \(A_i-1\),
   followed by integration by parts, gives an error
   \(C\epsilon\kappa\) relative to the same positive convolution.
   The conditional spatial Gaussian variance is comparable to
   \(\kappa^{-2}\). The logarithmic derivative of \(h\) is bounded.
2. The log-Lipschitz bound
   \(h(z+\xi)/h(z)\in[e^{-C|\xi|},e^{C|\xi|}]\)
   permits replacement of \(h\) by its value at \(M_r^{-1}y\), with
   uniform relative error \(O(\kappa^{-1})\), using Gaussian moments.
3. The remaining velocity convolution is exactly the periodic one in
   (23). Normalizations \(Z_{i,\epsilon}=1+o(1)\) are harmless.
4. For derivatives up to order two, put derivatives on the Gaussian
   kernel and multiply by the corresponding power of \(\kappa^{-1}\).
   The same proof uses only fixed Gaussian score moments. The
   periodic-primitive integration introduces at most one additional
   Gaussian derivative, still bounded after this rescaling.

It follows by the ordinary product/quotient rule, and then by Gaussian
backprojection, that the actual \(b_i\) and \(C_i\) converge uniformly,
with two rescaled velocity derivatives, to their periodic counterparts.
Both are bounded globally above and below by positive constants.
This is the step that rules out a Gaussian infinite-incoming-current
artifact in the example.

Also, by periodic averaging against \(h\),
\[
 E_{\alpha,\kappa}(r)
 =\int Q_0^{1-p}Q_1^p\,dy
 =Z_\kappa{\cal H}
       \left[\int(Q_{1,\tau(r)}^{\rm per})^p\,dm+o_\kappa(1)\right].
 \tag{25}
\]

## 6. Every true mark survives the Euclidean limit

The complete native current can be written either in the true
receiver/tangent/clock form
\[
 {\cal N}_i
 =\omega_i\int d\mu_i\int q_i
       [g_i(z_w)C_i(z_w)-g_i(z)C_i(z)
         -g_i(z)C_i(z)\Delta_w\log g_i]\,\nu(dw)
       +\frac{\omega_i}{c\alpha}\int g_iC_i\,d\mu_i\,\dot{\widehat K}_i ,
 \tag{26}
\]
or, equivalently at the prescribed material jet, as
\[
 {\cal N}_i
 =\omega_i\int d\mu_i
       [L_{q_i}(g_iC_i)+g_iC_i\,T\log g_i].
 \tag{27}
\]
Both formulas are actual full currents. For (26), small marks are
symmetrically paired before integration.

Rescale \(w=z/\kappa\). On bounded rescaled mark sets, (23) and its two
derivatives, periodic averaging in \(v\), and the slow variation of the
barrier reduce (26) to the periodic current. The exact comparison-row
material term in (27) is
\[
 p\,g_1C_1\,T\log g_1
       =-g_1C_1 L_{k^*}f(\kappa v)+O(g_1C_1(1+R^\beta)),
\]
which is precisely the last term of (8), plus the paid barrier term.

There is an integrable bound on the **complete** rescaled mark line.
For \(|z|\le1\), paired Taylor expansion and the two scaled derivative
bounds give \(Cz^2\) after integration in the original sender.
For \(|z|>1\), the integrated receiving term is bounded because
\[
 g_i(z_w)\le Z_\kappa,\qquad C_i(z_w)\le C,
\]
on every true plateau receiver and \(\mu_i\) has mass one.
The tangent is bounded by
\(C[1+|z|^\beta]\): the oscillatory height difference is bounded and
the barrier is globally \(\beta\)-Hölder. Thus, after division by
\(Z_\kappa\), a dominating function is
\[
 C\bigl[z^2\mathbf1_{\{|z|\le1\}}
          +(1+|z|^\beta)\mathbf1_{\{|z|>1\}}\bigr]
                         |z|^{-1-\sigma},
 \tag{28}
\]
which is integrable because \(\beta<\sigma<2\).
The actual curvature clock has the same full-mark domination.
This proves the full-mark passage; no tail or killing correction is
silently removed.

First let \(\alpha\downarrow0\) at each fixed \(\kappa\) to recover the
sign selector, then let \(\kappa\to\infty\). Uniformly for \(r\in[1,2]\),
\[
 \frac{{\cal N}_{\alpha,\kappa}(r)}
          {Z_\kappa{\cal H}\kappa^\sigma}
       ={\cal N}^{\rm per}_{p,\tau(r)}+o_\kappa(1)+o_\alpha(1).
 \tag{29}
\]
The majority leading current is zero, exactly as in the periodic model.
The additional barrier/source current is \(O(Z_\kappa)\) and therefore
vanishes in (29). Equations (11), (25), and (29) give, for suitable ordered
choices of the parameters,
\[
 {\cal N}_{\alpha,\kappa}(r)
       \le-c_*a\kappa^\sigma E_{\alpha,\kappa}(r)
                    \quad(1\le r\le2).                  \tag{30}
\]
Subtracting the nonnegative actual Gaussian copy preserves (30).
Integrating over the age band also preserves its sign.

## 7. Actual rare-seed observations and a common folded-row corollary

### 7.1 The same example survives the actual RPG observation

At each age let the actual RPG kernel be
\[
 K_{\zeta,r}=G_r*\rho_{\zeta,r},
\]
where \(\rho_{\zeta,r}\) is its genuine common accumulated-seed law.
On the compact age band, the chosen fixed Student seed exponent can be
taken large enough that
\[
 \sup_{1\le r\le2}E|S_{\zeta,r}|\le C_\kappa\zeta
       \longrightarrow0.
 \tag{31}
\]
Only convergence to zero is needed; the coefficient may depend on the
already fixed \(\kappa\). This is the original observation law, not a
replacement by a separately chosen smoothing kernel.

The pure-Gaussian inequality (24) is preserved exactly by the common
positive convolution:
\[
 cQ_0^0\le Q_1^0\le CQ_0^0
 \quad\Longrightarrow\quad
 cQ_0^\zeta\le Q_1^\zeta\le CQ_0^\zeta.
 \tag{32}
\]
Consequently the actual \(b_i^\zeta,C_i^\zeta\) remain uniformly bounded
above and below, independently of \(\zeta\).

For completeness, at each fixed \(\alpha,\kappa\), the proof of (23)
also gives global bounds
\[
 |\nabla Q_i^0|\le C_\kappa Q_i^0,\qquad
 |\nabla^2Q_i^0|\le C_\kappa Q_i^0.
\]
Positive convolution preserves these relative derivative inequalities.
The ordinary quotient rule therefore gives global first and second
derivative bounds for \(b_i^\zeta\), independent of \(\zeta\).
Alternatively, derivatives of \(C_i^\zeta\) can be put on the Gaussian
factor, whose derivatives have finite \(L^1\) norm.
Equation (31), positivity of \(Q_i^0\), and dominated convergence give
local \(C^2\) convergence
\[
 C_i^\zeta\longrightarrow C_i^0
\]
uniformly on the compact age band. The bounds just proved and (28)
dominate the complete original native current independently of
\(\zeta\). Hence
\[
 {\cal N}^{\zeta}_{\alpha,\kappa}(r)
       \longrightarrow{\cal N}^{0}_{\alpha,\kappa}(r)
       \quad\hbox{uniformly for }r\in[1,2].               \tag{33}
\]
The actual risks converge as well. The same strict negative estimate
therefore holds for every sufficiently small \(\zeta>0\), with ordered
limits as above. The actual Gaussian copy is still nonnegative.
If one also subtracts the full physical observation-copy current, the
fresh auxiliary Poisson part is nonnegative and the accumulated signed
seed transport tends to zero by RSD30 at each fixed \(\kappa\).
No infinite Gaussian receiving quantity is subtracted in this extension.

### 7.2 The actual common folded row agrees on every used edge

For sufficiently small \(\alpha\), the entire tag-0 plateau has
\(W<1/4\), and the entire tag-1 plateau has \(W>3/4\), for every velocity.
Every velocity receiver from either plateau stays on that plateau.
It follows that
\[
 H_{\rm fold}=\min(W,1-W)=Y_i
\]
at every actual sender and every actual receiver of color \(i\), and
also for the material trace at the chosen instant.

Thus the single, tag-independent common folded selector
\[
 q_{\rm fold}=m_0-\frac{\Lambda}{2}
       \psi\!\left(\frac{\delta_w^2H_{\rm fold}}
                              {\alpha^2r_0(w)}\right)
\]
equals \(m_0\) on the tag-0 population and exactly \(q_1\) on the tag-1
population, at every mark. Its height, material drift, barrier clock
and complete native current on these populations are the same as above.
If a globally smooth fold is desired at this finite classical stage,
choose a smooth concave fold that agrees with \(s\) on \(s\le1/4\) and
with \(1-s\) on \(s\ge3/4\). It leaves every used edge and current
unchanged.

Therefore the snapshot obstruction also applies to this genuine common
phase-row/common folded-height configuration. This corollary does not
turn the arbitrary snapshot populations into an evolved CPB law.

## 8. What this does and does not rule out

Since \(G_\kappa=O(\log\kappa)\), the common loss of weighted mass in
(25) is only a power of \(\kappa\), for fixed \(c,t_*\).
Taking \(\kappa\) to be a power of a large parameter \(X\) gives
\(\theta_\kappa^{-1}\) polynomial in \(X\), while
\[
 E_{\alpha,\kappa}(r)\gg M_0e^{-X}
\]
for any fixed snapshot mass bound \(M_0\).
The entire age band is therefore in a moderate-risk region, yet its
complete native-minus-Gaussian-copy current has the negative size (30),
rather than an exponentially small negative defect.

Thus a universal instantaneous moderate-risk bound cannot be deduced
from the listed snapshot hypotheses alone. Complementary own heights
and one original extremal comparison field do not repair the arbitrary-
prior obstruction by themselves. The disjoint spatial plateaus matter:
instantaneous velocity marks never connect the two colors' spatial
supports, although the kinetic Gaussian observation mixes them.

The surviving OMC30 obligation is genuinely about actual physical-time
evolution from the authorized initial ensembles, with the sharp field
and its equation valid throughout the relevant future strip. This
construction does not provide that evolution. It also does not impose
the exact prescribed two-anchor contact. Those are missing hypotheses,
not consequences of the instantaneous jet (16).
