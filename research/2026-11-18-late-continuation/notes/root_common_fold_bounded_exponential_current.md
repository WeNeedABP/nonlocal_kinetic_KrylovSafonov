# A bounded exponential current on the original common folded law

**CFR31 v1, 18 November 2026.** Author: `/root`, with the no-gray-stop
refinement supplied by `/root/native_current`.
Status: proposed complete auxiliary current and conditional reduction;
independent audit requested. The signed dilation gate and the unrestricted
target remain unresolved.

The deterministic barrier permits a valid return to CPB's common folded
law. The carried exponential is the **same folded field for both original
colors**. It is not the own-color error whose generator was incorrectly
identified with the fold in withdrawn NEX31 v1. No gray stopping is needed:
native fidelity pays the wrong-color population only at the fine face.

## 1. Fixed sources and one common actual law

Use the complete CPB v2 classical sharp-field construction and DFB28 v2
on a fixed strip `[0,H]`. Their frozen hashes are
`9c264371414cff9e6206dfe9c9abb6c36147c00d` and
`9c1127952e835436345db351fdbb8f8df5760c76`. The original structural tuple,
original tagged compact entrance, classical index, full receiving tails,
and true box exit are unchanged. Write

\[
 H_j=\min(W_j,1-W_j),\qquad
 A_W=\int|\delta_w^2W_j|\nu(dw),
 \quad\nu(dw)=|w|^{-d-\sigma}dw.
\]

Let `s(W)=1` below `1/2` and `-1` above `1/2`. The fold remainder is

\[
 R_w=s(W_j)\delta_w^2W_j-\delta_w^2H_j\ge0.
\]

The actual common row is exactly

\[
 q_j={\Lambda+\lambda\over2}
 -{\Lambda\over2}\chi\left(
       {\delta_w^2H_j\over\epsilon_0(t)r_0(w)}\right),
 \quad\chi(a)={a\over\sqrt{1+a^2}},
 \quad\epsilon_0(t)={\alpha^2\over(1+t)^2},
 \quad r_0(w)=\min(|w|^2,1).                             \tag{CFR1}
\]

Thus `lambda/2<=q_j<=Lambda'=Lambda+lambda/2`. This row does not depend
on the initial bit, output, or observation horizon. CPB constructs its
actual common phase law by the continuous-generator approximation.
Stop only at the true box exit `tau_j`; let `mu_i,t` be its live original
color submeasures. The underlying un-stopped phase law remains common.

The exact native folded inequality before exit is

\[
 (T+L_{q_j})H_j\le-{\lambda\over4}
       \left(A_W+\int R_w\nu(dw)\right)+e_j,
 \qquad e_j=h_j+C_H\alpha^2.                             \tag{CFR2}
\]

For completeness, at a smooth fold sender put `E=delta^2 H=s delta^2W-R`.
The comparison row `k_j in [lambda,Lambda]` and the selector give
`(q_j-k_j)E <= -(lambda/2)|E|+(Lambda/2)epsilon_0 r_0`.
In the folded generator the remaining term is `-k_j R/2`, not a
discarded receiving correction. Since `|delta^2W|<=|E|+R`, this proves
CFR2 with the displayed paired normalization. The inherited Tanaka
convention retains the favorable fold-corner losses.

## 2. The common bounded field, with all true receivers controlled

Use the amplified DFB barrier reconstructed in NBL31 v1,
`44420c59906d769e7c42df891bcd838bf6ba6009`. It has the form

\[
 B_j=B_\alpha+\delta_j+
 2M_j[\chi_0(v/R_j)+\chi_0(x/R_j)]+D_j(H-t),
\]

where `chi_0` is zero on the unit ball and one outside the ball of
radius two, `M_j` is the global classical bound, and

\[
 B_\alpha=C_b[Q(z)^\alpha-1]+C_b\alpha,
 \quad Q=C_H'\{1+|v|^2+(1+|x|^2)^{1/(1+\sigma)}\}.
\]

Choose the fixed multiplier to dominate twice the deterministic ancient
overshoot plus `2alpha`. The full absolute transport/generator bound in
DFB gives `D_j=C_H alpha+C_cut M_j R_j^(-sigma)` so that

\[
 (T+L_q)B_j\le0                                        \tag{CFR3}
\]

in the live box for every even row bounded by `Lambda'`. The same barrier
therefore works on the common row CFR1; no law estimate is transferred
from NBL's different tag-dependent rows.

Set

\[
 F_j=H_j+B_j,\qquad k={\theta\over\alpha},
 \qquad h=e^{-kF_j},\quad \theta>0.                      \tag{CFR4}
\]

The actual range/cutoff argument gives globally

\[
 F_j\ge B_\alpha/2\ge0,\qquad 0<h\le1,
\]

and, uniformly on all true receiving points outside the box,

\[
 h(t,z)\le\eta_{\alpha,j}\longrightarrow0
              \quad(j\to\infty\text{ at fixed }\alpha). \tag{CFR5}
\]

Indeed, inside the approximation box `H_j>=-O_alpha-delta_j` and
`B_alpha>=2O_alpha+2alpha`. Outside it a full cutoff dominates `M_j`.
At any true box receiver the kinetic power in `Q^alpha` tends to
infinity, even at a continuous spatial exit. This proves CFR5 including
arbitrarily large velocity overshoots. No raw exponential moment is used.

Define the nonnegative drift reserve

\[
 \mathcal R_F={\lambda\over4}
       \left(A_W+\int R_w\nu(dw)\right)
                    -(T+L_{q_j})B_j\ge0.
\]

Then `(T+L_q)F_j<=-R_F+e_j`. With `Phi(s)=s-1-log s`, the all-mark
exponential formula on the actual law gives

\[
 (T+L_q)h\ge kh\mathcal R_F-khe_j
        +h\int\Phi(e^{-k\Delta_wF_j})q_j\nu(dw).         \tag{CFR6}
\]

Any retained Tanaka or drift slack is additionally favorable. The full
large-mark expression is `h'-h+k h Delta F`, integrable at fixed
classical stage because `2alpha<sigma`; the small-mark paired formula
has its usual quadratic bound. This is the generator of the common
folded exponential, not a generator identity for either own-color error.

## 3. A paid common-field label budget

The fixed compact original source satisfies
`E[1_(I=i)F_j(0)]<=C_H alpha+o_j(1)`. For
`m_i(t)=int h dmu_i,t` and `pi_i=P(I=i)`, boundedness and CFR5 give

\[
\begin{split}
 &\int_0^H\!\int h\left[
       k\mathcal R_F+\int\Phi(e^{-k\Delta_wF_j})q_j\nu(dw)
                  \right]d\mu_{i,t}\,dt\\
 &\qquad\le\pi_i-m_i(0)+k\pi_i\int_0^He_jdt
                         +\pi_i\eta_{\alpha,j}\\
 &\qquad\le\min(\pi_i,C_H\theta)
                  +O_H(\theta\alpha)+o_j(1).             \tag{CFR7}
\end{split}
\]

All quantities refer to the same common actual law. There is no gray
stopping or changed prior in CFR7. The initial error estimate is useful
as `O(theta)` only when `theta` is small; the fine-face choice below is
allowed to choose a larger fixed theta and does not claim that budget
is then small. This unweighted budget does not by itself pay a singular
age multiplier.

## 4. Exact common-field observed current

Use the compatible fast kernel from FKG/NWB,

\[
 \Gamma_r=\int_0^r s^{2/\sigma-1}D_sD_s^Tds,
 \quad D_s=(sI,I)^T,
 \quad G_r(Y)=C_a\det(\Gamma_r)^{-1/2}
            e^{-(1+|\Gamma_r^{-1/2}Y|^2)^{a/2}},
 \quad0<a<\min(1,\sigma).
\]

For `r=T_*-t`, set `Xi_r=(x+rv,v)` and

\[
 P_i(t,r,y)=\int G_r(y-\Xi_r(z))h(t,z)d\mu_{i,t}(z),
 \quad E=\int Q(P_0,P_1)dy,
 \quad Q={P_0P_1\over P_0+P_1},\quad\beta_i=Q_i.        \tag{CFR8}
\]

Then `0<=beta_i<=1`, `sum beta_i Pi=Q`, and all populations are finite.
At every physical mark let `R_G=G'/G`, `s_F=h'/h`. The exact identity

\[
 R_Gh'-h+kh\Delta F=h\log R_G+h\Phi(R_Gs_F)              \tag{CFR9}
\]

uses the same field and receiver for both colors. Define

\[
 \operatorname{Res}_F=\sum_i\int\beta_i\int Gh
   \left[k\mathcal R_F+\int\Phi(R_Gs_F)q_j\nu(dw)\right]
                         d\mu_{i,t}\,dy\ge0,
\]

\[
 \operatorname{Dil}_F=\sum_i\int\beta_i\int
        h\,\partial_r^{\rm shape}G_r(y-\Xi_r(z))
                         d\mu_{i,t}\,dy.                 \tag{CFR10}
\]

The free-chart transport cancels separately. The shape derivative holds
its chart argument fixed. The uniform full-mark logarithmic estimate
gives, with structural `gamma=C Lambda'`,

\[
 dE\ge-\left({\gamma\over r}+ke_j\right)E\,dt
          +(\operatorname{Res}_F-\operatorname{Dil}_F)dt
          -dD_{\rm box}.                                \tag{CFR11}
\]

The finite-removal Brier secant is bounded linearly by removed `h`
mass because `Q_i<=1` and `int G=1`. Thus the one genuine true-box
measure costs at most `eta_(alpha,j)`. It includes diffuse exit times
and atoms. There is no gray receiving measure, reference, padding,
truncation defect, or omitted opposite receiver in CFR11.

The native jump integrals are first taken at fixed classical stage and
positive age floor. Finite annuli, localization, and the favorable
Tanaka convention justify the formula before its full-mark passage.
The derivative bound `int|partial_r^shape G|dy<=C/r` gives direct
absolute dilation integrability since `h,beta_i<=1`.

## 5. Fine prediction from native fidelity, without a gray stop

CPB's original clipped-label fidelity on this actual common law is

\[
 \sup_{t\le H}\sum_i\int
     |\operatorname{clip}_{[0,1]}W_j(t,z)-i|
                  d\mu_{i,t}(z)\le C_H\alpha+o_j(1).    \tag{CFR12}
\]

For a fixed `g=alpha^eta`, `0<eta<1`, call a source of color `i` good
when `Y_i=i+(1-2i)W_j<g`. Its complement has actual mass at most
`C_H alpha/g+o_j(1)` because its clipped own error is at least `g`.
For sufficiently small alpha, a good source has `Y_i<1/2`, and therefore

\[
 H_j=Y_i,\qquad h=e^{-k(Y_i+B_j)}
                  \quad\text{on that good source}.       \tag{CFR13}
\]

At one fixed fine face, delete the bad source submeasures only for the
purpose of an upper estimate. The Brier derivative bound pays the
entire deletion linearly by its `h` mass, hence by `C_H alpha/g+o_j(1)`.
This is a static estimate, not a new law, new stop, or deletion of
receivers from the current.

For an opposite good pair the exact product is

\[
 h(t,z)h(t,z')
 =\exp\{k[W_j(t,z')-W_j(t,z)-1-B_j(t,z)-B_j(t,z')]\}
 \le\exp\{k[W_j(t,z')-W_j(t,z)-1]\}.                     \tag{CFR14}
\]

The original sharp same-time modulus and the fast-kernel pair estimate
from NEX/NBL apply to these dominated good submeasures. At
`r_f=alpha^(sigma K)`, after `j->infinity` at fixed alpha,

\[
 E(T_*-r_f,r_f)
 \le C_\theta\alpha^{\theta K/2+o(1)}
                         +C_H\alpha^{1-\eta}.            \tag{CFR15}
\]

Initial compact near-bit mass gives a positive coarse face depending
on fixed theta. Choose `theta>2 sigma gamma`, then `eta in (0,1)`,
then `K>0` with

\[
 \sigma K\gamma<\min(1-\eta,1/2).                       \tag{CFR16}
\]

Every fine-face term vanishes after multiplication by `r_f^(-gamma)`.
The relative source costs `O_theta(alpha r_f^(-gamma))`; the true box
cost first vanishes at fixed alpha. Thus the sufficient remaining gate is

\[
 \liminf_j\int_{T_1}^{T_2}\int_0^{T-r_f}(T-t)^{-\gamma}
  (\operatorname{Res}_{F,j}^T-\operatorname{Dil}_{F,j}^T)
                  dt\,dT\ge-o_\alpha(1).                 \tag{CFR17}
\]

**CFR17 is unproved.** If it is established on this one common law,
integration of CFR11 yields the sharp-profile contradiction, with the
coarse, fine, source and true receiving faces all paid as above.

## 6. Relation to the withdrawn common-law shortcut

NEX31 v1 asserted a drift identity for `Y_i` by equating it to `H_j`
only at a sender. Opposite receivers invalidate that identity. Here
the carried field is actually `H_j+B_j` at **every** receiver. Its
generator is exactly the valid common folded generator. Own-color
errors enter only the static good-submeasure fine estimate CFR13--15.
No nonlocal drift is identified using a sender-only equality.

There is also a paid alternative with own-gray stopping. At an opposite
receiver let `R_i=(2Y_i'-1)_+`. If `R_i<=1/2`, then `H_j'>=1/4`;
if `R_i>1/2`, then `1<=2R_i`. Thus the loss incurred by replacing the
common folded exponential receiver with the own-color exponential is
at most `max(2,k exp(-k/4))R_i`. The native fold budget pays its actual
compensator by `O(alpha)`. This explains why the bounded barrier can
repair that ledger, but the full-cohort construction above is simpler
and does not need that extra debit.

The next action is to use the genuinely common field and common phase
row in the shared-receiver Jensen decomposition JFR31 and the signed
compatible-dilation comparison. The same positive reserve cannot be
spent twice, and common-law status alone does not prove the gate.
