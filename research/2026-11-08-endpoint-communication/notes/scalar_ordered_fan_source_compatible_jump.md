# A scalar endpoint jump with a bounded one-sided original source

Date: 2026-11-08. Author: `/root/scalar_endpoint`.
Abbreviation: SCJ. Window: 2026-11-08 endpoint communication.

**Claim status:** proved auxiliary method obstruction; independent audit pending.
**Scope:** one spatial and one velocity dimension, $1<\sigma<2$, one original nonnegative profile and its actual ordered proximal fan.
**Not claimed:** a counterexample to the target, a native two-color construction, or failure of unconditional overlap.

## 1. Result and the exact missing premise

There are smooth profiles $h_n(t,x,v)\ge1$, uniformly coercive on every fixed finite time interval, for the *same full constant even stable row*
$$
 Lf(v)=\operatorname{PV}\int_{\mathbb R}(f(v+w)-f(v))|w|^{-1-\sigma}\,dw,
$$
such that all of the following hold uniformly in $n$:

1. The original pointwise one-sided source satisfies $(\partial_t+v\partial_x+L)h_n\le0$ everywhere.
2. A genuine global minimum of $h_n(0,\cdot,\cdot)$ has bounded location and height and a bounded full receiving-energy integral.
3. The full absolute second-difference curvature integral is bounded at *every* physical fiber and velocity, including all tails.
4. The actual proximal minimizer is unique and smooth. It is strictly increasing in its center, with center derivative between $1/2$ and $1$. The native center Bregman budget therefore holds even by a pointwise bound.
5. Actual common-Brownian proximal flights, started at those global minima, have bounded height and action moments on bounded offset intervals.

Nevertheless, every retained ordered endpoint fan has a positive Stieltjes atom in its offset variable on a Brownian event of positive probability, for a positive interval of terminal times. In particular the conditional-on-Brownian endpoint maps need not be absolutely continuous. Their parameter derivatives can concentrate despite the uniform center derivative bounds.

The construction uses the *upper* source inequality only. Its source has an unbounded negative part. The exact native identity
$$
 h_{n,0}+h_{n,1}=\alpha_n^{-1}+2K\Phi_{\mathrm{native}}
$$
together with upper source bounds for both colors can also impose a lower bound on the source of either color, on fixed compact sets. SCJ does not satisfy that additional paired premise. Thus this is an obstruction to deriving SOF endpoint absolute continuity from the one-profile hypotheses listed above; it does not decide whether the exact paired native family has the desired property.

A positive source debit is not required for a jump. In this example the steep transition is a negative transport debit. Both signs of the native source, or an equivalent use of the original two-color identity, remain relevant.

## 2. A smooth subquadratic velocity potential

Fix $1<\beta<\sigma<2$, and set the proximal coefficient $b=1/2$. Choose an even smooth convex function $\phi$ such that
$$
 \phi(v)=v^2/2\quad (|v|\le4),\qquad
 0<\phi''(v)\le1,
$$
and $\phi(v)\asymp |v|^\beta$ as $|v|\to\infty$. Such a function is obtained by choosing a positive even smooth second derivative equal to $1$ on $[-4,4]$, comparable to $(1+|v|)^{\beta-2}$ outside a slightly larger interval, and integrating twice with $\phi(0)=\phi'(0)=0$.

There is a finite constant $C_\phi$ such that
$$
 0\le\delta_w^2\phi(v)
 \le C_\phi\min\{|w|^2,|w|^\beta\}
 \quad(v,w\in\mathbb R).                                      \tag{SCJ1}
$$
For $|w|\le1$, use $\phi''\le1$. For $|w|\ge1$, integrating the bound $\phi''(u)\le C(1+|u|)^{\beta-2}$ over an interval of length $O(|w|)$, maximized when the interval meets the origin, gives an increment bound $C|w|^{\beta-1}$ for $\phi'$, and then SCJ1.

Consequently
$$
 0\le L\phi(v)=\frac12\int\delta_w^2\phi(v)|w|^{-1-\sigma}\,dw
 \le C_{\phi,\sigma}<\infty                                  \tag{SCJ2}
$$
uniformly in $v$. No tail is discarded. The linear function $v$ has $Lv=0$: the small-jump principal value cancels, and the large-jump integral is absolutely convergent because $\sigma>1$.

## 3. Profiles, their original source, and their global minima

The constants below are chosen in this order: first $\beta,\sigma,\phi,K,\gamma$, then a small fixed $\delta>0$. Let
$$
 a_n(x)=\tanh(nx),\qquad
 \chi_\delta(x)=(1+(x+\delta)^2)^{\beta/2},
$$
$$
 H_n(x,v)=K+\chi_\delta(x)+\phi(v)-a_n(x)v,\qquad
 h_n(t,x,v)=1+e^{-\gamma t}H_n(x,v).                            \tag{SCJ3}
$$
The constants in the estimates for $\chi_\delta$ are independent of its translation. Since $\beta>1$, choosing $K$ sufficiently large gives
$$
 H_n\ge c[1+\chi_\delta+\phi]\ge1.
$$
Thus the profiles are nonnegative and uniformly coercive in $(x,v)$ on any fixed time interval.

Young's inequality and the growth of $\phi$ give
$$
 |v\chi_\delta'(x)|+C_{\phi,\sigma}\le C H_n(x,v)
$$
with $C$ independent of $n,\delta$. Fix $\gamma\ge C$. Direct calculation in the same original row yields
$$
 (\partial_t+v\partial_x+L)h_n
 =e^{-\gamma t}
 \left[-\gamma H_n+v\chi_\delta'
       -n\operatorname{sech}^2(nx)v^2+L\phi(v)\right]
 \le -e^{-\gamma t}n\operatorname{sech}^2(nx)v^2\le0.           \tag{SCJ4}
$$
This is pointwise at off-contact velocities as well as at contacts. The large derivative of $a_n$ has the favorable sign for the upper source inequality.

For a fixed $x$, the minimum of $\phi(v)-a_n(x)v$ is attained at $v=a_n(x)$, because $|a_n|\le1$ lies in the quadratic part of $\phi$. Its value is $-a_n(x)^2/2$. Let $x_n$ be any global minimizer of
$$
 F_n(x)=\chi_\delta(x)-\tfrac12\tanh^2(nx)
$$
and set $v_n=a_n(x_n)$. Then
$$
 x_n\longrightarrow-\delta,\qquad v_n\longrightarrow-1.       \tag{SCJ5}
$$
Indeed $F_n(-\delta)\to1/2$. Coercivity makes all minimizing sequences compact. A limit $x_\infty\ne0$ has limiting value at least $\chi_\delta(x_\infty)-1/2$, equal to $1/2$ only at $-\delta$. A limit $x_\infty=0$ has liminf at least $\chi_\delta(0)-1/2>1/2$. This proves SCJ5.

The height at the genuine global minimum is bounded. The *full* initial receiving seed is bounded too:
$$
 \int_{\mathbb R}
 [h_n(0,x_n,u)-h_n(0,x_n,v_n)]
 |u-v_n|^{-1-\sigma}\,du\le C.                               \tag{SCJ6}
$$
To check this, put $a=v_n\in[-1,1]$. The bracket is
$\phi(u)-au+a^2/2$, which is $O(|u-a|^2)$ near $a$ and
$O(1+|u-a|^\beta+|u-a|)$ at infinity. The bound is uniform in $a$.
Thus the seed in SOF is present at actual global minima, not merely at a convenient arbitrary starting point.

## 4. Actual proximal dynamics

Let $g_n(t,x,c)$ be the unique minimizer of
$$
 v\mapsto h_n(t,x,v)+\tfrac12(v-c)^2 .
$$
It is characterized by
$$
 e^{-\gamma t}[\phi'(g_n)-a_n(x)]+g_n-c=0.                    \tag{SCJ7}
$$
Its derivatives satisfy
$$
 \frac12\le\partial_c g_n
 =\frac1{1+e^{-\gamma t}\phi''(g_n)}\le1,\qquad
 \partial_x g_n
 =\frac{e^{-\gamma t}a_n'(x)}
        {1+e^{-\gamma t}\phi''(g_n)}\ge0.                     \tag{SCJ8}
$$
The minimizer lies between $a_n(x)$ and $c$; therefore
$$
 |g_n(t,x,c)|\le\max\{1,|c|\}.                               \tag{SCJ9}
$$

Use one standard Brownian motion $B$, revealed in the usual time order, and let
$$
 C_t^z=z+\sqrt2B_t,\qquad
 (X_n^z)'(t)=g_n(t,X_n^z(t),C_t^z),\qquad X_n^z(0)=x_n.        \tag{SCJ10}
$$
For each finite $n$, this is a globally defined unique adapted ODE solution, and the actual proximal Euler scheme converges to it at fixed $n$. Thus no arbitrary convexified velocity law is used.

At finite $n$, $q_n=\partial_zX_n^z$ solves
$$
 q_n'= (\partial_xg_n)q_n+\partial_cg_n,\qquad q_n(0)=0,
$$
and hence
$$
 q_n(t,z)\ge t/2.                                           \tag{SCJ11}
$$
This stronger-than-strict order and inverse-Lipschitz bound does not rule out forward jumps in the limiting map.

If $|c|\le3$, SCJ9 places the selected velocity in the quadratic part of $\phi$, and the actual equation becomes exactly
$$
 (X_n^z)'=\kappa(t)\tanh(nX_n^z)+\mu(t)(z+r(t)),              \tag{SCJ12}
$$
where
$$
 r(t)=\sqrt2B_t,\qquad
 \kappa(t)=\frac{e^{-\gamma t}}{1+e^{-\gamma t}},\qquad
 \mu(t)=\frac1{1+e^{-\gamma t}},\qquad \kappa+\mu=1.
$$

## 5. A robust Brownian tube that forces a parameter jump

Fix a finite horizon $T=1$, put $\tau=T/2$, and write
$\kappa_* =\min_{[0,T]}\kappa>0$. Choose
$$
 0<\delta<\min\{1/100,\kappa_*\tau/20\}.
$$
Define a deterministic left-branch path
$$
 \ell(t)=-\delta(1-t/\tau)^2,
$$
which starts at $-\delta$, touches zero at the interior time $\tau$, and is negative at every other time. Set
$$
 c_0(t)=\frac{\ell'(t)+\kappa(t)}{\mu(t)},\qquad
 z_0=c_0(0),\qquad r_0(t)=c_0(t)-z_0.                         \tag{SCJ13}
$$
Then $r_0(0)=0$, and
$$
 -\kappa+\mu(z_0+r_0)=\ell'.
$$
The functions are continuous, and the choices above keep $|c_0|<2$.

Let $a=\tau/2$, $b_*=3\tau/2<T$. Choose a fixed $\varepsilon>0$ so small that
$$
 \varepsilon<\min\{\delta/(16T),\kappa_*/20,1/100\}.
$$
The Brownian tube
$$
 E=\{\sup_{0\le t\le T}|\sqrt2B_t-r_0(t)|<\varepsilon\}    \tag{SCJ14}
$$
has positive probability. This is the usual full support of Brownian motion in continuous paths starting at zero; it can also be obtained by a finite polygonal approximation, positive Gaussian increment densities, and positive bridge small-ball probabilities.

Fix one continuous $r$ in this tube and put
$$
 M(t)=\int_0^t\mu(s)\,ds,\quad
 K_0(t)=\int_0^t\kappa(s)\,ds,\quad
 R(t)=\int_0^t\mu(s)r(s)\,ds,
$$
$$
 L_z(t)=-\delta-K_0(t)+zM(t)+R(t).
$$
This is the hypothetical trajectory that always uses the left limiting branch $-\kappa+\mu(z+r)$. Define the threshold
$$
 z_*(r)=\inf_{0<t\le T}
 \frac{\delta+K_0(t)-R(t)}{M(t)}.                            \tag{SCJ15}
$$
For the nominal forcing $r_0$, the ratio equals
$$
 z_0+\frac{\delta(1-t/\tau)^2}{M(t)}.
$$
It tends to $+\infty$ as $t\downarrow0$, has minimum $z_0$ at $\tau$, and exceeds $z_0+\delta/(4T)$ outside $[a,b_*]$. Changing $r_0$ to $r$ changes the ratio by at most $\varepsilon$. Therefore every minimizing time $\theta$ in SCJ15 lies in $[a,b_*]$, and
$$
 |z_*(r)-z_0|\le\varepsilon.                                \tag{SCJ16}
$$
No uniqueness of the minimizing time is needed.

For offsets $z\in[z_0-2\varepsilon,z_0+2\varepsilon]$, all centers lie in $[-3,3]$, and the right-branch velocity is uniformly positive:
$$
 \kappa(t)+\mu(t)(z+r(t))
 =\ell'(t)+2\kappa(t)+\mu(t)[z-z_0+r(t)-r_0(t)]
 \ge\kappa_* .                                            \tag{SCJ17}
$$

### 5.1 Offsets below the threshold

If $z<z_*(r)$, then $L_z(t)<0$ for every $t\in[0,T]$, with a strictly negative maximum. On this compact path, $\tanh(nx)\to-1$ uniformly. The integral equation, a simple bootstrap away from $x=0$, and $x_n\to-\delta$ give
$$
 X_n^z\longrightarrow L_z\quad\hbox{uniformly on }[0,T].     \tag{SCJ18}
$$

### 5.2 Offsets above the threshold

Fix $z>z_*(r)$ in the stated offset interval, and choose any minimizing time $\theta\in[a,b_*]$. Since $\tanh\ge-1$, the exact integral equation gives
$$
 X_n^z(t)\ge L_z(t)+(x_n+\delta).
$$
At $\theta$, $L_z(\theta)=M(\theta)(z-z_*)>0$, so $X_n^z(\theta)>0$, bounded away from zero, for all sufficiently large $n$. By SCJ17, once $n$ is large the actual velocity on this positive region is positive too. Consequently the path stays uniformly positive after $\theta$, and $\tanh(nX_n^z)\to1$ uniformly on $[\theta,T]$. The exact integral equation then implies, for $t\ge b_*$,
$$
 \liminf_{n\to\infty}X_n^z(t)
 \ge L_z(t)+2\int_{b_*}^t\kappa(s)\,ds.                     \tag{SCJ19}
$$
The extra integral accumulated before $\theta$ is nonnegative; it has not been assumed zero.

Take any retained monotone endpoint family $A_t(z;r)$ obtained from the actual finite fields, with the usual countable rational-offset construction. The preceding deterministic estimates hold simultaneously at all rational offsets. Taking rational one-sided limits at $z_*(r)$, SCJ18–SCJ19 yield
$$
 A_t(z_*+;r)-A_t(z_*-;r)
 \ge 2\int_{b_*}^t\kappa(s)\,ds>0
 \qquad(b_*<t\le T).                                      \tag{SCJ20}
$$
This is a Stieltjes atom, irrespective of the value assigned at the single parameter $z_*$. It occurs on the positive-probability event $E$ for a positive interval of times.

The threshold $z_*(r)$ is used only to *describe* the conditional endpoint map. It is not chosen by an adapted selector or sampled as an anticipatory initial offset. Every actual path in SCJ10 is adapted, and an initial offset $Z$, if used for its occupation law, remains independent of the Brownian path.

## 6. Full-tail and path budgets are retained

The velocity-linear term and the position-only term have zero second differences in $v$. Thus
$$
 \int_{\mathbb R}|\delta_w^2h_n(t,x,v)||w|^{-1-\sigma}\,dw
 =e^{-\gamma t}\int\delta_w^2\phi(v)|w|^{-1-\sigma}\,dw
 \le C.                                                     \tag{SCJ21}
$$
This holds for all $t,x,v,n$, not just on selected paths.

For bounded initial offsets, SCJ9 gives
$$
 \sup_{t\le T}|X_n^z(t)|
 \le |x_n|+T[1+|z|+\sqrt2\sup_{t\le T}|B_t|].
$$
Testing the proximal envelope with $v=a_n(x)$ shows that its value along these actual paths is at most
$C_T(1+|z|+\sup|B|)^2$. The same bound controls the time-integrated proximal action. Hence all finite moments are uniform in $n$. The original profile is finite at every bounded receiving velocity. Its symmetrized contact curvature budget is SCJ21, with the full tail retained; no absolute first-difference integral at a nonstationary contact is asserted. At a fixed physical fiber the profile is an affine perturbation of $\phi$, and all selected velocities satisfy SCJ9.

For the NBG convex center function
$$
 \Psi(t,x,c)=\frac{bc^2-D_n(t,x,c)}{2b},
$$
where $D_n=\inf_v[h_n+b(v-c)^2]$, one has $\Psi_c=g_n$ and
$1/2\le\Psi_{cc}\le1$. Its Bregman remainder therefore obeys
$$
 0\le\Psi(c+\xi)-\Psi(c)-\Psi_c(c)\xi\le\xi^2/2.
$$
For each fresh Gaussian mesh increment $\xi\sim N(0,2h)$,
the conditional expectation is at most $h$, and the summed expectation is at most $T$. Thus even a uniform *pointwise* center Hessian bound fails to prevent SCJ20.

The parameter derivative measures $q_n(t,z)\,dz$ converge, along a retained subsequence, to the Stieltjes measure $d_zA_t$. SCJ20 implies concentration of at least the displayed positive mass at $z_*(r)$. In particular these densities are not uniformly integrable near that parameter. SCJ11 shows that a quantitative inverse-compression estimate does not fix this problem.

## 7. Why this is not a native target counterexample

At the fixed off-contact point $x=0,v=1$, SCJ4 is an exact identity with
$$
 (\partial_t+v\partial_x+L)h_n(t,0,1)
 =-e^{-\gamma t}n+O(1),
$$
uniformly for $t$ in a fixed finite interval. The original source is bounded above, but not below.

For a native pair $h_{n,0},h_{n,1}$, the sum identity and *the same original row* give
$$
 (T+L)h_{n,0}=2K(T+L)\Phi_{\mathrm{native}}-(T+L)h_{n,1}.
$$
On a compact set where the barrier source and both upper source bounds are bounded, the right-hand side supplies a lower source bound. SCJ violates this paired consequence. It also has no second finite-height color anchor and no finite-locus exclusion statement for such a pair. Nor is SCJ asserted to realize the exact normalized bounded-profile plus prescribed logarithmic-barrier form of a native color. The obstruction concerns precisely the one-profile analytic premises enumerated in Section 1.

Accordingly, SCJ neither refutes the target nor proves that the same endpoint-map statement is false under every exact native hypothesis. It proves that one-sided source, actual-law fidelity, global-minimum initialization, coercivity, and full receiving/center budgets do not by themselves imply that statement. A repair must use a premise that distinguishes the native pair from SCJ, or bypass conditional endpoint absolute continuity.

## 8. Relation to the saved frontier and next action

The SOF outward-bracket argument survives. The unproved step in SOF §4 was absolute continuity of the *same retained endpoint map*, used together with brackets to get target coverage and a null-image implication. SCJ shows why order, strictly positive center response, and the one-profile upper-source ledger do not close that step: a jump skips a positive spatial interval.

The next concrete test is to convert the paired lower source bound into a bound on the total singular Stieltjes mass of the actual fan. The weaker overlap criterion in the companion note `scalar_endpoint_singular_defect_overlap.md` needs this mass to be small compared with the common target interval; it does not need it to vanish.

### Exact supporting sources used

- SOP, `research/2026-11-05-native-overlap/notes/native_overlap_scalar_ordered_proximal_fan.md`, Git blob `0712ee799c77f8e15491e2fda3b19538446cceab`; matching audit blob `69539d33ce68aa5573be4d157432ac0f7b7d8782`.
- SOF, `research/2026-11-05-native-overlap/notes/native_overlap_scalar_source_paid_outward_fan.md`, blob `8722c1037b5281e83375a0a2b2e89c891a4c2300`; matching audit blob `3d40030dd07710b70cbc908dddfe8cc5355fed77`.
- NBG, `research/2026-11-05-native-overlap/notes/root_native_gaussian_bregman_budget.md`, blob `4e800bf771666424f65c879bafbe8883890a53a2`.
- NSE, `research/2026-11-04-window/core_native_brownian_center_envelope_law.md`, blob `15ac751466206b6d6582058b09d1e3eaa28de537`.
- PWS, `research/2026-11-05-native-overlap/notes/native_overlap_proximal_wall_source_obstruction.md`, blob `227e05d68e8452526d7ac1992d64e3ef6136c3ad`; matching audit blob `ae285140acf6cc5361de5e4fea04671834064d81`. PWS's infinite-wall calibration fails the upper off-contact source. SCJ has globally finite fibers and satisfies the upper source, while exposing the additional lower-source/paired-identity issue.

All old sources remain unchanged. This note contains a new elementary argument, not a rerun of a historical numerical archive.
