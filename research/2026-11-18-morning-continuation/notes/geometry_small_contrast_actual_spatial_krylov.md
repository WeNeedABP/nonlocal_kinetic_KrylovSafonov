# An actual spatial Krylov estimate for arbitrary measurable rows at small contrast

18 November 2026. SPK29 v1. Restricted theorem. Independent audit
requested, especially for the phase rectangle majorant, frequency
smoothing, stopped Duhamel identity, and contrast-dependent overlap.

## Result

Fix \(d\ge1,\ 0<\sigma<2\). There exists
\(\epsilon_*=\epsilon_*(d,\sigma)>0\) such that the following applies
to **every existing** conservative kinetic law with \(X'=V\), zero
continuous martingale and symmetric-truncation drift, and predictable
increment-even kernel \(q_s(w)|w|^{-d-\sigma}dw\,ds\), where
\(\lambda\le q_s(w)\le\Lambda\) and
\(\epsilon=(\Lambda-\lambda)/\Lambda\le\epsilon_*\).
The row may depend on the complete original past, position, velocity
and mark. For \(0<a<H<\infty\) and every Borel set
\(E\subset[a,H]\times{\mathbb R}^{d}\),
\[
 {\mathbb E}\int_a^H 1_E(t,X_t)\,dt
   \le C\,\min\{1,|E|^{\,\sigma/(2\sigma+d-1)}\}.                 \tag{1}
\]
The constant may depend on \(a,H,d,\sigma,\Lambda\) and is independent
of the initial phase. When \(d=1\), the entire spatial occupation
density belongs to \(L^2(dt\,dx)\) there, uniformly. For \(d>1\),
(1) yields a weak \(L^{(2\sigma+d-1)/(\sigma+d-1)}\) density on
the strip, and local strong bounds at every smaller exponent greater
than one. The result is conditional upon existence of the specified
law and requires no measurability-based uniqueness theorem.

For two original laws with compact initial phases and a common
positive-age strip, reducing the contrast threshold further in terms
of the fixed geometry gives positive overlap of their **actual,
unblurred** spatial occupations. Both can be restricted to paths in
a fixed velocity compact, so a compact-positive endpoint velocity
ground can be retained. Section 4 states the precise comparison.

The previously verified small-contrast spatial column estimate SDS,
574ce9067a7d6892efd72e3b8fcb3f2365dd518d, imposed a fixed coefficient
mark envelope and phase library. No such restriction is present in (1).
The saved good-parameter openness already gives perturbative target
regularity near equal bounds; the object proved here is instead an
original-law projected occupation theorem for arbitrary predictable rows.

## 1. A one-sided full phase rectangle bound

Scale \(x,v\) together by \(\Lambda^{-1/\sigma}\) to normalize the upper
row bound to one. This changes the output Lebesgue constant in (1) by
only a structural factor. Write \(1-\epsilon\le q\le1\).
The only external input is Hou--Zhang, *Heat kernel estimates for
nonlocal kinetic operators*, Theorem 1.1(i),(ii), equations (1.13)--(1.14),
<https://arxiv.org/html/2410.18614v2>. We use its **constant unit row**
case. The lower density bound and fixed first and second derivative
upper bounds at time one compare to the same positive profile.
Consequently the unit-row kinetic stable density \(p_h\) satisfies
\[
 |\nabla p_1|+|\nabla^2 p_1|\le C p_1,\qquad
 p_h(x,v)=h^{-Q}p_1(x/h^{1+1/\sigma},v/h^{1/\sigma}),\quad
                         Q=d(1+2/\sigma).                           \tag{2}
\]
It is positive on compacts and bounded. These are consistent with
SKR28 v2 (research/2026-11-17-evening-continuation/notes/product_stable_kernel_relative_derivatives_and_cell_current.md).
We do not use an estimate for the unknown state-dependent heat kernel.

For a fixed terminal time \(T\) and center \((y,z)\), consider
\(P_s(x,v)=p_h(y-x-hv,z-v)\), \(h=T-s>0\).
It obeys the backward constant-row identity
\((\partial_s+v\cdot\nabla_x+L_1)P_s=0\), either by the reference
semigroup or by the Fourier multiplier
\(\exp\{-b_{d,\sigma}\int_0^h|\eta+r\xi|^\sigma dr\}\).
A velocity increment \(w\) moves the normalized argument of \(p_1\)
by \((-w,-w)/h^{1/\sigma}\).
The gradient bound in (2) gives \(p_1(\zeta+\theta)\le e^{C|\theta|}
p_1(\zeta)\). Hence the Hessian bound, paired Taylor formula and
positivity imply
\[
       (\delta_w^2P_s)_-\le C P_s
                    \min\{|w|^2 h^{-2/\sigma},1\}.                  \tag{3}
\]
For large marks this follows solely from \(\delta_w^2P_s\ge-2P_s\).
This one-sided inequality is essential: a jump arriving from a remote
sender can have a much larger positive increment.

Since \(q-1\le0\), the whole favorable positive curvature can be
retained or dropped, giving
\((L_q-L_1)P_s\le C\epsilon h^{-1}P_s\).
Testing on compact \(s\)-strips before \(T\) is legitimate: all spatial
test derivatives there are bounded and the kinetic transport cancels
in the backward identity. Standard localization and the bounded
generator remainder give
\[
 {\mathbb E}P_s(X_s,V_s)
          \le (T/(T-s))^\zeta {\mathbb E}P_0(X_0,V_0),\qquad
                  \zeta=C_*\epsilon,                               \tag{4}
\]
where \(C_*=C_*(d,\sigma)\). This uses only the actual compensator.
Taking \(T=s+h\), for \(s\in[a/2,H]\), \(0<h\le1\), the initial
factor is uniformly bounded, including for unbounded initial phases.
If the sender is in
\[
 B(x_*,h^{1+1/\sigma})\times B(v_*,h^{1/\sigma}),
\]
choose \(z=v_*,\, y=x_*+h v_*\). Both normalized arguments lie in
a fixed compact, so \(P_s\ge c h^{-Q}\) there. Thus for the actual
full phase marginal \(\mu_s\),
\[
   \mu_s\!\left(B(x_*,h^{1+1/\sigma})
                       \times B(v_*,h^{1/\sigma})\right)
                \le C h^{Q-\zeta}                                \tag{5}
\]
uniformly in the entire pair of centers. The law need only run through
time \(s\); the constant continuation to \(s+h\) is a test function.
Inequality (5) itself holds at arbitrary contrast, with its stated
exponent. It will be used when \(\sigma\zeta<1\).

## 2. Recovering an arbitrary original coefficient measure in Fourier space

Start in a Galilean frame with \(V_0=0\); one may condition on an
initial history before making this deterministic translation.
Stop when \(|V|\ge R\) for \(R\ge1\), keeping the true state at the
first exit \(\tau_R\). Write
\(\mu_s^R={\mathbb E}[1_{\{s<\tau_R\}}\delta_{(X_s,V_s)}]\).
It is bounded by \(\mu_s\) and supported in \(|v|\le R\).
For each \(w\) the signed actual coefficient measure is
\[
 A_{s,w}={\mathbb E}[1_{\{s<\tau_R\}}(q_s(w)-1)
                                      \delta_{(X_s,V_s)}].
\]
It has total variation at most \(\epsilon\mu_s^R\). At integration
times the predictable prestate and current state agree \(ds\)-a.e.
Equivalently define \(A_{s,w}\) by disintegration of the joint product
measure on \((s,w,x,v)\); all inequalities hold \(ds\,d\nu\)-a.e.

Let \(N\ge1\) be dyadic, \(|\xi|\asymp N\), \(b\le h\le2b\).
Put
\[
 b_N=N^{-\sigma/(1+\sigma)},\quad \ell=N^{-1},\quad
    r_N=N^{-1/(1+\sigma)},\quad r=\min\{1,(Nb)^{-1}\}.
\]
The natural box (5) at \(h=b_N\) has radii \(\ell,r_N\) and mass
at most \(C\ell^d r_N^d b_N^{-\zeta}\). Take a fixed nonnegative
smooth compactly supported probability bump with Fourier modulus at
least \(1/2\) on a ball containing the expanded unit shell of interest.
Such a bump is obtained by contracting its physical support. Convolve
\(A_{s,w}\) with this bump in \(x\) at scale \(\ell\) and in \(v\)
at scale \(r\); call the resulting signed density \(F_{s,w}\).
This is a frequency calculation on the actual measure. In the whole
shell/age slab,
\[
   |\widehat A_{s,w}(\xi,h\xi)|
                 \le 4|\widehat F_{s,w}(\xi,h\xi)|,                 \tag{6}
\]
by exact convolution since \(\ell|\xi|\) and \(r h|\xi|\) remain
bounded by fixed constants. In particular this step loses no
coefficient regularity in returning to the original measure.

For \(r\le r_N\) the smoothing rectangle is contained, up to a fixed
cover, in one natural box; for \(r\ge r_N\) use at most
\(C(r/r_N)^d\) such boxes. With (5) this gives, uniformly on the strip,
\[
  \|F_{s,w}\|_\infty\le
       C\epsilon b_N^{-\zeta}\max(1,b/b_N)^d,\qquad
  \|F_{s,w}\|_2^2\le
       C\epsilon^2 b_N^{-\zeta}\max(1,b/b_N)^d.                    \tag{7}
\]
The second inequality uses the total variation bound
\(\|F_{s,w}\|_1\le\epsilon\). Its velocity support lies in \(B_{R+C}\).
There is no loss from tails of the smoothing bump. All quantities in
(6)--(7) may depend on \(N,b,w\), however \(F_{s,w}\) is the **same**
density as \(h\) varies in the chosen age slab.

For fixed \(s,\xi,w\), let \(\widetilde F(\xi,v)\) denote the Fourier
transform only in \(x\), and \(e=\xi/|\xi|\). Integrate \(\widetilde F\)
on each transverse slice of \(B_{R+C}\) and apply Cauchy--Schwarz on
that slice, of \((d-1)\)-volume at most \(C(1+R)^{d-1}\).
One-dimensional Plancherel in \(e\cdot v\) now gives
\[
 \int_b^{2b}|\widehat F(\xi,h\xi)|^2dh
       \le C N^{-1}(1+R)^{d-1}\int|\widetilde F(\xi,v)|^2dv .
\]
For \(d=1\) there is no transverse-volume loss. Integrate in the
spatial shell by \(x\)-Plancherel and use (6)--(7). We obtain
\[
 \int_{a/2}^Hds\int_b^{2b}dh\int_{|\xi|\asymp N}
     |\widehat A_{s,w}(\xi,h\xi)|^2d\xi
 \le C\epsilon^2(1+R)^{d-1}N^{-1}
                      b_N^{-\zeta}\max(1,b/b_N)^d .                 \tag{8}
\]
This applied at each physical mark \(w\), before any mark integration.

## 3. Exact killed balance, high-frequency gain, and removal of the stop

Let \(s_0=a/2\). Use the constant-row reference kinetic semigroup after
\(s_0\). The spatial projection of the signed Duhamel term driven by
the actual coefficient \(A_{s,w}\) has Fourier transform
\[
 \widehat D_R(t,\xi)=\int_{s_0}^t
 e^{-c|\xi|^\sigma (t-s)^{1+\sigma}}
    \int[\cos((t-s)\xi\cdot w)-1]\,
                    \widehat A_{s,w}(\xi,(t-s)\xi)\,\nu(dw)\,ds .
                                                                    \tag{9}
\]
Evenness at the actual sender is used for the cosine. Positive and
negative jumps, with their complete stable tails, are included.
At fixed frequencies and finite time this is an absolutely defined
coefficient integral already before estimating its norm. It is the
usual Fourier formula for the stable reference (PFG v1,
projected_first_variation_has_spatial_sobolev_gain.md), here with the
literal original coefficient input.

At \(h=t-s\in[b,2b]\) the symbol difference is bounded by
\(C\min(1,(Nb|w|)^2)\), with full \(\nu\)-integral \(C(Nb)^\sigma\).
Apply Minkowski in \(w\), Cauchy--Schwarz in the age slab of length
\(b\), and (8) after the unit-Jacobian transformation
\((t,h)\mapsto(s=t-h,h)\). On the shell the contribution has
\(L^2(dt\,dx)\) norm at most
\[
 C\epsilon(1+R)^{(d-1)/2} b_N^{-\zeta/2}\max(1,b/b_N)^{d/2}
       N^{\sigma-1/2} b^{\sigma+1/2}
                       e^{-c_1 N^\sigma b^{1+\sigma}} .
\]
The dyadic sum about \(b_N\) is finite: the power at short ages is
positive and the exponential dominates the polynomial at long ages.
It gives
\[
 \|\Pi_N D_R\|_{L^2(dt\,dx)}
   \le C\epsilon(1+R)^{(d-1)/2}
                N^{-(1-\sigma\zeta)/(2(1+\sigma))}.                 \tag{10}
\]
The low frequency ball is bounded by the total variation of \(A_{s,w}\)
and \(\int\min(1,C_H|w|^2)d\nu<\infty\). Choosing \(\epsilon_*\) so
\(\sigma\zeta\le1/2\) leaves a fixed positive gap, and yields in
particular \(\|D_R\|_{L^2(dt\,dx)}\le
C\epsilon(1+R)^{(d-1)/2}\). The signed term also has true spatial
Sobolev gain at every exponent strictly below that in (10).
The harmless shell-local correlations produced by the bounded
coefficient are already retained in (8).

For each output \(t\), stopping the backward reference test at
\(\tau_R\) gives the exact spatial measure identity
\[
 \operatorname{pr}_x\mu_t^R
 =\operatorname{pr}_x(P^0_{t-s_0})^*\mu_{s_0}^R+D_R(t)-J_R(t),      \tag{11}
\]
in the sense of distributions (and \(dt\)-a.e. as measures on the
output strip). Here
\[
 J_R(t)= {\mathbb E}\!\left[
  1_{\{s_0<\tau_R\le t\}}
       \operatorname{pr}_x(P^0_{t-\tau_R})^*\delta_{(X_{\tau_R},V_{\tau_R})}
                         \right]\ge0 .
\]
Indeed Dynkin's formula uses the original generator on the alive sender,
including all original marks leaving the box; subtract the reference
value at the actual exit to get the killed marginal. The formula covers
a possible continuous exit too. Evaluating first on bounded Fourier
characters or smooth compact spatial tests gives (9) and (11); the
reference operator is conservative, so the signed exit sink above is
a genuine finite nonnegative measure. No state is moved to the
boundary or refitted. The baseline term has spatial \(L^2(dt\,dx)\)
norm uniformly bounded on \(a\le t\le H\), since \(t-s_0\ge a/2\)
and its spatial kernel is a translate of an isotropic stable density.

By positivity of \(J_R\), (11) dominates the killed spatial occupation
by the baseline density plus \(|D_R|\). Therefore for all Borel \(E\)
on the strip,
\[
  {\mathbb E}\int_a^H 1_{\{t<\tau_R\}}1_E(t,X_t)\,dt
       \le C[1+\epsilon(1+R)^{(d-1)/2}]\,|E|^{1/2}.                 \tag{12}
\]
The true conditional maximal inequality SFB29 (5) gives
\({\mathbb P}(\tau_R\le H)\le C_H R^{-\sigma}\).
For \(0<|E|\le1\), choose \(R=|E|^{-1/(2\sigma+d-1)}\).
Adding \(H{\mathbb P}(\tau_R\le H)\) gives (1); null and large
sets follow by ordinary approximation and the horizon bound.
If \(d=1\), the \(L^2\) bound of the positive domination in (12)
is uniform in \(R\). Test by a nonnegative \(L^2\) function and use
monotone convergence of the alive occupations, then \(L^2\) duality.
This gives the stated strong one-dimensional bound.

For nonzero initial velocity first make the Galilean change
\(X_t\mapsto X_t-X_0-tV_0,\ V_t\mapsto V_t-V_0\).
The spatial spacetime volume of the shifted test set is unchanged.
These estimates are uniform on every fixed initial history; integrating
the conditional statement covers arbitrary initial distributions.

## 4. Positive ordinary-time spatial overlap at small contrast

Keep the normalized upper bound one, a fixed initial phase compact,
a fixed observation strip \(a<t<H\) and an output cube \(K\) with
positive volume. The maximal inequality gives a fixed phase compact
at time \(s_0=a/2\) carrying at least half of each original mass,
also under the alive restriction for every sufficiently large fixed
velocity stop \(R\). For initially bounded velocities enlarge the common
physical box accordingly. The baseline term of (11) consequently has
spatial density at least \(c_0>0\) on \([a,H]\times K\): reference
spatial stable translations from that compact, over the buffered ages,
have a uniformly positive minimum there. This lower bound is
independent of \(R\) above that fixed threshold, and of
\(\epsilon\le\epsilon_*\).

The total mass of \(J_R(t)dt\) on the strip is at most
\(H{\mathbb P}(\tau_R\le H)\le C R^{-\sigma}\).
By (10), the total variation of \(D_R\,dt\,dx\) restricted to
\([a,H]\times K\) is bounded by
\(C_{a,H,K}\epsilon(1+R)^{(d-1)/2}\). Hence, for each of two given
laws, its alive spatial spacetime measure has on this cylinder a
negative deviation from its own baseline of total mass at most
\[
       C R^{-\sigma}
             + C_{a,H,K}\epsilon(1+R)^{(d-1)/2}.
\]
Choose \(R\) first, then \(\epsilon\) small, so this is less than
\(c_0(H-a)|K|/4\) for each law. Each killed occupation has a density
by (12). The integral of the smaller of their two densities on the
cylinder is at least \(c_0(H-a)|K|/2\). If there is a positive velocity
ground, the new overlap is bounded below by this quantity times its
positive infimum on the chosen velocity compact. The spatial paths
are in a fixed compact as well, by \(X'=V\). Restoring initial compact
masses or a common deterministic start-time shift changes constants.

At unrestricted contrast (5) remains valid. The specific unresolved
analytical threshold of this proof is \(\sigma\zeta<1\) in (10).
No statement for every fixed positive contrast, or for untruncated
full **phase** occupation density, is obtained from (1). The original
all-kernel Hölder target remains open.
