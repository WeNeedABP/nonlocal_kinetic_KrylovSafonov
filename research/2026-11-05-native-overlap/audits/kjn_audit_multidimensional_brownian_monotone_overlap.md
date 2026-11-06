# Independent audit of multidimensional Brownian convex-gradient overlap

Date: 2026-11-05. Auditor: /root/kjn_audit.
Verdict: **NO_GAP_FOUND in the stated deterministic time/center proper class,
including the local proximal extension.**
This is a written independent proof reconstruction. It does not certify a
formal proof or extend the conclusion to physical-position feedback.

## Frozen source and scope

The complete source audited is
[root_multidimensional_brownian_monotone_overlap.md](../notes/root_multidimensional_brownian_monotone_overlap.md),
Git blob **3a7e91271b5c92a6f9431ec11296ea02eb455242** (BCO).

The theorem uses deterministic jointly Borel, finite convex functions
\(F_t\), globally \(G\)-Lipschitz, a common exceptional null time set
in the outward condition, and standard Brownian center noise.
The selected gradient may be arbitrary on its nondifferentiability set.
The proof treats that choice correctly in ordinary time because the
positive-time center marginals are absolutely continuous.

The endpoint map depends on the Brownian center and deterministic time,
not on its evolving physical position. This restriction is essential
in the conditional moment argument. The local proximal application also
retains its explicit receiver radius condition
\(R\ge\max(1,2V+\delta)\), nonnegative lower-semicontinuous profile,
and uniform almost-every-time \(L^1(B_R)\) seed.

Two routine representative conventions used below are worth making
explicit. One can redefine profiles on their common exceptional null
time set. Also, arbitrary original and extended subgradient selections
need agree only on the ordinary-time Gaussian source mass used in the
argument; pointwise equality on a nonsmooth locus is unnecessary.
Neither convention changes an endpoint law in BCO's setting.

## 1. Hessian trace and the heat-potential bound

For a convex globally Lipschitz \(F\), distributional integration by
parts against a nonnegative cutoff \(\chi_r\), equal to one on \(B_r(y)\)
and supported in \(B_{2r}(y)\), gives
\[
 \Delta F(B_r(y))
 \le\langle\Delta F,\chi_r\rangle
 =-\int\nabla F\cdot\nabla\chi_r
 \le C_d G r^{d-1}.
\]
The Hessian is positive semidefinite as a matrix-valued measure; hence
each entry has total variation bounded by its trace.
This proves BCO3 for every center and radius.

For the variance-\(u\) Gaussian, split into the ball of radius
\(\sqrt u\) and dyadic annuli. Its supremum on the \(j\)-th annulus,
times the trace mass there, is at most
\[
 C_dG u^{-d/2} e^{-c4^j}(2^j\sqrt u)^{d-1}
   =C_dG u^{-1/2}2^{j(d-1)}e^{-c4^j}.
\]
The summable series proves BCO4 in every dimension. Smoothing the
measure first gives the same estimate with \(u+\varepsilon\), which
is no larger than the asserted \(u^{-1/2}\) bound.

For \(h>0\), the function \(F_t(c+h\,\cdot)/h\) has gradient
\(g(t,c+h\,\cdot)\), with exactly the same bound \(G\).
Its Hessian trace therefore satisfies the same estimate, without a
dimension-dependent loss in the factor \(h\).
This scaling is the point at which the prefix of the Brownian
decomposition remains uniformly controlled.

The time-indexed measures can be chosen as deterministic measurable
Radon-measure kernels. For example, their pairings against smooth
compact tests are obtained by differentiating the jointly Borel
convex functions in distributions. Subtracting the value at zero
removes any irrelevant unbounded time-dependent scalar, leaving a
uniformly locally bounded function.

## 2. Gaussian decomposition and the decreasing clock

For \(Z=B_a\), \(h_t=\min(t/a,1)\), and
\(R_t=B_t-h_tB_a\), every covariance of \(Z\) with \(R_t\) is zero.
Joint Gaussianity therefore proves independence of \(Z\) from the
whole residual path. Its law is \(N(0,aI_d)\).

On \(0<s\le t\le a\),
\[
 E[U_sU_t^{\mathsf T}]
 =\left(\frac{a^2}{t}-a\right)I_d,\qquad U_t=R_t/h_t.
\]
Thus \(U_t\) is Brownian motion read at the decreasing deterministic
clock \(q(t)=a^2/t-a\), as a process on \((0,a]\).
For \(a>t_1>\cdots>t_p>0\),
\[
 q(t_1)=a(a-t_1)/t_1\ge a-t_1,
\]
\[
 q(t_j)-q(t_{j-1})
   =\int_{t_j}^{t_{j-1}}\frac{a^2}{u^2}\,du
   \ge t_{j-1}-t_j.
\]
This checks BCO6–7 with the needed ordering. After \(a\),
\(U_t=B_t-B_a\) is ordinary Brownian motion at time \(t-a\).
No forward semimartingale property of the prefix \(U\) is invoked.

The potential in BCO8 is finite and convex because each difference
quotient is bounded in absolute value by \(G|z|\).
Distributional differentiation and Fubini give
\[
 \nabla\Psi_R(z)=x+\int_0^T g(t,c+R_t+h_tz)\,dt
\]
for almost every \(z\). For a fixed \(t>0\), the affine map from
\(z\) to \(c+R_t+h_tz\) is invertible, so the exceptional gradient
set pulls back to a Lebesgue-null set. Fubini and the independent
Gaussian density of \(Z\) then identify the conditional endpoint
as \(A_R(Z)\), irrespective of the allowed subgradient choices.

Taking another distributional derivative gives exactly
\[
             \nu_R(E)=\int_0^T\mu_t(E+U_t)\,dt.
\]
The translation has the displayed positive sign: the integrand
as a function of \(z\) is \(F_t^{h_t}(z+U_t)\) plus a constant.
There is no extra factor \(h_t\), since it is already in the Hessian
of \(F_t^{h_t}\).

## 3. The ordered Kac estimate

For fixed \(z\) and \(\varepsilon>0\), write
\(v_t=P_\varepsilon\mu_t\).
For ordered Brownian times \(s_1<\cdots<s_p\), repeated conditioning
starting from the latest time bounds
\[
 E\prod_{j=1}^p v_{t_j}(z+W_{s_j})
 \le (C_dG)^p s_1^{-1/2}
                         \prod_{j=2}^p(s_j-s_{j-1})^{-1/2}.
\]
Every use of the heat bound is uniform in the incoming Brownian state.
It does not require time continuity of \(v_t\); deterministic Borel
dependence on time is sufficient. Nonnegativity permits Tonelli.

On the tail \(s_j=t_j-a\). Expanding the \(p\)-th power and ordering
its physical times gives
\[
 p!(C_dG)^p
 \int_{\substack{r_j>0\\\sum_{j=1}^p r_j<T-a}}
                      \prod_{j=1}^p r_j^{-1/2}\,dr
 =p!(C_dG)^p
       \frac{\Gamma(1/2)^p(T-a)^{p/2}}{\Gamma(p/2+1)}.
\]
On the prefix one orders physical times in the opposite direction
and uses the lower bounds for the \(q\)-gaps. The resulting integral
is the same expression with \(a\) in place of \(T-a\).

There is no missing change-of-clock Jacobian here: the \(p\)-fold
integral is still over physical times. The Brownian transition
densities are merely bounded using their clock gaps, which are
larger than the corresponding physical gaps. Combining the two
nonnegative integrals gives BCO12, uniformly in \(a\) and
\(\varepsilon\).

This step would fail for a random \(\mu_t\) depending on the residual
Brownian path. Conditioning a future factor would then not apply the
heat semigroup to the same deterministic function. BCO explicitly
excludes precisely that feedback.

## 4. Random-measure identification and the area-formula regularity

The moment estimates are uniform in \(z\), so they give a bounded
sequence \(P_\varepsilon\nu_R\) in
\(L^p(\mathbb P_R\times B_Z)\) for every integer \(p>1\).
Weak compactness in this finite product domain gives a nonnegative
limit. Testing against bounded path-measurable factors times smooth
compact spatial tests identifies the limit with the random measure
\(\nu_R\).

The required domination in this identification is available directly:
for every residual path and every translated ball,
\[
                    \nu_R(B_r(y))\le C_dGT r^{d-1}.
\]
Gaussian tails and this deterministic growth bound also control
the noncompact tails of a mollified compact test.
A countable determining family of spatial tests identifies the
random measure almost surely. Countably many balls and integer
exponents then give one common full-probability event on which
\(\nu_R\) is a density in every finite local \(L^p\), with BCO13.

The matrix Hessian densities remain positive semidefinite and are
dominated by their trace. The bounded gradient \(A_R\) therefore lies
in \(W^{1,p}_{\rm loc}\) for every finite \(p\).
Taking \(p>d\) gives a continuous representative of \(A_R\), and
\(\Psi_R\) has that representative as its classical gradient.

The Lusin \(N\) assertion needed for the next step also follows from
\(p>d\). Here is an explicit justification rather than an assumption.
For a null set \(E\) in a bounded source ball, cover it by an open
set \(U\) inside a slightly larger ball and use Whitney cubes.
Morrey's oscillation bound on each cube, followed by Hölder over the
cubes, bounds the total volume of a cover of \(A_R(E)\) by
\[
 C\,|U|^{1-d/p}
           \left(\int_U |DA_R|^p\right)^{d/p},
\]
with a harmless bounded-overlap factor. Let the open cover shrink
to a null set. This proves that \(A_R(E)\) is null.
The standard Lipschitz decomposition of a Sobolev map gives the
area formula on its countably many Lipschitz pieces; the remaining
null source set has null image by this \(N\) property.
Thus the area formula used below is legitimate for the continuous
representative, including its critical set.

All maps can be selected jointly measurably in the path and center:
mollified gradients are jointly measurable and converge locally
uniformly to the continuous representative on the common
full-probability Sobolev event. The measure-level alternative stated
in BCO also avoids relying on a particular bad-image representative.

## 5. Outward boundary, coverage, and the common density

The choice of \(a\) satisfies
\(a\le T/4\) and \(aG\le TV/4\).
Doob's inequality gives
\[
 P(\sup|R|>M)\le16dT/M^2=1/4.
\]
For \(p=d+1\), BCO13 implies
\(E N_R\le B_p\); hence \(P(N_R>8B_p)\le1/8\).
Their intersection therefore has probability at least \(5/8\),
so the stated \(p_{\rm good}=1/2\) is valid.

On this event, the centers at the tail of a boundary point \(Z_*e\)
are \(q+Z_*e\), with \(|q|\le C_{\rm in}+M=Q\).
The common exceptional time set in BCO1 permits its simultaneous
use for every direction and residual path. Differentiating the
potential directionally under the integral gives
\[
 \nabla\Psi_R(Z_*e)\cdot e
 \ge-X+(T-a)V-aG
 \ge-X+TV/2=J.
\]
The continuous gradient supplied above makes this also the
corresponding inward derivative with reversed sign.

For \(|y|<J\), a minimum of \(\Psi_R-y\cdot z\) on the closed ball
cannot occur on its boundary: the inward direction strictly
decreases its value there. An interior minimizer satisfies
\(A_R(z)=y\). This proves the full open target-ball coverage,
not merely coverage of a set selected separately for each source.

For the derivative-bad set, \(|\det DA_R|\le\|DA_R\|_{\rm op}^d\)
and \(p=d+1\) give
\[
 |A_R(\{\|DA_R\|_{\rm op}>K_*\})|
 \le\int_{\|DA_R\|>K_*}|\det DA_R|
 \le K_*^{-1}N_R\le |B_J|/8.
\]
The nondifferentiability source set has null image by \(N\).
The image of \(\{\det DA_R=0\}\) is null by the area formula itself.
Every target outside these images therefore has a preimage with
\(0<\det DA_R\le K_*^d\).

The Gaussian input density on the source ball is at least \(m_*\).
Applying the area formula to the good source submeasure produces
an absolutely continuous conditional pushforward whose density
is at least \(m_*/K_*^d\) outside the bad target image.
Multiplicity causes no loss; one good preimage suffices, and further
preimages only add nonnegative density. Injectivity or strict
convexity is not needed.

After averaging, each unconditional absolutely continuous density
satisfies
\[
 p_i(y)\ge\frac{m_*}{K_*^d}(p_{\rm good}-b_i(y)),
 \qquad\int_{B_J} b_i\le |B_J|/8.
\]
Using \(\max(b_0,b_1)\le b_0+b_1\) yields exactly
\[
          \int\min(p_0,p_1)
                 \ge\frac{m_*|B_J|}{4K_*^d}>0.
\]
This calculation permits unrelated Brownian decompositions and
different initial \(x,c\) inside the specified bounds.
The constants are uniform for the displayed data.

## 6. Proximal seeds and extension to global Lipschitz potentials

For the nonnegative lower-semicontinuous profile \(\psi_t\), a finite
seed competitor makes the quadratic minimization nonempty. Its
sublevel sets are compact because of the quadratic penalty, so
minimizers exist. The dual supremum in BCO19 is finite convex.
Its full subdifferential is the convex hull of the compact set of
active minimizers. Measurability follows from the stated measurable
normal-integrand setting; it is not inferred merely from an arbitrary
Borel supremum over an uncontrolled set.

The \(L^1(B_R)\) seed supplies a point of height at most \(K_0\) in
\(B_1\), and for every \(e\) one of height at most \(K_\delta\) in
\(B_\delta(2Ve)\). The radius condition ensures all those balls
lie in the single controlled receiver ball. The same exceptional
time set works for every direction.

Writing \(c_e=c\cdot e\), a minimizer with \(v\cdot e\le V\)
has cost at least \(b(c_e-V)^2\).
The directional competitor has cost at most
\[
 K_\delta+b(c_e-A)^2+b(Q+\delta)^2.
\]
The difference of these two bounds is
\[
 b[2D c_e+V^2-A^2-(Q+\delta)^2]-K_\delta.
\]
BCO20 makes it strictly positive, uniformly for \(|q|\le Q\),
since \(c_e\ge Z_*-Q\). Every active minimizer, and then every
subgradient, therefore satisfies the outward condition.

The central competitor also gives
\[
 |v|\le |c|+\sqrt{K_0/b+(|c|+1)^2}
             \le2|c|+1+\sqrt{K_0/b}.
\]
This holds for active minimizers and their convex hull, proving
the local gradient bound used to choose \(G\).

The infimal convolution in BCO22 is finite convex and globally
\(G\)-Lipschitz. For a lower bound, the competitor \(w_0\) supplies
an affine minorant of \(F_t\) with slope of norm at most one;
adding \(G|z-y|\), with \(G>1\), keeps its infimum finite.
For \(z\) in the controlled ball choose any subgradient \(p_z\)
with \(|p_z|\le G\). Its supporting inequality gives
\[
 F_t(y)+G|z-y|
   \ge F_t(z)+p_z\cdot(y-z)+G|z-y|
   \ge F_t(z).
\]
Together with the choice \(y=z\), this proves exact equality
with \(F_t\) on that ball. Agreement in an open neighborhood
also gives equality of the full subdifferentials.

On the residual-good event and the Gaussian source ball,
all actual centers remain strictly inside this agreement region.
For each \(t>0\), the affine map from \(Z\) to its center has
positive scale \(h_t\); its Gaussian marginal gives zero mass
to the common nondifferentiability set. Thus arbitrary original
and extended selections yield the same ordinary-time integral
for almost every residual path and Gaussian source point in the
part used for the lower bound. The good pushforward submeasure
is consequently dominated by the original proximal endpoint law.
This pays the final transfer without requiring pointwise equality
of distinct selections on a nonsmooth locus.

## Conclusion and remaining gate

The frozen BCO proof is sound in its stated deterministic time/center
class. The dimension-independent heat-potential exponent, reversed-clock
moment argument, random-measure identification, \(p>d\) regularity,
outward coverage, and density lower bound fit together without an
unpaid step. The proximal extension uses only the stated uniform seed
and geometry; it keeps the lower bound on the original law.

No native physical-position feedback estimate is supplied.
For \(g(t,X,C)\), conditioning on \(Z\) makes the relevant Hessian
trace depend on the same residual path used in the Kac conditioning.
The deterministic heat-potential step then no longer follows.
The native source/receiving ledger and this feedback dependence
remain exact separate obligations. The unrestricted target remains
unresolved.

