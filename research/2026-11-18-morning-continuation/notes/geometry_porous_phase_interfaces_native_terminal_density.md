# Terminal spatial densities for infinitely many rough coefficient regions

**VPI29 v1, 18 November 2026.** Put \(S_a(x,v)=(x+av,v)\) and \(d_K((x,v),(y,u))=\max(|x-y|^{1/(1+\sigma)},|v-u|)\), with \(\sigma=2s\in(0,2)\). In the dimension and ellipticity range of the original target, consider a deterministic closed spacetime-phase interface \(\mathcal F\) with closed slices \(F_t\). Assume the following on the physical time strip.

* Every \(F_t\) is uniformly porous in \(d_K\): every ball of radius \(R\le R_*>0\) contains a ball of radius \(\eta R\) disjoint from \(F_t\), with fixed \(\eta>0\).
* For every \(t,s\) in the strip with \(|t-s|\le R_*^\sigma\), each point of \(F_t\) is at \(d_K\)-distance at most \(L|t-s|^{1/\sigma}\) from \(S_{t-s}F_s\). The hypothesis is imposed in both time directions. An identically empty interface is allowed.
* On each connected component \(U\) of the complement of \(\mathcal F\), the original even stable multiplier equals
\[
           q(t,x,v,w)=A_U(a_Ut+b_U\cdot x,v,w),\qquad
                  a_U^2+|b_U|^2=1,                                \tag{1}
\]
where each measurable even \(A_U\) has the original bounds \([\lambda,\Lambda]\). There is no bound on the number of regions and no relation between their profiles or covectors. Their identity may hold a.e. for the classical consequence. The row on \(\mathcal F\) may be arbitrary.

For the **standard original physical cutoffs** \(q_\delta=\lambda\) for \(|w|<\delta\), \(q_\delta=q\) otherwise, and a fixed normalized compact phase box with exit \(\tau\), the following terminal statement holds. For each \(T_0>0\) there is a modulus \(\omega_{T_0}(m)\to0\) such that every starting state, starting time, \(T_0\le T\le1\) in elapsed units within the strip, and Borel \(E\subset\mathbb R^d\) satisfy
\[
             \Pr(T<\tau,\ X_T\in E)\le \omega_{T_0}(|E|).            \tag{2}
\]
Constants depend only on the box, \(T_0,d,\sigma,\lambda,\Lambda,R_*,\eta,L\). The statement is uniform in every direction and in \(\delta\). It also holds for the backward convention with the physical time direction and velocity flow read consistently. Hence ordinary stopped time-position occupation has a structural uniform-integrability modulus in every normalized box. The exact original classical Euclidean Hölder estimate holds for (1) with constants depending only on \(d,\sigma,\lambda,\Lambda,R_*,\eta,L\), taking these conditions on full spacetime-phase slices through the equation domain or on a given extension with those constants.

A direct example has \(F_t=\mathbb R^d_x\times E\) for any fixed uniformly porous closed subset \(E\subset\mathbb R^d_v\). In \(d=1\), all gaps of any uniformly porous Cantor set of velocities may use unrelated affine spacetime arguments. There may be infinitely many gaps in each neighborhood of a cut point. Moving porous velocity cuts also qualify whenever their Hausdorff distance is bounded by \(L|t-s|^{1/\sigma}\). The previous [ASC](../../2026-10-28-continuation/affine_scalar_exact_holder.md) has one global affine coefficient. APOD and APT, respectively `e7a88741b6391056a79111948bcbe9cafe9cc1c4` and `dbcf69f20219b9e8b8d600dc0fae00cbe2e813c9`, obtained occupation and terminal bounds for custom physical small-mark cutoffs of a single phase. Here the warm-up uses the whole original piecewise coefficient; no phase choice or path restart is made at a true cut.

## The physical terminal bound within one good velocity ball

Suppose the whole row on a velocity ball \(D=B_r(v_*)\) is represented by one global profile of the form (1), and
\[
       |v|\le R,\qquad m\le|\ell(v)|\le M,\qquad
                  \ell(v)=a+b\cdot v \quad (v\in D).                \tag{3}
\]
Start at a known physical state and kill on leaving \(D\). Orient the orthogonal spacetime coordinate \(\zeta=\operatorname{sgn}(\ell)(at+b\cdot x)\) to increase along the path, and use the orthogonal projection \(P\) onto \((a,b)^\perp\) as the remaining \(d\) coordinates. Choose any orthonormal identification of this plane with \(\mathbb R^d\). Before exit \(d\zeta=|\ell(V)|dt\) and the arrival vector \(Y=P(t,X_t)\) has clock speed
\[
                         F(v)=P(1,v)/|\ell(v)|.
\]
The clock velocity has even row \(q_\delta/|\ell(v)|\), evaluated at the known signed clock and velocity, with bounds \(\lambda/M,\Lambda/m\). This is an actual consistent Markov velocity family up to its exit. Indeed in the global affine original cutoff, \((at+b\cdot X_t,V_t)\) evolves autonomously by the standard independent baseline/finite proposal recursion; on \(D\) its first coordinate is strictly monotone, giving the clock-time conditional restart from its current value and velocity. This argument allows the divided small-mark multiplier to depend on velocity.

The derivative of the full embedded \(F\) on a direction \(k\) is the vector
\[
    g=(0,k)/|\ell|-(1,v)\operatorname{sgn}(\ell)(b\cdot k)/|\ell|^2
                       \ \in\ (a,b)^\perp .
\]
It satisfies \(k=|\ell|(g_{\rm space}-v g_{\rm time})\), so the least singular value of \(DF\) is bounded below in terms of \(M,R\). Its first two derivatives are bounded in terms of \(m,R\) uniformly over all normalized covectors. The vector-clock theorem VCF1–2, `d2c2767aaffa207150a5a540854c49a80cc118ef`, applies to this genuinely killed ball. In particular the clock endpoint projected to \(Y\), **with its actual survival**, has a density bounded uniformly at all clock ages \(\ge m h/2\) for every fixed \(h>0\), with constants depending on \(r,m,M,R,h\) and the stable tuple. This follows by Fourier inversion of VCF1.2; the finite low frequency part costs at most the volume of its fixed ball.

By the physical path substitution \(dt=d\zeta/|\ell(V)|\le d\zeta/m\), for all nonnegative Borel physical time-position tests supported at elapsed times \(\ge h/2\) up to \(h\), the expected killed time integral is bounded by \(C(r,m,M,R,h)\) times their Lebesgue integral. Indeed the condition on physical time forces the indicated elapsed clock buffer. Integrate the clock density in \(Y\) and use the unit Jacobian of the orthogonal \((\zeta,Y)\leftrightarrow(t,x)\). For a nonnegative continuous spatial test, its time average over \([h-\epsilon,h]\) on each path has lower limit at least its value on the event \(h<\tau_D\), by continuity of \(X\). Fatou yields
\[
                     \Pr(h<\tau_D,\ X_h\in E)\le C(r,m,M,R,h)|E|   \tag{4}
\]
at **every** fixed \(h>0\). Domination on Borel sets follows from continuous tests. Thus (4) uses no density in terminal velocity, no extension beyond the time upper face, and no absolute-continuity assumption at a prescribed clock crossing.

## Dispersion before the local choice

Fix \(0<u<1\) small; constants multiplying \(u\) below are structural. At deterministic age \(s=T-h\ge T_0/2\), the original law has
\[
              \Pr(d_K((X_s,V_s),F_{t_s})\le C_*u)\le C u^\theta       \tag{5}
\]
by PKE29 `f1b52b0f6dd25d7b7d0eb6d80af70f8f3736e525`, uniformly in the deterministic physical \(t_s\). This uses the original full row before \(s\), including its arbitrary earlier crossings. Conditional starts and arbitrary given initial laws are allowed. We only require the compact phase box at this time on \(\{T<\tau\}\).

Cover the fixed phase box by \(C_Ru^{-d(2+\sigma)}\) deterministic \(d_K\) cells of diameter at most \(u/8\), and take a center \(z_c=(x_c,v_c)\) for each. Retain cells with at least one eligible point at distance \(>C_*u\) from \(F_{t_s}\). Whenever \(h\le c u^\sigma\) and \(Lh^{1/\sigma}\le u\), the moving tube
\[
   |v-v_c|<2u,\quad |x-x_c-(t-t_s)v_c|<(2u)^{1+\sigma},
                  \quad t_s\le t\le t_s+h                             \tag{6}
\]
is disjoint from the interface for \(C_*\) sufficiently large. In fact a point of \(F_t\) in (6) would lie within \(2u\) of \(S_{t-t_s}z'\) in \(d_K\) for some \(z'=(x',v')\in F_{t_s}\), by the movement hypothesis and approximation of the infimum. Then \(|v'-v_c|\le 4u\) and \(|x'-x_c|\le (2u)^{1+\sigma}+(2u)^{1+\sigma}+4hu\), giving \(d_K(z',z_c)\le C_\sigma u\). This contradicts eligibility. Tube (6) is connected and lies in a single complement component, so its covector \((a_c,b_c)\) and profile are fixed deterministically for this cell and these starting/ending times.

Choose another small parameter \(0<m<1/8\). In any retained cell discard velocities at time \(s\) with \(|a_c+b_c\cdot V_s|\le 2m\). If \(|b_c|\le1/(4(R+1))\) and \(|V_s|\le R\), this slab is empty. Otherwise WRC29's true buffered-time scalar velocity power `955a7ed343a99226d30e4b59a594b14b0d19e28b` bounds its probability by \(C_Rm^\kappa\), uniformly in orientation and offset. Therefore all discarded cells/slabs together cost at most
\[
                  C u^\theta+C_Ru^{-d(2+\sigma)}m^\kappa .           \tag{7}
\]
The covector is selected per deterministic cell; the bound does not apply an unconditional slab estimate with a path-dependent normal.

At every retained starting phase at \(s\), set \(r=\min(u,m)/8\). In \(B_r(V_s)\), (3) holds with \(m\) and a fixed upper bound. The conditional probability of a velocity excursion of size \(\ge r\) on the last interval is at most \(C h r^{-\sigma}\) by the original even stable maximal inequality. If the velocity remains in the ball, \(X_t-X_s-(t-t_s)V_s\) has size at most \(hr\); with the initial cell margins the entire path stays in (6). Couple from the actual known state to the single global affine cutoff profile of that tube using the identical additive baseline, finite proposals and acceptance uniforms. The paths agree until their first exit from the tube or the velocity ball; this uses the actual coefficient representation on all senders in (6). On the retained last flight the original event is therefore bounded by the genuine killed single-profile terminal law (4). No conditioning of the path on staying in the tube occurs in applying the upper bound.

Combining gives, uniformly in \(T\in[T_0,1]\),
\[
 \Pr(T<\tau,\ X_T\in E)\le
 C u^\theta+C_Ru^{-d(2+\sigma)}m^\kappa+C h r^{-\sigma}
             +C(r,m,R,h)|E| .                                      \tag{8}
\]
Given an accuracy choose \(u\), then \(m\), then \(h<T_0/2\), all small in that order, and finally \(|E|\) small. This proves (2) with a common nondecreasing modulus. Before any fixed positive elapsed buffer use its length as an occupation bound. Beyond it, split Borel time-position sections into those with spatial volume greater than \(\sqrt{|B|}\) and the others. Formula (2) then gives a uniform modulus tending to zero for the ordinary time-position occupation. The same argument on a buffered interval gives uniform integrability against \(d\nu(t)\,dx\) for any deterministic time probability \(\nu\), including ones with atoms, with \(|B|\) replaced by the corresponding product measure.

## Local classical transfer

Components of the open complement are countable. Choose their even Borel profiles as in (1), extended in phase and mark with the same bounds, and give the interface a bounded even representative. Jointly null changes inside the equation preserve the original equation a.e. The ordinary \(\lambda\)-baseline finite-proposal construction for \(q_\delta\) at any fixed \(\delta\) has phase-space endpoint absolute continuity at each positive physical age: after the last of the finitely many proposed excess jumps the terminal phase has independent additive kinetic stable increments with a density (XH2, `4f9f9b7dc6469c18380ea19ba3edc80bf86cf2ec`). Thus bounded stopped classical comparison uses the given coefficient as in XH4, with error \(O_f(\delta^{2-\sigma})\) after compact velocity clipping. All nested geometries use original physical time and original transport.

Kinetic translations, Galilean shifts and changes by \(r\le1\) send \(S_{t-s}\) to the same free transport in normalized variables and divide \(d_K\)-distances by \(r\). They preserve both interface hypotheses with the same constants, up to the fixed lower allowable scale \(R_*\). A single covector transforms to a single covector and may be renormalized or replaced by a constant when appropriate. Time reflection with velocity negation preserves the hypotheses. Consequently CB1–CB6 have their structural projected-occupation modulus in each physical chart for these standard cutoff laws. CB7/XH4 and the NB2 tail iteration yield the stated Euclidean Hölder estimate, including the original upper time face. Dependence on all independent time and position coordinates inside a complementary component remains outside (1).