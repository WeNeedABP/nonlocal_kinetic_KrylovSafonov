# An uncapped spatial trace on the absolute-curvature controlled law

Date: 2026-11-03. Author: `/root/defect`, following `/root`'s suggested
even-paired receiver calculation.
Status: complete auxiliary estimate; independent audit requested.
Abbreviation: UCT. This is a theorem about TSC's OWN controlled law Q.
It does not improve an original-P estimate by transferring occupations.

## UCT1. The exact existing controlled-law premises

On a fixed horizon `[0,T_*]`, take TSC/AHB's actual law Q and the SAME
ancient sharp field U_alpha. Its immutable bit I and compact two-anchor
initial receiving law are retained. In the spatial reflection convention
used here, `X'=V`. Its predictable even multiplier has the fixed bounds

\[
 \lambda/2\le k^Q_t(\omega,w)\le\Lambda+\lambda/2.
                                                        \tag{UCT1}
\]

For `c_alpha=clip_[0,1] U_alpha`, the proved OWN-law budgets are

\[
 \sup_{t\le T_*}E_Q|c_\alpha(t,Z_t)-I|\le C_*\alpha,
 \qquad
 E_Q\int_0^{T_*}\int |\delta_w^2U_\alpha(t,Z_t)|\nu(dw)dt
                                                \le C_*\alpha.
                                                        \tag{UCT2}
\]

Here `nu(dw)=|w|^(-d-sigma)dw`. TSC also pays the clipped BV source
and jump energy on Q, but they are not substitutes for the second,
absolute-linear estimate in UCT2. Its limiting predictable control may
retain I and the whole past. No original row identity is asserted.

The globally defined field retains the deterministic range estimate

\[
 o_\alpha(t,z):=\operatorname{dist}(U_\alpha(t,z),[0,1])
   \le C_*\alpha[1+\log(2+|z|)](2+|z|)^\alpha
                  \quad(0\le t\le T_*),                \tag{UCT3}
\]

and the exact sharp spatial modulus of c. With one fixed
`0<beta<min(1,sigma)` and `alpha<=beta/8`, the OWN-law phase moment
is uniform:

\[
 E_Q\sup_{t\le T_*}(1+|Z_t|)^\beta\le C_*.
                                                        \tag{UCT4}
\]

These are fixed-horizon specializations of the already proved TSC/AHB
statements. They hold for the one law Q, without using a likelihood
bound from its original MRP precursor P.

## UCT2. Direct uncapped receiving error from even pairing

Fix an even globally positive finite kernel

\[
 J(w)=j_0(1+|w|)^{-d-\sigma},\qquad q_J=\int J(w)dw.
                                                        \tag{UCT5}
\]

One may take `j_0<=lambda/2`, so it is also a genuine finite subchannel
of the Q row. No marking or count is needed in the argument.
At an actual source write `e_I=1-2I` and

\[
 Y=I+e_IU_\alpha(t,Z_t),\qquad
 d=|c_\alpha(t,Z_t)-I|=\operatorname{clip}_{[0,1]}Y.
\]

For each receiver, its clipped deficit is at most its raw deficit
plus its range overshoot. Even pairing therefore gives

\[
 \begin{aligned}
 \int J(w)|c_\alpha(t,X_t,V_t+w)-I|\,dw
 &\le q_JY+
       \frac{e_I}{2}\int J(w)\delta_w^2U_\alpha(t,Z_t)\,dw
       +\int J(w)o_\alpha(t,X_t,V_t+w)\,dw\\
 &\le q_J(d+o_\alpha(t,Z_t))
       +\frac12\int J(w)|\delta_w^2U_\alpha(t,Z_t)|\,dw
       +\int J(w)o_\alpha(t,X_t,V_t+w)\,dw.
 \end{aligned}                                         \tag{UCT6}
\]

All terms are finite almost everywhere after integration on Q. In
particular `J(w)<=j_0|w|^(-d-sigma)` permits the middle term to be paid
by UCT2. The actual row is not evaluated at the receiving point.

For clarity, the full receiver overshoot is paid rather than discarded.
The inequalities

\[
 2+|z+(0,w)|\le(2+|z|)(1+|w|),\qquad
 (1+\log r)r^\alpha\le C_\beta r^{\beta/2}\quad(r\ge1)
                                                        \tag{UCT7}
\]

with `alpha<=beta/8`, UCT3--4, and
`integral J(w)(1+|w|)^(beta/2)dw<infinity` imply

\[
 E_Q\int_0^{T_*}\int J(w)o_\alpha(t,X_t,V_t+w)\,dw\,dt
       +E_Q\int_0^{T_*}q_Jo_\alpha(t,Z_t)dt
                                                \le C_*\alpha.
                                                        \tag{UCT8}
\]

Taking expectations in UCT6 and using UCT2, UCT8 proves the direct
uncapped receiving estimate

\[
 \boxed{\quad
 E_Q\int_0^{T_*}\int J(w)
       |c_\alpha(t,X_t,V_t+w)-I|\,dw\,dt
                                             \le C_*\alpha.
 \quad}                                                 \tag{UCT9}
\]

There is no capped count, count tail, fresh receiver population, or
survival normalization in UCT9. It is a deterministic paired response
integrated on the same original occupation of Q. The decisive premise
is Q's absolute RAW field curvature; ordinary MRP energy by itself
does not imply UCT9 by this proof.

## UCT3. Spatial copy rate without the count logarithm

For R>=1 take the same common growing receiver average as GRB,

\[
 m_{\alpha,R}(t,x)=|B_R|^{-1}\int_{B_R}c_\alpha(t,x,y)dy.
\]

For |V_t|<=R, its receiver density is at most `C R^sigma J(y-V_t)`.
Thus UCT9 gives

\[
 E_Q\int_0^{T_*}1_{\{|V_t|\le R\}}
           |m_{\alpha,R}(t,X_t)-I|dt
                                      \le C_*R^\sigma\alpha.
                                                        \tag{UCT10}
\]

The sharp spatial modulus is preserved independently of R. The exact
same level-set classifier as GRB, with

\[
 r=e^{-s},\qquad\varepsilon=\alpha s/[16(1+\sigma)],
 \qquad s\ge s_0,\quad\alpha s\le1+\sigma,
\]

therefore gives

\[
 \int_0^{T_*}E_Q\operatorname{Var}_Q(I\mid t,X_t+e^{-s}G)dt
       \le C_*\{R^\sigma/s+R^{-\beta}+e^{-3s/4}\}.
                                                        \tag{UCT11}
\]

The posterior in this formula is formed from Q itself. Optimizing R
proves the general fixed-moment version

\[
 \int_0^{T_*}E_Q\operatorname{Var}_Q(I\mid t,X_t+e^{-s}G)dt
                       \le C_*s^{-\beta/(\sigma+\beta)}.
                                                        \tag{UCT12}
\]

For the actual sharp-target application, TSC preserves DSC's uniformly
compact initial receiving velocities. GRB13's large/small-jump split
applies with Q's fixed upper bound in UCT1, giving
`Q(sup_(t<=T_*)|V_t|>R)<=C_*R^(-sigma)` for sufficiently large R.
The right side of UCT11 can then use `R^(-sigma)` instead of
`R^(-beta)`. Taking `R=max(R_fixed,s^(1/(2sigma)))` proves

\[
 \boxed{\quad
 \int_0^{T_*}E_Q\operatorname{Var}_Q(I\mid t,X_t+e^{-s}G)dt
                     \le C_*s^{-1/2},
 \qquad s\ge s_0,\quad\alpha s\le1+\sigma.
 \quad}                                                 \tag{UCT13}
\]

This removes GRB15's square root of the count-logarithm factor on the
more strongly controlled Q law. It does not assert the same improvement
for the original MRP law P. Even though Q has the same exact field and
initial two anchors, its path population and physical row are different.

## UCT4. Chronological use and exact provenance

CGT is valid under Q with its own fixed stable upper bound and retained
tag. Thus UCT13 directly pays the ordinary incoming outgoing-position
trace, the same-future-posterior readout, and the bounded ideal spatial
shift channel there with rate `C s^(-1/2)`. The spatial partition limit
is also available on Q. Neither statement supplies positive overlap of
the two actual incoming color populations or a same-law scalar forward
defect on arbitrary tests.

The following precise sources were read for hypotheses and duplication:

- TSC, `../2026-10-29-window/binary_two_sided_sign_curvature_reduction.md`,
  frozen `1e1aabb824239c92006303a1ae982093520012d7`, in full. The law Q,
  absolute curvature, own source and exact coefficient interval are
  inherited. Its TSC6 explicitly retains the scalar-test obstruction.
- AHB, `../2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
  frozen `1f03dfed40ed048469ae409ca9921d6bc36be82c`, in full. Its
  deterministic overshoot envelope and own-law moments pay UCT8.
- LSP, `../../limiting_spatial_label_partition_20261027a.md`, frozen
  `fc5d60fc9df3e06617f88ccbd0804a31ef7549d0`, in full. Its uncapped
  receiver estimate concerns a different no-selected-channel law with
  lower row lambda/2; that estimate is already established there.
  UCT9 instead derives the estimate on the EXISTING TSC law Q and retains
  its absolute-curvature premise and actual future evolution.
- CBR, `../2026-10-29-window/binary_curvature_budget_and_fresh_receiver.md`,
  frozen `5dd3b3572b229db29b7b87e036d95964a0d24507`, in full. Its fresh
  product receiver source and normalized observation-curvature bound
  are different statements. UCT makes no positive-age preservation
  claim for that source's velocity convolution factor.
- GRB, `defect_growing_receiver_ball_spatial_trace.md`, frozen
  `5c21d342bd6ff47b3630299a2bcce739583eb961`: common-ball density
  comparison, exact classifier geometry and compact-initial maximal
  tail. UCT replaces only its capped linear receiving input.

The new content is UCT6--9 on TSC's own law and the resulting no-count
rates UCT12--13. The original mathematical target remains unresolved.
