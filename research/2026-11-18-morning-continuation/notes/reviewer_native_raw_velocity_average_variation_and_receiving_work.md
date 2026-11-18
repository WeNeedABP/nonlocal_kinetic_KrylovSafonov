# True sender variation and physical first-stage receiving work for a raw velocity average

**NVA29 v2, 18 November 2026.** In the scalar BSH28 sharp populations, and separately the fixed-rate SBR28 populations rebuilt on their own row, a single barrier-free average of the classical field predicts its original birth color from the true ordinary-time position. The same observable has divergent signed material variations on the true compact sender paths of those populations, quantitatively at rate \(\alpha^{-\kappa/(1-\kappa)}\). This gives a divergence at genuine marked receiving points on any prescribed transition height strip. The incoming transport velocity and the actual postvelocity at those marks must be distinguished. The calculation uses the conditional crossing Frostman bound of CHZ29 and does not give an upper bound from the original curvature reservoir.

Use a common fixed positive strip \(I_*\), two genuine original own-color laws \(P_i\), their original bounded stopped deterministic hinges \(a_i\in[0,d_h]\), and classical raw field \(W_j\). Write \(X'=V\) in the physical running orientation of BSH28. Initial phases lie in the original bounded set with both birth colors of fixed positive mass. The compact preparation of TMS29 may be run directly on these original laws, by genuine PKE29 steering and the conditional maximal estimate for any admissible row. Fix a bounded receiving interval \(J'\) of positive length, a nonnegative smooth probability density \(\chi\) compactly supported therein, and two separated compact sending velocity intervals \(U_0,U_1\) strictly above and below \(J'\), respectively. On independent events \(G_i\) of fixed positive probabilities the two paths in \(I_*\) have velocities in the interiors of the respective \(U_i\), stay in a fixed compact through this strip, and their spatial difference crosses zero with fixed signed endpoint margins. It is strictly increasing there, with derivative between fixed positive constants almost everywhere. The events can depend on their own full path. All these compact successful histories lie strictly inside the native stopped boxes for large \(j\). Fix slightly larger compact gates for comparing mark rates.

For any \(0<u_0<u_1<1\), choose a smooth nondecreasing \(\psi\) equal to zero on \((-\infty,u_0]\) and to one on \([u_1,\infty)\). Set
\[
             g_j(t,x)=\int_{J'}\chi(u)\psi(W_j(t,x,u))\,du.
 \tag{1}
\]
It takes values in \([0,1]\) and has ordinary continuous first derivatives on the relevant interior compact. All work statements below can use this same scalar function for both populations.

## Exact spacetime color proxy from the original bracket

At every receiving phase,
\[
       |\psi(W_j(t,x,u))-i|\le C_{\psi,d_h}(d_h-a_i(t,x,u)).
\]
For \(i=0\), a positive \(\psi\) requires \(W_j>u_0\); the active deficit equals \(W_j+B_j\ge u_0\), and the inactive deficit is \(d_h\). For \(i=1\), a nonzero \(1-\psi\) requires \(W_j<u_1\); the active deficit is \(1-W_j+B_j\ge1-u_1\). Both shifted constructions have \(B_j\ge0\). For each live compact original sending state, the true outgoing density \(K_i(t,x,v,u)\) dominates \(c\chi(u)\). The squared triangle bound around its own sending hinge gives
\[
 \begin{split}
 \int\chi(u)|\psi(W_j(t,x,u))-i|^2du
       &\le C\big[(d_h-a_i(t,x,v))^2+\Gamma_{q_i}(a_i)(t,x,v)\big].
 \end{split}                                                        \tag{2}
\]
The ordinary own sending deficit has expectation \(O_H(\alpha)+o_j(1)\) from the original bounded submartingale and initial error, and the full left-to-right physical square bracket has the same ordinary-time budget by BSH13 or SBR18. Integrating (2) under any live fixed compact sender gate and using Jensen proves
\[
  E_i\int_{I_*}{\bf1}_{\rm live,compact}
            |g_j(t,X_t)-i|^2dt\le C\alpha+o_j(1).                   \tag{3}
\]
The preaveraged left side of (2) obeys this bound as well. In particular, if \(\mu_i\) are the genuine gated ordinary \((t,X_t)\) measures of the two native colors, their unblurred common mass satisfies \((\mu_0\wedge\mu_1)(I_*\times\mathbb R)\le C\alpha+o_j(1)\). Indeed \(|g|^2+|1-g|^2\ge1/2\) everywhere. These are true compact sender occupations and do not require absolute continuity.

## Trace on a true crossing and material work along the original paths

On \(G_0\times G_1\) let \(S\) be the unique crossing of the continuous positions inside the prepared strip. Conditional on the complete path \(\omega_i\in G_i\), integrate over the independent successful opposite path to get the subprobability \(\nu^i_{\omega_i}(dt)\) of \(S\). For each interval \(L\subset I_*\) of width \(h\),
\[
                      \nu^i_{\omega_i}(L)\le C h^\kappa,            \tag{4}
\]
where \(\kappa\in(0,1)\) is the warmed scalar position exponent, uniformly over both original rows. If crossing occurs in \(L\), the two positions at its deterministic midpoint differ by at most \(2Mh\) from their bounded velocities. WRC29 applied to the opposite unchanged law at this midpoint gives (4) for every fixed own successful path. It also follows by running CHZ29's conditional crossing argument directly on the original rows. The bounded original spatial speeds and strict crossing margins are sufficient; there is no change to either birth-color law during this argument.

Put \(f_i(t)=g_j(t,X_t^i)\) on the true paths in \(G_i\) and \(\nu^i_{\omega_i}=0\) on their complement. At the contact \(f_0(S)=f_1(S)\), whence
\[
          \sum_i E_i\int |f_i(t)-i|^2 d\nu^i_{\omega_i}(t)
                       \ge \tfrac12 P_0(G_0)P_1(G_1)>0.             \tag{5}
\]
Partition \(I_*\) into cells of width \(h\) (with \(h\) chosen by equal division). In a cell the value \(|f_i(t)-i|^2\) is bounded by its ordinary cell average plus twice the variation of \(f_i\) on that cell. Apply (4) to both terms and sum, using (3) on the compact successful paths. This yields
\[
 c\le C h^{\kappa-1}(\alpha+o_j(1))+
         C h^\kappa\sum_i E_i[{\bf1}_{G_i}\operatorname{Var}_{I_*} f_i].
\]
Choose a cell width comparable to a sufficiently large fixed multiple of \(\alpha^{1/(1-\kappa)}\) and take \(j\to\infty\) at fixed \(\alpha\). Since \(|f_i|\le1\), each path's net change is at most one in absolute value. Thus for either sign
\[
 \liminf_{\alpha\downarrow0}\alpha^{\kappa/(1-\kappa)}
 \liminf_{j\to\infty}\sum_i E_i{\bf1}_{G_i}
     \int_{I_*}[(\partial_t+V_t^i\partial_x)g_j(t,X_t^i)]_\pm\,dt>0 .
 \tag{6}
\]
The chain rule holds on each successful compact Lipschitz position path. Both signed lower bounds concern these original sender populations. No sampling density on Lebesgue phase space is used.

For \(1\le p<\infty,\ 0<\theta<1,\ p\theta>1-\kappa\), the analogous fractional estimate is
\[
 \liminf_{\alpha\downarrow0}
 \alpha^{\theta/(1-\kappa)-1/p}\liminf_{j\to\infty}
 \sum_i\left(E_i{\bf1}_{G_i}
       [g_j(\,\cdot\,,X_\cdot^i)]_{W^{\theta,p}(I_*)}^{\,p}\right)^{1/p}>0.
 \tag{7}
\]
For an elementary trace proof, let \(b_i(t)=|f_i(t)-i|^2\), which is 2-Lipschitz in \(f_i\), and let \(b_{i,h}\) be its dyadic cell average at scale \(h\). Its integral against (4) is at most \(Ch^{\kappa-1}\int b_i\,dt\). At a finer scale \(l\) the difference of the averages on a child and its parent \(I\), raised to the \(p\)-th power, is bounded by \(C l^{p\theta-1}[b_i]_{W^{\theta,p}(I)}^p\) by double Jensen. Multiplying by the conditional mass \(C l^\kappa\), summing parent cells and taking the \(p\)-th root bounds that dyadic increment in \(L^p(\nu^i_{\omega_i})\) by \(C l^{\theta-(1-\kappa)/p}[f_i]_{W^{\theta,p}(I_*)}\). Sum the geometric series over \(l\le h\); the averages converge to the continuous path function. Integrate (5), take Hölder on the finite original law and use the same \(h\) (within a dyadic factor). This gives (7). The path function has no auxiliary stopping discontinuity on the selected flights.

## The quantity forced large at genuine physical marks

Expand the derivative in (6) under (1). Since \(\chi\psi'\ge0\), either signed part is bounded above by a fixed multiple of
\[
 \int_{J'}\chi(u){\bf1}_{u_0<W_j(t,X_t^i,u)<u_1}
          [(\partial_t+V^i_{t-}\partial_x)W_j(t,X_t^i,u)]_\pm\,du .
\]
The null ordinary times of velocity jumps do not affect the integral. Drop the whole-path events after this nonnegative lower bound, retaining instead the predictable live compact prehistory and \(V_{t-}^i\in U_i\), which hold on the successful histories. There \(K_i(t,X_t^i,V^i_{t-},u)\ge c\chi(u)\) on \(J'\). The separation from \(U_i\) makes this a bounded-rate region of true marks. Lévy compensation yields the same lower order \(c\alpha^{-\kappa/(1-\kappa)}\) after the sharp limits for the sum over \(i\) of
\[
 E_i\!\sum_{\substack{t\in I_*:\ \mathrm{actual\ jump}\\
        \mathrm{live,\ compact\ prehistory},\ V^i_{t-}\in U_i,\ V^i_t\in J'}}
 {\bf1}_{\{u_0<W_j(t,X^i_t,V^i_t)<u_1\}}
       [(\partial_t+V^i_{t-}\partial_x)W_j(t,X^i_t,V^i_t)]_\pm .    \tag{8}
\]
Each term is at a genuine physical receiving phase. It uses the source velocity in the material derivative, because the position traveled along the source path before considering its alternative receiving velocities. It is a rate/count sum, not an assertion that both colors jump at once.

The expected total number \(m_{j,\alpha}\) of these actual compact transition receivers, summed over the two original laws with the same mark restrictions as (8), is itself at most \(C\alpha+o_j(1)\). On the transition strip the own receiving deficit \(d_h-a_i(t,x,u)\) is bounded below by a fixed positive constant for **both** colors, using \(u_0>0\), \(u_1<1\) and the two shifted hinge definitions. Bound its square by twice the sending deficit squared plus twice the true squared hinge jump, then integrate against the actual physical kernel. The sender term costs \(O(\alpha)+o_j(1)\) because the separated marked region has a fixed upper rate; the other term is exactly part of the native bracket budget. Thus (8) forces the mean of each signed work over the normalized sum of these actual transition receipts to grow at least like \(\alpha^{-1/(1-\kappa)}\) in the same iterated limits. More generally for \(p\ge1\) the corresponding unnormalized \(p\)-th moment of the signed part is at least of order \(\alpha^{1-p/(1-\kappa)}\) by Hölder. These are conditional or moment consequences of the true original count measures, without assuming a positive probability of an intervention after a selected rare mark.

The identity \(T_{V_{t-}}W(t,x,u)=T_uW(t,x,u)+(V_{t-}-u)\partial_xW(t,x,u)\) makes the remaining mismatch explicit. Consequently (8) forces at least the same growth for the sum of the signed own postvelocity material derivative and a fixed multiple of \(|\partial_x W|\) at these actual records. On the compact, \(T_uW_j+L_{k_j^*}W_j=e_j\), \(|e_j|\le h_j\to0\), and the upper bounded even original equation row controls \([T_uW_j]_\pm\) by the opposite signed paired curvature. For any fixed mark radius, its exterior portion is uniformly bounded at these true receivers by CFM29's DFB28 tail estimate (all tested first-stage marks occur at bounded rate). Thus one may replace the summand after (8) by
\[
    C|\partial_x W_j(t,x,u)|
       + C\int_{0<|w|<r}[\delta_w^2 W_j(t,x,u)]_\mp\,d\nu(w)
\]
on the same raw transition strip, with the same growth after a bounded subtraction. This is either-sign receiver-space work or opposite signed small-mark curvature at a genuine first-stage receiver. The second integral is the full local generator integrand there, not a simultaneous second physical jump. The native single-stage ordinary bracket budget does not separately bound these terms.

## Equal ordinary-time spatial differences

On \(G_0\times G_1\), for either sign and every \(0<r<r_0\), the total ordinary duration with \(r<\pm(X_t^0-X_t^1)<2r\) is between \(c r\) and \(C r\), by the bi-Lipschitz position difference and endpoint margins. On each such shell include a shared \(u\) sampled with \(\chi(u)du\). Bad near-color receiving values from either marginal cost at most \(C r^\kappa(\alpha+o_j(1))\) in joint time/path/velocity mass. Indeed at each fixed \(t,u,\omega_i\), the opposite path must lie within \(2r\) of the known \(X_t^i\), of probability at most \(Cr^\kappa\) by WRC29; the first path's ordinary wrong-receiving mass is bounded by (2) and the original compact bracket. On the remaining weight the two raw clipped colors \(\psi(W_j(t,X_t^0,u)),\psi(W_j(t,X_t^1,u))\) differ by at least \(1/2\), using wrongness threshold \(1/4\). Thus every signed shell above \(C\alpha^{1/(1-\kappa)}\) has \(\gtrsim r\) accepted mass at identical ordinary physical time and a shared physical receiving velocity. Summing shells with weight \(1/|X_t^0-X_t^1|\) gives a lower bound \(c\log(1/\alpha)-C\) for the expected squared difference under these gated product paths, after the fixed-\(\alpha\) classical limit. This spatial difference statement uses an intensity test at common velocity; (8) separately identifies an actual one-copy count.

Inputs: BSH28 `7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3`, SBR28 `9cebeda3f0951d201b2f6ed53ee7a56c8be97306`, CHZ29 `03b2a7298f719bed92f6dff2423b75fadfc082e8`, TMS29 `ecceb7add5dd02d058671d56b78946f2503f1360`, MST29 `0aa5d0a42b20eeaff0d0aa3e517be3337a78e5d0`, WRC29 `955a7ed343a99226d30e4b59a594b14b0d19e28b`, CFM29 `300da3dc9fe8ce72a4d2d010201172e3b0152c86`. The original unrestricted classical estimate remains open.
