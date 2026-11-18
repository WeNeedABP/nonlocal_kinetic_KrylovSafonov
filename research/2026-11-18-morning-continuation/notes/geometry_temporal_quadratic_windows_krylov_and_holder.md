# Ordinary-time quadratic reference windows and the classical estimate

18 November 2026. TWK29 v1. Restricted positive theorem and comparison
with the time-tree obstruction HCT29.

## The coefficient and time hypotheses

Let \(\sigma=2s\), \(d\ge1\), and keep the target's two ellipticity
bounds and original increment evenness. Let \(m(t,w)\in[\lambda,\Lambda]\)
be deterministic, even, and independent of position and velocity.
Both signs of coefficient change from \(m\) are permitted. Suppose
that for almost every time and sending phase in the equation region,
\[
    b(t,x,v)=\int_{\mathbb R^d}|q(t,x,v,w)-m(t,w)|^2
                {|dw|\over |w|^{d+\sigma}}\ \le B(t),              \tag{1}
\]
for a measurable deterministic \(B\ge0\), allowed to be infinite.
For a statement about any existing path law, (1) is imposed at its
predictable senders \(dt\,d\Pr\)-almost everywhere. The classical
conclusion below permits the displayed Lebesgue-almost-everywhere
coefficient condition and uses a representative selected in section 3.

Use each oriented time interval \(I\) of length \(L\) in the comparison
region, in either direction. For \(t\in I\) define \(D_I(t)\) as the
supremum of lengths \(h\) for which the segment of length \(h\) ending
at \(t\) in that orientation stays in \(I\) and \(\int_{\rm segment} B\le K\).
Include \(h=0\). Assume for fixed \(K<\infty,\ C_0<\infty,\ 0<\gamma\le1\)
that
\[
       |\{t\in I:D_I(t)<uL\}|\le C_0 L u^\gamma,\qquad 0<u\le1 .    \tag{2}
\]
Only the orientation of the actual process is needed for an occupation
claim. Time shifts, reversal, and kinetic scalings preserve (1)--(2):
the scaled budget density is \(L B(t_0\pm L t)\).

Write \(A=d(1+1/\sigma)\). For every such actual predictable law
started at the entrance of \(I\) and any spacetime set \(E\),
\[
 {\mathbb E}\int_I1_E(t,X_t)\,dt
     \le C L\min\left\{1,
           \left({|E|\over L^{1+A}}\right)^{\gamma/(\gamma+A)}
                       \right\}.                                    \tag{3}
\]
This includes true pre-stopped restrictions of a global law and is
uniform in the initial history and phase. In particular the target's
Euclidean interior Hölder estimate holds under (1)--(2), with an
exponent and constant depending additionally on \(K,C_0,\gamma\).
The proof supplies the actual original time and position without
a spatial blur. No density at every deterministic time is asserted.

A simpler sufficient geometric condition is a closed time set \(S\)
such that
\[
 B(t)\le {K_0\over {\rm dist}(t,S)}\quad(t\notin S),\qquad
 |\{t\in I:{\rm dist}(t,S)<uL\}|\le C_S L u^\gamma .                \tag{4}
\]
It implies (2) with suitably enlarged fixed constants: if \(t\)
is at least \(2uL\) from \(S\) and at least \(uL\) from the oriented
entrance, the last \(uL\) segment costs at most \(K_0\).
The entrance region has measure \(uL\). Condition (4) allows
infinitely many singular times and infinite total quadratic action
on intervals meeting them.

## 1. A comparison on one actual good window

Write \(\nu(dw)=|w|^{-d-\sigma}dw\). Fix a deterministic oriented
subinterval \([u,t]\) of length \(h\) with \(\int_u^t B\le K\).
Start with the existing law \(P\) and its entire history at \(u\).
Change its jump compensator \(q_s(w)\nu(dw)ds\) to
\(m(s,w)\nu(dw)ds\) on this window. Use the stochastic exponential
\(Z\), \(Z_u=1\), with compensated jump multiplier
\(Y-1=m(s,w)/q_s(w)-1\). The ratio lies in a fixed compact subset of
\((0,\infty)\) and
\[
                \int (Y-1)^2q_s\,d\nu\le C B(s).
\]
Thus its compensated integral is square integrable on the window;
the stochastic exponential is strictly positive. For example its
logarithm has a square-integrable compensated term with coefficient
\(\log Y\) and a drift bounded by \(C B(s)\).

Conditionally on the history at \(u\), Itô's formula for \(Z^2\)
and \(Z^{-1}\), after stopping, gives
\[
        {\mathbb E}_P Z_t^2+{\mathbb E}_P Z_t^{-1}\le 2e^{CK}.
                                                                    \tag{5}
\]
The drift integrands relative to the current tested power are
\((Y-1)^2q_s\,d\nu\) and \((Y+Y^{-1}-2)q_s\,d\nu\), respectively.
Apply deterministic Gronwall with \(B(s)ds\) to the stopped formulas,
then localize and use Fatou. Uniform square integrability makes
\(Z\) a true mean-one martingale. Under \(dR=Z_t dP\), integration
by parts with compensated jump tests gives the stated deterministic
compensator. The symmetric-truncation velocity drift change vanishes:
the mark integrand \(w(m-q)\) is odd and absolutely integrable on
\(|w|\le1\) for a.e. window time by Cauchy--Schwarz against
\(\int_{|w|\le1}|w|^2d\nu\) and (1). There is no continuous martingale
part and \(dX=\pm V\,ds\) persists under the equivalent law.

Under \(R\), given the history at \(u\), the characteristic multiplier
of \(X_t-X_u\mp h V_u\) is
\[
   \exp\left[-\int_u^t\int (1-\cos((t-s)\xi\cdot w))m(s,w)
                                  \nu(dw)ds\right]
         \le e^{-c\lambda h^{\,1+\sigma}|\xi|^\sigma}.
\]
This follows by the affine characteristic exponential with deterministic
compensator; no original Markov uniqueness is involved. Fourier
inversion gives a conditional spatial density bounded by \(C h^{-A}\).
Cauchy--Schwarz under \(R\) uses
\({\mathbb E}_R Z_t^{-2}={\mathbb E}_P Z_t^{-1}\), also conditionally.
For every Borel \(F\subset\mathbb R^d\) this proves the one-window
estimate
\[
          P\{X_t\in F\mid{\cal F}_u\}
                     \le C\min\{1,(h^{-A}|F|)^{1/2}\}.              \tag{6}
\]
All marks are retained. None of these likelihoods crosses a singular
time unless its entire quadratic budget on that window is finite.

## 2. Dyadic ordinary-time integration

Scale \(I\) to length one. At every \(t\) with \(D=D_I(t)>0\)
use \(h=D/2\) in (6); it is a deterministic choice and its segment
costs at most \(K\) by monotonicity. The set \(D=0\) is null by (2).
For \(0<\delta\le1\), the times \(D<\delta\) cost at most
\(C\delta^\gamma\). At times \(b\le D<2b\), \(b\ge\delta\),
Cauchy--Schwarz in physical time, (2), and (6) yield
\[
 \int_{\{b\le D<2b\}} P\{X_t\in E_t\}\,dt
          \le C b^{(\gamma-A)/2}|E|^{1/2}.
\]
The bin ending at or beyond one obeys the same estimate using the
full interval length. Since \(A=d(1+1/\sigma)>1\ge\gamma\), the
dyadic sum is bounded by its smallest-bin bound times a fixed
constant. Take \(\delta=|E|^{1/(\gamma+A)}\) for \(0<|E|\le1\);
large and null sets follow by the horizon bound and approximation.
This proves (3), including its endpoint exponent. The argument
does not require pointwise phase-space regularization of the actual
kernel across \(D=0\).

A qualitative variant is enough for Hölder continuity. For every
\(\varepsilon>0\) it suffices that common \(u_\varepsilon>0\) and
\(K_\varepsilon<\infty\) exist such that, in every normalized oriented
interval, all but an \(\varepsilon\) fraction of output times have a
preceding window of length \(u_\varepsilon\) within the interval
and budget at most \(K_\varepsilon\). Equation (6) gives the PO
modulus \(\inf_\varepsilon[\varepsilon+C_\varepsilon |E|^{1/2}]\)
in unit variables. The class constants may depend on this given
quantitative family of windows. No power of the temporal exceptional
volume is needed for this conclusion.

## 3. Classical localization and the time-dependent selector

Use the audited conditional bridge CB7 in
research/legacy-root/notes/undated/conditional_holder_bridge.md
(ledger blob 2cd23572809bca17986841017590f6810fba2d10). Its finite
interlacing, full exterior receiving values, one-sided velocity cutoff
and uniform near-full-cylinder growth apply once every selected row
satisfies the same normalized PO. A class-preserving selector is
needed because the ambient coefficient comparison (1) is only almost
everywhere and the reference is allowed to be time measurable.

For a fixed good time \(t\), restrict feasible even rows to the
box \([\lambda,\Lambda]\) and the original quadratic budget
\(\int|q'-m(t,\cdot)|^2d\nu\le B(t)\). Apply Fubini to the CB7b
cutoff supersolution inequality. For a.e. fixed \(t\) it holds at
almost every \((x,v)\) for some feasible row, hence for the infimum
of the tested generator over this common set. This infimum is
continuous in the interior phase \((x,v)\) by comparison of paired
increments against the fixed upper stable measure, using the local
classical small-mark modulus and the cutoff at large marks, exactly
as in CB7b. The classical transport side has the corresponding
phase continuity there. Thus at a.e. fixed \(t\) the infimum comparison
holds at every required phase point. A single deterministic null
set of times is harmless in every stopped Dynkin integral and at all
deterministic start times. No time continuity of \(m\) or \(B\)
was introduced in this argument.

For an explicit jointly measurable minimizer, write \(F(w)\) for
the even paired increment of the cutoff test at the current phase.
It belongs to \(L^1(d\nu)\cap L^2(d\nu)\) locally in the comparison
region, since it is bounded and has the classical paired-integral
control. For \(a\ge0\) use
\[
 q'_a(w)=\max(\lambda,\min(\Lambda,m(t,w)-aF(w))).
\]
The cost \(J(a)=\int|q'_a-m|^2d\nu\) is continuous increasing,
\(J(0)=0\), and has its extended monotone limit at infinity.
Continuity on bounded \(a\)-intervals follows from the integrable
majorant \(C F^2\). If \(B=0\) use \(m\); if the limiting cost is at
most \(B\), take the pointwise \(a=\infty\) extreme, with \(q'=m\)
on \(F=0\). Otherwise take the first \(a\) attaining \(J(a)=B\),
measurably using rational levels. The resulting row is even and
measurable in all variables. For \(0<a<\infty\) it minimizes
\(F q'+|q'-m|^2/(2a)\) pointwise on the box; integration and its
saturated budget prove optimality against every feasible competitor.
The extreme and zero cases also minimize. This proves the cutoff
comparison along one row in the desired class.

For \(|w|<\eta\), restore \(m(t,w)\) in that row, decreasing the
action and making only the same vanishing local paired-operator error
as CB7c. Extend by \(m\) outside the comparison locus. The
time-inhomogeneous deterministic small-mark noise exists by its
compensated Poisson integral; all remaining marks have finite proposal
rate and are interlaced chronologically as in CB7a. Both orientations,
true exits, and the class (1)--(2) persist. Apply (3) in CB2--CB7
and NB2, and let the cutoff error vanish as there. This proves the
claimed classical estimate with its original bounded data, local
domain and Euclidean exponent. Under the qualitative variant the
same argument uses its common modulus instead.

## 4. A singular clock excluded by every power-Kato reference

Take an interior time \(t_*\) and, with fixed \(0<c\le\Lambda-\lambda\),
the deterministic row
\[
 q=\lambda+c\,1_{\{v_1>0\}}
     1_{\{|t-t_*|^{1/\sigma}\le |w|\le2|t-t_*|^{1/\sigma}\}} .
\]
Choose its value at \(t=t_*\) arbitrarily within the bounds. With
\(m=\lambda\) equation (1) holds with \(B(t)=C/|t-t_*|\).
Thus (4) holds with \(\gamma=1\). On the other hand take *any*
deterministic additive reference and its two starts at \(t_*\) with
opposite interior first velocities, equal positions. Couple these
additive starts by the same reference noise. At sufficiently small
backward elapsed times \(u\), with probability bounded below uniformly
they remain in the equation region and on their respective initial
velocity sides by the stable maximal inequality. At every such time
and every mark in the displayed shell the sum of the two squared
discrepancies from the reference is at least \(c^2/2\). Its mark
integral is at least \(c'/u\). Thus the sum of expected reference
action integrals from these two starts is infinite on every short
window. The earlier all-restart positive-power Kato hypothesis in
research/2026-11-03-window/root_reference_class_holder_synthesis.md
cannot hold for this row with any additive reference. Condition (3)
is an ordinary-output-time comparison that avoids this divergent
start cost.

## 5. Relation with the branching countertest

The exact row of HCT29 v1 (c44a4aa2577b9b5742ca87bd8b951750064308da)
satisfies (4). With \(m=\lambda\), on every level-\(n\) reset gap
its normalized active marks have a fixed floor \(r_*\), so
\(B(t)\le C\rho^{-n\sigma}\). It lies in a parent interval of length
\(H\rho^{n\sigma}\) containing a point of the limiting time Cantor
set \(S\), giving \(B(t)\le C H/{\rm dist}(t,S)\). Elsewhere use
zero action. With time ratio \(a_0=\rho^\sigma\) and \(B_c\) children,
the Cantor time set satisfies (4) at
\[
                 \gamma=1-\frac{\log B_c}{|\log a_0|}.
\]
Indeed for \(uL\le L\le H\), take tree levels whose parent and
fine lengths are comparable, up to fixed ratio \(a_0\), with \(L\)
and \(uL\). The widened observing interval meets only a bounded
number of coarse intervals by the level gap separation
\(g\ge a_0\). The number of relevant fine intervals is at most
\(C u^{-\log B_c/|\log a_0|}\), each contributing at most \(C uL\)
to the neighborhood. For \(L>H\) apply this whole-set estimate at
length \(H\) if \(uL\le H\); otherwise its whole neighborhood length
is at most \(H+2uL\). These bounds establish (4) uniformly.

HCT29 thus supplies actual laws with strong ordinary-time
concentrations **inside** a class for which this note proves the
classical estimate. For every fixed
\(\max(1-1/\sigma,0)<\gamma<1\), its construction can take
\(\tau=\sigma(1-\gamma)\) and \(\rho=B_c^{-1/\tau}\) with large
integer \(B_c\), giving the indicated \(\gamma\) exactly. Then
(8) of HCT29 excludes any proposed universal occupation power
strictly larger than \(\gamma/(\gamma+A)\) across these choices of
contrast and budgets even with coefficient-dependent prefactors.
In the endpoint case \(\gamma=1\), the single-focus HFP29/HFL29 row
has (4) with \(S=\{T\}\) by the same floor and distance argument;
its terminal layers give the same limiting exclusion. These are
sharpness statements across the stated classes, not a fixed-tuple
failure of all positive exponents.

The unrestricted problem places no normalized temporal quadratic
window condition on any deterministic additive reference. That
remaining premise is not inferred from ellipticity alone.