# Sharp all-contrast scalar projections from the velocity first moment

18 November 2026. SCM29 v1. Auxiliary actual-law result. Retains the
physical time in the moving front and in the primitive test of section 3.

## Statement and provenance

Let \(1<\sigma<2\). For an actual original kinetic law with arbitrary
predictable even sending row between the prescribed stable bounds,
a unit direction \(e\), and any adapted càdlàg finite-variation velocity
front \(b_t\) with \(\mathbb E{\rm Var}\,b<\infty\), put
\[
       Y_t=e\cdot X_t-\int_0^t b_s\,ds .
\]
For every Borel \(F\subset\mathbb R\), every true stopping time
\(\zeta\le T\), and arbitrary initial phase and front value,
\[
 {\mathbb E}\int_0^\zeta 1_F(Y_t)dt
        \le C\min\{1,\ |F|^{\,(\sigma-1)/(\sigma+1)}\}.              \tag{1}
\]
Here \(T\) is fixed, and \(C\) depends on the tuple, \(T\), and
\(\mathbb E{\rm Var}\,b\). No initial first moment or bounded velocity
stop is required. The exponent is independent of contrast and is the
largest such common exponent, already for \(b=0\) and scalar intervals
\(F\), by HCT29 below. The moving front may use the same actual past.
There is also a version for curved spacetime level functions and for
genuinely time-dependent tests with a signed **spatial primitive**
variation cost.

TPD (2f18035b5d5d50bea2a50e4a7326f9326bd9c693) already uses
martingale upcrossings and scalar coarea with bounded pre-stop velocities.
OST (c5797a8b33d7d6c8c57eddc1f406e256dc3e7277) removes that stop with
a stable-sized oscillation partition and PTC's tuple-dependent slow
slab power; its all-order result includes a deterministic bounded-
variation velocity front and a test variation cost. The new inputs
here are the exact positive convex slab source at \(\sigma>1\),
first-moment payment of unstopped upcrossings, the adapted front and
curved-level extension, the primitive variation test and the matching
across-contrast sharpness. This does not by itself bound arbitrary
Borel subsets of physical spacetime by their volume.

## 1. Slow-speed time and fast crossings along one unchanged law

A scalar version covers all applications. Suppose
\[
 Y_t=Y_0+\int_0^t W_sds,\qquad W=W_0+M+B ,
\]
where \(M_0=B_0=0\), \(M\) is a pure-jump martingale whose even
predictable compensator before the true stop \(\zeta\) lies between
\(\lambda_1|j|^{-1-\sigma}dj\,dt\) and
\(\Lambda_1|j|^{-1-\sigma}dj\,dt\), and \(B\) is adapted càdlàg
finite variation with expected total variation at most \(B_*\) through
the stop. Take both increments stopped at \(\zeta\), keeping any actual
overshoot. The conditional large-jump count and compensated small-jump
\(L^2\) maximal inequality, split at size \(r\), give
\[
  P\{\sup_{t\le\zeta}|M_t|>r\}\le
           \min(1,C\Lambda_1 T r^{-\sigma}),\qquad
  {\mathbb E}\sup_{t\le\zeta}|M_t|\le C(\Lambda_1 T)^{1/\sigma}.
                                                                    \tag{2}
\]
The last estimate is precisely where \(\sigma>1\) matters.
The full large-jump mean is finite and cancels under the even row.
These bounds also upgrade the compensated local martingale to a
true martingale with integrable supremum.

For \(u>0\) take the convex 1-Lipschitz function
\(p_u(w)=(u^2+w^2)^{1/2}\). All its paired increments are
nonnegative, and for \(|w|\le u,\ 4u\le |j|\le8u\),
\[
           p_u(w+j)+p_u(w-j)-2p_u(w)
                              \ge (8-2\sqrt2)u .
\]
The compensator of its jump-convexity term is therefore at least
\(c\lambda_1 u^{1-\sigma}1_{\{|W_{t-}|\le u\}}dt\).
In the change-of-variables formula an additional finite-variation
jump, even if simultaneous with \(\Delta M\), costs at most
\(|\Delta B|\): compare \(p_u(W_-+\Delta M+\Delta B)\) with
\(p_u(W_-+\Delta M)\). The continuous finite-variation contribution
has absolute value bounded by its variation. The compensated linear
martingale term has zero expectation by the bounded derivative and
localization; the small-jump \(L^2\) and large-jump \(L^1\) bounds
also apply to the stopped transform. Since
\(|p_u(W_\zeta)-p_u(W_0)|\le\sup|M|+{\rm Var}\,B\), we get
\[
  {\mathbb E}\int_0^\zeta 1_{\{|W_t|\le u\}}dt
        \le C \lambda_1^{-1}
          ((\Lambda_1T)^{1/\sigma}+B_*)\,u^{\sigma-1}.               \tag{3}
\]
The bound uses no first moment of \(W_0\) and no independence of \(B\).

Cover the times \(W\ge u\) by their positive hysteresis intervals:
start one when \(W\) first reaches \(3u/4\) (also at time zero if
already above), end it when \(W\) next reaches or falls below \(u/4\),
then repeat. Up to endpoints \(W\ge u/4>0\) on each such interval.
Their number is at most one plus the number of upcrossings of
\([u/4,3u/4]\). On finite truncations the buy-low/sell-high
predictable strategy gains at least \(u/2\) per completed trade;
its possible unfinished trade loses at most the oscillation of \(W\).
The martingale contribution has zero mean, while the trade along
\(B\) costs at most \(B_*\) in expected absolute variation.
One can equally use open thresholds strictly inside this band to avoid
boundary attainment ambiguities for càdlàg paths, at a fixed-factor
change of interval width. Reflection gives the same negative-speed
bound. In particular the two sign covers have total expected count
\[
          C\{1+[(\Lambda_1T)^{1/\sigma}+B_*]/u\}.                    \tag{4}
\]
Times at the true stop and individual interval endpoints have zero
Lebesgue measure. On a positive cover interval \(Y\) is increasing,
and its elementary one-dimensional change of variables gives
\(\int 1_F(Y_t) W_t\,dt\le |F|\); on a negative one use \(-W_t\).
Restricted to \(|W_t|\ge u\), summing and applying (4) bounds the
occupation by \(C |F|[u^{-1}+u^{-2}]\), with fixed data.
Combine with (3) and take \(u=|F|^{1/(\sigma+1)}\) for \(|F|\le1\)
to obtain (1), with the usual null-set limit. Equivalently the
time-erased law has a weak \(L^{(\sigma+1)/2}\) density.

For the initial kinetic formulation, project the true jump row onto
\(e\) by integrating over \(e^\perp\). It is even and obeys the
displayed one-dimensional stable bounds. Take
\(M=e\cdot(V-V_0)\), \(B=-(b-b_0)\).
Equation (3) is valid even for same-path adapted \(b\) since it pays
its actual variation, instead of testing a marginal at an unverified
random center.

## 2. Curved levels and matched-time pairs

For a real smooth \(\psi(t,x)\), let \(Y_t=\psi(t,X_t)\) and
\(W_t=\psi_t+\nabla_x\psi\cdot V_t\), evaluated at \((t,X_t)\)
with the actual velocity. On the true comparison region assume
\(0<c_0\le|\nabla_x\psi|\le C_0\). The martingale part of \(W\) is
\(\int\nabla_x\psi(t,X_t)\cdot dV_t\); its predictable projected
density has stable bounds multiplied by structural constants between
\(c_0^\sigma\) and \(C_0^\sigma\). The remaining continuous variation
has total size bounded by
\[
 B_*={\mathbb E}\int_0^\zeta
 \left|\psi_{tt}+2V_t\cdot\nabla_x\psi_t+
                    V_t^{\!T}D_x^2\psi\,V_t\right|(t,X_t)dt .        \tag{5}
\]
For a bounded smooth phase region and bounded pre-stop velocity
this is finite from the stated curvature, and any directly finite
value in (5) also suffices. There is no missing cross variation
with the continuous finite-variation position. Hence (1) controls
\(\{\psi(t,X_t)\in F\}\) for every Borel \(F\). A backward transport
uses its actual sign in these derivatives. In this form the set
tested in physical spacetime can have moving curved level surfaces.

For two independent original laws, the difference of their projected
velocities is a martingale with their two full even projected
compensators added, because they have no simultaneous jumps and
independence preserves the characteristics in the product filtration.
Use \(W=e\cdot(V^1-V^2)\), \(Y=e\cdot(X^1-X^2)\), and optionally
a further adapted finite-variation front. In particular (1) gives
the actual matched-physical-time scalar near-collision upper bound
\[
     \int_0^T P(|e\cdot(X_t^1-X_t^2)|\le r)\,dt
                    \le C r^{(\sigma-1)/(\sigma+1)} .                \tag{6}
\]
A time-averaged Riesz energy at every strictly smaller exponent follows
by layer cake. This does not identify a graph value on an exact
crossing-time trace.

## 3. A signed temporal cost for the spatial primitive

Let \(0\le f(t,y)\le1\) be smooth with compact spatial support and put
\[
    P(t,y)=\int_{-\infty}^y f(t,z)\,dz,\quad
    m=\sup_{t,y}|P(t,y)|,\quad
    J={\mathbb E}\int_0^\zeta |\partial_tP(t,Y_t)|dt .
\]
The deterministic bound \(\int_0^T\|\partial_tP(t,\cdot)\|_\infty dt\)
is sufficient for \(J\), but an actual-law smaller value can be used.
On any positive or negative interval in section 1, integrate
\(dP(t,Y_t)/dt=P_t(t,Y_t)+f(t,Y_t)W_t\). The contribution of
\(f|W|\) is at most \(2m\) plus the integral of \(|P_t|\) there.
Each of the two sign covers is internally disjoint. Thus, with fixed
characteristic and variation bounds,
\[
 {\mathbb E}\int_0^\zeta f(t,Y_t)\,dt
      \le C\{u^{\sigma-1}+m/u^2+m/u+J/u\},\qquad 0<u\le1 .
\]
For \(m,J\le1\) take \(u=\max(m^{1/(\sigma+1)},J^{1/\sigma})\);
the zero case follows by a limit. We obtain
\[
 {\mathbb E}\int_0^\zeta f(t,Y_t)\,dt
     \le C\{m^{(\sigma-1)/(\sigma+1)}
                           +J^{(\sigma-1)/\sigma}\}.                 \tag{7}
\]
The test pays the time variation of its spatial **primitive** at the
observed locations. Oppositely signed variations in space can cancel
before the absolute value is taken. No trace of a merely a.e. spatial
derivative on an unknown singular spacetime law is used: (7) applies
to the displayed smooth test, or gives bounds by majorization with
such tests. The native moving spatial decoder does not come with an
automatic estimate for \(J\).

## 4. Sharpness of the common time-erased power

For every \(\theta>(\sigma-1)/(\sigma+1)\), HCT29 v1
(c44a4aa2577b9b5742ca87bd8b951750064308da) constructs a fixed
positive lower bound, full even comparison row and one conservative
law where (1) with exponent \(\theta\) fails over a sequence of
intervals \(F_n\) with lengths tending to zero. Indeed use the
level-\(n\) time union of that construction, restrict to its true
focal event \(|X_t|\le C r_n^{1+\sigma}\), and then **enlarge** to
all times with the chosen projection in the fixed spatial interval
\(F_n=[-C r_n^{1+\sigma},C r_n^{1+\sigma}]\).
Its mass is at least \(c r_n^{\gamma_0+\beta_0}\), with
\(\gamma_0+\beta_0\) as close to \(\sigma-1\) as desired. This
proves the assertion even in one dimension and with zero front.
If \(0<\sigma\le1\), the same original time-tree lower bound lets
\(\gamma_0+\beta_0\) tend to zero and excludes **every** common
positive time-erased scalar power over all contrasts. The older
tuple-dependent powers persist in that order range.

The exact matching power here concerns observing a scalar value in
one fixed Borel set after the chosen moving coordinate. None of
(1), (6) or (7) supplies a uniform bound by unrestricted physical
spacetime volume or the classical target conclusion.