# Remote gray receivers with small actual fidelity and divergent energy

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: RGT26, version 1.
Status: complete auxiliary candidate; separate-agent audit requested.

NSM's receiving-energy divergence occurred near the bit value zero.
This note places the divergent fine energy in ONE fixed GRAY interval
strictly inside (0,1), without multiplying the future reward by a
small amplitude. The reward is a genuine later smooth spatial time
average under the same actual natural row, with a fixed gap.

The mechanism is rare remote receivers. Their Student mass tends to
zero, while their conditional reward remains gray. A translated
laminate produces more receiving energy than this tail mass removes.
The actual original parent stays unchanged. A full natural Lyapunov
identity pays its ordinary and counted fidelity and future work.

There is still only one immutable color \(I=0\). In particular this
does not supply native two-color coarse nondegeneracy or resolve the
Holder target. It also does NOT refute a cost that counts only jumps
crossing two separated levels with a fixed positive gap.

## 1. Statement

Fix \(d=3,\sigma=1\),
\[
 \nu(dw)=\pi^{-2}|w|^{-4}dw,\qquad
 g(v)=c_g(1+|v|^2)^{-2},\qquad \eta=g^2/\int g^2.
\]
All natural generators include the canonical drift; original rows
are even in the physical increment.

There exist one fixed ellipticity interval, a fixed later interval
\((T_1,T_2)\), a fixed normalized nonnegative smooth \(a(t)\) supported
there, a fixed earlier interval \(J\Subset(0,T_1)\), and fixed
\(0<a_g<b_g<1\), such that the following holds.

For each \(N\), one has a smooth original full row \(q_N\) in that
interval and a parameter \(D_N\to\infty\). The actual future reward is
\[
 Y_N=\int_{T_1}^{T_2}a(s)\psi_{D_N}(X_s)\,ds,\qquad
 \psi_D(x)=\frac{|x|^2}{D^2+|x|^2}\in[0,1].                 \tag{RGT1}
\]
Let \(U_N\) be its actual remaining-reward field; before \(T_1\),
\(U_N(t,Z_t)=E[Y_N\mid\mathcal F_t]\).
Start after a genuine product birth at \(X=0,V\sim\eta\), and let
\(C_t\) count the common true constant-rate natural reset \(a_*\eta\).

For one fixed smooth \(\Phi\) whose derivative is one on
\([a_g,b_g]\), with bounded global derivative, one has
\[
 E[(1+C_{T_2})Y_N]\longrightarrow0,\qquad
 E\int_0^{T_2}(1+C_t)\Gamma_{q_N}^gU_N(t,Z_t)\,dt
                                                    \longrightarrow0,
                                                               \tag{RGT2}
\]
and the same future-work convergence holds with \(\Gamma\Phi(U_N)\).
Nevertheless
\[
 E\int_J a_*\int\eta(v)\Gamma_{q_N}^g\Phi(U_N)(t,X_t,v)\,dv\,dt
                         \longrightarrow\infty.             \tag{RGT3}
\]
The lower bound uses only receiving pairs whose two values of \(U_N\)
lie in the fixed interval \([a_g,b_g]\). No small reward amplitude is
introduced.

## 2. A uniform natural moment and the fixed baseline

For every original even \(q\) in a fixed interval,
\[
 V_g^q=L_qg/g,\qquad |V_g^q|\le C.
\]
The complete paired small marks use the relative quadratic bound
on \(g\); the full large marks use the Student convolution bound.
For
\[
 W(v)=1/g(v)
\]
the exact identity is
\[
 L_q^gW=-V_g^q W.                                           \tag{RGT4}
\]
Indeed \(gW=1\) and \(L_q1=0\). This retains every mark.
The natural fourth moment is finite for this test. Localization,
Gronwall and Fatou therefore give
\[
 E_{x,v}^{g,q}W(V_t)\le e^{Ct}W(v).
\]
The same estimate for a stopped process justifies the localization.
Since \(W\) is a constant multiple of \((1+|v|^2)^2\),
the resulting fourth-moment bounds are uniform over the row class.

Fix \(T_1=2/3,T_2=3/4\), choose \(a\) as above, and take the implantation
slab \(I_0=[1/3,1/2]\). Its reward gap is at least \(1/6\).
Let
\[
 U_0^D(t,x,v)=E^{g,1}_{t,x,v}
       \int_{T_1}^{T_2}a(s)\psi_D(X_s)\,ds,\qquad t<T_1,      \tag{RGT5}
\]
with the usual remaining integral after \(T_1\).
This is the ONE actual baseline natural law, original row \(q_0=1\).

The moment estimate and \(X_s=x+\int_t^sV_rdr\) give, uniformly
on finite time intervals,
\[
 0\le U_0^D(t,x,v)\le
       C\frac{|x|^2+1+|v|^2}{D^2}.                         \tag{RGT6}
\]
All phase derivatives of \(U_0^D\) needed below are uniformly bounded
for \(D\ge1\). To check this without a variable-row theorem, use
the exact baseline ground formula NSL10. Its logarithmic weight
derivatives are bounded, while every derivative of \(\psi_D\)
is bounded uniformly for \(D\ge1\). Integration against \(a\)
preserves these bounds. In particular the complete paired mass
\(S_0^D=\int|\mathscr D_{U_0^D}|d\nu\) has a uniform upper bound \(C_0\).

We also need uniform LOWER values for sufficiently large starting
velocities. If \(|x|\le\delta_xD\) and \(|v|\ge\varepsilon D\), with
\(\delta_x\le\varepsilon/24\), then, for \(D\) sufficiently large,
\[
 U_0^D(t,x,v)\ge c_\varepsilon>0,\qquad t\in I_0.            \tag{RGT7}
\]
To verify it, use the original additive Cauchy path \(V_s=v+L_s\).
The event
\(\sup_{s\le T_2}|L_s|\le \zeta|v|\), with a fixed sufficiently
small \(\zeta\), has probability at least \(1/2\) for
\(|v|\ge\varepsilon D\) and large \(D\), by the elementary stable
maximal bound. On it, all reward positions have magnitude at least
\(|v|/12\), after decreasing \(\delta_x,\zeta\) if necessary.
The exact density
\[
 \frac{g(v+L_{T_2-t})}{g(v)}
 e^{-\int_0^{T_2-t}V_g^1(v+L_s)\,ds}
\]
has a fixed positive lower bound on the event:
the velocity ratio stays within a fixed factor and \(V_g^1\) is
bounded. Thus the SAME natural expectation in RGT5 is bounded
below by a positive multiple of
\((\varepsilon/12)^2/[1+(\varepsilon/12)^2]\).
No unweighted reference comparison is used for a small tail value.

## 3. Relative full-increment margins, including compact senders

Choose one fixed \(A\) sufficiently large, for example \(A=100\),
and let the remote center be
\[
 v_D=AD e_1 .
\]
First choose a small \(\varepsilon>0\) with \(4\varepsilon<A\).
Then choose \(\delta_x>0\) still smaller. These choices can be made
so that the following statements hold uniformly on
\(I_0\times\{|x|\le\delta_xD\}\), for every sufficiently large \(D\).

1. If \(|v|\le\varepsilon D\), then
   \(U_0^D(t,x,v)\le c_A/4\), by RGT6, where \(c_A>0\)
   is RGT7's lower bound at velocities of magnitude at least \(AD/2\).
2. If \(|v|\ge\varepsilon D\), then
   \(U_0^D(t,x,v)\ge c_\varepsilon>0\).
3. For \(|u|\le1\),
   \(U_0^D(t,x,u)\le c_\varepsilon/4\).
   This uses RGT6 after choosing
   \(C\delta_x^2<c_\varepsilon/8\), then increasing the lower threshold
   for \(D\).

All choices are sequential: \(c_A\) is obtained with \(A\) fixed;
choose \(\varepsilon\) using it; obtain \(c_\varepsilon\); choose
\(\delta_x\) using both lower bounds; finally choose \(D_0\).

Write \(S_0^D=\int|\mathscr D_{U_0^D}|d\nu\).
For \(|v|\ge\varepsilon D\), keep marks \(w=u-v\), \(u\in B_1\).
The first paired term is negative with size at least
\((3c_\varepsilon/4)g(u)/g(v)\).
After multiplication by \(\nu(u-v)\), its integral is bounded
below by a fixed positive constant for all large \(|v|\).
The opposite receiver term has absolute integral \(O(|v|^{-4})\).
Consequently
\[
 S_0^D(t,x,v)\ge s_\varepsilon>0
                       \quad (|v|\ge\varepsilon D).        \tag{RGT8}
\]

For \(|v|\le\varepsilon D\), instead take \(u\in B_1(v_D)\) and
\(w=u-v\). Both receiving velocities \(u\) and \(2v-u\) have
magnitude at least \(AD/2\) for large \(D\), while the sender
satisfies item 1. Both paired first differences are therefore
strictly positive. In particular
\[
 S_0^D(t,x,v)\ge c\,\frac{D^{-8}}{g(v)}
                       \quad (|v|\le\varepsilon D).        \tag{RGT9}
\]
The two powers \(D^{-4}\) are respectively the remote receiving
ground and the stable physical mark kernel. This is the SAME
receiving channel that will carry the perturbation's exterior tail.

These statements imply a lower bound \(cD^{-8}\) globally in \(v\)
on the phase slab, but the relative form RGT9 is essential.
An \(O(1)\) or \(O(\Delta)\) comparison error would not pay it.

Near the remote center there are fixed \(0<a_0<b_0<1\) such that
\[
 a_0\le U_0^D(t,x,v)\le b_0
     \quad\text{if }|v-v_D|\le1,\quad t\in I_0,\
                           |x|\le\delta_xD.                \tag{RGT10}
\]
The lower bound follows from RGT7. For the upper bound use the
original event \(\sup|L_s|\le D\). Its natural probability is
bounded below for these initial velocities by the same ground
density argument. On it, every reward position has magnitude at
most \(C_A D\), so \(\psi_D\le C_A^2/(1+C_A^2)<1\).
This gives a fixed positive deficit from one, uniformly in \(D\).

## 4. Translated laminate and the correct spatial cutoff scale

Use the fixed LRE template, with \(c=2^{160}\),
\(\rho=\kappa/\sqrt c\), \(s_k=(-c)^k\), \(r_k=\rho^k\), and
\[
 G=\phi_*c^2\rho^3>1,\qquad D_{\rm amp}=c\rho>1 .
\]
All template constants are fixed. For a small fixed root size \(r\),
translate the hierarchy:
\[
 h_{N,D}(v)=r^2\sum_{k<N}\sum_{Q'\in\mathcal Q_k}
        s_kr_k^2 V(( (v-v_D)/r-y_{Q'})/r_k).                 \tag{RGT11}
\]
It has support in a fixed interior collar of \(v_D+rQ\), amplitude
at most \(Cr^2\), and the same cell energy as the original hierarchy.

Choose a fixed temporal cutoff \(\theta_t\) inside the interior of
\(I_0\), equal to one on a smaller interval \(J\).
Choose \(\theta_x\in C_c^\infty(B_{1/2})\), equal to one on \(B_{1/4}\).
Put
\[
 \theta_D(t,x)=\theta_t(t)\theta_x(x/(\delta_xD)),\qquad
 P_{N,D}=U_0^D+\theta_Dh_{N,D}.                              \tag{RGT12}
\]
The spatial cutoff must have scale \(D\). On the remote support,
\[
 |\mathcal T\theta_D|
   =|\partial_t\theta_D+v\cdot\nabla_x\theta_D|\le C_{A,\delta_x},
\]
so
\[
 \mathcal TP_{N,D}=-A_0^D/2+R_{N,D},\qquad
 |R_{N,D}|\le C_\theta r^2,                                \tag{RGT13}
\]
uniformly in \(N,D\).
A fixed spatial cutoff would instead produce an unpaid factor \(D\).
The present cutoff contains every fixed compact parent region for
all sufficiently large \(D\).

The complete translated paired-mass bounds are
\[
 \int|\mathscr D_{h_{N,D}}|\,d\nu
       \le Cr D_{\rm amp}^k
          \quad\text{at a last active generation }k,
                                                               \tag{RGT14}
\]
and at most \(Cr\) outside the root. These constants are uniform
under the translation to \(v_D\). In the prefix conjugation proof,
both \(\|gH_j\|_\infty\) and its Hessian gain the factor \(g(v_D)\);
division by \(g(v)\) on the root cancels it. Relative derivatives of
the Student ground are globally bounded. Future components have
comparable ground ratios on the translated root and the same
collar/amplitude tail sum. The exterior estimate uses the full
uniform natural rate above the root collar.

There is a sharper exterior estimate for low velocities:
\[
 \int|\mathscr D_{h_{N,D}}(v,w)|\,d\nu
       \le C r^5\,\frac{D^{-8}}{g(v)}
                       \quad(|v|\le\varepsilon D).         \tag{RGT15}
\]
Indeed the sender value is zero, the support has volume \(O(r^3)\)
and amplitude \(O(r^2)\), and every receiving velocity in that
support has ground \(O(D^{-4})\) and physical mark length comparable
to \(D\). Comparing RGT15 with RGT9 makes the entire tail relatively
small for one fixed small \(r\).

Choose \(r\) also so that RGT10 and the amplitude bound imply
\[
 a_g:=a_0/2\le P_{N,D}\le b_g:=(1+b_0)/2<1
                         \quad\text{on the remote root}.   \tag{RGT16}
\]
Outside that root the field is \(U_0^D\in[0,1]\). Thus the complete
field remains in \([0,1]\).

## 5. Exact attainable intervals: every perturbation size is covered

Write
\[
 D_*=\mathscr D_{P_{N,D}},\quad
 P_*=\int(D_*)_+d\nu,\quad N_*=\int(D_*)_-d\nu,\quad
 S_*=P_*+N_*,\quad A_*=P_*-N_*,
\]
\[
 I_*=-2\mathcal TP_{N,D}.
\]
For an even row in \([\ell,u]\), the attainable signed integral is
exactly
\[
 [\,\ell P_*-uN_*,\ uP_*-\ell N_*\,].                       \tag{RGT17}
\]
Set \(\ell=1/4\). We show one finite \(u>2\), independent of \(N,D\),
for which \(I_*\) lies in this interval with relative margin
\(\epsilon_*S_*\), for one \(\epsilon_*>0\).

Outside the root, the new transport term is zero.
For high senders, RGT8 and the \(Cr\) exterior perturbation make
\(|I_*-A_*|\) small relative to \(S_*\). For low senders, use
the EXACT relative comparison RGT15/RGT9. Taking \(r\) sufficiently
small gives \(|I_*-A_*|\le S_*/4\) in both regions.
The row \(q=1\) has margin at least
\(\min(1-\ell,u-1)S_*\ge3S_*/4\) from either endpoint of RGT17.
Hence the desired target retains margin at least \(S_*/2\).

Inside the remote root, its compact receiving reset channel supplies
\[
 S_*\ge s_c>0                                               \tag{RGT18}
\]
uniformly in ALL perturbation sizes. To check this directly, take
receivers in \(B_1\): they have unchanged value at most
\(c_\varepsilon/4\), while the sender remains gray by RGT16.
The dominant paired term is therefore negative of fixed magnitude
after integration. The opposite endpoint is near \(2v_D\), outside
the perturbation, and its integrated contribution is \(O(D^{-4})\).
Increase \(D_0\) if necessary.

At a last active generation put
\[
 p=\theta_D rD_{\rm amp}^k .
\]
There are fixed \(C_0,C_1,C_2,C_3\) such that
\[
 S_*\le C_0+C_1p,\qquad |I_*|\le C_2,\qquad
 |I_*-A_*|\le C_3p+C_\theta r^2 .                          \tag{RGT19}
\]
Choose a fixed \(p_0>0\) so small that \(C_3p_0\le s_c/8\),
then choose \(r\) so that \(C_\theta r^2\le s_c/8\).
For \(p\le p_0\), RGT18 gives
\(|I_*-A_*|\le S_*/4\); the same \(q=1\) margin just proved applies.

For \(p\ge p_0\), choose \(r\) still smaller so that
\(\theta_Dc^k\ge p_0/r\) exceeds the fixed baseline-Hessian
dominance threshold. NSL's precise effective natural Hessian
calculation now applies, uniformly at translated centers:
the fine saddle dominates the bounded baseline and the \(O(r)\)
ground-gradient perturbation. Fixed fine cones yield
\[
 P_*,N_*\ge c_1p .                                         \tag{RGT20}
\]
No two-sign baseline margin is assumed here.

Choose ONE \(u\) so large that
\[
 u c_1\ge
  (\ell+\tfrac14)(C_1+C_0/p_0)+C_2/p_0 .                  \tag{RGT21}
\]
Then, using \(p\ge p_0\),
\[
 uP_*-\ell N_*-I_*
 \ge uc_1p-\ell(C_0+C_1p)-C_2
 \ge \tfrac14(C_0+C_1p)\ge S_*/4 .
\]
The identical bound for \(I_*-(\ell P_*-uN_*)\) follows using
\(N_*\ge c_1p\). Thus every \(p\ge p_0\) is covered, and the two
regimes meet at \(p_0\). There is no interval between a “small”
and a “large” limit left untreated.

All constants in RGT19--21 are independent of \(N,D\), and their
uniform bounds are established for \(r\) below a fixed initial
threshold. One can therefore choose \(p_0,u\) first and then
decrease the single fixed \(r\) to meet all preceding restrictions.
We have proved a uniform relative margin \(\epsilon_*=1/4\) in
RGT17 everywhere on the phase box.

## 6. Smooth selector, full tails, and exact actual reward

Let
\[
 H_g(v,w)=\frac{|w|^2}{1+|w|^2}
                     \frac{g(v+w)+g(v-w)}{g(v)},\qquad
 \sup_v\int H_g\,d\nu\le C_g.
\]
On the phase box, \(S_*\ge cD^{-8}\) by RGT8--9 and the preserved
relative margins. Set \(a=(\ell+u)/2\), \(d=(u-\ell)/2\).
The interval margin is equivalent to
\[
 |aA_*-I_*|\le(d-\epsilon_*)S_* .
\]
Choose \(b_D>0\), of size at most a fixed constant times \(D^{-8}\),
so that for
\[
 B_*=\int D_*\tanh(D_*/(b_DH_g))\,d\nu
\]
one has \(B_*\ge(1-\epsilon_*/(2d))S_*\).
This follows from
\(0\le S_*-B_*\le Cb_DC_g\), including the full tails.
Define
\[
 q_{N,D}^{\rm sel}
   =a-\frac{aA_*-I_*}{B_*}\tanh(D_*/(b_DH_g)).              \tag{RGT22}
\]
It is original-even, lies in the same fixed interval \([\ell,u]\),
and satisfies \(\int q_{N,D}^{\rm sel}D_*d\nu=I_*\) exactly.

Use a smooth time-position cutoff \(\chi_D\) supported inside
\(I_0\times B_{\delta_xD}\), equal to one on a neighborhood of the
support of \(\theta_D\). Glue
\[
 q_{N,D}=1+\chi_D(q_{N,D}^{\rm sel}-1)
\]
inside that box and set it equal to one elsewhere.
Where \(\chi_D\) transitions, \(\theta_D\) and its derivatives vanish.
Both rows solve the same baseline equation there, so interpolation
is exact. The full field satisfies
\[
 (\partial_t+v\cdot\nabla_x+L_{q_{N,D}}^g)P_{N,D}
       =-a(t)\psi_D(x),\qquad P_{N,D}(T_2)=0.               \tag{RGT23}
\]

The \(b_D\) parameter can tend to zero; derivative bounds are not
claimed uniform in \(D,N\). At every finite stage, paired small
Taylor estimates and the full \(H_g\) integrable domination give
bounded phase derivatives and scaled small-mark derivatives.
The large natural operator has finite full rate and bounded
individual phase derivatives. NLA4 therefore constructs the
actual conservative natural law. Bounded Dynkin identifies
\[
 P_{N,D}(t,z)=E^{g,N,D}_{t,z}
       \int_{\max(t,T_1)}^{T_2}a(s)\psi_D(X_s)\,ds .          \tag{RGT24}
\]
Thus \(U_{N,D}=P_{N,D}\). The field, reward and law in the final
construction are the same objects, not the comparison baseline.

## 7. Gray receiving energy

Choose ONE smooth bounded \(\Phi\) with bounded derivative and
\(\Phi'=1\) on a neighborhood of the fixed interval
\([a_g,b_g]\). Such a function may be flattened near zero and one.
At every terminal cell in the remote root, when \(\theta_D=1\),
both receiving values are in this interval, so
\[
 |\Phi(U(v'))-\Phi(U(v))|=|U(v')-U(v)|.
\]
The terminal-cell Hessian is \(s_NM\) plus a uniformly bounded
baseline remainder. NSL7's reflection and seminorm argument gives
unweighted cell-pair energy at least \(cr^6G^N\).
Here \(g(v),g(v')\) are comparable to \(D^{-4}\), so
\[
 \inf_{t\in J,\ |x|\le\delta_xD/4}
       \int\eta(v)\Gamma_{q_{N,D}}^g\Phi(U_{N,D})(t,x,v)\,dv
                       \ge cD^{-8}G^N.                    \tag{RGT25}
\]
Every other receiving pair is retained with nonnegative energy.

There is no claim that a fine pair crosses a fixed positive
value gap \(b-a\). The lower bound uses a smooth transform with
nonzero derivative in a gray interval, not the indicator of
a jump from below one level to above a separated second level.

## 8. Actual population, all future work, and the choice of D

Reserve the common genuine natural reset \(a_*\eta\) by taking
the scalar amplitude of \(g\) small enough under the fixed
original lower bound. This changes neither \(Q^g\) nor \(\eta\).
Start from the genuine product birth \(X=0,V\sim\eta\).

By RGT4,
\[
 \sup_{N,D}E\int_0^{T_2}|V_s|^4ds<\infty,\qquad
 \sup_{N,D}E\sup_{s\le T_2}|X_s|^4<\infty.                 \tag{RGT26}
\]
The initial expectation of \(1/g\) is finite since
\(\int\eta/g=(\int g)/(\int g^2)<\infty\).
No absolute density or reference population is used.

Let \(Y_{N,D}\) be RGT1's unscaled future reward. Since
\(\psi_D(x)\le |x|^2/D^2\),
\[
 EY_{N,D}^2\le CD^{-4},\qquad EY_{N,D}\le CD^{-2}.            \tag{RGT27}
\]
For the actual reset count, its constant compensator gives
\(EC_{T_2}=a_*T_2\) and
\(EC_{T_2}^2=a_*T_2+(a_*T_2)^2\); no future-path independence
is needed. Cauchy--Schwarz yields
\[
 E[(1+C_{T_2})Y_{N,D}]\le CD^{-2}.                         \tag{RGT28}
\]
The same-law compensation identity then pays the literal
pre-reward receiving fidelity for \(I=0\) by \(CD^{-2}\).

Use the accumulated-reward martingale
\[
 M_t=U_{N,D}(t,Z_t)+
           \int_{T_1}^{t\wedge T_2}a(s)\psi_D(X_s)\,ds
       =E[Y_{N,D}\mid\mathcal F_t],
\]
where the accumulated term is zero before \(T_1\).
Its jumps are exactly the jumps of \(U_{N,D}\).
The ordinary square identity gives future work at most \(CD^{-4}\).
The actual count-times-square formula has the nonnegative receiving
square of the FULL martingale, as in NSM18. Therefore
\[
 E\int_0^{T_2}(1+C_t)\Gamma_{q_{N,D}}^gU_{N,D}(t,Z_t)\,dt
       \le EY_{N,D}^2+E[C_{T_2}Y_{N,D}^2]\le CD^{-2}.        \tag{RGT29}
\]
The terminal-count variant follows from its exact conditional
compensator. Since \(\Gamma\Phi(U)\le\|\Phi'\|_\infty^2\Gamma U\),
the same future-work bound holds for the smooth gray transform.

RGT26 also gives a fixed \(R<\infty\) with
\[
 \inf_{N,D}P(\sup_{t\le T_2}|X_t|\le R)\ge1/2 .
\]
For all large \(D\), this fixed parent compact lies inside
\(|x|\le\delta_xD/4\), where \(\theta_D=1\) on \(J\).
Integrating RGT25 over this SAME actual parent event proves
\[
 E\int_J a_*\int\eta(v)
       \Gamma_{q_{N,D}}^g\Phi(U_{N,D})(t,X_t,v)\,dv\,dt
                       \ge cD^{-8}G^N.                    \tag{RGT30}
\]

Finally choose
\[
 D_N=D_0G^{N/16}
\]
with one sufficiently large fixed \(D_0\). Then RGT30 is at least
\(cD_0^{-8}G^{N/2}\), while RGT28--29 are at most
\(CD_0^{-2}G^{-N/8}\). This proves RGT1--3 at one fixed row
interval and one fixed source-to-reward gap, without reward
amplitude scaling.

## 9. Scope and review obligations

This invalidates a proposed general receiving-energy payment for
\(\Gamma\Phi(U)\) based only on actual future spatial time-average
harmonicity, fixed-gap genuine product sources, and one-color
ordinary/count-weighted near-bit budgets, even when \(\Phi\)
is flattened near both bits. The receiving blowup is truly gray.

The nondegenerate native TWO-color coarse face is still absent.
The fixed separated-level crossing cost is also not refuted.
Those distinctions are substantive. The actual target remains
unresolved; this construction has bounded transport and is
consistent with the positive Holder restrictions in FHT/BTG.

Load-bearing internal sources:
LRE b236402da3c40756ede72334e86e9a4ebb00fbf1;
LGE 8f0e79b4f119ce51ba5e1417e47cfb0fef3a5d2b;
NSL 062422cb4a09e759f25a905a9e900e4c6cd6970e;
NSM d1f525f036e9748beae35ca0737cdaa502488983;
NLA a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
The new remote relative-tail estimates, overlapping attainable
interval proof, spatial cutoff scaling, and exact Lyapunov/count
calculation are given in this note.

The parent suggested using the same remote receiving channel to
pay exterior margins and flagged the potential intermediate-size
gap. The author supplied the radial rare reward and the explicit
interval inequalities covering that gap. A separate-agent audit
is requested, with particular attention to RGT7--10, RGT15,
RGT18--22, and the same-law moment and counted-work identities.

