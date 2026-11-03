# Two actual diffuse source cones do not by themselves give overlap

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: new geometric countermodel; independent audit requested.

This is NOT an admissible stable kinetic law. Its routing corrections
are predictable nonmartingale velocity jumps. The example refutes
only the proposed geometric implication from two actual normal cone
currents, common diffuse even births, whole-graph occupation and
nonatomic/Frostman spatial marginals to overlap of their descendants.
The actual martingale and stable-row hypotheses must still enter a
closing argument.

## TFC1. A continuous polygonal route with a prescribed right tangent

Fix a small rational number \(\varepsilon>0\). For every start
\((s,y,v)\in[0,\infty)\times\mathbb R^2\), construct a Borel family
of paths \(Y^{s,y,v}\) on \([s,\infty)\).

Choose, by the first acceptable member of a fixed enumeration of
the rationals, rational times
\[
 t_n\in(s+2^{-n-1},s+3\,2^{-n-2}),\qquad n=0,1,\ldots .
\]
Then \(t_n\downarrow s\), and
\[
 2^{-n}/8<t_n-t_{n+1}<2^{-n}/2.                 \tag{TFC1}
\]
Put \(\ell_n=y+v(t_n-s)\) and
\(e_n=\varepsilon\,2^{-2n-10}\). Choose rational \(p_n\) with
\(|p_n-\ell_n|\le e_n\). Define \(Y\) by linear interpolation
between \((t_{n+1},p_{n+1})\) and \((t_n,p_n)\), set \(Y_s=y\),
and extend beyond \(t_0\) along the line of the last segment.

Every segment lies on a rational affine line
\[
 Y_t=q_n t+b_n,\quad
 q_n=\frac{p_n-p_{n+1}}{t_n-t_{n+1}}\in\mathbb Q,\quad
 b_n\in\mathbb Q .
\]
The elementary bound from (TFC1) is
\[
 |q_n-v|
 \le 8\,2^n(e_n+e_{n+1})
 \le \varepsilon\,2^{-n-6}.                      \tag{TFC2}
\]
Give the velocity the right-continuous value of the succeeding
segment at each vertex and set \(V_s=v\). Then \(V\) is cadlag,
pure jump, has finite variation, and
\[
 Y_t=y+\int_s^tV_r\,dr,\qquad
 \lim_{t\downarrow s}V_t=v,\qquad
 \sup_{t\ge s}|V_t-v|\le\varepsilon/64.            \tag{TFC3}
\]
The total routing variation is at most \(C\varepsilon\). For
\(0<u<t_0-s\), the sharper local bounds are
\[
 |V_{s+u}-v|\le C\varepsilon u,\qquad
 |Y_{s+u}-y-uv|\le C\varepsilon u^2.               \tag{TFC4}
\]
The constants only use the dyadic interval comparisons.

One can optionally choose each \(p_n\) by unbiased rounding to the
two neighboring points of the rational grid \(e_n\mathbb Z\), using
independent uniform coins available at the birth. Then
\(E[p_n\mid s,y,v]=\ell_n\), so for every deterministic age \(u>0\)
\[
 E[V_{s+u}\mid s,y,v]=v,\qquad
 E[Y_{s+u}\mid s,y,v]=y+uv.                       \tag{TFC5}
\]
The deterministic error bounds remain. Equation (TFC5) is only a
birth-conditioned first-moment identity. It does NOT make the
velocity a martingale after an intermediate history is observed.

All choices are Borel: the rational-time selection uses countably
many Borel tests, and the rounding uses ordinary Borel arithmetic
and independent coins.

## TFC2. Repeat a genuine diffuse even source on the same actual paths

Let \(N\) be a Poisson process of rate \(\lambda>0\), and let its
independent marks have the even bounded probability law
\[
 \Gamma(dw)=\tfrac12 1_{[2,3]}(w)\,dw
                      +\tfrac12 1_{[-3,-2]}(w)\,dw.
\]
Start with \(Y_0=V_0=0\). Until the first Poisson event keep \(Y=V=0\).
At every genuine event \(s\), set
\[
 V_s=V_{s-}+W_s,
\]
and follow the route from (TFC1--3) with data
\((s,Y_s,V_s)\) until the next Poisson event, when it is restarted.
Use fresh independent routing coins if using (TFC5).

There are finitely many genuine source events on every finite
horizon. The construction concatenates continuous positions and
cadlag velocities; the only accumulations of routing vertices are
at their own births, where (TFC3) gives the required right limit.
Future genuine Poisson times do not coincide with the countable
already determined routing vertices almost surely.

Relative to the natural filtration enlarged by the independent
routing coins, the distinguished source compensator is exactly
\[
 \lambda\,dt\,\Gamma(dw).                          \tag{TFC6}
\]
The source continues after every conversion. It is not switched off
on the descendants. Its accepted marks are actual physical jumps,
with both signs, a diffuse density and a fixed positive size.

The other physical velocity jumps are the routing corrections.
They are predictable from the birth data and chosen vertices and
are generally not centered conditional on the intermediate past.
They have no stable \(dt\,dw\) compensator and no lower stable floor.
These are explicit failures of the original kinetic hypotheses.

On a finite horizon,
\[
 \sup_t|V_t|\le 3N_T+C\varepsilon N_T,
\]
so all velocity supremum moments are finite. The positions satisfy
the exact pathwise kinetic relation \(X'=V\) after the independent
offset introduced next.

## TFC3. Uniformly nonatomic/Frostman positions and a whole ordinary graph

Let \(A\), independent of every object above, have the standard
two-digit base-16 Cantor law on
\[
 C=\left\{\sum_{j\ge1}15\,a_j16^{-j}:a_j\in\{0,1\}\right\}.
\]
Its interval masses satisfy
\[
 P(A\in[x-r,x+r])\le C_0r^{1/4},\qquad 0<r\le1.
\]
Its difference set has Lebesgue measure zero: its first \(n\) digits
use at most \(3^n\) intervals of length \(O(16^{-n})\), whose total
length tends to zero. Put
\[
 X_t=A+Y_t.
\]
The dynamics and routing of \(Y,V\) never use \(A\). Therefore, at
EVERY deterministic time,
\[
 \sup_xP(|X_t-x|\le r)\le C_0r^{1/4}.               \tag{TFC7}
\]
In particular all spatial marginals are nonatomic, including times
at which a routing correction may occur.

For ordinary path times, \(Y_t=q t+b\) with \(q,b\in\mathbb Q\)
and \(V_t=q\). Define the deterministic exceptional time set
\[
 E=\bigcup_{\substack{q,q',b,b'\in\mathbb Q\\q\ne q'}}
 \{t:(q-q')t+(b-b')\in C-C\}.                      \tag{TFC8}
\]
It is Borel and Lebesgue null. If \(t\notin E\), then the sets
\[
 C+qt+b,\quad q,b\in\mathbb Q,
\]
belonging to distinct slopes \(q\) are disjoint. Different intercepts
with the SAME slope may overlap; that produces no velocity ambiguity.

Enumerate the rational slopes. Assign \(u(t,x)=q\) on the first
eligible set \(\bigcup_{b\in\mathbb Q}(C+qt+b)\), and assign any value
elsewhere or for \(t\in E\). These sets are Borel, so \(u\) is Borel.
The countable physical source/vertex times of a path have zero
Lebesgue time. Consequently
\[
 V_t=u(t,X_t)\quad dt\,dP\text{-almost everywhere}. \tag{TFC9}
\]
Thus the entire ordinary phase occupation has a whole Borel velocity
graph, despite the genuine diffuse even source and the uniform
Frostman estimate.

This is an occupation graph. No graph assertion at every exceptional
deterministic time or at a source POSTinstant is needed or claimed.

## TFC4. Two genuine normal cone populations with exactly the same births

Fix a small deterministic age \(H>0\), a compact buffered source
region, and a predictable incoming selection
\(|V_{s-}|\le1/4\). It has positive source mass, since it includes
all retained first source events while \(V=0\).

Split the distinguished source by the sign of \(W_s\), retaining
the same incoming selection, source cutoffs and absolute-mark law.
Their actual birth measures, after the sign is forgotten, are equal:
\[
 \beta_+=\beta_-
 =\frac{\lambda}{2}
       1_{\{\text{retained PREconditions}\}}\mu_{\rm base}. \tag{TFC10}
\]
Here \(\mu_{\rm base}=dt\,\operatorname{Law}(X_t)\), with the
incoming selection understood through the ordinary graph.
The equality follows from the original Poisson compensator,
not from comparing altered future laws.

Stop each true descendant at age \(H\), the next genuine source,
or a chosen physical buffer exit. For sufficiently small fixed
\(\varepsilon\), (TFC3) keeps the positive descendants in
\(V\ge3/2\), and the negative descendants in \(V\le-3/2\), until
that stop. Both have a fixed upper speed bound on the selected core.

The next source changes the velocity by at least two; it therefore
also realizes the first exit from a fixed small neighborhood of the
original POSTvelocity. Routing corrections never cause that exit.
Thus these are genuine velocity/buffer/age stops. Their physical
endpoints and true exit marks are retained.

Define the actual finite currents in physical spacetime by
\[
 J_\pm(F)
 =E\sum_{s\ {\rm retained},\ \pm W_s>0}
      \int_s^{\rho_s}F(t,X_t)\cdot(1,V_t)\,dt.
                                                               \tag{TFC11}
\]
Their mass is finite by the source count, fixed age and speed bounds.
The ordinary AC chain rule along the actual paths gives exactly
\[
 \operatorname{div}J_\pm=\beta_\pm-\epsilon_\pm,    \tag{TFC12}
\]
where \(\epsilon_\pm\) are the true stopping endpoint measures.
The currents lie in the two separated forward physical-time cones.

Their ordinary time occupations are absolutely continuous with
respect to \(\mu_{\rm base}\). Indeed an ordinary \(\mu_{\rm base}\)-null
set has zero time occupation on almost every original path; weighting
by the finite number of active source intervals preserves that zero.
The source-density ratio may depend on the age, but domination itself
is exact.

Finally (TFC9) and the velocity separation imply
\[
 \mu_+\perp\mu_-:
 \quad\mu_+\text{ is carried by }\{u\ge3/2\},\quad
 \mu_-\text{ by }\{u\le-3/2\}.                      \tag{TFC13}
\]
Their common nonzero births, actual descendant domination, true
normal boundaries and opposite cones therefore do NOT force
shared ordinary occupation mass.

## TFC5. Precisely what this diagnoses

The following data can coexist:

- a true constant-rate, diffuse, even source acting on the same
  actual paths before and after previous births;
- bounded source marks and actual right POSTtangents;
- uniform every-time spatial Frostman bounds and no position atoms;
- a whole ordinary Borel velocity graph;
- two source populations with identical birth measures, exact finite
  normal currents, actual cone stops, and ordinary occupations
  dominated by the same base law;
- mutually singular ordinary occupations of those two populations.

With unbiased rounding the single-birth centered first moments and
the short-age position/velocity error bounds can also hold. Such
birth-conditioned estimates do not replace the martingale property
at EVERY later stopping history.

The example's decisive omissions are the actual velocity-martingale
property, the absolutely continuous original jump characteristics,
and the continuing stable lower/upper row. Predictable corrective
jumps supply its compression into the rational-line families.
Accordingly it does not refute a two-cone theorem which uses those
additional kinetic hypotheses. It only prevents inferring that
the stated normal-current geometry already proves such a theorem.

The inherited one-way OWC diagnostic inspired the scope question:
../2026-11-02-window/rank_one_way_partial_coordinate_calibration.md,
50f7ea8e33ab8cccc2d23b20b84b8f11fede1dd5.
The actual paired-current framework is PEC:
../2026-11-02-window/direct_paired_even_source_currents.md,
f8dd41d1682ea3719c062cbb7f69eeb4091239cd.
Both were read in full. The rational-route/Cantor-offset construction,
including the repeated diffuse source and the two-cone conclusion,
is new here.
