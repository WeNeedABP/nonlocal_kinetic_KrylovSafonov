# Smooth velocity hyperplanes: material jet flatness and genuine jump escape

**JFT30 v2, 18 November 2026.** This is an alternate source-level proof of an inherited hyperplane-exclusion conclusion. **It is not a new theorem-scope advance.** CHX, written on 28 October, already excludes critical spatial-Hölder velocity hyperplanes at every fixed positive time, with arbitrary measurable time dependence; this strictly includes the smooth fields treated here. The inherited NGB estimate also gives the present smooth-field conclusion directly.

The proof below is preserved because it gives a different genuine jump-packing derivation. For \(0<\sigma<1\), pure-jump finite-variation velocity forces successive material jets of a smooth graph equation to vanish on its ordinary-time zero occupation, replacing a first-order material-modulus estimate by higher-order flatness. This is an alternate argument, not an enlargement of the known class. Section 8 records the exact prior implications and corrects v1's novelty wording.

**Scope.** No density, monokinetic conditional law, Markov selection, or frozen future is assumed. The conclusion concerns occupation of a prescribed sufficiently smooth moving hyperplane. It does not supply regularity of the arbitrary measurable hyperplanes obtained from PSH/PWI, and it does not resolve the unrestricted Hölder target.

## 1. Genuine law and theorem

Let \(0<\sigma<2\), \(d\ge1\), and \(H<\infty\). Let \((X,V)\) be an existing conservative kinetic law on \([0,H]\), with continuous \(X\), càdlàg \(V\), and
\[
 X_t=X_0+\int_0^tV_s\,ds.
\]
Assume that \(V\) has no continuous local-martingale component and no drift in the symmetric-truncation convention. Its actual predictable jump compensator is
\[
 q_t(w)|w|^{-d-\sigma}\,dw\,dt,\qquad
 q_t(w)=q_t(-w),\qquad
 0<\lambda\le q_t(w)\le\Lambda.                              \tag{1}
\]
The row may depend predictably on the entire retained past.

Let \(O\subset(0,H)\times\mathbb R^d\) be open. Choose the integer
\[
 m=\begin{cases}
 \lceil1/\sigma\rceil,&0<\sigma<1,\\
 1,&1\le\sigma<2.
 \end{cases}                                                \tag{2}
\]
Suppose \(n:O\to\mathbb R^d\), \(c:O\to\mathbb R\) are \(C^m\), and
\[
 |n(t,x)|=1\qquad((t,x)\in O).
\]
Define
\[
 F(t,x,v)=n(t,x)\cdot v-c(t,x),\qquad
 {\cal H}_{t,x}=\{v:F(t,x,v)=0\}.
\]

**Theorem.**
\[
 \boxed{\qquad
 \mathbb E\int_0^H
  1_O(t,X_t)\,1_{\{V_t\in{\cal H}_{t,X_t}\}}\,dt=0.
 \qquad}                                                     \tag{3}
\]
The assertion is local: it is enough that the fields have the stated regularity on a neighborhood of each compact set under consideration. No uniform bound on their derivatives over all of \(O\) is needed.

In particular, for \(d=1\), every \(C^m\) function \(b(t,x)\) satisfies
\[
 \mathbb E\int_0^H1_O(t,X_t)1_{\{V_t=b(t,X_t)\}}\,dt=0.         \tag{4}
\]
A countable family of such local smooth graph equations also has zero occupation.

## 2. Finite-variation material jets when \(0<\sigma<1\)

Fix the subcritical-order case \(0<\sigma<1\). The actual small-jump variation is finite on every finite horizon, almost surely, because
\[
 \mathbb E\sum_{t\le H}|\Delta V_t|1_{\{|\Delta V_t|\le1\}}
 \le \Lambda H|S^{d-1}|\int_0^1r^{-\sigma}\,dr<\infty.         \tag{5}
\]
There are finitely many jumps larger than one on \([0,H]\), almost surely. Their realized sizes are finite, although their total expectation need not be finite.

Evenness in (1) makes the absolutely convergent small-mark drift integral zero. Consequently \(V\) is a pure-jump finite-variation path:
\[
 V_t=V_0+\sum_{0<s\le t}\Delta V_s.                            \tag{6}
\]
In particular its ordinary Lebesgue derivative is zero for almost every \(t\), pathwise. This statement uses the stipulated absence of any additional continuous drift.

Write
\[
 T_v=\partial_t+v\cdot\nabla_x,\qquad
 G_j(t,x,v)=T_v^jF(t,x,v),\quad 0\le j\le m-1,               \tag{7}
\]
where \(v\) is held fixed when applying \(T_v\).

Localize to paths in a compact subset of \(O\) and to bounded velocity. For \(j\le m-2\), the composition
\[
 Z_j(t)=G_j(t,X_t,V_t)
\]
is of bounded variation. At almost every time where the relevant derivatives exist, the ordinary chain rule, \(X'_t=V_t\), and \(V'_t=0\) give
\[
 Z_j'(t)=G_{j+1}(t,X_t,V_t).                                 \tag{8}
\]
The localization is harmless: a càdlàg path is bounded on every finite horizon, \(X\) is absolutely continuous, and compact subintervals and base neighborhoods exhaust the region where (8) is used.

We use the elementary zero-set fact: if a real BV function \(Z\) is differentiable at a density point of \(\{Z=0\}\), then \(Z'=0\) there. Indeed, zeros approach that point from arbitrarily small distances, so any existing derivative is zero. Almost every point of its zero set is such a differentiability and density point. Thus
\[
 Z'=0\quad\text{for a.e. time in }\{Z=0\}.                    \tag{9}
\]

Apply (9) to \(Z_0\), then to \(Z_1\), and so on. Inductively, the exceptional set remains a finite union of time-null sets. Therefore
\[
 F(t,X_t,V_t)=0
 \quad\Longrightarrow\quad
 G_1(t,X_t,V_t)=\cdots=G_{m-1}(t,X_t,V_t)=0                  \tag{10}
\]
for ordinary-time almost every point on almost every path. The same assertion holds with \(V_{t-}\): a càdlàg path differs from its left limit only at countably many times.

For \(\sigma\ge1\), no finite-variation assertion is made and no higher jets are needed: the only condition used below is \(G_0=F=0\).

## 3. Predictable sending set and local constants

Fix a compact \(K\Subset O\) and \(M<\infty\). Let
\[
 a_{K,M}=
 \mathbb E\int_0^H
  1_K(t,X_t)1_{\{|V_t|\le M\}}1_{\{F(t,X_t,V_t)=0\}}\,dt.     \tag{11}
\]
The objective is to prove \(a_{K,M}=0\).

At a potential sending time use the predictable eligibility indicator
\[
 J_t=
 1_K(t,X_t)1_{\{|V_{t-}|\le M\}}
 \prod_{j=0}^{m-1}1_{\{G_j(t,X_t,V_{t-})=0\}}.               \tag{12}
\]
For \(\sigma\ge1\), this product consists only of \(1_{\{F=0\}}\). All functions in (12) are deterministic continuous or Borel functions of predictable arguments; \(X\) is continuous and adapted. Thus \(J\) is predictable.

By (10), or directly when \(m=1\),
\[
 \mathbb E\int_0^HJ_t\,dt=a_{K,M}.                            \tag{13}
\]
This formulation avoids placing a future event in the compensator and does not require an unsupported trace inference. Alternatively, finite-annulus compensation upgrades (10) to every real eligible graph-sending mark. We will simply select the explicitly jet-flat sending set (12).

Choose a compact neighborhood \(K'\Subset O\) containing \(K\) in its interior. On \(K'\) and \(|v|\le M+2\), fix a finite constant \(C_M\) bounding all base derivatives needed for the order-\(m\) Taylor formula and all first derivatives used below. Constants may depend on the chosen fields and neighborhood.

Choose \(R\in(0,1]\) and \(\varepsilon>0\), and put
\[
 h(r)=\varepsilon r^\sigma,\qquad 0<r\le R.                  \tag{14}
\]
They will be decreased, once and for all, to ensure that every path segment in the quiet event below stays in \(K'\) and inside \([0,H]\). Because its velocity will be at most \(M+2\), the required base displacement is bounded by \((M+3)h(R)\). Compact containment supplies a positive buffer.

## 4. Actual post-mark quiet event

The upper stable bound and evenness imply the following conditional maximal estimate for the original future, in every dimension:
\[
 \mathbb P\left(
   \sup_{0\le u\le\ell}|V_{T+u}-V_T|>r/8
   \,\middle|\,{\cal F}_T\right)
 \le C_{d,\sigma}\Lambda\,\ell r^{-\sigma},                  \tag{15}
\]
for a stopping time \(T\), an \({\cal F}_T\)-measurable radius \(r>0\), and an \({\cal F}_T\)-measurable duration \(0\le\ell\le H-T\).

One proof splits future marks at a fixed small multiple of \(r\). The expected number of larger marks is \(O(\Lambda\ell r^{-\sigma})\). The remaining compensated small-mark martingale has expected quadratic variation \(O(\Lambda\ell r^{2-\sigma})\); evenness removes the corresponding truncation drift. Conditional Doob inequality proves (15). The same argument is valid for \(\sigma<1\), where the absolutely convergent symmetric small-jump sum agrees with this representation.

Choose \(\varepsilon\) so small that \(C_{d,\sigma}\Lambda\varepsilon\le1/4\). For a real jump at \(T\) from the eligible sending set, of size \(r\le R\), define
\[
 Q_T=\left\{
  \sup_{0\le u\le h(r)}|V_{T+u}-V_T|\le r/8
 \right\}.                                                  \tag{16}
\]
Then
\[
 \mathbb P(Q_T\mid{\cal F}_T)\ge3/4.                          \tag{17}
\]
The original post-mark evolution is retained. The event \(Q_T\) is future-defined and is used only through this conditional probability estimate.

## 5. Jet-flat senders cannot return to the hyperplane on a quiet interval

At an eligible mark write
\[
 z=(T,X_T)=(t,x),\quad v=V_{T-},\quad w=\Delta V_T,\quad r=|w|.
\]
Retain only the predictable cone
\[
 |n(t,x)\cdot w|\ge r/2.                                    \tag{18}
\]
Assume \(Q_T\).

For \(0<u\le h(r)\), put
\[
 \eta_u=V_{T+u}-V_T,\qquad
 \delta x_u=X_{T+u}-x-u v .
\]
Then
\[
 |\eta_u|\le r/8,\qquad
 |\delta x_u|\le(9/8)ru.                                    \tag{19}
\]
The same velocity bound holds for \(V_{T+u-}\), since the left limit is a limit of velocities satisfying (16).

All material derivatives of orders \(0,\ldots,m-1\) at the old sending velocity \(v\) vanish. Taylor expansion along its old straight flight therefore gives
\[
 |F(t+u,x+uv,v)|\le C_Mu^m.                                 \tag{20}
\]
For \(m=1\), this is merely the first-order bound from \(F(t,x,v)=0\).

The spatial perturbation and normal variation satisfy
\[
 \begin{aligned}
 |F(t+u,X_{T+u},v)-F(t+u,x+uv,v)|
   &\le C_M r u,\\
 |n(t+u,X_{T+u})-n(t,x)|\,|w|
   &\le C_M r u .
 \end{aligned}                                               \tag{21}
\]
Since \(F\) is affine in its velocity argument and \(|n|=1\), (18)--(21) imply
\[
 \begin{aligned}
 |F(t+u,X_{T+u},V_{T+u})|
 &\ge |n(t,x)\cdot w|-|\eta_u|-C_M(u^m+ru)\\
 &\ge r/2-r/8-C_M(u^m+ru).                                  \tag{22}
 \end{aligned}
\]
Increase \(C_M\) if necessary to absorb all constants.

By (2), \(m\sigma\ge1\). For \(r\le1\), \(u\le h(r)=\varepsilon r^\sigma\), and \(\varepsilon\le1\),
\[
 u^m\le\varepsilon^m r^{m\sigma}\le\varepsilon^m r,\qquad
 ru\le\varepsilon r^{1+\sigma}\le\varepsilon r.               \tag{23}
\]
Decrease \(\varepsilon\) so that \(C_M(\varepsilon^m+\varepsilon)\le1/8\). Then (22) yields
\[
 |F(t+u,X_{T+u},V_{T+u})|\ge r/4,
 \qquad 0<u\le h(r).                                        \tag{24}
\]
Exactly the same proof gives (24) with the left velocity \(V_{T+u-}\).

Thus a successful cone jump prevents every subsequent sending point on this hyperplane throughout the quiet interval, regardless of its jump size, cone direction, or material jets. It also prevents ordinary graph occupation there.

## 6. Cross-scale packing and divergent lower source

Let
\[
 \kappa_d=
 {\cal H}^{d-1}\{\theta\in S^{d-1}:|e_1\cdot\theta|\ge1/2\}>0.
\]
At every eligible sender the cone (18) has angular measure \(\kappa_d\). For \(0<a<R\), the actual lower stable bound gives
\[
 \int_{a\le|w|\le R}
 1_{\{|n(t,X_t)\cdot w|\ge|w|/2\}}
 h(|w|)q_t(w)|w|^{-d-\sigma}\,dw
 \ge\lambda\kappa_d\int_a^Rh(r)r^{-1-\sigma}\,dr.             \tag{25}
\]

A successful interval is \((T,T+h(|\Delta V_T|)]\), where the real jump has an eligible sender, satisfies (18), and satisfies \(Q_T\). By (24), no other eligible sending jump can occur in its interior. Hence all successful intervals are pairwise disjoint, apart from possible common endpoints, **across all mark sizes**. Their total length is at most \(H\), pathwise.

First restrict to \(a\le|\Delta V_T|\le R\), so that there are finitely many candidate marks almost surely. Conditional expectation at each genuine mark, using (17), yields
\[
 \begin{aligned}
 H
 &\ge \mathbb E\sum_T
       J_T\,1_{\mathrm{cone},\,a\le|\Delta V_T|\le R}
       h(|\Delta V_T|)1_{Q_T}\\
 &\ge \frac34\,\mathbb E\sum_T
       J_T\,1_{\mathrm{cone},\,a\le|\Delta V_T|\le R}
       h(|\Delta V_T|).                                     \tag{26}
 \end{aligned}
\]
Only after removing the future-defined success indicator do we apply compensation. Equations (13) and (25) give
\[
 H\ge
 \frac34\lambda\kappa_d\,a_{K,M}
 \int_a^R\varepsilon r^\sigma r^{-1-\sigma}\,dr
 =
 \frac34\lambda\kappa_d\,a_{K,M}\,
 \varepsilon\log(R/a).                                      \tag{27}
\]
Letting \(a\downarrow0\) proves \(a_{K,M}=0\).

Exhaust \(O\) by compact sets \(K\) and let \(M\uparrow\infty\). Monotone convergence proves (3). Countably many graph equations are handled by a countable union of their occupation-null events.

## 7. The alternate proof mechanism and the unchanged missing bridge

JEP30 already proves graph exclusion when a material modulus supplies a Dini-divergent escape time. If \(\sigma\ge1\), a \(C^1\) plane field already gives the critical escape \(h(r)=\varepsilon r^\sigma\) directly, so that part is a specialization of the earlier mechanism.

For \(\sigma<1\), a first-order \(C^1\) estimate by itself gives an old-flight error \(O(h)\). It would force \(h=O(r)\), whose packing integral \(\int_0^R h(r)r^{-1-\sigma}dr\) is finite. The finite-variation zero-set argument used here identifies vanishing material jets at the actual sending occupation. It replaces \(O(h)\) by \(O(h^m)\) and restores the logarithmically divergent critical choice \(h=\varepsilon r^\sigma\) whenever \(m\sigma\ge1\).

The argument uses real sending marks, the actual future upper estimate, and the original lower jump source. In particular it excludes the relevant smooth graph occupation without assuming that all conditional velocity mass lies on that graph.

As a consequence, if a singular projected occupation component has the affine conditional support supplied by PSH, that component cannot put positive mass on a set where the support equation agrees with any countable family of the smooth local hyperplanes in this theorem. In dimension one, its conditional graph cannot have such a smooth representation on a set of positive projected singular mass.

The unresolved point is substantial: PSH supplies only measurable fields. Neither a smooth representation on positive singular mass nor the necessary material jet regularity follows from measurability or ordinary Lusin continuity. The theorem therefore supplies a stronger genuine-source regularity obstruction, not unconditional projected absolute continuity, a native common-clock comparison, or the original Hölder conclusion.

## 8. Source interface and version status

The earlier actual-law packing argument is JEP30 v2,
\`scalar_native_jump_escape_packing_and_dini_graph_exclusion.md\`,
blob \`ee2cc5575d57d705d54e0a8999ab05e560e390d3\`.
Its all-dimensional source and packing steps were independently audited in COM-JEP30-A2, blob \`2211ac8e1f51100c643fcf0a9ab0a1f4c9c8a70d\`.

The affine-support interface is the inherited PSH/PWI result, reconstructed with explicit provenance in MSR30 v2,
\`scalar_singular_spatial_time_affine_velocity_support.md\`,
blob \`c73d1479cb398b7fe8df555833008096a61c56a4\`.
No novelty claim is made for that interface.

### 8.1 The stronger inherited CHX theorem

The complete CHX source was recovered and read after v1:
\`research/2026-10-28-window/label_rigidity_critical_hyperplane.md\`,
blob \`bb58c0655d632c0699c0adfedfcb3b70d8d68abc\`.
CHX1--4 prove the following stronger result for the same original-law characteristic class. If the spatial normal and center have a finite local Hölder constant at exponent
\[
 \eta=\frac1{1+\sigma},
\]
then at every fixed \(t>0\),
\[
 P(|X_t|\le B,\ |V_t|\le B,\
       n(t,X_t)\cdot V_t=c(t,X_t))=0.
\]
No time regularity is assumed. Countable patches and stopped occupation are covered. CHX5a even permits a uniformly bounded critical modulus ratio along one deterministic sequence of spatial scales.

Every \(C^m\) field in Section 1 is locally Lipschitz in space on compact time-space patches, uniformly on each such patch, hence has the required critical spatial Hölder bound there. The CHX fixed-time conclusion followed by Fubini therefore proves the entire theorem in Section 1, with strictly weaker regularity assumptions. The material-jet proof does not enlarge this inherited scope.

### 8.2 A direct deduction from NGB already suffices for smooth fields

NGB was also read completely:
\`research/2026-10-30-window/scalar_noisy_position_arbitrary_hyperplane_bound.md\`,
blob \`4c9f15064d9f5327c4c54b5ef6d42d48163d9508\`.

At a buffered fixed time, let \(Y=X_t+\varepsilon G\), with independent standard Gaussian \(G\). NGB gives, for every Borel unit normal and center,
\[
 P(|n(Y)\cdot V_t-c(Y)|\le r)
 \le C\min\{1,(r/\varepsilon^{1/(1+\sigma)})^\zeta\}.
\]
On a compact patch with \(|V_t|\le B\), suppose the fields are spatially Hölder of exponent \(\beta>1/(1+\sigma)\), with constant \(L\). On the exact unblurred hyperplane event and \(|G|\le R\), provided both spatial arguments remain in the patch,
\[
 |n(Y)\cdot V_t-c(Y)|
 \le (B+1)L R^\beta\varepsilon^\beta.
\]
NGB bounds this event by
\[
 C[(B+1)L R^\beta
       \varepsilon^{\beta-1/(1+\sigma)}]^\zeta
 +P(|G|>R).
\]
First let \(\varepsilon\downarrow0\), then \(R\uparrow\infty\). Exhaust interior patches and bounded velocities. This proves zero fixed-time probability, and hence zero occupation, for every such supercritical spatial-Hölder field. In particular it proves all smooth cases of this note. Only local field values are used; extend the normal and center Borel-measurably away from the patch to apply the global NGB statement.

At the exact critical exponent this elementary NGB limit does not vanish. CHX supplies that endpoint through a conditional marked-escape event and upward conditional-expectation convergence.

### 8.3 Corrected status and preserved proof

JFT30 v1 is preserved as blob
\`21e02dd6e70087f3551843d2dbf58c15eef0dfa2\`.
Its mathematical proof was independently audited with verdict NO_GAP_FOUND in
\`7a140ebd0281cd081649d877bae715198bbdbb33\`.
That audit validates the alternate proof, not a novelty claim.

Version 2 corrects the attribution after the exact CHX/NGB overlap was recognized. Sections 1--6 are mathematically unchanged. Their BV-jet plus actual-jump-packing route is retained as a source interface and possible reusable proof mechanism. The theorem's scope is inherited and the missing measurable-plane regularity bridge remains exactly the one already identified in CHX5.
