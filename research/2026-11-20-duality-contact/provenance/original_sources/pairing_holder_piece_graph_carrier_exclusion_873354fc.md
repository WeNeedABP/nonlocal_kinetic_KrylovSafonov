# Positive-mass graph carriers have no supercritical Holder pieces

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: new direct corollaries of BGS, with explicit extension proofs.
Independent audit requested. No arbitrary Borel decomposition is asserted.

## HPG1. A terminal graph restriction is enough

Use the exact all-dimensional actual full-row hypotheses of
pairing_burgers_straightening_graph_tubes.md (BGS), frozen
a935b84da29d86a1e3d7c55344cef92f1fe33aad.
Fix \(T>0\), and write \(\mu_T=\operatorname{Law}(X_T,V_T)\).

Let \(E\subset\mathbb R^d\) be Borel, and suppose that a map
\(g_E:E\to\mathbb R^d\) satisfies
\[
 |g_E(x)-g_E(y)|\le H|x-y|^\gamma,\qquad x,y\in E,
 \qquad \frac1{1+\sigma}<\gamma\le1.                \tag{HPG1}
\]
Then
\[
 \mu_T\{(x,v):x\in E,\ v=g_E(x)\}=0.                \tag{HPG2}
\]
The graph need not be regular outside \(E\), and \(E\) may have
zero spatial Lebesgue measure or a fractal boundary.

Here is the extension step, so no regularity outside \(E\) is
silently supplied. For each coordinate \(i\), set
\[
 \widetilde g_i(x)
   =\inf_{y\in E}\{g_{E,i}(y)+H|x-y|^\gamma\}.       \tag{HPG3}
\]
For nonempty \(E\), this is finite: fix \(y_0\in E\) and use
the triangle inequality for the metric \(|x-y|^\gamma\).
The same metric triangle inequality proves that it is globally
\(H\)-Holder and that it agrees with \(g_{E,i}\) on \(E\).
Thus \(\widetilde g\) is a global vector Holder extension with
constant at most \(\sqrt d\,H\). Applying BGS17 to
\(\widetilde g\) and sending its tube radius to zero proves HPG2.

In particular a terminal carrier contained in a countable union
of such pieces has zero actual terminal mass. No assertion that
every Borel graph admits such a countable cover is made.

If a restricted piece instead satisfies the displayed power bound
with \(\gamma>1\), exhaust it by bounded spatial subsets. On a subset
of diameter \(D>0\), that bound implies the Lipschitz estimate
\(H D^{\gamma-1}|x-y|\). Apply the \(\gamma=1\) case there and
take the countable union. A diameter-zero piece has a constant
extension. Thus the zero-mass conclusion also covers exponents
above one, without incorrectly treating \(|x-y|^\gamma\) as a
metric in that range.

## HPG2. Critical little-Holder restrictions also extend

Let \(\gamma_*=1/(1+\sigma)\). Suppose first that \(E\) is bounded,
\(g_E\) is bounded, and its restricted small-scale modulus is
\[
 |g_E(x)-g_E(y)|
 \le \omega(|x-y|)|x-y|^{\gamma_*},
 \qquad \omega(r)\longrightarrow0\quad(r\downarrow0).
                                                               \tag{HPG4}
\]
Replace \(\omega\) by a bounded nondecreasing upper envelope on
small scales; enlarge the modulus at other scales using the
boundedness of \(g_E\). The following elementary concave-majorant
construction preserves the little-Holder property.

Let \(h(r)\) be such an upper modulus on \(0<r\le D\), with
\(D>\operatorname{diam}E\), and define
\[
 p(u)=\sup_{u\le s\le D}\frac{h(s)}s,\qquad
 \rho(r)=\int_0^r p(u)\,du,\quad 0\le r\le D.         \tag{HPG5}
\]
Because \(h(s)=o(s^{\gamma_*})\) near zero and \(\gamma_*>0\),
this integral is finite. The function \(p\) is nonincreasing,
so \(\rho\) is increasing and concave, with \(\rho(0)=0\).
Also
\[
 h(r)\le r p(r)\le\rho(r).
\]
For every \(\epsilon>0\), choose \(a>0\) with
\(h(s)\le\epsilon s^{\gamma_*}\) for \(s\le a\).
For \(u\le a\),
\[
 p(u)\le\epsilon u^{\gamma_*-1}+C_a,
\]
where \(C_a=\sup_{a\le s\le D}h(s)/s<\infty\).
Hence
\[
 \rho(r)\le
 \frac{\epsilon}{\gamma_*}r^{\gamma_*}+C_a r,
\]
which proves \(\rho(r)=o(r^{\gamma_*})\).

Extend \(\rho\) linearly beyond \(D\) with its final right slope
(or constantly if that slope is zero). An increasing concave
function vanishing at zero is subadditive; thus
\(\rho(|x-y|)\) is a metric unless it vanishes identically, in
which case the graph is constant. Applying the coordinatewise
formula HPG3 with \(H|x-y|^\gamma\) replaced by
\(\rho(|x-y|)\) gives a global vector extension with modulus
at most \(\sqrt d\,\rho\). It is little-Holder at the same
critical exponent. BGS18--19 therefore imply HPG2.

For a local or unbounded graph restriction, exhaust by bounded
spatial/velocity pieces on which a uniform restricted modulus
is stated. Every such piece has zero mass. This is an explicit
restricted-modulus condition, not a Lusin assertion for arbitrary
Borel functions.

## HPG3. A precise necessary roughness for a Borel terminal decoder

Suppose a Borel graph \(v=g(x)\) carries positive actual terminal
mass. HPG1--2 imply:

- no Borel subset of that graph with positive terminal mass can
  have a spatial Holder restriction with exponent
  \(\gamma>1/(1+\sigma)\);
- no positive-mass restricted piece can satisfy the stated
  little-Holder modulus at the critical exponent;
- in particular no countable family of Lipschitz graph pieces
  can cover positive terminal mass.

These are measure-specific assertions about the graph's actual
terminal carrier. They are stronger than saying that one chosen
global representative has no global modulus. Conversely, they do
not imply that an arbitrary Borel graph is impossible. The method
threshold is not claimed optimal.

The inherited JFG law has a circle-valued terminal decoder.
Restrict its real velocity to an interval shorter than \(2\pi\)
having positive probability, and unwrap the circle value into
that interval. This gives a genuine real Borel graph restriction
with positive terminal mass. HPG therefore forces that restriction
to fail every positive-mass supercritical Holder decomposition.
This is compatible with JFG/FDM's rough terminal graph; it is not
a contradiction to their actual full-row construction.

## HPG4. Why the curved rational-route calibration is excluded

MFR,
communication_route_projection_frostman_and_floor_obstruction.md,
58a077c87c1b2d53186c44363825cdcbbd9f70fc,
has, at ordinary times and on each rational carrier,
\[
 X=A+tA^2+qt+b,\qquad V=A^2+q,\qquad
 A\in C\subset[0,a_*],\quad q,b\in\mathbb Q.        \tag{HPG6}
\]
For fixed \(t\ge0\), the function \(F_t(A)=A+tA^2\) has derivative
at least one. On the corresponding spatial carrier the velocity
readout is
\[
 g_{q,b,t}(x)=
    [F_t^{-1}(x-qt-b)]^2+q,
\]
and its restricted Lipschitz constant is at most \(2a_*\), since
\[
 \frac{d}{dx}[F_t^{-1}(x)]^2
       =\frac{2A}{1+2tA}\le2a_*.
\]
A global extension has the same scalar Lipschitz constant.

Outside MFR's deterministic null time set, its ordinary law is
carried by the countable union of these Lipschitz graph pieces.
HPG1 would therefore give zero terminal probability if the
complete actual row satisfied BGS1. MFR is not such a law:
its routing corrections occur at predictable rational atoms and
do not have the full even stable characteristics.

This gives another exact separation between unconditional
projection concentration and the true conditional row input.
MFR can satisfy a Frostman bound for EVERY normalized terminal
linear phase projection while remaining entirely on countably
Lipschitz graph pieces. BGS, which uses the actual adapted
transformed-row PTC theorem, excludes that stronger phenomenon.

## HPG5. The remaining approximation obligation

A mere Borel graph can be approximated in measure by smooth
functions, but the approximation errors and Lipschitz constants
are not linked by that statement. BGS22 shows the exact
constraint relevant here: order-one predictive mass at velocity
accuracy \(r\) requires spatial slope complexity at least order
\(r^{-\sigma}\), up to the displayed probability and time factors.

To close the unrestricted whole-graph gate through this route,
one would need an ACTUAL original-row argument that produces
a positive-mass graph restriction satisfying HPG1/4, or produces
smooth approximants below that complexity scale. Neither follows
from normal-current geometry, original profile fidelity, or
unconditional projection concentration alone. No such bridge is
claimed in this note.

Supporting versions:
- BGS a935b84da29d86a1e3d7c55344cef92f1fe33aad.
- PTC b2e48bd3e2adf15c23fc469d1f9b6860b004ccca.
- JFG 6c8bbaf18a621a38187ca2b426df55a379f8bd91.
- MFR 58a077c87c1b2d53186c44363825cdcbbd9f70fc and independent
  pairing_audit_route_projection_and_conditional_floor.md,
  2c5ac057620848e1d7386c86c3c8874418134cef.

The restricted extension argument, critical concave majorant,
measure-specific roughness conclusion and connection to MFR
are new corollaries here. They retain BGS's exact proper scope.
