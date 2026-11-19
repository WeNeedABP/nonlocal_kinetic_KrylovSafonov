# Bounded exponential labels from the inherited deterministic barrier

Date: 2026-11-18 UTC. Author: `/root/native_current`.
Identifier: **NBL31**, version 1.
Status: complete proposed auxiliary construction and conditional native
current; independent audit requested. The signed observation estimate and
the unrestricted target remain open.

DFB28 v2 already constructed the deterministic range barrier and its
decreasing time correction. This note reuses that result, with a harmless
larger range multiplier, inside **pure exponential labels** on NEX31 v2's
actual tag-dependent laws. The resulting labels lie in `(0,1]` globally.
They need no gray stop, reference density, output padding, or truncated
exponential defect. Their true box receiving values tend uniformly to zero.
There is also a paid, unweighted full-mark entropy budget for each original
label. None of these statements assigns a favorable sign to the remaining
observation dilation.

## 1. Exact sources, laws, and order of limits

Use the CPB classical fields on a fixed strip `[0,H]`, with the original
tagged initial distribution, approximation error `delta_j -> 0`, box
`U_j={|x|,|v|<R_j}`, and global bound

\[
 |W_j|\le M_j\le C_H(1+R_j)^\alpha,\qquad M_j\ge1.
\tag{NBL1}
\]

They approximate the ancient sharp field on the box of radius `2R_j`.
Fix `0<beta<min(1,sigma)` and restrict `alpha<=beta/8`. The limit in `j`
is always taken first, at fixed positive `alpha` and every fixed auxiliary
parameter. Actual box exits retain their full velocity overshoot or their
continuous spatial receiving position.

For original tag `i`, put `Y_i=i+(1-2i)W_j`. Use exactly NEX31 v2's actual
continuous increment-even row

\[
 c_i={\Lambda+\lambda\over2}-{\Lambda\over2}
 { (1-2i)\delta_w^2W_j\over
   \sqrt{|\delta_w^2W_j|^2+\epsilon_0(t)^2r_0(w)^2}},
\quad \epsilon_0(t)={\alpha^2\over(1+t)^2},
\quad r_0(w)=\min(|w|^2,1).
\tag{NBL2}
\]

Thus `lambda/2<=c_i<=Lambda'=Lambda+lambda/2`, and, before the true box
exit, the original classical comparison equation proves directly

\[
 (T+L_{c_i})Y_i\le-\mathcal R+e_j(t),\qquad
 \mathcal R={\lambda\over4}\int|\delta_w^2W_j|\nu(dw),
 \quad e_j=h_j+C_H\alpha^2,\quad \nu(dw)=|w|^{-d-\sigma}dw.
\tag{NBL3}
\]

The tag-dependent laws are constructed by positive stable baseline,
finite-annulus interlacing, and the continuous-generator tight limit as
in NEX31 v2. They are not asserted to have a common untagged phase row.
In this note the only stopping is the true box exit `tau_j`; the gray
stopping used for the truncated exponential is removed. NBL3 holds
everywhere in the live box and therefore survives that change.

## 2. The inherited barrier with a strict tail margin

DFB28 v2 uses

\[
 Q(z)=C_H'\{1+|v|^2+(1+|x|^2)^{1/(1+\sigma)}\},\qquad
 B_\alpha(z)=C_b[Q(z)^\alpha-1]+C_b\alpha.
\tag{NBL4}
\]

Choose `C_H'` so that `Q>=2` and so that it dominates the square of the
fixed-strip kinetic range gauge. Enlarge `C_b` once so that

\[
 B_\alpha\ge2\operatorname{dist}(U_\alpha,[0,1])+2\alpha.
\tag{NBL5}
\]

This is the same DFB argument: if `u=alpha log R`, then
`u exp(u)<=(exp(2u)-1)/2`, while the remaining `alpha exp(u)` is bounded
by a constant times `alpha+exp(2u)-1`. The estimates proved there are

\[
 |TB_\alpha|+\int|\delta_w^2B_\alpha|\nu(dw)\le C_H\alpha.
\tag{NBL6}
\]

In particular this complete, absolute generator estimate holds under
every row bounded above by `Lambda'`, not only the original folded row.
Its proof splits at the kinetic phase radius: the small marks use the
`C alpha R^(2alpha-2)` Hessian bound and the large marks use the integrable
logarithmic difference of a small power. It retains all stable marks.

Let `chi` be smooth, zero on the unit ball, one outside the ball of radius
two, with `0<=chi<=1`. Set

\[
 B_j(t,z)=B_\alpha(z)+\delta_j+
    2M_j[\chi(v/R_j)+\chi(x/R_j)]+D_j(H-t),
\quad D_j=C_H\alpha+C_{\rm cut}M_jR_j^{-\sigma}.
\tag{NBL7}
\]

Choose the constants in `D_j` using the upper row bound `Lambda'`.
Before exit, the cutoff transport derivatives vanish, the position cutoff
has no velocity generator, and the complete velocity cutoff generator
is bounded by `C M_j R_j^(-sigma)`. Hence

\[
 (T+L_{c_i})B_j\le0,\qquad
 \mathcal B_i:=-(T+L_{c_i})B_j\ge0.
\tag{NBL8}
\]

Set

\[
 Z_i=Y_i+B_j,\qquad k={\theta\over\alpha},\qquad
 h_i=e^{-kZ_i},\qquad\theta>0.
\tag{NBL9}
\]

Inside the `2R_j` approximation box, `Y_i>=-dist(U_alpha,[0,1])-delta_j`,
so NBL5 implies `Z_i>=B_alpha/2+alpha`. Outside that box at least one
cutoff equals one and `Y_i>=-M_j`; therefore `Z_i>=B_alpha+M_j` there.
Consequently, everywhere on the complete receiving phase space,

\[
 Z_i\ge B_\alpha/2\ge0,\qquad 0<h_i\le1.
\tag{NBL10}
\]

There is no future-dependent or path-dependent shift. At the true box
receiving point `max(|x|,|v|)>=R_j`, NBL4 and NBL10 give

\[
 \sup_{t\in[0,H],\ z\notin U_j}h_i(t,z)
 \le \exp\{-{kC_b\over2}
        [c_H^\alpha R_j^{2\alpha/(1+\sigma)}-1]\}
 =:\eta_{\alpha,j}\longrightarrow0.
\tag{NBL11}
\]

Enlarge the right side to one for the finitely many indices where needed.
This bound includes arbitrarily large true overshoots. Initial sources
are in the fixed compact set and the cutoff source vanishes at fixed
`alpha`, so

\[
 \mathbb E[1_{I=i}Z_i(0)]\le C_H\alpha+o_j(1),
\quad \mathbb E[1_{I=i}(1-h_i(0))]\le C_H\theta+o_j(1).
\tag{NBL12}
\]

The latter bound may be replaced by the tag mass. It is useful as an
`O(theta)` estimate only when `theta` is small; no such smallness is
silently imposed when choosing the fine-face parameters later.

## 3. A full native exponential reserve that is already paid

By NBL3 and NBL8,

\[
 (T+L_{c_i})Z_i\le-(\mathcal R+\mathcal B_i)+e_j.
\tag{NBL13}
\]

For `Phi(s)=s-1-log s>=0`, the exact exponential chain formula is

\[
 (T+L_{c_i})h_i
 =-kh_i(T+L_{c_i})Z_i+
  h_i\int\Phi(e^{-k\Delta_wZ_i})c_i\nu(dw).
\tag{NBL14}
\]

Small marks have a quadratic integrable remainder. At large marks the
complete multiplied expression equals
`h_i'-h_i+k h_i Delta Z_i`. The first two terms are bounded and
`Delta Z_i` grows at most like `|w|^(2alpha)` plus a fixed classical
constant. It is integrable since `2alpha<sigma`. Thus this is an ordinary
all-mark formula at each classical stage, not a formal difference of
infinite exponential moments.

Let `mu_i,t` be the actual live original source measure, including its
tag mass, and let `m_i(t)=int h_i dmu_i,t<=pi_i=P(I=i)`. The true box
removal has mass at most `pi_i` and costs at most `pi_i eta_(alpha,j)`.
Integrating NBL14 proves the **unweighted native budget**

\[
\begin{split}
 &\int_0^H\!\int h_i\left[
 k(\mathcal R+\mathcal B_i)+
 \int\Phi(e^{-k\Delta_wZ_i})c_i\nu(dw)\right]d\mu_{i,t}\,dt\\
 &\qquad\le\pi_i-m_i(0)+k\pi_i\int_0^He_jdt+
 \pi_i\eta_{\alpha,j}
 \le\min(\pi_i,C_H\theta)+O_H(\theta\alpha)+o_j(1).
\end{split}
\tag{NBL15}
\]

All terms on the left are nonnegative. The same argument gives
`m_i(t)>=m_i(0)-O(theta alpha)-o_j(1)`. This rebuilds the useful tilted
mass lower bound on these actual laws without importing a law from the
common folded experiment. The positive source-drift slack in NBL13 is
also paid if it is retained rather than replaced by its lower bound.

The function `Phi` is the reverse relative-entropy integrand of a
multiplicative intensity tilt. NBL15 is not an assertion of a pathwise
likelihood change, nor of control of `s log s-s+1`. It has no singular
age weight. Multiplying its integrand by `r^(-gamma)` would be a new
claim and cannot be inferred from this unweighted budget.

## 4. Translation-invariant Brier populations and complete current

Use NWB31's compatible fast kernel with `0<a<min(1,sigma)`:

\[
 \Gamma_r=\int_0^r s^{2/\sigma-1}D_sD_s^Tds,
 \quad D_s=(sI,I)^T,
 \quad G_r(Y)=C_a\det(\Gamma_r)^{-1/2}
       e^{-(1+|\Gamma_r^{-1/2}Y|^2)^{a/2}},
\tag{NBL16}
\]

and `Xi_r(z)=(x+rv,v)`, `r=T_*-t`. Define

\[
 P_i(t,y)=\int G_r(y-\Xi_r(z))h_i(t,z)d\mu_{i,t}(z),
 \quad E(t,r)=\int {P_0P_1\over P_0+P_1}dy.
\tag{NBL17}
\]

This unweighted risk is finite: `int P_i=m_i<=pi_i`, and
`Q(P)=P0 P1/(P0+P1)<=min(P0,P1)`. Its population derivatives satisfy
`0<=Q_i<=1` and `sum_i Q_i P_i=Q`. Regularize at `(0,0)` if needed and
remove the regularization at each fixed positive age. There is no
reference density and no nontrivial prior-refitting step.

For every original receiver let

\[
 R_w={G_r(y-\Xi_r(z+(0,w)))\over G_r(y-\Xi_r(z))},
 \quad s_w=e^{-k\Delta_wZ_i}.
\]

The exact mark identity is

\[
 R_wh_i'-h_i+kh_i\Delta_wZ_i
       =h_i\log R_w+h_i\Phi(R_ws_w).
\tag{NBL18}
\]

With `beta_i=Q_i(P0,P1)` define the nonnegative reserve

\[
 \operatorname{Res}=\sum_i\int\!\beta_i(y)
 \int G_rh_i\left[k(\mathcal R+\mathcal B_i)+
       \int\Phi(R_ws_w)c_i\nu(dw)\right]d\mu_{i,t}\,dy,
\tag{NBL19}
\]

and the signed pure shape term

\[
 \operatorname{Dil}=\sum_i\int\!\beta_i(y)
       \int h_i\partial_r^{\rm shape}G_r(y-\Xi_r(z))
                        d\mu_{i,t}\,dy.
\tag{NBL20}
\]

The derivative in NBL20 holds the free-chart argument fixed. The
material derivative of the actual free chart is zero. NWB/FKG give
`|L_c log G_r|<=C Lambda'/r`. Thus the full current obeys

\[
 dE\ge-\left({\gamma\over r}+ke_j\right)E\,dt
       +(\operatorname{Res}-\operatorname{Dil})dt-dD_{\rm box},
 \qquad \gamma=C\Lambda'.
\tag{NBL21}
\]

No additive Fenchel defect or gray receiving measure remains. The box
secant is bounded **linearly** by the removed `h_i` mass because `Q_i<=1`
and `int G_r=1`. Therefore `D_box([0,H])<=eta_(alpha,j)`, up to the
sum of the tag masses, which is one. This argument includes diffuse
exit times as well as atoms. It does not sum square roots of exit mass.
On a fixed positive age floor it also pays every weighted box face.

The absolute shape term is integrable directly from bounded labels:
`beta_i<=1` and `int|partial_r^shape G_r|dy<=C/r` imply
`|Dil|<=C/r`. The fast-noise tail gives the corresponding uniformly
small tail after truncating standardized noise. Unlike an unbounded
exponential, no opposite-population cancellation is required merely to
make this integral legal.

## 5. Coarse and fine faces, and the remaining exact obligation

The initial compact near-bit submasses have `Z_i<=C_H alpha` after the
classical limit; alternatively this follows on positive submasses from
NBL12 by Markov. Hence both populations have a compact submass on which
`h_i>=exp(-C_H theta)`. At each fixed positive coarse age and on a fixed
bounded output set this gives a positive lower bound for `E`, depending
on `theta` but not on `alpha`.

For two original sources of opposite tags, the exact product satisfies

\[
 h_0(t,z)h_1(t,z')
 =\exp\{k[W_j(t,z')-W_j(t,z)-1-B_j(t,z)-B_j(t,z')]\}
 \le\exp\{k[W_j(t,z')-W_j(t,z)-1]\}.
\tag{NBL22}
\]

Thus NEX31 v2's sharp same-output pair argument applies unchanged,
with the equivalent compatible Gramian in place of diagonal scales.
After the fixed-alpha classical limit it gives

\[
 E(T_*-r_f,r_f)\le C_\theta
  \exp\left\{{\theta\over2\alpha}(r_f^{\alpha/\sigma}-1)\right\},
 \quad r_f=\alpha^{\sigma K},
 \quad E(T_*-r_f,r_f)\le C_\theta\alpha^{\theta K/2+o(1)}.
\tag{NBL23}
\]

In applying the sharp pair argument to a classical field, first restrict
both sources to the approximation box. Its complement contributes at
most the original law's vanishing box probability because `h_i<=1`;
then take `j->infinity` at fixed alpha. No global exponential moment of
the raw range is used.

Fix `theta>2 sigma gamma`, then `K>0` so small that
`sigma K gamma<1/2`. The weighted fine face tends to zero, the actual
box face vanishes at the fixed-alpha limit, and the integrated relative
source costs `O_theta(alpha r_f^(-gamma)) -> 0`. Therefore a sufficient
remaining condition is exactly

\[
 \liminf_j\int_{T_1}^{T_2}\int_0^{T-r_f}(T-t)^{-\gamma}
       (\operatorname{Res}_j^T-\operatorname{Dil}_j^T)dt\,dT
       \ge-o_\alpha(1).
\tag{NBL24}
\]

**NBL24 is unproved.** The label-only budget NBL15 does not establish
it. It does provide an already-paid quantity on the same actual laws
against which a mixed observation estimate can now be tested. JFR31's
shared-receiver/output/horizon decomposition applies to the pure
remainder in NBL18, with `b=0`, without any modification of receivers.

## 6. A bounded-receiver surplus, with its exact domain

The new bound `h_i'<=1` is additional information. For a fixed sender
`0<h<=1` and `R>0`, minimizing over the legitimate receiving range gives

\[
 \inf_{0<h'\le1}\{Rh'-h-h\log(h'/h)\}
 =h\log R+\mathcal C(R,h),
\quad
 \mathcal C(R,h)=
 \begin{cases}
 0,&R\ge h,\\
 h\log(h/R)-h+R,&R<h.
 \end{cases}
\tag{NBL25}
\]

Indeed the unconstrained minimizer is `h'=h/R`; it is admissible
exactly when `R>=h`. Otherwise the minimum is at `h'=1`. In particular
`mathcal C>=0` and the actual mixed remainder `h Phi(R h'/h)` is at
least `mathcal C(R,h)`. This surplus can be combined with the exact
shared-output restriction, but the same remainder cannot be spent
twice. No coercivity claim for NBL24 follows merely from NBL25.

## Sources and distinction from inherited work

- DFB28 **v2**, `research/2026-11-17-evening-continuation/notes/material_deterministic_fold_range_barrier.md`,
  blob `9c1127952e835436345db351fdbb8f8df5760c76`, read completely;
  supplies the deterministic range barrier, complete generator bound,
  true cutoff correction, and decreasing-time payment.
- SBR28 v1, `root_shifted_barrier_inside_wide_row_selector.md` in the
  same notes directory, blob `9cebeda3f0951d201b2f6ed53ee7a56c8be97306`,
  read completely; already places a range barrier inside bounded hinge
  features on a separately rebuilt selector. This note does not claim
  that general idea as new or transfer that different law's estimates.
- NEX31 **v2**, `native_truncated_exponential_full_mark_ledger.md`,
  blob `e8a992132cb017d23a6b8964dc206e2e3069eff5`, and its independent
  audit `a70bc0385d1a1b4d87f81e4d290ecd9f6ec606d7`; supplies the directly
  valid tag selector, full exponential mark algebra and sharp pair face.
- NWB31 v1, `native_weighted_brier_compatible_exponential_current.md`,
  blob `56e5a7abd02430d8fe7b1b2e9c7132370c17b117`; compatible Gramian
  and complete shape convention. Its fixed reference is removed here
  by a new globally bounded-label and uniformly vanishing-receiver
  argument, not by an unjustified limit of that reference.
- JFR31 v1, `root_shared_receiver_fenchel_jensen_decomposition.md`,
  blob `d5296d9044b43a88d21bf6321aec3f7378963195`, read completely.

The bounded-receiver surplus NBL25 was pointed out by `/root` during
this continuation. The present new combination is the pure bounded
exponential ledger and its paid label entropy, with inherited barrier
and selector inputs explicitly retained. The next task is the signed
native estimate NBL24 or a rigorously scoped obstruction to it.
