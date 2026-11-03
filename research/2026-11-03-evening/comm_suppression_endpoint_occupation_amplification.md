# Polynomial endpoint and occupation loss under small-jump suppression

Date: 2026-11-03. Author: `/root/communication`.
Status: complete auxiliary counterprobe; independent audit requested.
Abbreviation: SEO.

This tests a specific proposed repair of the truncated-to-Brownian route:
replace its exponential path-density bound by an endpoint or occupation
comparison mild enough to beat `log(1/R)`. The original row here is the
constant full stable row. Even in that case, the finite-horizon one-color
fidelity, source, bracket and sharp-modulus data alone force a polynomial
comparison loss. The construction has NO normalized opposite-anchor
amplitude and is NOT an ancient sharp-failure family through arbitrary
later process times. It is not a target counterexample or a refutation
of a trace theorem using those additional premises.

## SEO1. Two actual laws and one spatial terminal bump

Fix `d>=1`, `0<sigma<2` and normalize the symmetric stable Levy measure
`nu_sigma(dw)=c_(d,sigma)|w|^(-d-sigma)dw` so its characteristic exponent
is `|xi|^sigma`. For `0<R<1`, put

\[
 T_R=R^{\sigma-2},\qquad q=1+\sigma,\qquad
 h_R=T_R^{-1/q}.                                      \tag{SEO1}
\]

The original law P is the constant full stable kinetic law from `(0,0)`.
Observe it in the rescaled variables

\[
 V_t=L_{T_Rt},\qquad
 X_t=T_R^{-1}\int_0^{T_Rt}L_sds,\qquad0\le t\le1.
                                                               \tag{SEO2}
\]

Thus `X'=V`, and its rescaled row is `T_R nu_sigma`; the unscaled
original row is fixed, with contrast one. Let Q_R be the ACTUAL law
obtained by suppressing all original physical jumps `|w|>R` before this
rescaling. Its rescaled velocity compensator is exactly

\[
               T_R1_{|w|\le R}\nu_\sigma(dw)dt.       \tag{SEO3}
\]

Both laws are explicit additive laws. No rough-law existence or future
feedback density assertion is needed.

Under Q_R, `E|V_t|^2=C_(d,sigma)t`, because
`T_R integral_(|w|<=R)|w|^2 nu_sigma(dw)` is a fixed positive constant.
The outgoing variables `Y_t=X_t+(1-t)V_t` consequently satisfy

\[
                  \sup_{R,t}E_{Q_R}|Y_t|^2\le C.      \tag{SEO4}
\]

Choose one fixed large L and a smooth spatial bump F with
`0<=F<=1`, `F=1` on `B_L`, and support in `B_(2L)`. L is chosen so
that, for an independent symmetric stable noise N_a of stable time
`0<=a<=1/q`,

\[
          \inf_{R,t,\,a\le1/q}E_{Q_R}F(Y_t+N_a)\ge1/2.
                                                               \tag{SEO5}
\]

Chebyshev's inequality for Y and the stable tail estimate for N_a prove
this after fixing L sufficiently large. At `a=0` the noise is zero.

The original terminal bump mass is

\[
 m_R=E_PF(X_1)=P^x_{T_R/q}F(0)
                  \asymp T_R^{-d/\sigma}.           \tag{SEO6}
\]

This follows directly from stable scaling and positivity/continuity of
the unit stable density at zero. The latter also follows from its Fourier
formula: its value at zero is the positive finite integral of
`exp(-|xi|^sigma)`, and dominated convergence gives continuity there.
The constants in SEO6 depend only on the fixed bump and structural data.

## SEO2. A genuine classical backward profile with arbitrarily small budgets

Choose any sufficiently small `alpha>0` and set

\[
 \epsilon_R={\alpha\over m_R},\qquad
 U_R(t,x,v)=\epsilon_R
       P^x_{T_R(1-t)^q/q}F(x+(1-t)v),\qquad0\le t\le1.
                                                               \tag{SEO7}
\]

Require `epsilon_R<=epsilon_*`, where the fixed epsilon_* is small
enough for the modulus below. For each FIXED R, alpha can be arbitrarily
small, including far below `exp(-C/R^2)` for every fixed C.

The Fourier multiplier, or the independent-increment formula, gives

\[
 (\partial_t+v\cdot\nabla_x+T_RL_\sigma)U_R=0,
 \qquad U_R(1,x,v)=\epsilon_RF(x),\qquad U_R(0,0,0)=\alpha.
                                                               \tag{SEO8}
\]

The profile is bounded and classical up to its terminal time in the
one-sided sense. It is the exact conditional expectation of its terminal
readout under P. With the immutable label `I=0`,

\[
 \begin{gathered}
 0\le U_R\le\epsilon_R,\qquad
 E_PU_R(t,X_t,V_t)=\alpha\quad\hbox{for every }t,\\
 E_P[U_R(X,V)]_1
       =E_PU_R(1,X_1,V_1)^2-\alpha^2
       \le\epsilon_R\alpha.                         \tag{SEO9}
\end{gathered}
\]

There is no source term under P, and clipping to `[0,1]` changes nothing.
The last inequality also bounds the full literal physical receiving
energy. These are stronger than the corresponding `O(alpha)`
finite-horizon one-color budgets.

The exact same-time kinetic alpha modulus can have constant at most one.
Indeed convolution preserves F's Lipschitz bound, and `0<=1-t<=1`, so

\[
 |U_R(t,x,v)-U_R(t,y,w)|
       \le\min\{\epsilon_R,
          C\epsilon_R(|x-y|+|v-w|)\}.               \tag{SEO10}
\]

For any of the fixed equivalent kinetic norms with spatial weight q,
if its distance r is at most one then the right side is at most
`C epsilon_R r<=r^alpha` after fixing epsilon_*. For `r>=1`, boundedness
gives the same conclusion. The analogous unscaled field is
`U_R(t/T_R,x/T_R,v)`, so the original constant stable row and modulus
are retained on the long original time interval.

## SEO3. The actual suppressed law amplifies the terminal error

For `1-h_R<=t<=1`, the stable time in SEO7 is at most `1/q`. Thus
SEO5 proves

\[
              E_{Q_R}U_R(t,X_t,V_t)\ge\epsilon_R/2.
                                                               \tag{SEO11}
\]

In particular, the endpoint comparison factor obeys

\[
 {E_{Q_R}U_R(1,X_1,V_1)\over
                      \sup_t E_PU_R(t,X_t,V_t)}
       \ge {c\over m_R}\ge cT_R^{d/\sigma}.          \tag{SEO12}
\]

The SAME actual profile also gives a time-integrated comparison loss:

\[
 \boxed{\quad
 {E_{Q_R}\int_0^1U_R(t,X_t,V_t)dt\over
                      E_P\int_0^1U_R(t,X_t,V_t)dt}
       \ge cT_R^{d/\sigma-1/(1+\sigma)}.
 \quad}                                               \tag{SEO13}
\]

The exponent is strictly positive for every `d>=1` and `sigma>0`.
In terms of R, both lower bounds grow as positive powers of `1/R`.
They exceed `log(1/R)` by an unbounded factor. The physical times in
the lower-bound interval have positive elapsed age; the remaining
terminal age tends to zero, which is retained explicitly in SEO11.

Under Q_R the same field has its exact continuous drift source

\[
 G_R=-T_RL_{\{|w|>R\}}U_R.
\]

It is integrable for each fixed R and alpha. Its expected total
variation is at least its net mean change, so for small R,

\[
 E_{Q_R}\int_0^1|G_R|dt
      \ge E_{Q_R}U_R(1,X_1,V_1)-\alpha
      \ge c\alpha T_R^{d/\sigma}.                   \tag{SEO14}
\]

Thus the source budget cannot in general acquire a factor smaller than
this endpoint factor either. Every displayed new-law quantity still
tends to zero as alpha decreases at fixed R; that absolute smallness
does not remove the R-dependent ratio to the original alpha.

## SEO4. Exact consequence and limitation

A bound replacing suppression's path likelihood by
`C_R` times the original finite-horizon one-color fidelity, with
`C_R=o(log(1/R))`, is false even for this fixed original additive row.
The same is true for the time-integrated fidelity comparison in SEO13.
One may improve the crude exponential path factor substantially here,
but a mild factor of the proposed order is already excluded.

This does NOT disprove a new-law spatial Bayes trace for the actual
normalized opposite-anchor sharp family. The label here is constant,
so its Bayes risk is identically zero. There is no amplitude-one
opposite pair, and no claimed ancient extension through arbitrarily
late process times. A successful trace can use those additional facts,
the continuous small-mark lower bound, or a relation more precise than
scalar transfer of the old fidelity/source budgets.

The construction is elementary and independent of the earlier large
absolute-action probes. It tests endpoint/occupation conditioning itself.
