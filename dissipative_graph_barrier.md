# Terminal barriers around rough dissipative velocity graphs

Version DGB1, 2026-10-24. **Complete auxiliary candidate; independent review pending.** This is a full-kernel estimate, with an additional hypothesis only on the receiving graph. It covers continuous dissipative vector fields in every dimension and arbitrary finite-valued nonincreasing Borel graphs in one dimension. There is no spatial modulus-of-continuity or total-variation constant. It does not identify the merely measurable conditional center in MI with this class, and does not prove projected occupation or the target Holder estimate.

Write sigma=2s in (0,2). Processes are the actual full-lambda-small-jump, finite-remainder cutoff processes of CB7, with exact forward transport dX=V dt and any increment-even coefficient in [lambda,Lambda]. All estimates below are uniform in that microscopic cutoff. No new existence assertion for an arbitrary rough limiting martingale problem is made. The scalar antecedent is TVB1 and TVB5 in terminal_velocity_barrier.md; the atom-free spatial terminal marginal used in DGB4 is TAB5.1 in terminal_affine_barrier.md, frozen 6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9. The all-dimensional radial barrier is proved here rather than inferred from the scalar statement.

## DGB1 — A radial stable supersolution in every dimension

For bounded smooth phi on R^d, let
\[
 M_d^+\phi(y)=\frac12\int_{\mathbb R^d}
 [\Lambda(\delta_w^2\phi(y))_+-\lambda(\delta_w^2\phi(y))_-]
 |w|^{-d-\sigma}dw.
\]
There are structural R>=1, 0<alpha<1 and C0<2 such that
\[
 W_r(\tau,y)=C_0\left({r^\sigma\over r^\sigma+\tau}\right)^\alpha
 \psi\left({y\over R(r^\sigma+\tau)^{1/\sigma}}\right),
 \qquad \psi(z)=(1+|z|^2)^{-1/4},                       \tag{DGB1.1}
\]
satisfies W_tau-M_d^+W>=0 and W_r(0,y)>=1_{|y|<r}.

Here are the details extending TVB1. Put beta=1/2 and z0=1/10. The Hessian of psi is negative definite on |z|<=3z0. For |z|<=z0 and |w|<=2|z|, the entire segment z+[-1,1]w lies in that concavity ball. For |w|>=2|z|, both |z+w| and |z-w| are at least |z|. Consequently every centered difference is nonpositive in the core. On 1<=|w|<=2 it is at most 2[psi((1-z0)e)-psi(z0 e)]<0, with any unit vector e. Thus
\[
 M_d^+\psi(z)\le-c_{d,\sigma}\lambda\quad(|z|\le z_0).
                                                               \tag{DGB1.2}
\]
There is also the global estimate
\[
 \int|\delta_w^2\psi(z)||w|^{-d-\sigma}dw
          \le C_{d,\sigma}\psi(z).                    \tag{DGB1.3}
\]
For |w|<=1, bounded relative Hessians on unit neighborhoods give this by integration of |w|^{2-d-sigma}. For |z|=A>4 and |w|>1, split at |w|=A/2. In the smaller region psi(z+w)<=C psi(z). In the larger region with |z+w|>A/2 the same bound holds. The remaining convolution is bounded by
\[
 C A^{-d-\sigma}\int_{|u|\le A/2}(1+|u|^2)^{-\beta/2}du
       \le C A^{-\beta-\sigma}\le C\psi(z),
\]
since beta<d. The other translated term and bounded |z| follow identically. Finally
\[
 -\sigma^{-1}z\cdot\nabla\psi(z)
 = {\beta\over\sigma}{|z|^2\over1+|z|^2}\psi(z)
 \ge d_0\psi(z)\quad(|z|\ge z_0).
\]
Choose R so C Lambda R^{-sigma}<=d0/4, and then alpha<=min(1/2,d0/4,c lambda R^{-sigma}/2). The bracket
\[
 -\alpha\psi-\sigma^{-1}z\cdot\nabla\psi-R^{-\sigma}M_d^+\psi
\]
is nonnegative in the core by DGB1.2 and outside by DGB1.3. Scaling proves DGB1.1; take C0=1/psi(e/R)<2 for its terminal domination.

## DGB2 — A smooth Burgers field with only an upper symmetric derivative bound

Suppose a smooth vector field U(t,x) on a time-space region satisfies
\[
 U_t+(U\cdot\nabla_x)U=0,
 \qquad {DU+DU^{\mathsf T}\over2}\preceq L_0 I,
 \qquad L_0\ge0.                                      \tag{DGB2.1}
\]
The relative velocity Y=V-U(t,X) has deterministic drift -DU Y. Define
\[
 b_{L_0}(h)=
 \begin{cases}(1-e^{-\sigma L_0 h})/(\sigma L_0),&L_0>0,\\h,&L_0=0.
 \end{cases}
\]
The radial counterpart of TVB5 is
\[
 P\{s+h<\zeta,\ |V_{s+h}-U(s+h,X_{s+h})|<r\}
 \le C_0\left({r^\sigma\over r^\sigma+b_{L_0}(h)}\right)^\alpha,
                                                               \tag{DGB2.2}
\]
where zeta can be exit from the U-domain and any additional comparison box.

For completeness, take q'=1+sigma L0 q, q(0)=r^sigma, A'/A=-alpha/q and A(0)=C0. Thus q(h)=e^{sigma L0 h}[r^sigma+b_L0(h)] and A(h)=C0[r^sigma/(r^sigma+b_L0(h))]^alpha. For W(h,y)=A(h)psi(y/[R q(h)^{1/sigma}]), z=y/[R q^{1/sigma}],
\[
 W_h-M_d^+W+(DU\,y)\cdot\nabla_yW
 ={A\over q}\left[-\alpha\psi-\sigma^{-1}z\cdot\nabla\psi
       -R^{-\sigma}M_d^+\psi
       +q((DU-L_0I)z)\cdot\nabla\psi\right]\ge0.       \tag{DGB2.3}
\]
The final term is nonnegative: the radial derivative of psi is nonpositive and z dot (DU-L0 I)z<=0. At a fixed (t,x), velocity jumps change Y by exactly w, so the same stable bounds control its collision generator. Apply the bounded-test Dynkin formula to W(h-theta,V-U), stop on compact subregions, and discard its nonnegative exit value. Fatou removes the compact stops. The initial value is at most A(h), proving DGB2.2. Derivatives may be arbitrarily large locally; no bound on the negative symmetric part or skew part is used.

## DGB3 — Terminal data with a one-sided Lipschitz inequality

Let g:R^d->R^d be smooth and satisfy
\[
 (g(x)-g(y))\cdot(x-y)\le L|x-y|^2\quad\hbox{for all }x,y,
 \qquad L\ge0.                                        \tag{DGB3.1}
\]
For a terminal time T>0 set h=T when L=0, and h=min(T,1/(2L)) otherwise. On the last interval [T-h,T], define the backward free-flow map
\[
 F_\tau(\xi)=\xi-\tau g(\xi),\quad 0\le\tau\le h,
 \qquad U(T-\tau,F_\tau(\xi))=g(\xi).                 \tag{DGB3.2}
\]
This defines a global smooth field. Indeed F_tau is strongly monotone with constant 1-tau L>=1/2 (constant one if L=0); it is injective and proper. Its derivative I-tau Dg is invertible because its symmetric part is positive definite. Its image is open by local inversion and closed by properness, hence all R^d. The inverse is smooth. Differentiating DGB3.2 proves the Burgers equation.

The derivative of U is A(I-tau A)^(-1), A=Dg(xi). If L=0, put z=(I-tau A)y; then
\[
 z\cdot A y=y\cdot Ay-\tau|Ay|^2\le0.
\]
For L>0 the symmetric part is at most L/(1-tau L) I, hence at most 2L I. An explicit verification of the first bound is
\[
 {L\over1-\tau L}|z|^2-z\cdot Ay
 ={L|y|^2-(1+\tau L)y\cdot Ay+\tau|Ay|^2\over1-\tau L}\ge0.
\]
To see the sign, write Ay=Ly+b with y dot b<=0; the numerator becomes -(1-tau L)y dot b+tau|b|^2.

Apply DGB2 on this last interval, conditionally on its starting state. If L=0 its clock is h=T. Otherwise L0=2L and b_(2L)(h)>=e^{-sigma}h. We obtain, with structural C,
\[
 \boxed{\quad
 P\{|V_T-g(X_T)|<r\}
 \le C\left({r^\sigma\over r^\sigma+h}\right)^\alpha,
 \quad h=\begin{cases}T,&L=0,\\ \min(T,1/(2L)),&L>0.
 \end{cases}\quad}                                    \tag{DGB3.3}
\]
The estimate is independent of g's size, lower derivative, skew derivative, and all higher derivatives. Initial phase points and initial times are arbitrary; time zero here is only a translation. Unbounded smooth g is allowed: the Burgers extension and the test are local smooth objects, the test remains bounded, and compact stopping followed by Fatou suffices. Actual finite-horizon cadlag V and continuous X are bounded pathwise, so the compact stops exhaust the interval.

Now suppose g is merely continuous and DGB3.1 holds. Convolution with a compactly supported nonnegative smooth approximate identity preserves exactly the same inequality: integrate the inequality for g(x-z)-g(y-z). The convolutions are globally defined smooth functions because g is locally bounded, converge locally uniformly to g, and need not have any uniform derivative bound. Apply DGB3.3 to them. For each r'>r, the event |V_T-g(X_T)|<r is contained in the eventual lower limit of the r'-tube events for the approximants. Fatou, and then r' decreasing to r, prove DGB3.3 for g itself.

In particular this gives an all-dimensional estimate for every continuous dissipative field (L=0), with no Holder or Dini modulus. The statement includes d=2 and d=3.

## DGB4 — Arbitrary nonincreasing Borel graphs in one dimension

In d=1 continuity can be removed. Let g:R->R be finite valued and suppose g(x)-Lx is nonincreasing. The discontinuities of g are countable. If X_T has the actual full-kernel law, TAB's spatial-slab bound gives P(X_T=a)=0 for every a and every T>0. Thus X_T avoids that countable set almost surely.

Let f=g-Lx. Clip f to [-n,n], then mollify with a compact nonnegative approximate identity of width 1/n. The result f_n is smooth, bounded and nonincreasing. Set g_n=Lx+f_n; it satisfies DGB3.1 with exactly L and converges to g at every continuity point. Therefore g_n(X_T) converges to g(X_T) almost surely. The r'-tube/Fatou passage just used proves DGB3.3 for this Borel g.

No total-variation bound, local modulus, or continuity at the exceptional points is needed. In particular arbitrary nonincreasing graphs have the L=0 estimate
\[
 P\{|V_T-g(X_T)|<r\}
 \le C\left({r^\sigma\over r^\sigma+T}\right)^\alpha.    \tag{DGB4.1}
\]
This includes decreasing singular Cantor-type graphs. The forward orientation matters: the same proof does not permit an arbitrary nondecreasing graph. For exact backward transport dX=-V dt, replace V by -V; the admissible one-dimensional graph inequality is then the corresponding lower one-sided bound.

## DGB5 — Arbitrarily time-dependent receiving graphs and the limitation

Let g(t,x) be jointly Borel, and suppose each time slice satisfies one of the classes just proved with a common L. No time regularity or Burgers equation for this prescribed receiving function is required: the auxiliary Burgers extension is constructed separately for each terminal time. For every T>0 and r>0, Tonelli and DGB3.3 yield
\[
 E\int_0^T {\bf1}_{|V_t-g(t,X_t)|<r}\,dt
 \le\min\left\{T,
 C r^{\sigma\alpha}\big[T^{1-\alpha}+L^\alpha T\big]\right\}.
                                                               \tag{DGB5.1}
\]
When L=0 the second term means only C r^{sigma alpha}T^{1-alpha}. The integral of t^{-alpha} is finite because alpha<1. The same estimates hold for killed events or stopped occupation, by domination by the corresponding global process; no boundary overshoot moment is required.

These are uniform bounds for substantial rough graph classes. They do not furnish a uniform bound over all merely measurable graphs. In particular MI's singular conditional velocity center is not known to satisfy a one-sided Lipschitz inequality, continuity, monotonicity, or any such decomposition. The new result cannot be inserted at that missing premise. General projected occupation and the exact target remain unresolved.

## DGB6 — Borel one-sided Lipschitz graphs in every dimension

**Post-audit extension.** DGB1–DGB5 above are preserved verbatim from frozen blob 811d39ec094a2097fe4477a1fdc1a8189072afea, reviewed in dissipative_graph_barrier_audit.md. The following strengthening keeps exactly the actual finite-cutoff process class. Its additional dependency is the qualitative endpoint absolute continuity proved in SK2 of same_kernel_coupling_bridge.md, frozen 8534bd3914824215dbe715243d7f41e839c21089, and TR3 of time_dependent_reference_holder.md, frozen 637abb483ddb16c1a524b6b7055de737e41ed35e.

In every d>=1, DGB3.3 holds for any finite-valued Borel g:R^d->R^d satisfying the global one-sided inequality DGB3.1. Continuity can be removed without adding a modulus or a variation constant.

First g is locally bounded, with no appeal to a monotone-map structure theorem. Put f(x)=Lx-g(x), so f is monotone:
\[
 (f(x)-f(y))\cdot(x-y)\ge0.
\]
Fix x0 and r>0, and let R=2r sqrt(d). The finitely many anchor values f(x0+/-R e_i) are finite; let M be the largest of their norms. For x in B_r(x0) with f(x)!=0, choose an index i of a largest absolute component of f(x), and choose its sign. For the corresponding anchor y,
\[
 f(x)\cdot(y-x)\ge (R/\sqrt d-r)|f(x)|=r|f(x)|.
\]
Monotonicity also gives
\[
 f(x)\cdot(y-x)\le f(y)\cdot(y-x)\le M(R+r).
\]
Hence |f(x)|<=M(2 sqrt(d)+1). This proves local boundedness, including the trivial case f(x)=0. Consequently g is locally integrable.

Let g_n be its convolution with a nonnegative compactly supported smooth approximate identity. Integrating DGB3.1 against the convolution variable proves the same OSL inequality for g_n with exactly L. The functions g_n converge to g at Lebesgue-almost every x. For each fixed actual cutoff and each deterministic T>0, the endpoint X_T has an absolutely continuous spatial law. Thus g_n(X_T) converges to g(X_T) almost surely. Applying DGB3.3 to g_n and using the same enlarged-radius/Fatou passage proves DGB3.3 for this g. Its constants are uniform in the cutoff even though this qualitative absolute-continuity step has no uniform density bound.

For clarity, the exact endpoint-density input is elementary. Split the actual process into a full additive lambda-stable velocity process and independent finite proposals above its positive cutoff. Condition on the entire proposal configuration up to T, including its uniform acceptance marks. Its last proposed time q is strictly less than T almost surely. The post-q state depends only on the additive noise through q. The remaining independent integrated stable noise over (q,T) has a full phase-space density: its characteristic exponent is a positive multiple of integral_q^T |eta+(T-u)xi|^sigma du, bounded below for fixed T-q>0 by c|(xi,eta)|^sigma. Fourier inversion gives a density. The endpoint law is therefore a mixture of translates of such densities. The argument uses the last proposed time, not the last accepted time, and asserts no cutoff-uniform density bound.

DGB5.1 likewise holds when every receiving-time slice is merely Borel, finite valued, and OSL with the same L, in any dimension. Apply the just-proved terminal statement separately at each time and use Tonelli for the jointly Borel tube indicator. No regularity in receiving time is added.

This is still an estimate for specified one-sided Lipschitz graphs. It does not prove that an arbitrary singular-limit conditional center has such a representative or a countable OSL decomposition. Nor does the argument silently assume absolute continuity of a limiting rough process: qualitative absolute continuity was used only for each actual finite-cutoff law before the uniform bound was obtained.
