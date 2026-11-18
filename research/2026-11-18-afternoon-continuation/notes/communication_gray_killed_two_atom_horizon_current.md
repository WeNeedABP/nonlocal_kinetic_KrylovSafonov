# GKT30 — A finite gray-killed two-atom horizon theorem on low sending heights

**18 November 2026, version 1.** Proposed complete extension of the two-atom calculation; independent audit requested. It uses the ACTUAL complete killed current directly, with no subtraction of divergent Gaussian receiving and death currents. High sending heights and general mixtures remain separate.

Sources: FHK30 `ee233e57159a010da309ca588757cce51fe0bd01`; LAB30 `537b1de9aae40b7577f352c5d6d2f5edbd1eeda6`; CFP30 `b923f61c8a0734e8bbc783a749243e33ec46aaaf`. Root requested a finite moderate-mark extraction with a legal all-mark complement.

## 1. The genuine experiment and low-height condition

Fix one physical time and two complete original records, with masses
\(\pi_i>0\), kinetic phase difference \((x,v)\), and sending modified heights \(H_i\). All these records, the actual even rows \(q_i(w)\), and every receiving height \(H_i(w)\) are the SAME for every prospective age. Assume
\[
 \lambda\le q_i(w)=q_i(-w)\le\Lambda,\qquad
 H_i(w)\ge-C_H\alpha .
 \tag{1}
\]
Use the actual exponential weight
\[
 k={1\over c\alpha},\qquad
 \bar\pi_i=\pi_i e^{-kH_i},\qquad
 \omega_0=1-p,\quad\omega_1=p,\quad0<p\le1/2.
\]
Take a COMMON folded-gray stop at \(H\ge g=\alpha A\). At this fixed sending time, a physical marked receiver survives exactly when its actual modified folded height is below \(g\); a box receiver known to lie above \(g\) is included in the gray class. No opposite-color deletion is allowed in this theorem. An opposite jump below the folded threshold survives with its original label, as in CFP.

Put
\[
 u_i(w)=-k[H_i(w)-H_i],\quad
 a_i={g-H_i\over c\alpha},\quad
 U_i={H_i+C_H\alpha\over c\alpha}\ge0.
\]
Then every actual \(u_i(w)\le U_i\), while every gray-killed receiver has \(u_i(w)\le-a_i\). Impose the explicit low-sending-height condition
\[
 \boxed{\qquad a_i-U_i-2\ge\log2,\qquad i=0,1.\qquad}
 \tag{2}
\]
For example \(H_i\le g/4\) and sufficiently large \(A\), at fixed \(c,C_H\), imply (2). No height is replaced by this threshold.

Use FHK's actual compatible covariance \(\Omega_r\), phase separation
\(L_r=(x+rv,v)\), and physical mark map \(D_rw=(rw,w)\). Define
\[
 E_r=\bar\pi_0^{1-p}\bar\pi_1^p
       \exp[-p(1-p)L_r^\top\Omega_r^{-1}L_r/2],
 \quad d_r=D_r^\top\Omega_r^{-1}L_r,
\]
and \(c_0=p,\ c_1=-(1-p)\).

## 2. Exact complete killed current and its all-mark sign

Let \(\delta_i(w)\in\{0,1\}\) be the actual surviving-receiver indicator. It is independent of observation age. After the exact Gaussian output integration, the complete paired jump/height-tangent/gray-removal block is
\[
 {E_r\over2}\sum_i\omega_i\int q_i(w)
 \left[
 \delta_i(w)e^{u_i(w)+c_i d_r\cdot w}
 +\delta_i(-w)e^{u_i(-w)-c_i d_r\cdot w}
 -2-u_i(w)-u_i(-w)
 \right]\nu(dw).
 \tag{3}
\]
A favorable source-free exponential height-clock term may be added and retained. Formula (3), not an un-killed current minus a separately infinite receipt, defines the calculation.

For a fixed color and mark pair, write the bracket in (3) as \(J_i(r,w)\).

* If both receivers survive,
\[
 J_i=\psi(u_i(w)+s)+\psi(u_i(-w)-s)\ge0,
 \quad s=c_i d_r\cdot w,\quad\psi(z)=e^z-1-z.
\]

* If both receivers are gray-killed,
\(J_i=-2-u_i(w)-u_i(-w)\ge2a_i-2\).

* If exactly one receiver is gray-killed, discard only the nonnegative surviving exponential. The true bounds on \(u_i\) give
\[
 J_i\ge a_i-U_i-2.
\]

Consequently (2) proves
\[
 \boxed{\qquad J_i(r,w)\ge0\quad
       \hbox{for EVERY original mark and age}.\qquad}
 \tag{4}
\]
Moreover, a pair containing ANY gray-killed receiver satisfies
\(J_i(r,w)\ge\log2\). The sign uses the deterministic lower receiving-height bound from the real barrier; it would be false to infer it from a small removed probability alone.

At a fixed classical stage, strict live sending height gives a small mark neighborhood with no killing, so the paired small-mark expression is \(O(|w|^2)\). LAB's coercive phase barrier makes every sufficiently distant receiver gray, and its actual height grows at most like a fixed constant plus \(|w|^\beta\), with \(\beta<\sigma\). Thus (3) is finite for the genuine classical barrier experiment at each positive age. More generally the theorem has the lower extended interpretation through its nonnegative paired expression. In neither case is an infinity-minus-infinity subtraction used.

## 3. A finite moderate-mark ball retains the full homogeneous variance gain

Let \(J\) be any age interval and define
\[
 I_J=\int_JE_r\,dr,\qquad
 d\mathbb P_J=E_r\,dr/I_J,\qquad
 C_J=\operatorname{Cov}_{\mathbb P_J}(d_r).
\]
If \(C_J=0\), the lower bound below is zero. Otherwise, for each color use the finite symmetric physical mark ball
\[
 {\cal B}_{i,J}=
 \left\{|w|\le {1\over |c_i|\sqrt{\operatorname{tr}C_J}}\right\}.
 \tag{5}
\]
On this ball,
\[
 0\le\log(1+c_i^2w^\top C_Jw)\le\log2.
 \tag{6}
\]

For a mark pair with both receivers surviving, FHK's exact horizon minimization applies to the SAME fixed numbers \(u_i(w),u_i(-w)\). It gives
\[
 \int_J E_rJ_i(r,w)\,dr
 \ge I_J\log\!\left[
   E_J e^{c_i d_r\cdot w}E_J e^{-c_i d_r\cdot w}\right]
 \ge I_J\log(1+c_i^2w^\top C_Jw).
 \tag{7}
\]
For a pair with at least one gray death, its horizon-independent status and (2)--(6) give the SAME lower bound directly:
\[
 \int_J E_rJ_i(r,w)\,dr\ge I_J\log2
                 \ge I_J\log(1+c_i^2w^\top C_Jw).
\]
There is no omitted gray error in this finite-ball calculation.

The restricted stable integral has the uniform homogeneous lower bound
\[
 \int_{{\cal B}_{i,J}}
       \log(1+c_i^2w^\top C_Jw)\,|w|^{-d-\sigma}dw
 \ge c_{d,\sigma}|c_i|^\sigma
                       (\operatorname{tr}C_J)^{\sigma/2}.
 \tag{8}
\]
To verify it, scale \(w\) by
\(|c_i|\sqrt{\operatorname{tr}C_J}\).
The remaining matrix has trace one, so an eigenvalue is at least \(1/d\).
On a fixed cone in its eigenvector direction and radii \(0<r<1\), the logarithm is bounded below by a structural multiple of \(r^2\). The stable integral is finite and strictly positive because \(\sigma<2\).

Using (4) to retain the entire complementary mark region as nonnegative, and the original lower row bound on (5), gives
\[
 \boxed{\quad
 \int_J{\cal N}^{\rm gray\ killed}_r\,dr
 \ge c_{d,\sigma}\lambda I_J
     [(1-p)p^\sigma+p(1-p)^\sigma]
                  (\operatorname{tr}C_J)^{\sigma/2}.
 \quad}                                                   \tag{9}
\]
This is the same homogeneous variance gain as FHK, obtained from a finite mark ball and the ACTUAL complete killed current.

For FHK's top layer of a moderate band \(A_R\le X\), its covariance lower bound and the corresponding uniform bound on \(|d_r|\) show
\[
 \sup_{r\in J,\ w\in{\cal B}_{i,J}}
                     |c_i d_r\cdot w|
 \le C_\sigma(1+X)^2 .
\]
Thus the retained ball has finite polynomially bounded Gaussian score. This observation is not used to discard its complement; that complement is already nonnegative by (4).

## 4. The full two-atom horizon conclusion

All subsequent kinetic matrix, Gaussian-copy, top-layer observability and dyadic-band steps of FHK use only:

1. nonnegativity of the complete native current at every age;
2. the variance lower bound (9);
3. the unchanged two-atom sending risk \(E_r\).

These three inputs have now been proved for the genuine gray-killed experiment. Therefore, with the same polynomial cutoff power and adjusted structural constants, the covariance choice
\[
 0<\theta\le c_{d,\sigma}
       [\lambda\Xi_{p,\sigma}]^{2/\sigma}
                  (1+X)^{-(10/\sigma+3)}
\]
gives, for every \(0\le r_0\le R/2\),
\[
 \boxed{\quad
 \int_{r_0}^{R}
       ({\cal N}^{\rm gray\ killed}_r-{\cal D}_r)\,dr
 \ge\int_{r_0}^{R}{\cal D}_r\,dr
                       -C_\sigma E_*e^{-c_\sigma X}.
 \quad}                                                   \tag{10}
\]
Here \(E_*=\bar\pi_0^{1-p}\bar\pi_1^p\),
\({\cal D}_r\) is the actual Gaussian-copy magnitude from FHK, and
\(\Xi_{p,\sigma}\) is exactly its displayed color factor.

The passage to a zero age floor uses (4) and the finite Gaussian-copy budget. The theorem adds no adverse age clock. The actual exponential multiplier \(1/(c\alpha)\) enters only the low-height condition and the true sending mass, not a fitted receiving value.

## 5. Exact limitations

The prior still consists of two complete atoms. General output-dependent posterior pair weights cannot be inserted into (7) without proof.

The low sending heights in (2) are a real hypothesis. In a full population, records with \(H>g/4\) have small exponential-weighted mass, but that static fact alone does not pay their complete native current or a changing active optimizer. No such payment is claimed here.

A non-gray own-color deletion is not covered by (3)--(4). The legitimate common folded stop in CFP avoids that deletion and keeps every opposite jump below the threshold. If a different stop is used, its actual current must be recalculated.

The un-stopped exponential route NGE is another option and does not need gray receipts. The present theorem is preserved because it repairs FHK's pure-Gaussian infinity issue for a genuine gray-killed experiment on its stated low-height scope. It does not resolve the remaining general-mixture native observability problem or the unrestricted target.
