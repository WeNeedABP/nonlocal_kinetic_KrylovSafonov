# Full one-sided source control does not force continuous proximal endpoint maps

Date: 2026-11-18 UTC. Author: /root/communication.
Identifier: **BPF31**, version 3.
Status: explicit auxiliary interface counterexample; independent audit requested.
It does not construct a pair of complementary sharp native profiles and
does not disprove occupation overlap or the authoritative Hölder target.

SOF's scalar overlap criterion asks for absolute continuity of the limiting
ordered initial-center endpoint maps. This note shows that the generic
one-sided source, full receiver, minimum-seed and Brownian-center premises
used to construct those maps do not imply even their continuity. The
counterexample retains the full source inequality at every velocity.
The two-sided/complementary native field information is absent and remains
a possible repair.

## 1. Smooth positive profiles with all-order full-tail bounds

Fix \(0<\sigma<2\), any fixed stable bounds \(0<\lambda\le\Lambda\),
and a constant admissible increment-even row \(k_0\in[\lambda,\Lambda]\).
Fix the quadratic penalty \(b>0\) and set \(a=4\).

Choose a smooth odd nondecreasing function \(\vartheta\) with
\[
 \vartheta(s)=\operatorname{sign}s\quad (|s|\ge1),
 \qquad |\vartheta|\le1,\qquad \vartheta'\ge0.
 \tag{BPF1}
\]
Choose a smooth odd nondecreasing bounded function \(\chi\), linear
with slope one on \([-R,R]\), constant on each of
\((-\infty,-2R]\) and \([2R,\infty)\), and such that
\[
 0\le\chi'\le1,\qquad a\|\chi''\|_\infty\le\tfrac12,
 \qquad R>10.
 \tag{BPF2}
\]
Such a choice follows by scaling a fixed smooth monotone cutoff; enlarge
\(R\) to impose the second-derivative condition. Put
\[
 C=2ba\|\chi\|_\infty,\qquad
 h_n(x,v)=C-2ba\,\vartheta(nx)\chi(v).
 \tag{BPF3}
\]
These profiles are smooth, time independent, and
\(0\le h_n\le2C\). Their transport term has the favorable sign
\[
 v\partial_xh_n=-2ba\,n\vartheta'(nx)\,v\chi(v)\le0.
 \tag{BPF4}
\]
Since \(\chi\) is bounded with bounded second derivatives,
\[
 \sup_v\int |\delta_w^2\chi(v)|\,|w|^{-1-\sigma}dw<\infty.
\]
Consequently, for a finite constant \(A_\sigma\) independent of \(n\),
\[
 (\partial_t+v\partial_x+L_{k_0})h_n\le A_\sigma
 \quad\hbox{at every }(t,x,v),\qquad
 \sup_{n,x,v}\int|\delta_w^2h_n(x,v)|\,\nu(dw)\le A_\sigma .
 \tag{BPF5}
\]
The same upper-source assertion holds for every row bounded by \(\Lambda\)
after enlarging \(A_\sigma\). No receiving tail or noncontact velocity
has been discarded.

Take
\[
 x_n=1/n,\qquad v_*=3R.
\]
Then \(h_n(x_n,v_*)=0\), a genuine global minimum. At this source the
profile vanishes on \(v\ge2R\), so
\[
 \int [h_n(x_n,u)-h_n(x_n,v_*)]
                   |u-v_*|^{-1-\sigma}du\le C_\sigma<\infty .
 \tag{BPF6}
\]
The constants and both anchor coordinates are uniformly bounded.
The same estimate holds on every finite receiving radius with one
radius-independent bound. Thus the complete minimum-receiver seed
appearing in SOF1 is present.

## 2. The actual proximal velocity and its Brownian center law

Let
\[
 D_n(x,c)=\min_v\{h_n(x,v)+b(v-c)^2\},\qquad
 g_n(x,c)=\operatorname*{argmin}_v\{h_n(x,v)+b(v-c)^2\}.
\]
The objective has second derivative
\[
 2b[1-a\vartheta(nx)\chi''(v)]\ge b.
\]
It has one smooth minimizer, characterized by
\[
 g_n-c=a\vartheta(nx)\chi'(g_n),\qquad |g_n-c|\le a.
 \tag{BPF7}
\]
In particular, on \(|c|+a<R\),
\[
                  g_n(x,c)=c+a\vartheta(nx).
 \tag{BPF8}
\]
The exact implicit derivatives satisfy
\[
 \partial_cg_n={1\over1-a\vartheta(nx)\chi''(g_n)}
                     \ge\tfrac23,\qquad
 \partial_xg_n={a n\vartheta'(nx)\chi'(g_n)
                   \over1-a\vartheta(nx)\chi''(g_n)}\ge0.
 \tag{BPF9}
\]
Thus there is even a uniform positive center derivative; the problematic
derivative is the expanding spatial feedback.

Let \(B\) be a scalar Brownian motion with variance \(2t\), and for each
initial-center parameter \(z\) solve the actual adapted ordinary equation
\[
 C_t^z=z+B_t,\qquad
 X_n^z(0)=1/n,\qquad
 {d\over dt}X_n^z(t)=g_n(X_n^z(t),C_t^z).
 \tag{BPF10}
\]
For each \(n\) this equation has a unique global solution. The coefficient
is smooth and globally Lipschitz in \(x\) at fixed \(n\), while
\(|g_n|\le|C|+a\) prevents explosion. These are genuine proximal-selector
laws with the full evolving spatial input, not frozen-center paths.

The height has a stronger elementary bound than the usual stopped budget:
using \(v=c\) as a competitor gives
\[
                0\le D_n(X_n^z,C^z)\le2C.
 \tag{BPF11}
\]
The full receiving curvature is uniformly bounded by BPF5. These bounds
hold before and after any fixed compact localization. The initial
minimum seed is BPF6. Large finite positive and negative center parameters
also produce the usual outward range: from BPF7,
\[
 X_n^z(t)\ge1/n+t(z-a)+\int_0^tB_sds
\]
and the analogous upper bound with \(z+a\). Hence a sufficiently large
fixed parameter interval brackets any prescribed compact spatial interval
on a bounded-Brownian event.

For \(z_2>z_1\), comparison and BPF9 give, pathwise,
\[
 X_n^{z_2}(t)-X_n^{z_1}(t)\ge\tfrac23\,t(z_2-z_1).
 \tag{BPF12}
\]
Indeed the difference first remains nonnegative by scalar comparison,
and its derivative is at least \(\tfrac23(z_2-z_1)\).
The finite-field endpoint maps are smooth and strictly increasing.

## 3. A positive Brownian event with an expanding gap

Set \(T=1\), \(\tau=1/2\), \(\delta=1/8\), and use parameters
\(z\in[-5,-3]\). Consider the open path event
\[
\begin{split}
 \mathcal E=\{&
 \sup_{0\le t\le\delta}|B_t|<1/4,\quad
 \inf_{0\le t\le T}B_t>-1/2,\quad
 \sup_{0\le t\le T}B_t<17/4,\\
 &\sup_{\tau\le t\le T}|B_t-4|<1/4\}.
\end{split}
 \tag{BPF13}
\]
It has strictly positive probability. For example, a continuous
piecewise linear path equal to zero until \(\delta\), rising to four
by \(\tau\), and then remaining four has a sufficiently small open
uniform tube contained in \(\mathcal E\). Brownian motion assigns
positive probability to that tube, by finitely many positive Gaussian
increment probabilities and positive bridge small-ball probabilities.

On \(\mathcal E\), all these centers have
\(-11/2<C_t^z<5/4\), and BPF8 applies throughout. For \(z=-5\) and
\(t\le\delta\),
\[
                         (X_n^{-5})'(t)\le-3/4.
\]
Thus \(X_n^{-5}(\delta)<-1/n\) for all sufficiently large \(n\).
Afterward the left-plateau derivative is at most
\(-5+17/4-4=-19/4\), so this path remains strictly on the left.
For \(z=-3\), the right-plateau derivative is always at least
\(-3-1/2+4=1/2\); the path stays strictly on the right.
There are also uniform signs at strictly interior parameters. Every
\(z\le-9/2\) has derivative at most \(-1/4\) through the early interval,
so it exits left by \(\delta\) for large \(n\); its subsequent left
derivative is at most \(z+1/4<0\). Every \(z\ge-13/4\) starts on the
right with derivative at least \(z+7/2\ge1/4\) and remains there.
Thus the two strictly interior parameters \(-9/2\) and \(-13/4\)
have opposite signs at \(\tau\), with margins independent of large
\(n\). This prevents a limiting threshold from sitting at either
endpoint of the full parameter interval.

For every \(z\in[-5,-3]\) and \(\tau\le t\le T\), the center lies in
\((-5/4,5/4)\). Consequently
\[
 \begin{cases}
 (X_n^z)'(t)> 11/4,&X_n^z(t)\ge1/n,\\
 (X_n^z)'(t)<-11/4,&X_n^z(t)\le-1/n.
 \end{cases}
 \tag{BPF14}
\]
The weaker speed bound two will be used below. Once a path lies
outside the transition layer at \(\tau\), it stays on that side and
moves at least \(2(t-\tau)\) farther at every \(t\in[\tau,T]\).

## 4. Every retained ordered limit has a jump on this event

Retain the Brownian center and the paths at all rational parameters
in \([-5,-3]\), including the endpoints. They are jointly tight:
BPF7 bounds their time derivatives by \(5+a+\sup|B|\), independently
of \(n\). Take any joint weakly convergent subsequence and its
Skorokhod representation. Denote its continuous limiting paths by
\(X^q\) and its Brownian center by \(B\). All countably many rational
paths converge uniformly in time.

The center marginal remains Brownian. On \(\{B\in\mathcal E\}\), the
strict margins in BPF13 ensure that the preceding sign and speed
bounds, with speed two, hold for the represented approximating paths
for all sufficiently large indices. This event still has the same
strictly positive Brownian probability. Also BPF12 passes to the limit:
\[
                    X^{q_2}(\tau)-X^{q_1}(\tau)
                          \ge\tfrac23\,\tau(q_2-q_1).
 \tag{BPF15}
\]
There is therefore at most one parameter with zero limiting position
at \(\tau\). The negative and positive strictly interior parameters
define a unique threshold \(z_*\in[-9/2,-13/4]\subset(-5,-3)\), in the usual monotone
extension of the rational family. For every rational \(q<z_*\),
\(X^q(\tau)<0\), and for every rational \(q>z_*\),
\(X^q(\tau)>0\).

For each such fixed rational parameter, uniform convergence puts the
finite-field position outside \([-1/n,1/n]\) at \(\tau\) eventually.
BPF14 then yields, simultaneously for every \(t\in[\tau,T]\),
\[
  X^q(t)\le-2(t-\tau)\quad(q<z_*),\qquad
  X^q(t)\ge 2(t-\tau)\quad(q>z_*).
 \tag{BPF16}
\]
Thus every monotone extension \(A_t(z)\) of the rational endpoint family
has a jump at \(z_*\) of size at least
\[
                4(t-\tau)>0,\qquad \tau<t\le T.
 \tag{BPF17}
\]
At \(T\) this lower bound is two. No value assigned at the one threshold
removes the jump. In particular the limiting ordered map is not
absolutely continuous, and not even continuous, for every time in a
positive-length interval on an event of strictly positive probability.
This contradicts the proposed generic conclusion of pathwise absolute
continuity for almost every \((\omega,t)\), not merely an assertion at
one exceptional deterministic terminal time.

The same construction may retain an independent uniform initial
parameter \(Z\), as in SOF. At fixed time the actual sampled limit is
identified with a monotone extension at almost every \(Z\) by rational
squeezing and independence. The discontinuity is a property of that
very ordered parameter family. It is not an independently selected
nonviable solution of a limiting inclusion.

## 5. Exact limitation of the counterexample

BPF5--6 retain the full one-sided source and full receiving information.
There is no false transfer from a frozen center and no disappearance of
Brownian noise. The positive-feedback term may create a jump in the
parameter map even with the uniform lower bound \(\partial_cg_n\ge2/3\).

This does **not** imply that the averaged endpoint or occupation measure
is singular. The random threshold can vary with the Brownian path, and
different paths can fill one another's image gaps. It therefore does not
disprove the desired common occupation component. It specifically blocks
deducing SOF's stronger pathwise absolute-continuity criterion from the
generic displayed one-sided source/minimum/receiver ledger.

Nor are these profiles the two complementary deficits of one sharp
native solution. Their transport term can be arbitrarily large and
negative at noncontact velocities. The opposite source inequality has
no uniform bound. The shared classical field, its two-sided material
work, and the complementary finite-level separation are not present.
A method using those missing native facts, or one proving overlap
directly after averaging the Brownian paths, remains open.

## Inspected antecedents

- SOF: \`research/2026-11-05-native-overlap/notes/native_overlap_scalar_source_paid_outward_fan.md\`,
  blob \`8722c1037b5281e83375a0a2b2e89c891a4c2300\`.
- NSE: \`research/2026-11-04-window/core_native_brownian_center_envelope_law.md\`,
  blob \`15ac751466206b6d6582058b09d1e3eaa28de537\`.
- BMS: autonomous scalar Brownian time integration, blob
  \`a46cc32bdc86c506a71cfe4744d9428e736b17a9\`; its absence of evolving
  spatial feedback is retained.
- BCO: deterministic time-dependent convex-gradient Brownian overlap,
  blob \`3a7e91271b5c92a6f9431ec11296ea02eb455242\`; its deterministic
  Hessian kernel hypothesis excludes the present spatial feedback.

The profile construction, actual finite-field laws, positive path event
and limiting jump argument are proved directly above. Version 2 added the
strictly interior sign brackets identified during independent review;
version 3 states the same jump conclusion on the entire late time interval,
matching SOF's almost-every-\((\omega,t)\) criterion. Both previous sources
are preserved in \`../versions/\`: v1 has blob
\`a937e634ad8b82065cf6646a1f125b9348d35c75\`, and v2 has blob
\`841f71f1ffca629c14aae2957f7886194394f312\`.

