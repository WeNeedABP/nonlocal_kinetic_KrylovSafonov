# A bounded-slope posterior transported by its prior

**BPT29 v1.** 18 November 2026. This is an all-mark inequality for
the exact original colored laws at positive stable observation floors.
Its prior-speed bound still permits separation on a logarithmic
history.

Use TBC29's original two-oblique observer, physical/auxiliary
commutator, row bounds, and frozen-submeasure qualifications. With
$x=p_0$, $y=p_1$, put $b=e^a y$, $r=b/x$, $P=x+b$, $u=b/P$. Set
$M=2(d+\sigma)$ and fix $0<\beta<\min(1,\sigma/(2M))$. Define
$$
 V_{\beta,a}(x,y)=x[1-(1+r)^{-\beta}],\qquad
 \mathcal V_{\beta,a}=\int V_{\beta,a}.
$$
At either zero axis use the continuous zero value. For positive
arguments, writing $V=x\phi(r)$ with concave increasing
$\phi(r)=1-(1+r)^{-\beta}$ gives a homogeneous concave functional.
Its original-density slopes satisfy
$0\le\partial_x V\le1$, $0\le\partial_y V\le\beta e^a$. Its prior
derivative is
$$
 \partial_a V=\beta x u(1-u)^\beta.                         \tag{1}
$$
For the two *tilted* density arguments $x,b$, the difference of
entropy gradients, second minus first, is
$$
 G(u)=\partial_b V-\partial_x V=(1+\beta)(1-u)^\beta-1.
\tag{2}
$$

For each physical mark block and either sign of its shift, SKR28
gives the two-sided odds ratio bound
$D_\eta=C(1+\eta)^{2M}$, $\eta=h^{-1/\sigma}|w|$. Consequently
$(1-u(z\pm D_0w))/(1-u(z))\le D_\eta$. In the unit inner range,
the first and second direction derivatives of the log odds are
at most $Ch^{-1/\sigma}$ and $Ch^{-2/\sigma}$. The function
$s\mapsto(1+e^s)^{-\beta}$ has its first two derivatives bounded
in absolute value by $C_\beta(1+e^s)^{-\beta}$. Differentiation
along the marked direction and the small-shift relative bound yield
$$
 |\Delta_w^2 G|\le C_\beta\eta^2(1-u)^\beta \quad(\eta\le1).
$$
The outer estimate is
$|\Delta_w^2 G|\le C_\beta(1+\eta)^{2M\beta}(1-u)^\beta$.
The strict choice $2M\beta<\sigma$ integrates the whole stable
tail, giving
$$
 \int |\Delta_w^2G(z)|\,\nu(dw)
     \le C_\beta h^{-1}(1-u(z))^\beta.                     \tag{3}
$$

The physical covariance numerator $W^w=Pu(1-u)(A_1^w-A_0^w)$
satisfies $|W^w|\le Cxu$, including every original measurable
row label. Its full contribution for this entropy is
$\frac12\iint W^w\Delta_w^2 G\,\nu(dw)dz$, by evenness at the
sender and translation over the whole phase. Symmetric annular
truncation converges by (3); the bound is $C_\beta h^{-1}
\int\partial_a V$ by (1). The nonnegative homogeneous Bregman
production of the common flux and the two constant obliques dominate
the auxiliary derivative, as in BRC28. Summing the blockwise
inequality gives
$$
 (\partial_t-\partial_h)\mathcal V_{\beta,a}
       \ge -{C_\beta k\over h}\,\partial_a\mathcal V_{\beta,a}.
\tag{4}
$$
This inequality uses the original full colored row. Correlated
fixed subpopulations still qualify for its spatial calculation.
An actual physical sink requires its own gradient debit, bounded
at a fixed $a$ by the original-density slopes above. In (4) proper,
take conservative laws. For a time-dependent nondecreasing prior
along a decreasing-width path,
$da/dt=C_\beta k/h$, $dh/dt=-1$, formula (4) gives
$$
 \mathcal V_{\beta,a_0+C_\beta k\log(H/h_0)}(t_1,h_0)
        \ge \mathcal V_{\beta,a_0}(t_0,H),
 \qquad t_1-t_0=H-h_0.                                     \tag{5}
$$
For a weak formulation, use the smooth change of variables
$(t,h,a)\mapsto(t,t+h,a+C_\beta k\log h)$. Positivity on
nonnegative weak tests and positive-floor $L^1$ continuity of the
observed laws give the endpoint version for conservative continuous
marginals; the entropy is Lipschitz on compact prior intervals.
This avoids assuming a trace of a signed residual on a chosen curve.

The transport relation preserves bounded slopes at every finite
floor and replaces a localized cutoff error by an explicit prior
shift. However the shift can be $C_\beta k\log(H/h_0)$, and the
endpoint slope contains its exponential. For actual separated-law
receivers with $\int\min(x,y)\le C^k e^{-c k z}$ and
$h_0=e^{-\sigma z}$, the resulting upper bound for the left of
(5) need not go to zero with the currently available constants.
Neither bounded slopes nor true majority separation alone pays this
comparison. A smaller *native* accumulated prior speed, or a joint
positive production/receiver estimate, would be needed here.

Sources: TBC29 v2, blob 5c0f2fe296957d756381e9d19f37266c2c11f01a;
BRC28 v1 ea7e5c9007b96aa5216c747a94e20e286222abe1;
SKR28 v2 d6d1362764f835a282ded962c6af64925e17fe31;
FRA 2f510031b18ab0f23d485fe1b806a6c45185c454.
