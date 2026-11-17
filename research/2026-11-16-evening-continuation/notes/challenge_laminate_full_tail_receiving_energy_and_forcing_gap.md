# A multiscale full-tail receiving-energy calibration, and the exact harmonicity gap

Date: 2026-11-16 UTC. Author: /root/challenge_geometry.
Identifier: LRE26, version 1.
Status: complete auxiliary construction candidate; independent audit requested.

This note constructs smooth ORIGINAL even stable rows at ONE fixed
fractional order and ONE fixed contrast, with bounded smooth profiles
whose literal Student-product receiving energy diverges. The profiles
are harmonic on a fixed interior velocity ball for the SAME natural
ground-transformed row and have uniformly bounded global forcing.

After a small amplitude rescaling, the actual full process has vanishing
ordinary and count-weighted future jump work, vanishing one-color live
and receiving fidelity, but divergent instantaneous receiving energy.
This is a dynamic original-law calibration, not a replacement snapshot.

It is NOT an obstruction to NLA's exact fixed-future spatial harmonic
field. The global forcing is small but nonzero, and there is only one
near-bit color. Section 9 isolates those missing premises.

## 1. Statement and notation

Fix \(d=3\), \(0<\sigma<2\), and a fixed Student ground
\[
 g(v)=c_g\langle v\rangle^{-3-\sigma},\qquad
 Z=\int g^2,\qquad \eta=g^2/Z,\qquad
 \nu_\sigma(dw)=|w|^{-3-\sigma}\,dw .
\]
There are constants \(0<\lambda<\Lambda<\infty\), a fixed
\(\varepsilon>0\), \(C<\infty\), \(G>1\), and smooth functions
\(0\le W_N\le1\), with smooth original rows
\[
 q_N(v,w)=q_N(v,-w),\qquad \lambda\le q_N\le\Lambda,             \tag{LRE1}
\]
such that the canonical natural generator satisfies
\[
 L_{q_N}^{g}W_N=0\quad\hbox{on }B_\varepsilon,\qquad
 \|L_{q_N}^{g}W_N\|_\infty\le C,                               \tag{LRE2}
\]
while
\[
 \mathcal E_N
 =\int\eta(v)\int q_N(v,w)\frac{g(v+w)}{g(v)}
                  |W_N(v+w)-W_N(v)|^2\,\nu_\sigma(dw)\,dv
 \ge cG^N.                                                   \tag{LRE3}
\]
Every physical mark is retained. Harmonicity is asserted only on
\(B_\varepsilon\); the bounded cutoff is not claimed to be globally
harmonic.

All derivatives and scaled mark derivatives required for the NLA
fixed-stage construction are finite individually in \(N\). No such
norm is claimed uniform. The rows are independent of time and position,
so the kinetic continuation is obtained by \(X'=V\).

The constants may depend severely on \(\sigma\), the chosen template,
and the fixed ground. They do not depend on \(N\).

## 2. External finite-template input and provenance

The one input is the finite smooth amplification template in Lemma 3.1
of Nam Q. Le, Qi Sun, and Hung V. Tran,
*Unbounded variation solutions for uniformly elliptic equations in
nondivergence form in dimension three*, arXiv:2608.13380, v1,
13 August 2026. The author-uploaded v1 was inspected through its complete
public text, especially Lemmas 2.3 and 3.1 and equations (23)--(27):
[author-uploaded paper](https://www.researchgate.net/publication/412248949_Unbounded_variation_solutions_for_uniformly_elliptic_equations_in_nondivergence_form_in_dimension_three).
The arXiv record lists a later v2; no v2-only assertion is imported.

Here is the exact finite input used. Put \(Q=(-1/2,1/2)^3\),
\(M=\operatorname{diag}(-1,1,1)\),
\[
 \kappa=63/2000000,\qquad
 \phi=\frac{3^{12}7^3}{2^{36}5^6}.
\]
For any fixed sufficiently large \(c\), a smooth \(V\in C_c^\infty(Q)\)
and finitely many disjoint child cubes \(Q_\nu\Subset Q\) exist with
side \(\rho=\kappa/\sqrt c\), total volume at least \(\phi\), and
\[
 M+D^2V\ \hbox{uniformly indefinite on }\overline Q,\qquad
 M+D^2V=-cM\ \hbox{near each }\overline{Q_\nu}.                  \tag{LRE4}
\]
Also \(\|V\|_\infty\le1/300\).
No local PDE theorem is used below beyond this finite geometric input.

The lower eigenvalue magnitudes and derivative bounds needed below
are obtained by compactness of this ONE fixed smooth template. The
source's local-split proof retains opposite transverse diagonal signs
after localization, which verifies the indefinite condition. Its exact
numerical ellipticity exponent is not needed here.

Choose \(c\) once so that
\[
 D:=c\rho^{2-\sigma}>1,\qquad
 c\rho>1,\qquad
 G:=\phi c^2\rho^{4-\sigma}
   =\phi\kappa^{4-\sigma}c^{\sigma/2}>1.                        \tag{LRE5}
\]
This is possible for every fixed \(\sigma>0\). In fact the last
inequality implies the first two for \(0<\sigma<2\).
There is no passage \(\sigma\uparrow2\).

For a concrete arithmetic check, the source choice \(c=2^{75}\) at
\(\sigma=7/4\) gives \(G>700\). The exact certificate is
\[
 G^8=\phi^8\kappa^{18}c^7>700^8.
\]
This was checked by integer/rational arithmetic, not a floating-point
parameter search. The construction does not require this numerical
specialization.

## 3. Repeated copies of one template

Let \(\mathcal Q_0=\{Q\}\), and generate \(\mathcal Q_{k+1}\) by
the same scaled child configuration in every cube of \(\mathcal Q_k\).
Every generation-\(k\) cube has side \(r_k=\rho^k\), and their total
volume is at least \(\phi^k\). Write
\[
 s_k=\tfrac12(-c)^k,\qquad f_0(y)=\tfrac14 y\cdot My,
\]
\[
 f_N=f_0+\sum_{k=0}^{N-1}F_k,\qquad
 F_k(y)=\sum_{Q'\in\mathcal Q_k}
             s_kr_k^2 V((y-y_{Q'})/r_k).                      \tag{LRE6}
\]
The supports in each generation are disjoint. By induction,
\(D^2f_k=s_kM\) on a neighborhood of every generation-\(k\) cube.

Fix a smooth cutoff \(\chi=1\) on \(B_2\), supported in \(B_3\).
Since all perturbations lie in \(Q\), the bounded profile is
\[
 F_N^\circ=\chi f_0+\sum_{k<N}F_k.
\]
For \(j=0,1,2,3\),
\[
 \|D^jF_k\|_\infty\le C_V|s_k|r_k^{2-j},\qquad
 \|F_N^\circ\|_\infty\le C_0.                                \tag{LRE7}
\]
The second bound follows from \(cr_k^2/r_{k-1}^2=c\rho^2=\kappa^2<1\).
Increase \(C_0\) once if necessary and set
\[
 u_N(y)=\frac{F_N^\circ(y)+C_0}{2C_0}\in[0,1].                \tag{LRE8}
\]

There is a fixed \(\eta_0>0\) such that BOTH the support of \(V\) and
all closed child cubes lie at distance at least \(\eta_0\) from
\(\partial Q\). This uses only finite compact containment in LRE4.
Every later descendant perturbation in a cube is consequently
contained in its \(\eta_0\)-interior.

For \(y\in B_{7/4}\), choose the largest \(k<N\) for which \(y\)
belongs to an OPEN cube of \(\mathcal Q_k\). If there is none, put
\(k=-1\). Boundary points excluded from an open child are handled
at their preceding generation. For \(k\ge0\), no perturbation of
generation \(j>k\) is nonzero in
\[
 B_{\eta_0 r_{k+1}}(y).
\]
Indeed \(y\) lies outside every generation-\(k+1\) cube, and all
such future supports lie in their fixed interior collars. This
also controls future cubes in other branches. When \(k=-1\), the
same assertion uses the root scale \(r_0=1\).

On this neighborhood the final function equals its finite prefix.
Compactness of the fixed template, together with the geometric sums
in LRE7 and \(c\rho>1\), supplies constants \(h_0,H_0,H_1>0\) such that
\[
 \lambda_{\max}(D^2F_N^\circ(y))\ge h_0|s_k|,\qquad
 \lambda_{\min}(D^2F_N^\circ(y))\le-h_0|s_k|,
\]
\[
 |\nabla F_N^\circ|\le H_0|s_k|r_k,\quad
 |D^2F_N^\circ|\le H_0|s_k|,\quad
 |D^3F_N^\circ|\le H_1|s_k|/r_k                           \tag{LRE9}
\]
on a possibly smaller fixed relative neighborhood, except that the
eigenvalue inequalities are first at \(y\). For \(k=-1\), interpret
\(|s_k|=1/2,r_k=1\) and use the unchanged quadratic on \(B_{7/4}\setminus Q\).
The third-derivative bound on the prefix follows from summing
\(|s_j|/r_j\), \(j\le k\); later derivatives are absent locally.
No lower bound on a vanishing Hessian is being assumed.

Choose a fixed \(\tau>0\) smaller than \(\eta_0\rho/2\) and than the
Hessian-variation threshold from LRE9. There are positive and negative
angular cones, each with a fixed positive solid angle, such that
for \(0<|w|<\tau r_k\),
\[
 \delta_w^2u_N(y)\ge a|s_k||w|^2\quad\hbox{on the positive cone},
\]
\[
 \delta_w^2u_N(y)\le-a|s_k||w|^2\quad\hbox{on the negative cone}.
                                                                    \tag{LRE10}
\]
This follows by selecting eigenvector cones for the two opposite
eigenvalues, then using the \(D^3\) bound. Constants absorb \(2C_0\).

## 4. Full increment tails, including every later generation

For any smooth bounded \(H\),
\[
 \int|\delta_w^2H(y)|\,\nu_\sigma(dw)
 \le C_\sigma \|D^2H\|_\infty^{\sigma/2}
                    \|H\|_\infty^{1-\sigma/2},
\]
by splitting the bound
\(\min(\|D^2H\|_\infty|w|^2,4\|H\|_\infty)\).
Applied to \(F_j\), this costs
\[
 C|s_j|r_j^{2-\sigma}=C D^j.
\]
For the prefix \(j\le k\), summation is at most
\(C|s_k|r_k^{2-\sigma}\) because \(D>1\). The fixed cutoff quadratic
adds only a structural constant.

For \(j>k\), \(F_j(y)=0\) and all its support is at distance at least
\(\eta_0r_{k+1}\) from \(y\). Therefore
\[
 \int|\delta_w^2F_j(y)|\,\nu_\sigma(dw)
 \le C\|F_j\|_\infty r_{k+1}^{-\sigma}.
\]
Summing the amplitudes, rather than their derivative norms, gives
\[
 \sum_{j>k}\int|\delta_w^2F_j(y)|\,d\nu_\sigma
 \le C r_{k+1}^{-\sigma}
            |s_{k+1}|r_{k+1}^2\sum_{\ell\ge0}\kappa^{2\ell}
 \le C|s_k|r_k^{2-\sigma}.                                  \tag{LRE11}
\]
The constant includes \(c\rho^{2-\sigma}\), which is fixed.
For \(k=-1\), use the root collar and the summable total amplitudes.
At \(k=N-1\) there is no future term.

Thus the COMPLETE positive and negative increment masses
\[
 P_N(y)=\int(\delta_w^2u_N(y))_+\,d\nu_\sigma,\qquad
 N_N(y)=\int(\delta_w^2u_N(y))_-\,d\nu_\sigma
\]
satisfy, for all \(y\in B_{7/4}\),
\[
 a_1|s_k|r_k^{2-\sigma}
 \le P_N(y),N_N(y)
 \le A_1|s_k|r_k^{2-\sigma}.                                \tag{LRE12}
\]
The lower bound is LRE10 integrated up to \(\tau r_k\). The upper
bound includes the entire cutoff exterior and all physical large
marks. It does not replace the full operator by a local Hessian.

## 5. The SAME ground row: a fixed small spatial scaling

Set \(W_N(v)=u_N(v/\varepsilon)\), where the fixed
\(\varepsilon>0\) will now be chosen small. Define the paired exact
natural increment
\[
 \mathscr D_N(v,w)
 =\frac{g(v+w)}{g(v)}[W_N(v+w)-W_N(v)]
  +\frac{g(v-w)}{g(v)}[W_N(v-w)-W_N(v)].                     \tag{LRE13}
\]
For an ORIGINAL even \(q\),
\[
 L_q^gW_N(v)=\tfrac12\int q(v,w)\mathscr D_N(v,w)\,d\nu_\sigma.
                                                                    \tag{LRE14}
\]
This identity includes the canonical natural drift. The natural row
is not declared increment-even.

On the fixed compact \(\varepsilon B_{7/4}\), the ground and all
relative derivatives are bounded. In the fine neighborhood
\(|w|\le\tau\varepsilon r_k\), LRE9 gives
\[
 |\mathscr D_N-\delta_w^2W_N|
 \le C_g|s_k|\varepsilon^{-2}
                         (\varepsilon r_k+|w|)|w|^2.
\]
To see this, subtract the two unweighted first differences:
each new factor \(g(v\pm w)/g(v)-1\) is \(O(|w|)\), and
\(|\Delta W_N|\le C|s_k|(r_k|w|/\varepsilon+
|w|^2/\varepsilon^2)\). Choose \(\varepsilon\) so this error is
less than half the positive/negative fine cone margin. The choice
is independent of \(N,k\).

The full upper bound also survives the ground. Use the exact identity
\[
 \mathscr D_N=
 \frac{\delta_w^2(gF_N^\circ(\cdot/\varepsilon))(v)
       -F_N^\circ(v/\varepsilon)\delta_w^2g(v)}
      {2C_0g(v)}.                                            \tag{LRE15}
\]
For a prefix component \(gF_j(\cdot/\varepsilon)\), its supremum is
at most \(C|s_j|r_j^2\) and its Hessian at most
\(C\varepsilon^{-2}|s_j|\). Its whole absolute increment integral
is therefore at most
\(C\varepsilon^{-\sigma}|s_j|r_j^{2-\sigma}\).
The potential term is smaller. For future components the value at
\(v\) vanishes and their support is outside
\(B_{\eta_0\varepsilon r_{k+1}}(v)\); the same amplitude sum as LRE11
applies. The denominator \(g(v)\) has a fixed positive minimum here.

Consequently the exact paired natural masses obey
\[
 a_2\varepsilon^{-\sigma}|s_k|r_k^{2-\sigma}
 \le \int(\mathscr D_N)_\pm\,d\nu_\sigma
 \le A_2\varepsilon^{-\sigma}|s_k|r_k^{2-\sigma},
 \qquad v\in\varepsilon B_{7/4}.                             \tag{LRE16}
\]
This is a full receiving-tail statement. It is not a formal local
limit of a nonlocal operator.

## 6. Smooth selection of a bounded ORIGINAL even row

Write on the compact \(K=\varepsilon\overline B_{7/4}\)
\[
 A_N(v)=\int\mathscr D_N(v,w)\,d\nu_\sigma,\qquad
 S_N(v)=\int|\mathscr D_N(v,w)|\,d\nu_\sigma .
\]
LRE16 yields a fixed \(\omega>0\) such that
\[
 |A_N|\le(1-\omega)S_N,\qquad \inf_K S_N>0.                  \tag{LRE17}
\]
The lower bound can be chosen uniform in \(N\), since \(D>1\).

For \(b>0\), set
\[
 B_{N,b}(v)=\int\mathscr D_N(v,w)
       \tanh\!\left(\frac{\mathscr D_N(v,w)}{b|w|^2}\right)
                                  d\nu_\sigma .
\]
For fixed \(N\), these continuous positive functions increase to
\(S_N\) as \(b\downarrow0\). Dominated convergence proves continuity,
and monotone uniform convergence on the compact \(K\) follows by the
elementary compactness/Dini argument. Choose one \(b_N>0\) with
\[
 B_{N,b_N}\ge(1-\omega/2)S_N \quad\hbox{on }K.
\]
Then \(C_N=A_N/B_{N,b_N}\) is smooth on a neighborhood of \(K\) and
\[
 |C_N|\le\vartheta_*:=(1-\omega)/(1-\omega/2)<1.
\]

Take a smooth \(\zeta\) equal to one on \(B_\varepsilon\), supported
in \(\varepsilon B_{3/2}\), and define
\[
 q_N(v,w)=1-\zeta(v)C_N(v)
       \tanh\!\left(\frac{\mathscr D_N(v,w)}{b_N|w|^2}\right),
                                                                    \tag{LRE18}
\]
with value one outside the cutoff region. It is smooth across that
region, even in \(w\), and lies in
\([1-\vartheta_*,1+\vartheta_*]\). By construction
\(\int q_N\mathscr D_N=0\) on \(B_\varepsilon\), proving the first
part of LRE2.

All fixed-\(N\) phase derivatives and scaled mark derivatives are
bounded. Near \(w=0\), the paired increment and its phase derivatives
are \(O_N(|w|^2)\); division by \(|w|^2\) has bounded angular/scaled
derivatives. At large \(w\), the Student ratios and fixed compact
phase cutoff provide the corresponding bounds. The denominators
are separated from zero on the required phase compact.

For the global source bound, outside \(B_\varepsilon\) every
perturbation is separated from the evaluation point by the fixed
distance \(\varepsilon(1-\sqrt3/2)>0\). The complete natural rate
above any fixed mark radius is uniformly bounded for a Student
ground and an original row in \([\lambda,\Lambda]\). Thus
\[
 \sum_j |L_{q_N}^g F_j(\cdot/\varepsilon)(v)|
       \le C_\varepsilon\sum_j\|F_j\|_\infty\le C .
\]
The fixed cutoff quadratic has a uniform generator bound from its
bounded derivatives, the bounded canonical drift, and the full
large-mark rate. Inside \(B_\varepsilon\) the generator is zero.
This proves the second part of LRE2.

The same argument with \(g=1\) gives ORIGINAL local nonlocal-harmonic
profiles, without the natural transform. For that version the large
stable mass is used directly. The natural version above is the one
used next.

## 7. Literal receiver energy grows at fixed fractional order

On each generation-\(N\) cube of side \(r_N\), the unscaled function
\(f_N\) is a quadratic with Hessian \(s_NM\), plus an affine term.
For the unit centered cube \(Q\), the mixed quadratic/linear term in
\[
 \iint_{Q\times Q}
 \frac{|A(y\cdot My-z\cdot Mz)+b\cdot(y-z)|^2}
      {|y-z|^{3+\sigma}}\,dy\,dz
\]
integrates to zero under \((y,z)\mapsto(-y,-z)\). The pure quadratic
integral is a fixed strictly positive finite number. It is finite
because \(0<\sigma<2\). Scaling therefore gives, uniformly over the
affine term,
\[
 [f_N]_{H^{\sigma/2}(Q')}^2
       \ge c_\sigma s_N^2 r_N^{7-\sigma}.
\]
Sum over the disjoint generation-\(N\) cubes, whose total volume is
at least \(\phi^N\):
\[
 [F_N^\circ]_{H^{\sigma/2}(Q)}^2
 \ge c_\sigma c^{2N}r_N^{4-\sigma}\phi^N
 =c_\sigma G^N.                                             \tag{LRE19}
\]
The fixed normalization and scaling contribute only
\((2C_0)^{-2}\varepsilon^{3-\sigma}\).

On the resulting compact velocity cubes, \(g(v)g(v+w)\) has a fixed
positive lower bound and \(q_N\ge\lambda\). Since
\[
 \eta(v)Q_N^g(v,w)
       =Z^{-1}q_N(v,w)g(v)g(v+w),
\]
the genuine full receiving energy dominates those within-cube
pairs. This proves LRE3. Contributions of all other receivers
remain nonnegative and are retained.

This proves a fixed-order nonlocal energy obstruction. The original
\(g=1\) version supplies bounded classical, locally harmonic profiles
for a full even kernel; their fractional energy has no
ellipticity-only bound. It does not contradict a sufficiently small
positive Hölder exponent.

## 8. A genuine product-source process with small future work

NLA4's fixed-smooth-stage construction applies to LRE18 and its
natural ground transform: the original lower/upper bounds, bounded
individual phase derivatives, scaled mark bounds, full large tails,
and canonical drift hypotheses have just been checked. Thus an
actual conservative natural law exists for every \(N\).

Choose the structural amplitude of the ground small enough to mark
the usual genuine product channel inside the common original lower
bound. Its natural rate is one fixed \(a_*>0\), with receiver \(\eta\).
This changes neither \(Q_N^g\) nor \(\eta\), since a scalar multiplier
of \(g\) cancels in both. Let \(C_t\) count these actual resets after
one genuine product birth; its compensator is \(a_*t\).

Put
\[
 a_N=G^{-N/4},\qquad U_N=a_NW_N,\qquad I=0.
\]
Then \(0\le U_N\le a_N\) and
\(\|L_{q_N}^gU_N\|_\infty\le Ca_N\). Therefore all ordinary and
literal receiving absolute bit-zero fidelities, including their
counted versions on a fixed finite horizon, tend to zero.

Let \(\Gamma_N U_N\) be the COMPLETE natural jump-square density.
The actual square formula gives
\[
 E\int_0^H\Gamma_NU_N(V_t)\,dt
 =E[U_N(V_H)^2-U_N(V_0)^2]
       -2E\int_0^H U_NL_{q_N}^gU_N(V_t)\,dt
 \le C_Ha_N^2.                                               \tag{LRE20}
\]
This works from every initial law. Individual smoothness justifies
localization; the final bound contains no individual derivative.

The reset product formula is equally explicit:
\[
 E[C_HU_N(V_H)^2]
 =E\int_0^H C_{t-}(2U_NL_{q_N}^gU_N+\Gamma_NU_N)\,dt
    +a_*\int_0^H\int\eta(v)U_N(v)^2\,dv\,dt .
\]
At a reset, the last contribution uses the TRUE receiving square.
Its sign is nonnegative, so
\[
 E\int_0^H(1+C_t)\Gamma_NU_N(V_t)\,dt\le C_Ha_N^2.             \tag{LRE21}
\]
Also \(E[C_H\mid\mathcal F_t]=C_t+a_*(H-t)\), so the same bound
holds with a terminal-count weight in place of the adapted count.

By contrast, at EACH genuine product birth the conditional expected
instantaneous receiving energy is
\[
 \int\eta(v)\Gamma_NU_N(v)\,dv
       =a_N^2\mathcal E_N\ge cG^{N/2}\longrightarrow\infty.    \tag{LRE22}
\]
Since the row and field are time/position independent, integration
against any actual parent source on a fixed time strip multiplies
this number by its true finite source mass. The product source is
not resampled from a reference spatial law. Every later jump and
every exit continues in the actual law. The expected count-weighted
future work nevertheless tends to zero by LRE21.

Thus small receiving fidelity, small ordinary/count-weighted work,
and a small GLOBAL bounded forcing cannot alone imply a uniform
fresh receiving-energy trace. Exact harmonicity may still change
the conclusion.

## 9. The exact NLA obligations still absent

There are two missing native premises.

First, \(U_N\) is only locally harmonic. Its global generator is
small, but nonzero. If one defines the ACTUAL fixed-gap harmonic
field from the velocity terminal reward
\[
 \widetilde U_N(t,v)=P_{t,H}^{g,N}U_N(v),
\]
then the exact actual Duhamel identity is
\[
 \widetilde U_N(t)-U_N
       =\int_0^{H-t}P_{0,r}^{g,N}(L_{q_N}^gU_N)\,dr,
 \qquad \|\widetilde U_N-U_N\|_\infty\le C_Ha_N.               \tag{LRE23}
\]
That supremum bound does NOT preserve the growing receiving energy:
the fine profile amplitudes are much smaller still. No receiving
Sobolev bound on the correction in LRE23 has been established.
The divergent trace of \(U_N\) cannot be assigned to
\(\widetilde U_N\) without such an estimate.

Second, the native reward is a common fixed later SPATIAL reward,
and the native coarse face contains two nondegenerate colors with
the original birth record. Here the calibration has only the
bit-zero population. A velocity payoff, stopped-exit payoff, or
one-color small field does not satisfy those additional premises.

The remaining adversarial task is therefore precise: preserve a
large part of LRE22 after the ACTUAL correction in LRE23, and then
realize the required common future spatial reward and two-color
face. Neither step is claimed. Conversely, a positive native trace
proof must use these missing premises, rather than only bounded
forcing, product fidelity, and the ordinary future bracket.

## Audit requests and source bindings

Review should reconstruct (i) the last-active-generation collar at
boundary points and across other branches; (ii) the future AMPLITUDE
sum in LRE11, as distinct from a divergent derivative sum; (iii) the
fixed small scaling for the exact natural increment; (iv) smooth
positive row selection on an interior compact; (v) the full-tail
global source bound; and (vi) the actual count-times-square identity.

The finite template is the only external mathematical input. Its
primary author-uploaded v1 and the proof sections were inspected as
specified in Section 2; the entire later v2 was not retrieved.
For the actual process and Student estimates, the exact internal
input is NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, especially
NLA3--4 and its complete-tail bounds. No arbitrary Borel-row
construction is asserted. The exact target remains unresolved.
