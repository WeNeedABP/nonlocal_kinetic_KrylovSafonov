# A strict gain in the spatial ball exponent on compact velocity paths

18 November 2026. SFB29 v1. Written auxiliary theorem. A fresh review is requested.

## The statement

Put \(\sigma=2s\) and \(D=d+\sigma\). There is
\(\varepsilon=\varepsilon(d,\sigma,\lambda,\Lambda)\in(0,\sigma)\)
such that the following holds. Consider an existing conservative kinetic law
\(X_t=X_0+\int_0^t V_l\,dl\), with càdlàg velocity having zero continuous
martingale part, zero symmetric-truncation drift and jump compensator
\(q_t(w)|w|^{-d-\sigma}\,dw\,dt\). The predictable row is increment-even
and takes values in \([\lambda,\Lambda]\). It may depend on the complete
past. Given \(0<a_0\le b_0<\infty\), compact initial and target bounds,
there are \(c,r_0,B>0\) depending only on these and the structural tuple.
For deterministic \(T\in[a_0,b_0]\), bounded target position \(y_*\), and
\(0<r\le r_0\), uniformly conditional on the initial history in the stated
initial compact,
\[
 {\mathbb P}\!\left(|X_T-y_*|<r,\ 
       \sup_{0\le t\le T}|V_t|\le B\ \middle|\ {\cal F}_0\right)
       \ \ge\ c\,r^{d+\sigma-\varepsilon}.                         \tag{1}
\]
The same proof works with reversed kinetic flight after a sign reflection.
A ground \(g\ge0\) with positive infimum on compact velocity balls gives
the same power for the spatial receiving mass weighted by \(g(V_T)\).

IFC (blob 5adba58800b2772c59c101b9b80e2585390e0561) gives exponent
\(d+\sigma+\delta\) for every \(\delta>0\), on a fixed velocity compact.
Its provenance comparison (03e158c65780155067cb2cf3134a3c040d012fa7)
also records the \(\ell^\sigma\) stable-noise floor from compact mass.
The strict gain in (1) comes from a positive far-field jump contribution
to a compact test and a dyadic truncation that retains it. Neither path-law
existence for every measurable row nor a full-phase density is assumed.

## 1. A compact nonkinetic test

For a dimensionless drift-free even row let
\[
 L_q\phi(z)=\tfrac12\int\big(\phi(z+w)+\phi(z-w)-2\phi(z)\big)
                      q(w)|w|^{-d-\sigma}\,dw .
\]
There are \(A>0\), \(0<e_0<\sigma\), and \(0\le\phi\in C^\infty_c\),
positive near zero and bounded by one, such that for \(\beta_0=D-e_0\)
\[
  L_q\phi(z)+\tfrac A\sigma\{\beta_0\phi(z)+z\cdot\nabla\phi(z)\}
                       \ge0                                          \tag{2}
\]
at every \(z\) for every allowed row.

Write \(P(z)=(1+|z|^2)^{-D/2}\). Pick a smooth nonincreasing
\(\eta:\mathbb R\longrightarrow[0,1]\) equal to one on \((-\infty,0]\)
and zero on \([1,\infty)\). For \(M\ge4,\ 0<k\le1\) take
\[
 \phi(z)=P(z)\eta\!\left(k\log(\langle z\rangle/\langle M\rangle)\right),
 \qquad \langle z\rangle=(1+|z|^2)^{1/2}.
\]
The scale-independent derivative bounds
\(|D^j\phi(z)|\le C_j\langle z\rangle^{-D-j}\) hold for \(j=0,1,2\)
by the product rule. In particular the rough generator is bounded below
by \(-C_0\) everywhere (paired local Taylor bound and integrable tails).
For \(|z|=b\ge4\) the part \(|w|<b/2\) is bounded below by
\(-C\Lambda b^{-D-\sigma}\) from the paired Hessian bound. On the exterior
use evenness to write the unpaired difference. Its negative term costs
at most \(C\Lambda b^{-D-\sigma}\), while the arrivals \(z+w\in B_1\)
alone give at least \(c\lambda b^{-D}\), since \(\phi=P\) on \(B_1\).
Thus there are \(M\) large and \(c_1>0\), both independent of \(k\), for
which
\[
                    L_q\phi(z)\ge c_1P(z)\qquad (|z|\ge M).          \tag{3}
\]
This proof also applies outside the support of the test.

For \(|z|\le M\), \(\beta_0\phi+z\cdot\nabla\phi=
[D/(1+|z|^2)-e_0]P(z)\). First require
\(e_0\le D/[2(1+M^2)]\). This expression is then bounded below by
\(b_M=D P(M)/[2(1+M^2)]>0\). Choose \(A b_M/\sigma\ge C_0+1\).
For \(|z|>M\), differentiating the logarithmic cutoff gives
\[
       \beta_0\phi+z\cdot\nabla\phi
                     \ge -(e_0+\|\eta'\|_\infty k)P.
\]
Choose \(e_0,k>0\) small enough that \(A(e_0+\|\eta'\|_\infty k)/
\sigma\le c_1/2\), in addition to the previous bound and \(e_0<\sigma\).
This proves (2). Denote the finite support radius by \(S\).
All these choices are structural.

## 2. The exact forecast submartingale

Fix \(T,y_*\) and put
\[
 Y_t=X_t+(T-t)V_t-y_*,\qquad
 R(t)=\big[A(T-t)^{1+\sigma}/(1+\sigma)\big]^{1/\sigma},
 \quad p=1+1/\sigma .
\]
Integration by parts gives \(dY_t=(T-t)dV_t\). At physical time \(t<T\)
its stable row has intensity \((T-t)^\sigma\) times a reindexed
increment-even row in the same bounds. Symmetric truncation under the
positive scalar map has zero annular drift. Changing marks once more to
\(w/R(t)\) therefore gives for \(R^{-\beta_0}\phi(Y/R)\) the drift
\[
 (T-t)^\sigma R^{-\beta_0-\sigma}
 \left[L_{\widetilde q}\phi(Y/R)
           +\tfrac A\sigma\{\beta_0\phi(Y/R)+(Y/R)\cdot\nabla\phi(Y/R)\}
 \right]\ \ge 0 .
\]
On any interval bounded away from \(T\), the test and its derivatives
are bounded, and localization followed by bounded convergence gives an
actual submartingale. Consequently, if \(s=T-h,\ s'=T-h/2\),
\(R=R(s)\), and \(\rho=R(s')/R(s)=2^{-p}\), then
\[
 E[\phi(Y_{s'}/(\rho R))\mid{\cal F}_s]\ge
                  \rho^{\beta_0}\phi(Y_s/R).                        \tag{4}
\]
Every mark in the underlying row contributes. This is a single-particle
estimate at the observation time chosen before the test.

## 3. A finite-time ball entrance and a dyadic path restriction

The following elementary conditional fact will be used twice. Over a
fixed positive duration \(u\), a \(d\)-dimensional pure-jump semimartingale
with the above nonkinetic row bounds and even symmetric-truncation drift
zero has a positive conditional probability to end in \(B_b(0)\) from
any \(|Z_0|\le K\). The probability floor depends on \(u,b,K\) and the
tuple. The same statement is uniform for \(u\) in any compact positive
interval.

Indeed, for every stopping time \(S_0\) and future length \(l\) the row
bounds give
\[
 {\mathbb P}\big(\sup_{0\le t\le l}|Z_{S_0+t}-Z_{S_0}|>L
                  \mid{\cal F}_{S_0}\big)\le C lL^{-\sigma}.        \tag{5}
\]
Split actual jumps at \(L/4\). Their exterior count has mean at most
\(ClL^{-\sigma}\), and the compensated interior martingale has second
moment at most \(Cl L^{2-\sigma}\). Symmetric annular drift vanishes.
Doob's inequality finishes (5). No full-tail first moment is used.
Choose \(K_1\) so a departure beyond \(|Z_0|+K_1\) by time \(u\)
has conditional probability at most \(1/8\). In a final interval of
length \(l>0\), with \(l\le u/2\) and \(Cl(b/2)^{-\sigma}\le1/4\),
label actual jumps landing in \(B_{b/2}(0)\) by predictable independent
thinning with constant density \(j\,1_{\{|Z_-+w|<b/2\}}\,dw\) until
departure or the first label. This is dominated by the full compensator
when \(j>0\) is small in terms of \(K+K_1+b\). Require the possible
mean count \(j|B_{b/2}|l\le1/8\). At each window time the live probability
is at least \(3/4\). Stopped compensation shows a first-label probability
at least \(3j|B_{b/2}|l/4\). Conditional on the full receiving history
there is probability at least \(3/4\) of moving no further than \(b/2\)
in the remaining time by (5). Open endpoint radii can be enforced by
using \(b/3\) throughout. This proves the stated uniform entrance.
The auxiliary labels leave the original law unchanged.

Apply the fact on \([s,s']\) to \(Z=Y/R\) using the deterministic clock
\(du=(T-t)^\sigma R^{-\sigma}dt\). The elapsed operational time is the
fixed positive constant \((1-2^{-(1+\sigma)})/A\). Because \(\phi\) is
positive near zero and \(S<\infty\), for some \(m>0\),
\[
 E[\phi(Y_{s'}/(\rho R))\mid{\cal F}_s]\ge m
                  \quad \text{whenever }|Y_s|\le SR .              \tag{6}
\]
This positive floor need only hold on the fixed compact support.
It is uniform in dyadic scale, law and past.

Set \(\beta=D-e_0/2\), so \(\rho^{\beta}<\rho^{\beta_0}\).
For a fixed \(L\) define the event
\[
 H_s=\{\sup_{s\le u\le s'}|V_u-V_s|\le Lh^{1/\sigma}\}.
\]
Equation (5) for the physical velocity gives
\({\mathbb P}(H_s^c\mid{\cal F}_s)\le C L^{-\sigma}\).
Subtracting this from (4) and (6) is legitimate because \(0\le\phi\le1\).
Choose \(L\) so the subtraction is at most
\[
 \min\{m/2,\ (\rho^{\beta_0}-\rho^\beta)m/(2\rho^\beta)\}.
\]
If \(\rho^\beta\phi(Y_s/R)\le m/2\) on the support, (6) pays the loss.
For the other points on the support use (4) and the strict coefficient
gap. Outside the support the desired right side is zero. We have proved
\[
 E[1_{H_s}\phi(Y_{s'}/R(s'))\mid{\cal F}_s]
              \ge \rho^\beta\phi(Y_s/R(s)).                         \tag{7}
\]
The probability removed at each step is controlled by the same law's
conditional bound. No conditioning on survival or change of row occurs.

## 4. Fixed compact paths and the terminal estimate

One preparatory interval handles arbitrarily large fixed source/target
compacts without changing \(\varepsilon=e_0/2\). On \([0,T/2]\) use
\(Y/R(T/2)\) and its deterministic clock. The time-change duration is
a fixed positive number, and the initial scaled position is bounded in
terms of \(a_0,b_0\) and the compacts. The entrance fact gives a positive
uniform probability of ending where \(\phi(Y_{T/2}/R(T/2))\ge m_1>0\).
By (5) the probability that the physical velocity moves by more than
a fixed \(L_1\) on this interval is arbitrarily small, uniformly.
Hence for the preparatory velocity event \(H_*\) with \(L_1\) sufficiently
large,
\[
 E[1_{H_*}\phi(Y_{T/2}/R(T/2))\mid{\cal F}_0]\ge m_2>0 .
\]

Starting with remaining age \(h_0=T/2\), apply (7) for \(N\) stages with
\(h_n=h_0 2^{-n}\), \(s_n=T-h_n\), \(R_n=R(s_n)\). The tower property
yields
\[
 E[1_{H_*\cap\bigcap_{n<N}H_{s_n}}\phi(Y_{s_N}/R_N)
               \mid{\cal F}_0]\ge m_2 \rho^{\beta N}.
\]
On this event with positive test one has \(|Y_{s_N}|\le S R_N\). Moreover
the summed velocity excursions on earlier stages are at most
\(L\sum_{n<N}h_n^{1/\sigma}\), a uniform finite bound. On the last
uncontrolled interval take the conditional event
\(\sup_{s_N\le u\le T}|V_u-V_{s_N}|\le L_2h_N^{1/\sigma}\), of probability
at least \(3/4\) by (5). Integration by parts on this interval gives
\[
 |Y_T-Y_{s_N}|\le h_N\sup_{s_N\le u\le T}|V_u-V_{s_N}|
                  \le L_2 h_N^p .
\]
Since \(Y_T=X_T-y_*\), choose the least \(N\ge0\) for which
\(2[S(A/(1+\sigma))^{1/\sigma}+L_2]h_N^p\le r\). Uniformly for small \(r\)
this gives \(\rho^{\beta N}\ge c r^\beta\). Multiplying the last conditional
probability by the preceding positive-test mass and including the
preparatory bound proves (1). The event also stays in one fixed spatial
compact, by \(X'=V\). The fixed compact can exceed the target PDE's
original unit cylinder.

## 5. Actual observation and the remaining obligation

For each of two actual birth populations with a positive mass on fixed
phase and physical-time compacts, apply (1) on a common observation strip
whose ages stay in \([a_0,b_0]\), on the very continuation law of each birth.
With the same compact-positive endpoint ground the resulting spatial
measures obey \(\mu_{i,t}(B_r(y))\ge c r^{d+\sigma-\varepsilon}\) on
every fixed compact output region. A normalized noise kernel bounded
below on the half-unit ball therefore gives each smoothed density a lower
bound \(c\ell^{\sigma-\varepsilon}\) there. Integrating the smaller density
on a positive-volume compact gives the same order for their common
blurred mass. For any single spatial decoder \(\theta\in[0,1]\), the
blurred square-error risk is at least half this overlap. If \(E_0\) is its
actual original risk, the mean squared change of the same decoder under
the given observation noise is bounded **below** by
\(c\ell^{\sigma-\varepsilon}-E_0\), with a changed constant, by the
elementary square inequality. These statements also hold after integrating
over the specified physical-time strip.

For the unrestricted classical target the required quantitative *upper*
control of this same native change remains open. At the level of this
criterion an \(O(\ell^\sigma)\) upper bound after the native limit, or
any rate \(o(\ell^{\sigma-\varepsilon})\), would now suffice.
No density or unblurred common measure follows by letting \(\ell\downarrow0\).
The true terminal receivers and ground are unchanged.
