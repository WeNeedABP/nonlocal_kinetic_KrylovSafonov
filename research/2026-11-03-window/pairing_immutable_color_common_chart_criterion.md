# Immutable colors in the regular uncolored chart: exact normality criterion

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: complete conditional extension and exact unpaid-interface identification.

MCT gives a canonical whole-current lift in the actual uncolored
regular chart. This note isolates the additional quantity needed to
extend that result to each immutable-color linear RHF current. It
does not infer this quantity from conservation of the colors or from
bounded cumulative generator clocks.

## ICC1. The regular chart and the original marked currents

Work in MCT's scalar, positive-time-buffer, full-tail, no-fidelity-death
scope, with one actual immutable initial label \(I\in\{0,1\}\).
All original rows, true POSTsource values and physical futures are
retained jointly with that label. Let \(\nu\) be the full phase law
and \(\nu_i=1_{\{I=i\}}\nu\) its two positive subpopulations.

The common uncolored MC chart uses \(\psi(v)=\arctan v\):
\[
 DS=
 \begin{pmatrix}a+P_\psi&-m_\psi\\G_1-j&1+\rho\end{pmatrix},
 \qquad
 N=\begin{pmatrix}P_\psi&-m_\psi\\-j&\rho\end{pmatrix}.
 \tag{ICC1}
\]
Use the same regular clock as MCT. At positive common observation
all entries, sources and label marks come from one joint law.

For \(|r|<L\), let
\[
 h_{i,r}=(\rho_{i,<r},j_{i,<r}),\qquad
 T_{i,L}=(\rho_{i,<r},j_{i,<r},-Z_{i,L})
 \tag{ICC2}
\]
be the ORIGINAL-threshold RHF current, using the same fixed
renormalized gauge for every population. The vertical flux is
positive, linear in the original marked row, and satisfies
\(\int_{-L}^{L}Z_{i,L}\,dr\le C_L\rho_i\). Its complete divergence
consists of the actual color source and the recorded threshold faces.
A smooth physical cutoff is applied after common observation, with
all its derivative faces retained.

For the ordinary color law there is no extra phase source. For BCM's
coherent mixture the true color source is
\(\mathcal A_i-D_{\eta,i}\), not merely its positive part.
These sources have uniformly finite total variation and regular time
marginals in the setting of MCT.

## ICC2. Exact pair algebra in the original threshold gauge

At one observed base take two independent posterior samples
\((v,i)\), \((w,j)\), write \(W=v-w\), and set
\[
 b=1_{\{i=1\}},\quad b'=1_{\{j=1\}},\quad
 \chi=1_{\{v<r\}},\quad\chi'=1_{\{w<r\}} .
\]
The symmetrized contribution to \(Nh_{1,r}\) is exactly
\[
 \frac W2
 \bigl(\psi(v)b'\chi'-\psi(w)b\chi,\ b\chi-b'\chi'\bigr).
 \tag{ICC3}
\]
Split it into average-tag \(\bar b=(b+b')/2\) and difference-tag
\(\Delta b=b-b'\) terms, as in BCI3--4. In the average-tag term,
the straddling threshold interval obeys
\[
 |(w,v)\cap[-L,L]|
 \le (1+L^2)|\psi(v)-\psi(w)|.
\]
Above both velocities its first component is already proportional
to \((v-w)(\psi(v)-\psi(w))\). Therefore
\[
 \int_{-L}^{L}|\text{average term}|\,dr
 \le C_L C(v,w),\qquad
 C(v,w)=(v-w)(\psi(v)-\psi(w))\ge0 .
\]
The difference term instead gives precisely
\[
 \int_{-L}^{L}|\text{difference term}|\,dr
 \le C_L 1_{\{i\ne j\}}|v-w|.
 \tag{ICC4}
\]
There is no extra common-velocity factor. These are statements in
the ORIGINAL \(r\) gauge; no bounded-readout hinge has been identified
with the RHF vertical current.

For spatial observation \(\phi_e\), set \(g_e=\phi_e*\check\phi_e\).
The overlap identity and triangle inequality imply on every compact
physical buffer
\[
 \int dt\,dx\int_{-L}^{L}|N_eh_{i,r,e}|\,dr
 \le C_L\left[
 E\int g_e(X-X')C(V,V')\,dt+
 E\int g_e(X-X')1_{\{I\ne I'\}}|V-V'|\,dt\right].
 \tag{ICC5}
\]
For the ordinary law the two paths are independent copies of the
SAME actual marked law. For a weighted population such as BCM, the
expectation means the two independent original paths with their
ACTUAL two time weights inserted. It does not declare those weights
to be a conservative path-law change. Keeping only a compact observed
base can only reduce the positive right-hand side.

For the ordinary law the first term is uniformly bounded by the
conditional monotone pressure identity BCI6/15. For BCM's family its
coherent two-weight expansion and MCP's source-cohort estimates give
the same uniform bound on the retained positive-time buffer. The
second is the remaining unsigned opposite-color linear overlap clock.

## ICC3. A conditional normality theorem

Assume, in addition to MCT's regular-clock hypotheses, that
\[
 \sup_{0<e<e_0}
 E\int_J g_e(X_t-X'_t)
          1_{\{I\ne I'\}}|V_t-V'_t|\,dt
 \le C_{\rm lin}<\infty
 \tag{ICC6}
\]
on a slightly enlarged physical time buffer \(J\), with the actual
two time weights inserted for a weighted population as in ICC2.
For BCM's family the same constant is required uniformly.

Then each localized colored RHF current has uniformly bounded normal
mass in the UNCOLORED common chart.

Indeed the horizontal push is
\[
 DS\,h_{i,r}
 =\operatorname{diag}(a,1)h_{i,r}
       +Nh_{i,r}+(0,G_1\rho_{i,<r}).
 \tag{ICC7}
\]
Here \(a,G_1\) are uniformly bounded in the regular-clock setting.
The single density and local first-flux terms are integrable.
ICC5--6 pay the pair term, and the positive RHF bound pays the
vertical component. Changing variables to chart coordinates cancels
the denominator \(J=\det DS\) in the integrated mass. It does not
produce an extra determinant advantage.

Every boundary term is the pushforward of a finite actual color
source or a genuine physical/threshold cutoff face. Thus both
current and boundary masses are uniformly bounded. Common time
observation is removed AFTER fixing the spatial width, using local
\(L^1\) flux and bounded density factors exactly as in BCI4. A
countable compact diagonal preserves these bounds. No cross-time
crossing estimate or global first velocity moment is required.

Normal-current compactness therefore supplies a lift
\(\widehat T_{i,L}\), and the same inverse-map homotopy as MC yields
\[
 (G,\operatorname{Id}_r)_\#\widehat T_{i,L}=T_{i,L}.
 \tag{ICC8}
\]
On MCT's buffer the genuine forward chart is continuous and its
inverse is injective over the retained compact. MCT's injective
Lipschitz pushback lemma makes this colored lift UNIQUE among normal
lifts supported on that actual chart image. Normality is the
additional premise used before that uniqueness statement.

## ICC4. Coherent finite-clock mixture transfer under the same criterion

Let the ordinary and BCM mixture populations have the SAME immutable
labels, and assume ICC6 uniformly for all of them. Then the colored
lifts converge in the actual uncolored OWN charts:
\[
 \widehat T_{\eta,i,L}\rightharpoonup\widehat T_{0,i,L}.
 \tag{ICC9}
\]
The physical identity is linear:
\[
 T_{\eta,i,L}=(1-\eta)T_{0,i,L}+\eta T_{q_\eta,i,L}.
\]
Every positive colored component is dominated by the corresponding
uncolored population. MCT's local \(q>1\) flux interpolation therefore
gives the same physical total-variation convergence as MCT11.
The common chart maps and their inverse maps have the same
\(O(\eta)\) convergence as in MCT6--7. Uniform normal mass follows
from ICC3. Passing the pushback and invoking its injectivity proves
ICC9 without a forward Lipschitz transition.

The true color arrival and death measures also have the same
separate chart limits. BCM's true source-lag comparison retains the
immutable initial color in the PREhistory. Hence
\(D_{\eta,i}\rightharpoonup\mathcal A_i\), and continuity of the
regular forward chart gives
\[
 (S_\eta,\operatorname{Id}_r)_\#
       [D_{\eta,i}(v<r)\,dr]
 \rightharpoonup
 (S_0,\operatorname{Id}_r)_\#
       [\mathcal A_i(v<r)\,dr].
 \tag{ICC10}
\]
The positive arrival has the same limit. The threshold integration,
true phase velocities and tail cutoff are those of MCT16. Both
signs remain present.

## ICC5. Why immutable-color conservation alone has not paid ICC6

Color conservation supplies exact cumulative identities, for example
\(F_{i,t}=-j_i\), \(F_{i,x}=\rho_i\) for the ordinary law.
These determine a SIGNED determinant
\(\rho j_i-j\rho_i\). They do not, without an additional argument,
bound its absolute variation at common observation.

A simple pointwise calculation shows the missing coercivity.
Take an observed phase measure of total mass \(\rho\), half at
velocity \(0\) with color zero and half at velocity \(d>0\) with
color one. On a fixed threshold subinterval above both velocities,
\[
 \rho j_1-j\rho_1=\frac{\rho^2d}{4},\qquad
 \mathrm{COV}=\frac{\rho^2d\arctan d}{4}.
 \tag{ICC11}
\]
For \(d=\rho^{-1/2}\), the full determinant is \(J\asymp\rho\),
the uncolored pressure divided by \(J\) is bounded, while the
absolute colored determinant divided by \(J\) is of order
\(\sqrt\rho\). Thus MC's pointwise coercive determinant estimate
does not give a uniform colored density bound merely by replacing
the full law by a dominated color sublaw in its numerator.

This is an algebraic diagnostic, not a constructed actual
full-row counterexample and not a proof that a normal lift fails.
Normality needs integrated mass, and a separate actual-law argument
could still bound that integral. ICC6 states exactly one sufficient
integrated quantity.

Inherited FSG/UCR and GSC/GCR pay ICC6 for their SAME genuinely
fidelity-alive populations, using opposite-color velocity clearance.
Those actual deaths can produce nonregular clock fibers; their own
chart theorem must retain them. One cannot transfer their estimate
to an unstopped law, nor simply apply MCT's regular-chart injectivity
at those death fibers. Conversely, finite generator CDF clocks and
absence of extra color births do not by themselves reproduce the
clearance proof.

## ICC6. Remaining nonlinear current and source interface

Even when ICC6 is supplied and each linear color current is normal,
the following do not follow automatically:

1. Uniform Lipschitz regularity of a colored cumulative potential.
   For the full mass-color base current, its potential
   \(F_i\circ G\) has distributional derivative equal to the rotated
   pushed color flux, so the established conclusion is local BV
   with the paid current mass. The uncolored compact-entropy
   Lipschitz estimate MC10 uses a SAME-VELOCITY smooth readout;
   an arbitrary immutable label is not such a readout.
2. A legal product of a nonlinear posterior derivative with a
   different normal current. Two finite normal currents, or a BV
   colored potential and a finite normal current, do not by
   themselves supply the needed product trace.
3. Equality of the RHF original-threshold work and the EWR
   spatial-copy information current. EWR contains its actual
   copy-regression velocity and all four physical/copy faces.
   Color names and physical pushback alone do not identify that
   gauge or its nonlinear posterior weights.
4. A surviving positive broad-source gain. ICC10 shows that the
   finite-clock mixture's true color death has the same limiting
   chart source as its birth. It cannot be omitted.

Thus the new conditional conclusion is precise: a paid unsigned
opposite-color overlap clock extends MCT to canonical linear
colored lifts and their coherent mixture transfer. The unrestricted
normality/payment and the nonlinear original-current sign remain
separate obligations.

## Exact sources read

- MCT, `pairing_finite_clock_mixture_chart_transfer.md`,
  `cbfe557ea3e55d2d4292d04f6a526e060bfdd828`.
- MC, `../2026-11-02-evening/root_measure_clock_bounded_moment_chart.md`,
  `ca74c551d2bc91ec3c3e46a48b05ecfc784914e8`.
- BCI, `../2026-11-02-evening/copy_bounded_moment_binary_current_interface.md`,
  `6df7a4e034721f2202fc7cced87ae58b2c8909b8`,
  read completely for both pair components, the same-time clock, and
  its lawful time-after-space observation order.
- BCM, `alternative_finite_clock_broad_cohort_mixture.md`,
  `207d3b3f9874271190e66aa64703f9c5b06465f9`.
- MCP, `pairing_macroscopic_broad_cohort_pressure.md`,
  `4d99f1219210ddf168275a8a67bc77a673c92a5b`, with its required
  observation-scope companion,
  `pairing_macroscopic_pressure_observation_scope.md`,
  `edf07813b58c0f681a506f39d27beb82752814ea`.
