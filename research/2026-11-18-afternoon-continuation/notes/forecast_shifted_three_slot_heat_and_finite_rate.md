# SGH30 — Exact three-slot heat geometry and an additive large-mark defect

Status: proved auxiliary identities and complete finite-mark rate bound; independent audit requested. The small-mark finite-reserve/Fisher bridge and the full native current are still open.

This note studies root's three-slot shifted-power proposal. VHP30 separately proves its ordinary-source estimate and its sharp first-moment obstruction. The results below keep the actual optimizer and derive current information beyond a comparison of risk values.

## 1. Profiles and the actual optimizer

Fix \(0<p\le1/3\), \(a=1-2p\), and an integer \(m\ge3\). Let
\(\alpha_* =a,\ \alpha_0=\alpha_1=p\).
At one output, let \(\rho_i(dh)\) be finite nonnegative height measures with positive masses, and put \(\rho_*=\rho_0+\rho_1\). Assume
\[
 h\le h_+<1,\qquad
 B:=\int(-h)_+^m\,\rho_*(dh)<\infty .
\]
The height is dimensionless: in the native application it is \(h=H/g\).

For \(b>0\), set
\[
 \Phi_j(b)=\int(b-h)_+^m\,\rho_j(dh),\quad
 M_j(b)=\int(b-h)_+^{m-1}\rho_j(dh),\quad
 N_j(b)=\int(b-h)_+^{m-2}\rho_j(dh).
\]
Define
\[
 F=\inf_{\substack{b_j>0\\\prod_jb_j^{\alpha_j}=1}}
                   \sum_j\alpha_j\Phi_j(b_j).
 \tag{1}
\]
In logarithmic coordinates \(t_j=\log b_j\), the objective is convex and the constraint is the linear hyperplane
\(\sum_j\alpha_jt_j=0\). The objective is coercive on that hyperplane: every sufficiently large positive coordinate has a positive-mass cost comparable to \(e^{mt_j}\), and the constraint then bounds the negative coordinates. The bound \(h_+<1\) prevents zero risk at all three slots.

The unique optimizer is interior, every \(M_j(b_j)>0\), and its KKT identities are
\[
 \boxed{\qquad b_jM_j(b_j)=K>0,\quad j=*,0,1.\qquad}
 \tag{2}
\]
Strict convexity on active slots follows from
\[
 {d^2\over dt^2}\Phi_j(e^t)
 =m[b_jM_j+(m-1)b_j^2N_j]>0.
\]
A slot with zero first derivative could not satisfy the common positive KKT multiplier. Moreover \(M_*(b)\ge M_i(b)\), so
\[
 b_*\le b_i,\qquad i=0,1.
 \tag{3}
\]
Boundary pure-color infima are not replaced by this interior formula; they are considered separately below.

## 2. Exact optimized Gaussian heat correction

Now suppose
\[
 \rho_j(y,dh)=\int G_\Omega(y-z)\,\mu_j(dz,dh),
\]
with a common positive Gaussian covariance \(\Omega\), and
\(\mu_*=\mu_0+\mu_1\). Heights are held fixed in this observation calculation. Let \(b_j(y)\) be the actual optimizer.

Put
\[
 \eta_j=1+(m-1){b_jN_j\over M_j},\qquad
 Z=\sum_j{\alpha_j\over\eta_j},\qquad
 \beta_j={\alpha_j/\eta_j\over Z},
 \qquad
 g_j=\nabla_y\log M_j(y,b_j)\big|_{\text{fixed }b_j}.
 \tag{4}
\]
Differentiating the KKT equations and the exact constraint gives
\[
 \nabla\log K=\sum_j\beta_jg_j,\qquad
 \nabla t_j={1\over\eta_j}
                 \left(\sum_k\beta_kg_k-g_j\right).
 \tag{5}
\]
The positive semidefinite envelope Hessian correction is therefore EXACTLY
\[
 \boxed{\displaystyle
 {\mathsf J}_F
 =mKZ\sum_j\beta_j
          (g_j-\bar g)\otimes(g_j-\bar g),
 \qquad \bar g=\sum_j\beta_jg_j.}
 \tag{6}
\]
It is the negative input-Hessian contraction relevant to a common Gaussian covariance derivative. No fixed or foreign decision has been substituted.

For a covariance increment \(d\Omega\succeq0\), the integrated risk production is
\(\frac12\int d\Omega:{\mathsf J}_F\). The backward Gaussian copy has the opposite sign. Formula (6) is an identity, not a finite-mark domination theorem.

### A universal defective semiconvexity bound

Let \(s(z,y)=\nabla_y\log G_\Omega(y-z)\). At the current output, weight the disjoint union of slots and their latent records by
\(\alpha_j(b_j-h)_+^mG_\Omega(y-z)\mu_j/F\).
Denote covariance under this probability by \(\operatorname{Cov}_{\rm loss}\).

The envelope formula gives
\[
 D^2\log F=-\Omega^{-1}
        +\operatorname{Cov}_{\rm loss}(s)
        -{{\mathsf J}_F\over F}.
 \tag{7}
\]
For any tangent decision direction \(d=(d_j)\), \(\sum_j\alpha_jd_j=0\), the decision/output cross derivative may have its common score mean subtracted, because the KKT gradient is \(mK(\alpha_j)_j\). Cauchy--Schwarz gives
\[
 \begin{split}
 &\left|\sum_j\alpha_j
    \int m b_j(b_j-h)_+^{m-1}d_j(s-\bar s)\,\rho_j(dh)\right|^2\\
 &\quad\le
 \left[\sum_j\alpha_jm(m-1)b_j^2N_jd_j^2\right]
 \left[{m\over m-1}F\operatorname{Var}_{\rm loss}(s)\right].
 \end{split}
\]
The first bracket is no larger than the actual logarithmic-decision Hessian. Taking its Schur complement proves the matrix inequality
\[
 {\mathsf J}_F\preceq{m\over m-1}
                     F\operatorname{Cov}_{\rm loss}(s).
\]
Consequently
\[
 \boxed{\displaystyle
 D^2\log F\succeq-\Omega^{-1}
                    -{1\over m}{{\mathsf J}_F\over F}.}
 \tag{8}
\]
This holds for arbitrary height profiles satisfying Section 1, not only a constant height. It is a DEFECTIVE semiconvexity inequality. Its Fisher defect cannot be dropped or silently integrated through a finite shift.

## 3. Common-height formulas and the small-risk transition

If every height is the same \(\delta\in(0,1)\), put
\[
 s_j={\delta\over b_j},\quad t_j=1-s_j,\quad
 Q=\sum_j\alpha_jt_j,\quad
 \rho_j={t_j\over m-s_j}.
\]
Then
\[
 F=KQ,\quad
 \eta_j^{-1}=\rho_j,\quad
 \theta_j={\alpha_jt_j\over Q},\quad
 Z=\sum_j\alpha_j\rho_j.
 \tag{9}
\]
Here \(\theta_j\) are the actual Euler population weights. In particular
\[
 1\le {mKZ\over F}\le{m\over m-1}.
\]
If \(b_*\ge2\delta\), then every \(b_i\ge2\delta\), all \(t_j\ge1/2\), and the combined minority \(\beta\)-mass is \(O(p)\), uniformly in \(m\).

If \(b_*\le2\delta\), the exact KKT identity gives
\[
 K=P\,b_*(b_*-\delta)^{m-1}\le2P\delta^m,\qquad
 F\le2P\delta^m.
 \tag{10}
\]
Write \(R=P^aP_0^pP_1^p\) for the unshifted raw risk. The constraint also gives
\[
 {F\over R}
 =Q\left(\prod_jt_j^{\alpha_j}\right)^{m-1}
 \le2^{-a(m-1)}
 \quad\hbox{on this bad-output region.}
 \tag{11}
\]
For common height, \(g_*\) is the posterior convex combination of \(g_0,g_1\). Thus
\[
 {\mathsf J}_{R}\succeq {pR\over2}
             (g_0-g_1)\otimes(g_0-g_1),
\]
whereas any \(\beta\)-variance of these three scores is at most one quarter of the same squared difference. Equations (6), (9), and (11) imply
\[
 \boxed{\displaystyle
 {\mathsf J}_F
 \preceq {C\over p}\,2^{-a(m-1)}{\mathsf J}_{R}
 \quad\hbox{on }b_*\le2\delta.}
 \tag{12}
\]
This is an exponentially small RAW-FISHER comparison on the transition region. It does not by itself compare the complete original finite-mark currents.

## 4. Complete finite-mark rate defect, with an additive height baseline

The following bound needs no Gaussian observation. At one sending output, let a genuine mark row \(q\) lie in \([\lambda,\Lambda]\), retaining its latent dependence. Use the same \(q\) for the star and its two colored subprofiles. Let \(\Phi_j^q\) be the \(q\)-weighted profiles, and let \(b^q\) minimize their constrained objective.

Set \(R_q=\Lambda/\lambda\) and \(L_q=\log R_q\). The \(q\)-weighted KKT constant satisfies
\[
 \lambda K\le K^q\le\Lambda K.
\]
Indeed, violation of either inequality would make all three optimizing \(b_j^q\) strictly smaller, or all strictly larger, than the old \(b_j\), contradicting the same product constraint. Hence
\[
 R_q^{-1}K\le D_j(b_j^q)\le R_qK,\qquad
 D_j(b)=bM_j(b).
 \tag{13}
\]
Since \(d\log D_j/d\log b\ge1\),
\[
 |\log(b_j^q/b_j)|\le L_q.
 \tag{14}
\]

A stronger growth bound follows directly from the height power:
\[
 {dD_j\over d\log b}
 \ge {m\over2}D_j-m2^{m-2}B_j,
 \qquad B_j=\int(-h)_+^m\rho_j(dh)\le B.
 \tag{15}
\]
To check it, split the heights into \(h\ge-b\) and \(h<-b\). On the first set, \(b/(b-h)\ge1/2\). On the second,
\(b(b-h)^{m-1}\le2^{m-1}(-h)^m\).
These are the full unbounded negative receiving heights of the profile; none is clipped.

If \(K\ge R_q2^mB\), (13)--(15) imply
\(d\log D_j/d\log b\ge m/4\) throughout the segment between the two optimizers. Thus
\[
 |\log(b_j^q/b_j)|\le4L_q/m.
\]
The exact logarithmic constraint gives
\[
 \sum_j\alpha_j|\log(b_j^q/b_j)|
 \le2p\sum_{i=0,1}|\log(b_i^q/b_i)|.
\]
Along each segment, the \(q\)-weighted logarithmic derivative of the cost is at most \(m\Lambda R_qK\). Consequently
\[
 \sum_j\alpha_j[\Phi_j^q(b_j^q)-\Phi_j^q(b_j)]
 \ge-C_{\lambda,\Lambda}pK
 \quad\hbox{when }K\ge R_q2^mB.
\]
In the complementary case, the cruder (14) gives the lower bound
\(-C_{\lambda,\Lambda}mpK\), which is at least
\(-C_{\lambda,\Lambda}4^mB\).
Combining both cases,
\[
 \sum_j\alpha_j[\Phi_j^q(b_j^q)-\Phi_j^q(b_j)]
 \ge-C_{\lambda,\Lambda}pK
        -C_{\lambda,\Lambda}4^mB.
 \tag{16}
\]

Finally, if \(b_*\ge2h_+\), the star contribution gives
\(F\ge aK/2\), so \(K\le6F\).
If \(b_*<2h_+\), then
\[
 K\le\int(2h_++(-h)_+)^m\rho_*
       \le4^m[h_+^mP+B].
\]
Thus
\[
 K\le6F+4^m[h_+^mP+B].
 \tag{17}
\]

At an oriented ORIGINAL physical mark, the true receiving optimizer is merely another feasible decision. Its \(q\)-weighted cost is no smaller than the \(q\)-minimum used in (16). After the exact observation change of variables, (16)--(17) therefore prove
\[
 \boxed{\displaystyle
 J_{\rm oriented}
 \ge-C_{\lambda,\Lambda}pE
       -C_{\lambda,\Lambda}C_0^m
           \int[h_+^mP(y)+B(y)]\,dy .}
 \tag{18}
\]
Here \(C_0\) is an absolute fixed constant, enlarged to absorb \(4^m\) and the displayed polynomial factors. The paired even-mark current satisfies the same bound. Every incoming gain for that mark is retained.

Equation (18) is a complete finite-mark RATE bound. It can be integrated over any finite-activity part of the original stable measure, in particular the entire large-mark region. It is not integrable near zero by itself. A \(b_h=\|\Omega^{-1/2}h_{\rm mark}\|^2\) factor, together with a retained positive finite reserve, remains to be proved before it becomes a full stable-current theorem.

## 5. Two endpoint calibrations

For a common POSITIVE height \(\delta\), the optimized binary entropy is symmetric, concave, strictly positive in the open simplex, and pure-zero. At \(u=0\), the feasible boundary choice
\[
 b_*=b_0=\delta,\qquad b_1=\delta^{-(1-p)/p}
\]
gives zero occupied loss. The same choice for \(u>0\) gives a linear upper bound
\[
 F_\delta(u)\le
 p u\bigl(\delta^{-(1-p)/p}-\delta\bigr)^m.
\]
The symmetric bound holds at the other endpoint. Interior optimization is smooth, and KKT expansion gives the finite endpoint derivative
\[
 F_\delta'(0)=p\bigl(\delta^{-(1-p)/p}-\delta\bigr)^m.
\]
Hence this fixed-height entropy belongs to BEC30's bounded-gradient pure-zero class. A uniformly vanishing RELATIVE frozen defect \(O(p)+O(c)\) cannot hold for every such input. This does not exclude an ADDITIVE defect such as the baseline in (18), because the BEC transition can occur at an extremely small risk.

For a common NEGATIVE height \(-\delta\), \(\delta>0\), the pure-color baseline is
\((1-p)\delta^m\).
As \(u=P_1/P\downarrow0\), with total mass normalized to one, let
\[
 D=m(1-p)+p,\qquad r={p\over D}.
\]
The exact KKT equations yield
\[
 K\sim
 \delta^{m(m-1)(1-p)/D}u^r,\qquad
 F_{-\delta}(u)-(1-p)\delta^m\sim D K.
 \tag{19}
\]
Indeed the occupied \(b_*,b_0\) are asymptotic to
\(K\delta^{1-m}\), the rare \(b_1\) is asymptotic to
\((K/u)^{1/m}\), and the exact product constraint determines \(K\).
Thus the rare-input exponent near this baseline is \(p/[m(1-p)+p]\), of order \(p/m\), rather than \(p\). Alpha-power bad masses may still be payable with a sufficiently slow \(A(\alpha)\), but a merely inverse-\(A\) bad mass cannot be priced by the raw-\(p\) modulus without further work.

## 6. Native scale and exact remaining obligations

If live positive heights satisfy \(H/g\le h_+=\kappa/g\), and the genuine negative moment obeys
\[
 \int B\le(Cm/A)^m,\qquad g=\alpha A,
\]
then the additive large-mark baseline in (18) is bounded by
\[
 C_0^m(\kappa/g)^m\,M_{\rm tot}
                  +(C_1m/A)^m.
\]
For \(m\sim cA\), sufficiently small fixed \(c\), and
\(\kappa/g=O(\log A/A)\), these terms are very small. The exact defective heat geometry (8) and the common-height transition estimate (12) show why an additive full-current theorem is not ruled out by BEC.

Still unproved are the SMALL-mark estimate with an integrable Gaussian displacement defect, its retained finite-reserve comparison with (6), and the full actual height-source/receiving current. VHP30's rare-height first-moment obstruction remains valid and is not repaired by this note.

### Frozen sources

- VHP30: 3ceca443914ede5043cb4bc14407d4ab7cf0c9e7; independent audit 1ea249b1a8ac06c8c379eeb9efc0cf8067e3ee1f.
- BEC30 v2: 1b092bac45a155fccf8831d92a3f007c4d990245.
- DFG28: 6c45f5ef67f64b5b5614a29d4c998a536cff4dde.
