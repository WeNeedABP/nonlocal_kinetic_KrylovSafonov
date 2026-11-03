# Actual graph-tube concentration by backward Burgers straightening

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: new proper-class quantitative actual-law theorem; independent
audit requested. The unrestricted Borel graph gate and the original
Holder target remain open.

The estimate holds in every spatial and velocity dimension. It uses
the ACTUAL full predictable row, and no initial density, moment,
Markov property or continuity of that row. Its new input is regularity
of the terminal graph, not an alteration of the research target.

## BGS1. Law and terminal graph

Let \(X,V\) be an actual conservative kinetic law in dimension \(d\),
with \(X'=V\), cadlag pure-jump velocity, no continuous velocity
martingale part, zero symmetric-truncation drift, and predictable row
\[
 \lambda |w|^{-d-\sigma}\le K_t(w)\le
 \Lambda |w|^{-d-\sigma},\qquad K_t(w)=K_t(-w),
 \qquad 0<\sigma<2.                                  \tag{BGS1}
\]
The row may depend on the complete actual history. These global
hypotheses are the inherited full-row probabilistic setting, not a
claim that the original local PDE kernel is globally specified
without its established extension/localization procedure.

Fix a deterministic terminal time \(T>0\) and a globally
\(L\)-Lipschitz map \(g:\mathbb R^d\to\mathbb R^d\). Put
\[
 \delta=\min\{T,\,[4(1+L)]^{-1}\}.                    \tag{BGS2}
\]
There are \(C<\infty\), \(\beta>0\), depending only on
\(d,\sigma,\lambda,\Lambda\), such that
\[
 P\{|V_T-g(X_T)|\le r\}
 \le \min\{1,\ C(r\delta^{-1/\sigma})^\beta\},
 \qquad r>0.                                        \tag{BGS3}
\]
The exponent may be smaller than the original PTC exponent, because
a uniformly bounded linear change of the actual velocity row changes
its ellipticity constants by fixed structural factors.

In particular,
\[
 P\{V_T=g(X_T)\}=0                                   \tag{BGS4}
\]
for every such \(g\), at EVERY fixed positive terminal time.

The same proof is conditional after a bounded stopping time \(S\):
if a future interval of deterministic length \(\delta\) is available,
\(g\) is an \(\mathcal F_S\)-measurable random Lipschitz map with a
deterministic bound \(L\), and \(\delta L\le1/4\), then the bound in
BGS3 holds conditionally on \(\mathcal F_S\), at \(S+\delta\).
All resulting futures and rows remain original.

## BGS2. Exact backward characteristic coordinates

First assume \(g\) is \(C^1\), with \(\|Dg\|_\infty\le L\).
For \(t\in[T-\delta,T]\), write \(\tau=T-t\), and define \(y=y(t,x)\)
as the unique solution of
\[
 x=y-\tau g(y).                                     \tag{BGS5}
\]
The map on the right is globally bi-Lipschitz, because
\[
 (1-\tau L)|y-y'|
 \le |y-\tau g(y)-y'+\tau g(y')|
 \le(1+\tau L)|y-y'|.
\]
Existence and uniqueness also follow from the contraction
\(y\mapsto x+\tau g(y)\). Define
\[
 b(t,x)=g(y(t,x)).
\]
Direct differentiation, with all matrices in their stated order,
gives
\[
 Db=Dg(y)[I-\tau Dg(y)]^{-1},\qquad
 \partial_t b+(Db)b=0,\qquad b(T,x)=g(x).             \tag{BGS6}
\]
The two matrices in the first formula commute because the inverse
is a function of \(Dg(y)\). Moreover
\[
 \|Db\|_\infty\le \frac{L}{1-\delta L}\le2L.          \tag{BGS7}
\]
Thus this backward Burgers field exists on the short interval
without a shock or any regularity assumption on the original row.

Since \(X\) is absolutely continuous, the ordinary chain rule along
its actual path yields, for
\[
 Y_t=V_t-b(t,X_t),
\]
the EXACT semimartingale equation
\[
 dY_t=dV_t-(Db)(t,X_t)Y_t\,dt.                      \tag{BGS8}
\]
No Taylor error and no frozen response of the physical future
appears in this identity. The value of \(g\) itself may grow
linearly; path localization suffices for this chain rule.

## BGS3. A bounded predictable matrix removes the entire drift

Set \(s=T-\delta\). Along the same actual path solve
\[
 A_s=I,\qquad
 \frac{dA_t}{dt}=A_t(Db)(t,X_t).
                                                               \tag{BGS9}
\]
The matrix \(A\) is continuous, adapted and of finite variation.
By BGS7 and \(\delta L\le1/4\),
\[
 \|A_t\|,\ \|A_t^{-1}\|\le e^{2L\delta}\le e^{1/2}
 \quad(s\le t\le T).                                \tag{BGS10}
\]
For \(Z_t=A_tY_t\), the product rule has no jump cross term, because
\(A\) is continuous, and BGS8--9 cancel exactly:
\[
 dZ_t=A_t\,dV_t.                                    \tag{BGS11}
\]

The transformed velocity jump \(z=A_tw\) has actual predictable
density
\[
 K^Z_t(z)=|\det A_t|^{-1}K_t(A_t^{-1}z).             \tag{BGS12}
\]
It is increment-even. The uniform singular-value bounds imply
\[
 \lambda_* |z|^{-d-\sigma}
 \le K^Z_t(z)\le\Lambda_* |z|^{-d-\sigma},
\]
where, for example,
\[
 \lambda_*=\lambda e^{-d-\sigma/2},\qquad
 \Lambda_*=\Lambda e^{d+\sigma/2}                    \tag{BGS13}
\]
are valid fixed choices. Sharper factors are unnecessary.

The zero symmetric-truncation drift is preserved. Indeed changing
between the original and linearly transformed truncation balls
only creates an integral of an odd vector over a symmetric
difference of truncation regions, so that correction vanishes.
There is no new continuous martingale part. Thus \(Z\) is an actual
adapted pure-jump stable-comparable semimartingale to which the
VELOCITY-ONLY PTC theorem applies.

It is unnecessary for \(Z\) to be the velocity of the OLD \(X\).
PTC1 is stated for scalar semimartingales before its kinetic
extension. Project \(Z\) on any one fixed unit vector and integrate
the transformed row over orthogonal hyperplanes; that scalar row
has uniform stable bounds. Equivalently one may adjoin the auxiliary
coordinate \(\widetilde X_t=\int_s^tZ_a\,da\); it does not alter
\(Z\), its row, or the event being estimated.

## BGS4. The actual conditional concentration step

The initial \(Z_s\) may depend on the entire incoming history.
PTC1 imposes no restriction on its law. Conditional on
\(\mathcal F_s\), its scalar projection therefore satisfies
\[
 P\{|e\cdot Z_T|\le a\mid\mathcal F_s\}
 \le \min\{1,C(a/\delta^{1/\sigma})^\beta\}.
                                                               \tag{BGS14}
\]
The target center here is the fixed number zero; no conditioning
on the terminal position is used.

At \(T\), \(Y_T=V_T-g(X_T)\), and
\[
 |Y_T|\le r\quad\Longrightarrow\quad
 |e\cdot Z_T|\le e^{1/2}r.
\]
Applying BGS14 proves BGS3. Randomness of \(A_T\) is harmless:
only its deterministic operator norm bound is used to include the
event in a fixed scalar ball.

For a stopping-time starting history and a graph fixed by that
history, the characteristic construction and matrix ODE are
measurable from the retained initial graph and subsequent actual
path. Disintegration gives the same uniform PTC argument. No
postselection of a graph after observing the future is allowed in
this conditional formulation.

For a merely Lipschitz \(g\), take ordinary spatial mollifications
\(g_n\). They satisfy \(\operatorname{Lip}g_n\le L\) and
\(\|g_n-g\|_\infty\to0\). Apply the uniform smooth bound to radius
\(r+\|g_n-g\|_\infty\), then pass to the limit. This proves BGS3--4
without differentiating a nonsmooth graph along the actual law.

## BGS5. Spatial Holder graphs and the kinetic critical exponent

Suppose \(g\) is globally \(\gamma\)-Holder, \(0<\gamma\le1\), with
constant \(H\). For spatial mollification scale \(a\le1\),
\[
 \|g-g_a\|_\infty\le C H a^\gamma,\qquad
 \operatorname{Lip}g_a\le C H a^{\gamma-1}.          \tag{BGS15}
\]
If
\[
 \gamma>\frac1{1+\sigma},                           \tag{BGS16}
\]
choose \(a\asymp(r/H)^{1/\gamma}\) for small \(r\), with the
constant adjusted so the approximation error is at most \(r\).
BGS3 then gives
\[
 P\{|V_T-g(X_T)|\le r\}
 \le C_{T,H}\, r^{\beta_\gamma},\qquad
 \beta_\gamma=
 \beta\,\frac{\gamma(1+\sigma)-1}{\gamma\sigma}>0.   \tag{BGS17}
\]
Here \(C_{T,H}\) also depends on the original structural constants
and the fixed exponent \(\gamma\). The constant-map case \(H=0\)
is directly PTC. For other radii the trivial bound one applies.

The exponent follows from the exact scale
\[
 r\,[1+\operatorname{Lip}g_a]^{1/\sigma}
 \lesssim r+
 H^{1/(\gamma\sigma)}
 r^{\,1-(1-\gamma)/(\gamma\sigma)}.
\]
The separate factor \(rT^{-1/\sigma}\) is absorbed in the fixed
positive-terminal-time constant.

At the critical exponent \(\gamma_*=1/(1+\sigma)\), there is still
an exact zero-graph conclusion for a little-Holder modulus:
assume
\[
 |g(x)-g(y)|\le
 \omega(|x-y|)|x-y|^{\gamma_*},\qquad
 \omega(a)\longrightarrow0\quad(a\downarrow0),     \tag{BGS18}
\]
with \(\omega\) bounded and nondecreasing on small scales.
Then
\[
 \|g-g_a\|_\infty\lesssim\omega(a)a^{\gamma_*},
 \quad
 \operatorname{Lip}g_a\lesssim\omega(a)a^{\gamma_*-1}.
\]
Use the approximation error as the tube radius in BGS3. Its
normalized size is bounded by
\[
 C\omega(a)a^{\gamma_*}T^{-1/\sigma}
   +C\omega(a)a^{\gamma_*}
   +C\omega(a)^{1+1/\sigma}\longrightarrow0.        \tag{BGS19}
\]
The cancellation of the power of \(a\) in the last term is exactly
\(\gamma_*+(\gamma_*-1)/\sigma=0\). Therefore BGS4 holds under BGS18.
A general critical Holder bound with fixed nonzero \(H\) gives no
vanishing conclusion by this calculation.

Local graph variants can be obtained by first using a global
Lipschitz/Holder extension of the graph on a retained compact
spatial set and estimating only the event in that set. Such a
localization must retain its stated extension norm. The theorem
does not silently add a modulus to an arbitrary Borel graph.

## BGS6. Arbitrary temporal variation and a quantitative decoding cost

Let \(g(t,x)\) be jointly Borel, with a uniform spatial Lipschitz
constant \(L\), but with NO time continuity. On a positive-time
buffer \(I=[t_*,T_*]\), use the preceding terminal construction
separately at each deterministic \(t\). It gives
\[
 \int_I P\{|V_t-g(t,X_t)|\le r\}\,dt
 \le C|I|\min\{1,
      [r(t_*^{-1}+1+L)^{1/\sigma}]^\beta\}.          \tag{BGS20}
\]
The same use of BGS17 applies to uniformly spatial
\(\gamma\)-Holder graphs. No common backward Burgers extension
across different terminal times is required.

More quantitatively, let \(g_r(t,\cdot)\) be a family of terminal
Lipschitz predictors with constants \(L_r(t)\). Pointwise application
gives the domination
\[
 P\{|V_t-g_r(t,X_t)|\le r\}
 \le \min\{1,\,
       C[r^\sigma(t_*^{-1}+1+L_r(t))]^{\beta/\sigma}\}.
                                                               \tag{BGS21}
\]
Consequently if \(r^\sigma L_r(t)\to0\) in measure on \(I\), then
the left side tends to zero in \(L^1(I)\). In particular, a family
that predicts the velocity to accuracy \(r\) with an order-one
time-averaged probability cannot have
\(r^\sigma L_r\to0\) in measure.

At one fixed terminal time, if its prediction probability is at
least \(m>0\), BGS3 forces, for sufficiently small \(r\),
\[
 1+L_r\ge c\,m^{\sigma/\beta} r^{-\sigma},           \tag{BGS22}
\]
up to a fixed \(T^{-1}\) term. This is an actual-row lower bound on
the spatial slope complexity of a Lipschitz approximation to a
decoder. It is not a bound for an arbitrary exact Borel decoder.

## BGS7. Precise placement and remaining obligation

The inherited JFG law has an exact Borel terminal decoder at one
positive time, so BGS3 cannot hold uniformly over all Borel \(g\).
After restricting its real velocity to a strip shorter than \(2\pi\),
its circle decoder unwraps to a real Borel graph with positive
terminal mass. Thus the regularity premise here is material.

The inherited SHE/FHE notes exclude proper regular hypersurfaces
from OCCUPATION using genuine source excursions and packing.
FHE's spacetime-Holder hyperplane criterion at order at least one
uses \(\gamma\sigma\ge1\). The inherited SCG theorem also excludes
whole graphs with regulated spatial sections qualitatively.
None of these statements is reclassified here as new. BGS instead
gives a direct fixed-terminal quantitative vector-graph estimate
at every order, with the spatial threshold \(1/(1+\sigma)\), using
an exact adapted drift removal and the already proved PTC theorem.
No temporal regularity is required for its averaged corollary.

The arbitrary Borel time-averaged conditional concentration target
is still unpaid. Approximating a Borel graph by smooth functions
does not control the growth of their Lipschitz constants relative
to their error. BGS22 identifies that missing quantitative cost.
It gives neither a favorable original EWR current sign nor an
all-dimensional proof of the authoritative Holder estimate.

## Exact sources and provenance

PTC, ../2026-10-28-continuation/source_power_terminal_projection_concentration.md,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, read completely.
Its PTC1 and PTC5 are used at their exact conditional actual-row scope.

JFG, ../2026-11-01-window/root_common_field_terminal_velocity_graph.md,
6c8bbaf18a621a38187ca2b426df55a379f8bd91, read completely,
and TGE, stable_diagnostic_terminal_graph_occupation_entropy.md,
0be2355132715dcb72079b72cdc8d555160feb37, read completely.
JFG refutes only the unrestricted fixed-terminal version; TGE
does not provide a time-averaged Borel graph counterexample.

FHE, ../2026-11-01-window/stable_diagnostic_fractional_hypersurface_excursions.md,
0fe43ea2d105002f41de317e55b7891e3e018b81, read completely.
Its actual-source packing route and scope are retained separately.

The backward Burgers field, adapted matrix cancellation, full-row
transformation, terminal graph-tube estimate and decoding-complexity
consequences are the new work in this note.
