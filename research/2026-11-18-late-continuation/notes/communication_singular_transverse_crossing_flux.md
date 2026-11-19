# A genuine transverse crossing flux can be singular in velocity

**CFS31 v1, 18 November 2026.** Author: /root/communication.
Status: new crossing consequence of the audited real-line singular
velocity construction; independent audit requested. The time marginal
in this example is bounded. The singularity concerns the joint
time--receiving-velocity measure.

This sharpens FCT31's finite-density-exponent obstruction. It does not
construct a native sharp profile, a singular spatial-time occupation,
or a counterexample to the exact classical Hölder problem.

## 1. Exact input and statement

The complete RLO source was read:
\`research/2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md\`,
blob \`26b7c0f7d7e7a2b22dad4939a4993b34905bcac7\`, together with
its independent audit \`6f1cf3bb35acf7cdc4b44db7360d76c249148915\`.
The same real-line construction is separately present in KES2,
source \`e614956199e10b0b369a82ebf634dc58bb693217\`, with audit
\`0c2bcbc58afb19a528c4c97fdf7e69e1e882e558\`.
The full nonkinetic finite-shell input was reconstructed in NIA,
\`5d6c4e72c7cc39b886cdf0430f6423f6fd67cb30\`.

Fix any \(0<\sigma<2\) and any strict tuple
\(0<\lambda<\Lambda\). There exist:

* a single Borel velocity-only increment-even row
  \(k(v,w)\in[\lambda,\Lambda]\);
* a genuine conservative kinetic law \(X'=V\), with the literal
  original velocity jump characteristics and zero symmetric-truncation
  drift;
* a common smooth compactly supported product initial density for
  \((X_0,V_0)\), with \(X_0<0\);
* a bounded first-crossing experiment at the fixed boundary \(x=0\),
  with own retention at its actual stop and all retained histories
  in one compact, with velocities bounded above and away from zero;

such that its retained crossing measure \(\nu(dt,dv)\) has positive
mass and is **purely singular relative to \(dt\,dv\)**. Its time
marginal nevertheless has a bounded density.

Moreover one may choose actual finite-shell rows, smooth in the velocity
state and with the same fixed stable bounds, from that same initial
density, whose absolutely continuous crossing measures converge weakly
to \(\nu\). Their crossing densities therefore fail uniform
integrability on one fixed compact time--velocity rectangle.

These assertions require neither a native bit field nor a common Markov
selection for the limiting law. Every finite-shell law is constructed
by its ordinary finite-proposal Feller process. The limiting law is the
specific actual path limit described below.

## 2. The actual velocity input and its smooth entrance

Use just the first, unglued RLO law. For \(P=2\pi\), it supplies a real
càdlàg velocity \(W\), started uniformly on \([0,P)\), with one
periodic row \(k_\infty(w_0,w)\) in the fixed tuple, and a periodic
Lebesgue-null Borel set \(S\) such that
\[
             \int_0^H 1_{S^c}(W_t)\,dt=0
             \quad\hbox{almost surely for every finite }H.       \tag{1}
\]
The row is increment-even, has no continuous covariance and has
zero symmetric-truncation drift. Its full real jumps are retained.

Choose any nonnegative probability density
\(g\in C_c^\infty((0,P))\). Tilt the whole RLO path law by
\(P g(W_0)\). This bounded density is measurable at the initial
time, has expectation one, and preserves every original martingale
identity by initial predictable multiplication. It changes the
initial velocity density to \(g\) and preserves the pathwise
property (1). It does not select a future event.

Choose once \(B>3\), put
\[
                  V_t=B+W_t,\qquad k(v,w)=k_\infty(v-B,w),
                                                                    \tag{2}
\]
and write \(S_B=B+S\). The new initial density is \(g(v-B)\);
all row bounds and evenness are unchanged. Equation (1) now holds
with \(V,S_B\). Put
\[
                v_-=B-2>0,\qquad v_+=B+P+2.
\]

The original conditional maximal inequality is uniform under the
initial tilt. Choose a fixed \(H>0\) so small that
\[
 P\{\sup_{0\le t\le H}|V_t-V_0|\le1\}\ge3/4.                    \tag{3}
\]
The same choice works for all finite-shell approximations below.
No first moment of the stable large jumps is needed.

## 3. Independent smooth spatial entrance and own crossing retention

Choose \(0<a<b<v_-H/2\), and a nonnegative probability density
\(\varphi\in C_c^\infty((a,b))\). Let \(Y\) have this density,
independently of the **entire** velocity path, and set
\[
             X_0=-Y,\qquad
             A_t=\int_0^tV_s\,ds,\qquad X_t=-Y+A_t.             \tag{4}
\]
Because the row is velocity-only, this independent spatial entrance
gives precisely a genuine kinetic law for that same row. Its initial
density is the smooth product
\(\varphi(-x)g(v-B)\). No future law is differentiated with
respect to an initial mark or a birth time.

Take a continuous nonincreasing function
\(\chi:[0,\infty)\to[0,1]\), equal to one on \([0,1]\) and zero
on \([2,\infty)\). Define the running excursion and own weight
\[
 Q_t=\sup_{0\le s\le t}|V_s-V_0|,\qquad J_t=\chi(Q_t),
\]
and the original crossing
\[
                  \tau=\inf\{t\ge0:X_t\ge0\}.               \tag{5}
\]
Run until \(\tau\wedge H\); if \(\tau\le H\), retain that actual
crossing independently with probability \(J_\tau\).
This is an \(\mathcal F_\tau\)-measurable own retention rule.
All receiving velocities are their full actual values.

On every path with \(J_\tau>0\), the entire prehistory has
\[
             v_-\le V_s\le v_+\quad(0\le s\le\tau).
\]
Thus \(X\) is strictly increasing until its first crossing, its speed
is bounded away from zero, and
\[
             -b\le X_s\le0,\qquad
             a/v_+\le\tau\le H.                             \tag{6}
\]
The retained histories lie in a single compact phase/time region.
On the quiet event (3), every \(Y\) in the support of \(\varphi\)
crosses by time \(b/(B-1)<H\) and \(J_\tau=1\). Hence the finite
retained crossing measure
\[
 \nu(F)=E[J_\tau 1_{\{\tau\le H\}}1_F(\tau,V_\tau)]
\]
has total mass at least \(3/4\).

## 4. Exact coarea identity and the singular joint flux

For every nonnegative Borel test \(F(t,v)\),
\[
 \boxed{\quad
 \int F\,d\nu
 =E\int_0^H J_t\,\varphi(A_t)\,V_t\,F(t,V_t)\,dt.
 \quad}                                                       \tag{7}
\]

Here is the pathwise justification. Until the first time \(Q_t\)
reaches two, the map \(t\mapsto A_t\) is absolutely continuous and
strictly increasing, with derivative \(V_t\in[v_-,v_+]\) almost
everywhere. Once that excursion occurs, \(J\) is zero forever.
Integrating the first-crossing formula in the independent starting
distance \(Y\) and changing variables \(Y=A_t\) on this monotone
portion gives (7). At the cutoff endpoint the weight is zero.
A velocity jump causes no jump of \(A\); its single crossing level
is a null set for the independent spatial density, so endpoint
choices in the velocity evaluation do not alter the formula.
Nonnegative Tonelli then gives (7) for general Borel tests.

This is a coarea calculation for a permitted velocity-only coefficient,
for which changing the independent initial position leaves the entire
velocity path law unchanged. It is not a regularity assertion about
a rough position-dependent future law.

Using (1)--(2) in (7) gives
\[
            \nu\big([0,H]\times S_B^c\big)=0.                \tag{8}
\]
The set \(S_B\cap[v_-,v_+]\) is Lebesgue-null, whereas
\(\nu(1)\ge3/4\). Thus \(\nu\) is a positive purely singular
joint time--velocity measure on the compact rectangle in (6).

In contrast, (7) with \(F(t,v)=f(t)\) proves
\[
 \nu_{\rm time}(dt)=
 E[J_t\varphi(A_t)V_t]\,dt,\qquad
 0\le {d\nu_{\rm time}\over dt}\le v_+\|\varphi\|_\infty.     \tag{9}
\]
Time smoothing alone therefore does not pay a Lebesgue
time--velocity receiving-fiber deficit. The failure in this example
is exactly in its velocity component.

## 5. The genuine finite-shell approximation and failure of uniform integrability

For clarity, this section works with RLO's **unglued** singular law.
Its finite rows are
\[
 k_N(v,w)=a_*+e_*
     \sum_{j\le N}1_{\{1/n_j\le|w|<2/n_j\}}\cos(n_jv),
 \quad a_*={\lambda+\Lambda\over2},\
 e_*={\Lambda-\lambda\over2}.                               \tag{10}
\]
The increment shells are disjoint. Each row is smooth in the state
\(v\), increment-even and within the same fixed bounds.
For each \(N\), its real finite-proposal process is well posed.

The RLO construction first starts these real processes from their
finite-shell circle invariant probabilities, retaining the same
finite marked Haar-reset channel and its flag. It takes a subsequential
joint path limit, then shifts to the first true flag flip \(S\)
and subtracts the initial integer multiple \(P\lfloor W_S/P\rfloor\).
The resulting limit is the Haar-entrance law used in section 2.

The same operations on the finite processes give their well-posed
laws started uniformly on \([0,P)\). Along the chosen RLO subsequence
these shifted/recentered laws converge weakly on every finite
càdlàg horizon to the stated Haar-entrance law. The following details
justify using the approximation, rather than merely assuming it.

1. The flag has a fixed positive rate, so
   \(P(S_N>L)=P(S>L)=e^{-qL}\) uniformly. Truncate the random shift
   at a finite \(L\), then remove this truncation.
2. Under joint Skorokhod convergence, the first isolated flip of the
   discrete flag is matched by the first finite-\(N\) flip. Thus
   \(S_N\to S\), and the joint real path and actual receiving velocity
   shift to their post-flip values. The flag has only finitely many
   flips on each compact horizon.
3. The post-flip coordinate modulo \(P\) is Haar. Hence
   \(P(W_S\in P\mathbb Z)=0\), so the integer recentering is continuous
   at the limiting receiving value almost surely.
4. At a deterministic positive time after the shift there is no fixed
   velocity jump, by the actual absolutely continuous jump clock.
   Finite-horizon shift endpoints may therefore be chosen at continuity
   times and then exhausted. These observations give the usual
   shifted càdlàg path convergence.

Equivalently, these steps may be checked on bounded continuous
finite-horizon path tests before the exponential tail in step 1
is removed. The finite-\(N\) strong Markov property identifies
their shifted laws with their unique Haar-entrance laws; no strong
Markov property is imposed on the limit.

Tilt each finite law by \(P g(W_0)\), then boost by \(B\), exactly
as in section 2. Since this initial tilt is bounded and continuous
on the real initial coordinate, weak path convergence is preserved.
All now share the same smooth compact velocity entrance. Add the
same independent \(Y\), and use exactly the same \(H,\chi,\varphi\)
and the actual first-crossing rule. Denote the resulting crossing
measures by \(\nu_N\).

Formula (7) holds separately on every finite original law. For
continuous \(F\) on the fixed compact crossing rectangle, its
right-hand path functional is continuous under Skorokhod convergence
almost surely after ordinary-time integration. Indeed the velocity
paths converge at almost every time and have uniformly bounded
ranges on each convergent path sequence; their time integrals
converge uniformly. The running excursion \(Q_t\) converges at
every continuity time of its nondecreasing càdlàg path, hence almost
everywhere. Where \(J_t\ne0\), the velocity lies in the same
fixed band. Dominated convergence in (7) proves
\[
                              \nu_N\Rightarrow\nu.          \tag{11}
\]

Each \(\nu_N\) is absolutely continuous relative to \(dt\,dv\).
To see this without a kinetic transition theorem, the finite
velocity process consists of a translation-invariant stable
reference and finitely many bounded-rate proposal channels.
At any deterministic positive time its velocity marginal is
absolutely continuous: condition on its finite proposal times,
propagate an absolutely continuous starting law under the additive
increments, and multiply or translate at each proposal/acceptance.
A direct recursion over the finite number of proposals proves this
claim; the zero-proposal part is included. Formula (7), with bounded
\(J_t\varphi(A_t)V_t\), then gives the asserted joint absolute
continuity by Tonelli. In fact it suffices that the initial
velocity density is absolutely continuous.

If the densities \(d\nu_N/(dt\,dv)\) were uniformly integrable on
the fixed compact rectangle, every finite-measure weak limit would
be absolutely continuous there. Equation (11) and the positive
singularity (8) contradict this. More concretely, take a compact
part of the null carrier with positive \(\nu\)-mass, cover it by
open sets of arbitrarily small Lebesgue measure, and use
Portmanteau to obtain a positive lower bound for \(\nu_N\) of
those sets along arbitrarily large \(N\).

Thus the failure is visible along genuine smooth finite-shell laws
at one fixed tuple, not only on a Borel limiting martingale law.

## 6. Precise consequence and remaining native obligation

NLC31's deterministic native curves have a receiving-fiber estimate
of the form
\[
       \int_0^H\!\int r(v)
            |b_\alpha(t,x_i(t),v)-i|\,dv\,dt\le C_H\alpha.
\]
Equations (7)--(11) rule out a generic argument that pays this
quantity at an actual compact transverse crossing by a uniform
absolute-continuity or uniform-integrability theorem for the full
crossing flux. The failure already occurs at the constant boundary
\(x=0\), with one velocity-only permitted row and smooth compact
product entrances. Even all row smoothness constants being finite
separately does not produce a uniform bound over the family.

This is a statement about generic nonnegative Borel deficits.
It does **not** show that the specific sharp native fields can
concentrate their deficits on these crossing carriers while
retaining their exact Hölder modulus, original martingale property,
opposite anchors and linear source budget. Those same-field
conditions may supply a different, valid payment. They are absent
from the RLO construction.

The result also does not obstruct the projected spatial-time
uniform-integrability criterion PWI5 directly. In (4), the
independent smooth initial spatial density in fact gives an
absolutely continuous spatial marginal by translation at every
time. The actual crossing's singular velocity variable is an
additional observation, not the physical spatial projection
appearing in the target.

