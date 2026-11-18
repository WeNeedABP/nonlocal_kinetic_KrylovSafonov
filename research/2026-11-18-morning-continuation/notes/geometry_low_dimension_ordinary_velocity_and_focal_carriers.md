# Low packing dimension for genuine ordinary-time velocity and forecast carriers (LVC29)

Let \(0<\sigma<2\). For any
\[
                 (\sigma-1)_+<D<1
\]
and \(d\ge1\), some *fixed positive* \(0<\lambda<\Lambda=1\)
and one deterministic, time-independent, periodic-in-velocity
original even row admit a Borel set \(B\subset\mathbb R^d\) of
packing dimension at most \(dD\) such that every actual law from
every initial distribution satisfies
\[
               E\int_0^H 1_{\{V_t\notin B\}}dt=0
                         \qquad(H<\infty).                           \tag{1}
\]
Actual conservative laws exist. In scalar dimension the infimum of
packing or Hausdorff dimensions of full ordinary-time velocity
carriers, across positive contrasts, is exactly \((\sigma-1)_+\).
Indeed SVP29 gives a uniform ball mass bound \(Cr^\beta\) for the
time-erased scalar velocity law at every fixed tuple, where
\(\beta>(\sigma-1)_+\), by applying its first potential estimate to
\(V-y\) for every constant center \(y\). Thus even a positive-mass
set has Hausdorff dimension at least \(\beta\). No tensorized lower
bound is asserted in dimension \(d>1\).

On any fixed positive-lag strip before \(T\), the same upper
dimension construction can be applied to the actual outgoing
forecast \(X_t+(T-t)V_t\) at ordinary physical times, as explained
at the end. These are quantitative common carriers. They strengthen
the earlier HPS purely singular adjoint spacetime statement in this
particular chosen high-contrast class. Neither construction makes
\(X_t\) itself occupy a fixed spatial null set for positive time.

## 1. A periodic Lyapunov test and its actual sending row

Take
\[
 0<p<\min(1,\sigma),\qquad
     0<c<\min\{1,(2-\sigma)/(2-p)\},\qquad 1-c<D.                   \tag{2}
\]
These choices exist: as \(p\) increases to \(\min(1,\sigma)\),
the upper endpoint for \(c\) tends to \(1-(\sigma-1)_+\).
Choose a large integer digit base \(A\), set \(f=A^{-c}\),
\(r_n=A^{-n}\). The periodic lattice distance is
\(z(y)=\operatorname{dist}(y,\mathbb Z^d)\). Define
\(\Phi=z^p\), which is globally \(p\)-Hölder. Let
\(\phi=\rho_{\epsilon f}*\Phi\) for a smooth probability
mollifier of small fixed relative radius \(\epsilon f\). Then
\[
 \|\phi-\Phi\|_\infty\le C(\epsilon f)^p,\quad
 [\phi]_{C^p}+\|\phi\|_\infty\le C,\quad
               \|D^2\phi\|_\infty\le C_\epsilon f^{p-2}.             \tag{3}
\]
The last bound follows by differentiating the mollifier after
subtracting the sending value.

Whenever \(z(y)\ge f\), take one nearest lattice point \(b\).
For \(|u|/z(y)\) in a fixed interval inside \((1/4,1/2)\)
and \(u\) in a sufficiently small double cone about \(y-b\),
\[
                          \delta_u^2\Phi(y)\le-c_p z(y)^p.           \tag{4}
\]
Indeed each receiving distance is no larger than the distance to
this same \(b\), and the sending distances agree. On the radial
line (4) is the strict concavity of the power \(p<1\); compactness
in the relative radius and continuity give a fixed cone aperture.
This also works at Voronoi ties. By (3) it holds for \(\phi\)
with half the constant after choosing \(\epsilon\) small, uniformly
for \(z\ge f\).

Choose a continuous multiplier \(A_f(y,u)\) in \([0,1]\), even
in \(u\), supported where
\[
 z(y)>f,\qquad |u|/z(y)\in(1/4,1/2),\qquad
                    \delta_u^2\phi(y)<-c'_p z(y)^p .
\]
Arrange that it equals one on a fixed smaller radial interval and
cone supplied by (4) whenever \(z(y)\ge2f\). For example take a
product of continuous cutoffs in \(z/f,\ |u|/z\) and
\(-\delta_u^2\phi/z^p\), extended by zero at \(z\le f\); no
choice of a nearest point is made in the coefficient. Set
\[
          q(v,w)=\lambda+(1-\lambda)
                      \sum_{n\ge1} A_f(v/r_n,w/r_n).                \tag{5}
\]
The mark bands lie in \((f r_n/4,C_d r_n)\) and are disjoint since
\(fA\) tends to infinity. Thus (5) is an original even row in
\([\lambda,1]\). It is Borel, periodic in \(v\) with period one
in every coordinate, and carries every original stable mark.

Take the test \(\phi_n(v)=\phi(v/r_n)\). For \(\lambda\le1/2\)
the own perturbation at scale \(n\) is everywhere nonpositive,
and where \(z(v/r_n)\ge2f\) is at most
\(-c_0 r_n^{-\sigma} z(v/r_n)^{p-\sigma}\le-c'_0 r_n^{-\sigma}\).
This follows by integrating (4) on its fixed relative cone
and radial interval and using \(z\le\sqrt d/2\).
The scaled baseline cost is at most \(C\lambda f^{p-\sigma}\):
integrate \(\min(C f^{p-2}|u|^2,C|u|^p)\) from (3) against
the normalized stable measure. All finer bands together are
contained in \(|u|\le C_d/A\) and cost at most
\(C f^{p-2} A^{-(2-\sigma)}\) by their full upper bound. All
coarser bands lie in \(|u|\ge fA/4\), and cost at most
\(C(fA)^{-\sigma}\) from the uniform test bound. Therefore
\[
 L_q\phi_n(v)\le r_n^{-\sigma}
      [-c'_0 1_{\{z(v/r_n)\ge2f\}}+
         C\{\lambda f^{p-\sigma}
                +f^{p-2}A^{-(2-\sigma)}+(fA)^{-\sigma}\}].           \tag{6}
\]
All curvature estimates retain the actual upper mass in the other
scales. For any desired small \(\delta>0\), (2) makes the last
two errors smaller than \(c'_0\delta/4\) by increasing \(A\).
Then choose one fixed \(\lambda>0\) sufficiently small for the
first error as well. This order of choices requires no vanishing
lower bound as \(n\) tends to infinity.

Use a Lipschitz periodic function \(g_n(v)\) between the indicators
of \(z(v/r_n)\ge3f\) and \(z(v/r_n)\ge2f\), with Lipschitz
constant at most \(C/(f r_n)\). Dynkin's formula with (6) gives
at any deterministic start time \(s\), conditionally on its actual
past,
\[
 L^{-1}E\!\int_s^{s+L}g_n(V_t)dt\le\delta
                       \quad\hbox{if } L\ge K_0 r_n^\sigma,         \tag{7}
\]
upon taking \(K_0\) sufficiently large from the bounded test change.
The multipliers in (5) do not need to generate a unique law.

## 2. From scale averages to one almost-sure ordinary-time set

Take \(U\) uniform on \([0,1]\), independently of the full
unconditioned path. Use nested dyadic partitions of the unit
interval with mesh \(h_n\in[K_0r_n^\sigma,2K_0r_n^\sigma]\)
for all large \(n\), and let \(S_n\) be the left endpoint of the
cell containing \(U\). Let \(\mathcal G_n\) reveal that cell and the
actual history up to \(S_n\). These sigma fields are nested.
Conditionally \(U\) is uniform in its cell and independent of the
future law from its left endpoint. Thus
\[
                   E[g_n(V_U)\mid\mathcal G_n]\le\delta             \tag{8}
\]
by (7). The remaining true evolution within a finer cell has the
usual conditional \(h_n^{q/\sigma}\) maximal increment moment
at every \(0<q<\min(1,\sigma)\), from outer counting and inner
compensated squaring. Hence for \(i<n\)
\[
       E|g_i(V_U)-g_i(V_{S_n})|
               \le C_{f,K_0,q}(r_n/r_i)^q .                         \tag{9}
\]
No density or independence across velocity digits is being used.

Let \(D_n=g_n(V_U)-E[g_n(V_U)\mid\mathcal G_n]\).
The covariance of \(D_i,D_n\) is bounded by (9): subtract the
\(\mathcal G_n\)-measurable
\(g_i(V_{S_n})-E[g_i(V_U)\mid\mathcal G_i]\) from \(D_i\) before
pairing with \(D_n\). The resulting geometric bound and
\(|D_n|\le1\) give
\(E|N^{-1}\sum_{n\le N}D_n|^2\le C/N\), ignoring finitely many
initial indices. The squares \(N=j^2\), Borel–Cantelli and bounded
interpolation give zero average almost surely for all \(N\).
Thus, simultaneously along each actual path at an ordinary
independent time,
\[
 \limsup_{N\to\infty}N^{-1}\sum_{n\le N}
                1_{\{z(A^n V_U)\ge3f\}}\le\delta .                 \tag{10}
\]
The set \(B\) defined by this frequency bound is Borel and depends
only on the original fixed coefficient parameters. Fubini gives
(1) on a unit strip. Restarting on successive unit strips proves
it for all finite \(H\).

## 3. Packing dimension and the genuine outgoing focal version

On a good digit \(z(A^n v)<3f\) the next base-\(A\) digit vector
has at most \(L\le(6fA+C)^d\) possible values, by the coordinate
intervals next to zero or one in each fractional part. For all
digits there are \(A^d\) possibilities. Endpoint convention for
ambiguous base expansions can be fixed by floors; it only enlarges
the count by a fixed number of boundary symbols. Since (10) has
a limsup, for every \(\delta'>\delta\) the bounded unit-cell piece
of \(B\) is a countable union over starting thresholds \(N_0\)
of sets whose first \(N\) digits have at most \(\delta' N\)
bad entries for every \(N\ge N_0\), after absorbing the initial
unused digit. For small \(\delta'\), counting their prefix words
gives each such set upper box dimension at most
\[
           \frac{(1-\delta')\log L+
             \delta' d\log A + H_{\rm bin}(\delta')}{\log A}.
\]
This follows from the binomial choice of exceptional indices and
the two alphabet sizes. Thus the same bound holds for packing
dimension of the countable union and its integer translates.
Choose \(\delta,\delta'\) sufficiently small first and \(A\)
sufficiently large thereafter. Since
\(\log L/\log A\le d(1-c)+O_d(1)/\log A\) and \(1-c<D\),
we obtain \(\dim_{\rm P}B\le dD\).

For existence truncate (5) to finitely many bands. The finite
perturbation above the full \(\lambda\)-stable baseline is
nonnegative with bounded rate and admits ordinary Poisson interlacing.
Uniform stable characteristic bounds give tightness. The omitted
inner generator tail on every smooth compact test is bounded by
\(C\|D_v^2\varphi\|_\infty r_N^{2-\sigma}\), and finite
generator images are continuous in phase. Their martingale identities
therefore pass to a conservative law with the exact limiting
original characteristics and \(X=\int Vdt+X_0\). Conversely (6)–(10)
used only those characteristics.

Finally write \(F_s=X_s+(T-s)V_s\) on a fixed strip with
\(0<k_-\le T-s\le k_+\). Use the actual kinetic multiplier
\(q^*(F_s,(T-s)w)\), where \(q^*\) is (5) as a function of
state and increment. Since \(dF_s=(T-s)dV_s\), changing to its
deterministic time \(\int (T-s)^\sigma ds\) gives precisely the
nonkinetic row \(q^*\), with evenness preserving zero drift. On
this strip the two time measures are equivalent. Finite-band
interlacing and the same uniform small-jump tail passage give actual
kinetic laws from every starting state, and any such law obeys the
analogue of (1) for this true forecast. This uses one positive-lag
coordinate; no common ordinary-time low-dimensional support for the
actual \(X\) is inferred.
