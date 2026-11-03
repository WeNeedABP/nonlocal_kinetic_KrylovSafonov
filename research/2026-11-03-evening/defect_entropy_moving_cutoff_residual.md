# A full-horizon signed residual after entropy-weighted original-color payment

Date: 2026-11-03. Author: `/root/defect`.
Status: complete auxiliary estimate and sharper normalized reduction;
independent reconstruction requested. Abbreviation: EMR.

This improves HIE in two ways. A regularized convex entropy pays the
original coarse color response without a color stop, and a moving mark
cutoff makes both relevant age integrals finite over the ENTIRE horizon.
For `0<sigma<1`, every term except the coarse continuation-error contrast
vanishes at an explicit rate. That remaining contrast is still unproved.

## EMR1. Exact original-law inputs

Use the actual whole-space realization and globally clipped color in
MRP, `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
Git blob `24bf43568433987c8b6f000bae1ca60d227d8b25`. After its harmless
spatial reflection, transport is `X'=V`. Write `c(t,z)` for its clipped
color and `I` for the retained initial binary label.

For the lower branch let `C=c(t,Z_t)`; for the upper let `C=1-c(t,Z_t)`.
Conditioning on either initial color changes constants only by the
reciprocal of that color's fixed positive mass. Each resulting process
satisfies

\[
 C_t=C_0+N_t+A_t,\qquad 0\le C_t\le1,\qquad
 m=EC_0,\qquad S=E\operatorname{TV}(A),
 \qquad m+S\le K\alpha.                               \tag{EMR1}
\]

Here `N` is a true square-integrable martingale and `A` is CONTINUOUS
predictable finite variation. Its sign is unrestricted. Every physical
jump is the literal receiving jump
`C'=C(t,X_t,V_(t-)+w)`, and its compensator is

\[
 k_t(w)\nu(dw)dt,\quad \nu(dw)=|w|^{-d-\sigma}dw,
 \quad \lambda\le k_t(w)\le\Lambda,\quad k_t(w)=k_t(-w).
                                                               \tag{EMR2}
\]

The row may depend on the full original history. No Markov selection
or change of law is made. From the martingale property and EMR1,

\[
              \sup_{0\le t\le T} EC_t\le m+S=:M.       \tag{EMR3}
\]

The global clipped field has the exact same-time kinetic alpha modulus.
In particular its terminal value `f(z)=c(T,z)` satisfies that modulus
and `0<=f<=1`. Fix one constant isotropic additive reference `a` in
`[lambda,Lambda]`, and let `u(t,z)=P^a_(t,T)f(z)` be its actual backward
continuation. This same f and a are used for both original branches.
For `h=T-t>0`, PSC2 supplies

\[
           \|D_v^2u(t)\|_\infty
                  \le C h^{(\alpha-2)/\sigma},         \tag{EMR4}
\]

uniformly for alpha in its fixed small range. The derivative acts at
the current phase, hence includes the terminal receiving spatial shift
`h w`; it is not a velocity-only terminal smoothing estimate.
The source here is PSC, frozen
`3b63886f1a8a8c7c66ea6faf4d9c2e27228b55bb`, independently audited in
`comm_audit_plateau_stopped_signed_criterion.md`.

## EMR2. Weighted jump energy from a regularized convex entropy

For `delta>0`, define

\[
 \Phi_\delta(r)=\int_0^r\log(1+q/\delta)dq
       =(r+\delta)\log(1+r/\delta)-r,
             \qquad 0\le r\le1.
\]

It is nonnegative and convex, with

\[
 0\le\Phi_\delta(r)\le r\ell_\delta,
 \quad0\le\Phi'_\delta\le\ell_\delta,
 \quad\Phi''_\delta(r)={1\over r+\delta},
 \qquad\ell_\delta=\log(1+1/\delta).                  \tag{EMR5}
\]

For any true source and receiver in `[0,1]`, Taylor's integral formula
gives the exact nonnegative Bregman remainder and its lower bound:

\[
\begin{split}
 B_\delta(C,C')
 &=\Phi_\delta(C')-\Phi_\delta(C)
                         -\Phi'_\delta(C)(C'-C)\\
 &\ge{(C'-C)^2\over2(\delta+\max(C,C'))}
 \ge{(C'-C)^2\over2(\delta+C+C')}.                    \tag{EMR6}
\end{split}
\]

Apply the convex semimartingale formula to the ORIGINAL bounded C.
The continuous martingale bracket contribution is nonnegative and is
retained. The source has no jumps, so it produces precisely
`integral Phi'_delta(C_(t-))dA_t`, with no missing POSTsource correction.
The bounded derivative makes the stochastic integral against N a true
square-integrable martingale. Using EMR3 and EMR5 gives

\[
 E\sum_{0<t\le T}B_\delta(C_{t-},C_t)
 \le E\Phi_\delta(C_T)-E\Phi_\delta(C_0)
               -E\int_0^T\Phi'_\delta(C_{t-})dA_t
 \le(m+2S)\ell_\delta.                               \tag{EMR7}
\]

The jump compensator therefore yields

\[
 \boxed{\quad
 D_\delta:=E\int_0^T\!\int
       {|C'-C|^2\over C+C'+\delta}k_t(w)\nu(dw)dt
                    \le2(m+2S)\ell_\delta.
 \quad}                                               \tag{EMR8}
\]

This includes ALL physical jumps and their actual receiving values.
There is no stopped overshoot, removed exit, or assumed source density.
In particular it does not replace the continuous BV source by an
unproved classical equation for the clipped field.

## EMR3. A receiving-mass bootstrap on any finite-intensity mark region

Let `E_t` be a deterministic symmetric mark region such that

\[
            A_E:=\Lambda\int_0^T\nu(E_t)dt<\infty.
                                                               \tag{EMR9}
\]

Define the original absolute receiving work on this region by

\[
        B_E=E\int_0^T\!\int_{E_t}|C'-C|k_t(w)\nu(dw)dt.
\]

Finiteness is established before using Cauchy--Schwarz: because both
values are in `[0,1]`, `B_E<=A_E`. Equivalently one may first restrict
to finitely many bounded annuli and a truncated time interval, apply
the inequalities below there, and pass monotonically. There is no
circular assumption that B_E is finite.

Weighted Cauchy--Schwarz, followed by `C'<=C+|C'-C|`, gives

\[
\begin{split}
 B_E^2
 &\le D_\delta\,E\int_0^T\!\int_{E_t}
                        (C+C'+\delta)k_t(w)\nu(dw)dt\\
 &\le D_\delta\{(2M+\delta)A_E+B_E\}.                \tag{EMR10}
\end{split}
\]

For the last line, the departure term is bounded by
`Lambda integral nu(E_t) (2EC_t+delta)dt`; this uses only the actual
upper intensity and EMR3. It does not move the coefficient to a
receiver or change the actual occupation law.
Solving the scalar quadratic inequality proves

\[
 \boxed{\quad
 B_E\le D_\delta+
           \sqrt{D_\delta(2M+\delta)A_E}.
 \quad}                                               \tag{EMR11}
\]

For any additive row in the same bounds,

\[
 \left|E\int_0^T\!\int_{E_t}(k_t-a)\Delta_w C\,d\nu dt\right|
       \le{\Lambda-\lambda\over\lambda}B_E.          \tag{EMR12}
\]

This actually bounds the integral of the absolute first-increment
response. Only after this literal receiving estimate is established
may evenness be used to write the same signed quantity as
`(1/2) integral_(E_t) (k-a) delta_w^2 C`.
That equality reflects w to -w at the SAME actual pre-source and
history. It makes no source-receiver symmetry claim.

## EMR4. A moving cutoff pays both complete age integrals

Normalize the fixed horizon to `T=1` for the formulas; any fixed
positive T changes only structural constants. For `0<rho<=1`, set

\[
 h=1-t,\qquad
 r_\alpha(h)=\rho h^{(2-\alpha)/(2\sigma)},\qquad
 E_t=\{w:|w|\ge r_\alpha(h)\}.                        \tag{EMR13}
\]

For each fixed alpha>0, the entire coarse mark intensity is finite:

\[
 A_E=C\rho^{-\sigma}\int_0^1h^{-1+\alpha/2}dh
                 ={2C\over\alpha}\rho^{-\sigma}.    \tag{EMR14}
\]

Choose `delta=alpha` in EMR8. With the actual MRP input `M<=K alpha`,
and `L_alpha=log(e/alpha)`, EMR11--14 give

\[
 B_E\le C\left[
       \alpha L_\alpha+
       \rho^{-\sigma/2}\sqrt{\alpha L_\alpha}
                    \right].                         \tag{EMR15}
\]

For the fine additive-test response, same-row evenness and Taylor's
formula give at every original source

\[
 \left|{1\over2}\int_{|w|<r_\alpha(h)}
            (k_t(w)-a)\delta_w^2u(t,Z_{t-})\nu(dw)\right|
 \le C h^{(\alpha-2)/\sigma}r_\alpha(h)^{2-\sigma}.
\]

The full time integral has the IDENTICAL integrable age exponent:

\[
\begin{split}
 \int_0^1 h^{(\alpha-2)/\sigma}
                   r_\alpha(h)^{2-\sigma}dh
 &=\rho^{2-\sigma}\int_0^1h^{-1+\alpha/2}dh\\
 &={2\over\alpha}\rho^{2-\sigma}.                   \tag{EMR16}
\end{split}
\]

Near the terminal time, `r_alpha(h)` can exceed the usual smoothing
scale `h^(1/sigma)`. No opposite inequality was used: the global
second-derivative bound and Taylor estimate hold on the entire mark
ball, so EMR16 stays valid in that range. Both EMR14 and EMR16 are
finite for every fixed positive alpha. No hidden terminal buffer is
being kept in either calculation.

## EMR5. Exact terminal admissibility and the full-horizon residual

Define the signed defect for the common terminal payoff f by

\[
 d_i=E_{P_i}f(Z_1)-E_{Q_i^a}f(Z_1),
\]

where each reference has the SAME incoming distribution as its
corresponding original branch. For each `t<1`, u is a smooth bounded
additive backward solution. Localized original Dynkin, followed by
phase localization, gives its defect up to t. On the full horizon,
the coarse part of its generator difference is absolutely integrable
because `|Delta_w u|<=1` and EMR14 is finite. Its fine part is
absolutely integrable by EMR16. Thus the expected absolute drift has
a finite full-horizon bound for each fixed alpha and rho.

Moreover `u(t,Z_t)` tends in `L1` to `f(Z_1)`. Indeed the terminal
function is bounded and continuous with its exact alpha modulus;
the reference future increments shrink in probability, the actual
phase path has no deterministic terminal jump, and its velocity
has the inherited stable moment bound. More explicitly the deterministic
free-flight shift contributes at most
`h^(alpha/(1+sigma)) E|V_t|^(alpha/(1+sigma))`, and the reference
noise contributes `C h^(alpha/sigma)`. Both vanish for fixed alpha.
Continuity of f and the actual terminal phase then handles `f(Z_t)`.
Dominated convergence in the drift and this terminal limit prove

\[
       d_i=E_i\int_0^1 (L_{k_i}-L_a)u(t,Z_{t-})dt.     \tag{EMR17}
\]

This also independently proves the needed terminal-limit admissibility
from EMR4 and EMR14--16. It does not extend a local original law past
its exit: the input is the conservative whole-space MRP law. A local
version would have its extra actual POSTexit term.

Now define the exact full-horizon COARSE continuation-error response

\[
 \mathcal R_i^{\alpha,\rho}
 =E_i\int_0^1\!\int_{|w|\ge r_\alpha(1-t)}
       (k_i(t,w)-a)\Delta_w[u-c](t,Z_{t-})\nu(dw)dt.
                                                               \tag{EMR18}
\]

It is an ordinary absolutely integrable first-increment integral for
each fixed alpha,rho: `|Delta(u-c)|<=2`, and EMR14 is finite.
The identity `Delta u=Delta(u-c)+Delta c` on this very same region,
EMR12 and EMR15, and the fine bound EMR16 yield

\[
 \boxed{\quad
 |d_i-\mathcal R_i^{\alpha,\rho}|
 \le C\left[
  \alpha L_\alpha+
  \rho^{-\sigma/2}\sqrt{\alpha L_\alpha}
              +{\rho^{2-\sigma}\over\alpha}\right].
 \quad}                                               \tag{EMR19}
\]

For the upper branch, apply EMR8--15 to `C=1-c`; its receiving
increments are the negatives of those of c, so the same bound holds
for the coarse c term. The formula EMR18 itself always uses the SAME
common field c. There is no label-dependent redefinition of the
terminal test or its reference continuation.

## EMR6. A sharper normalized consequence for sigma below one

For `0<sigma<1`, choose

\[
 \rho_\alpha=(\alpha^3L_\alpha)^{1/(4-\sigma)},\qquad
 \theta={2(1-\sigma)\over4-\sigma}>0,\qquad
 \gamma={2-\sigma\over4-\sigma}.
                                                               \tag{EMR20}
\]

For small alpha this lies in `(0,1]`. The second and third terms in
EMR19 are exactly of size `alpha^theta L_alpha^gamma`; the first is
smaller. Thus

\[
 \boxed{\quad
 |d_i-\mathcal R_i^{\alpha,\rho_\alpha}|
          \le C\alpha^\theta L_\alpha^\gamma
                     \longrightarrow0.
 \quad}                                               \tag{EMR21}
\]

Let the two additive terminal laws have common-component mass at least
`m_*>0`, as in the fixed compact two-anchor geometry. Since their
original terminal wrong-color means are at most `M_i=O(alpha)`, the
exact PGC inequality and EMR21 give

\[
 m_*\le\mathcal R_1^{\alpha,\rho_\alpha}
            -\mathcal R_0^{\alpha,\rho_\alpha}
                  +C\alpha^\theta L_\alpha^\gamma.    \tag{EMR22}
\]

This is a full-horizon statement with no color exits, terminal-buffer
error, or exponential-age parameter. It improves HIE's exponent
`(1-sigma)/(3-sigma)` and isolates a simpler remaining object. The
bound and the residue are genuinely under the original laws, with
their unchanged receiving states and future dynamics.

## EMR7. What is still not paid

The signed difference in EMR22 has not been bounded from above by a
quantity tending to zero. It contains `u-c` at the actual source and
at every coarse receiver. Positivity of c and its weighted original
energy do not identify that future-dependent additive continuation
with c under those laws. PEV's invariant-mean entropy estimate is a
different observation-law statement and cannot simply be inserted here.

The original-color estimate EMR15 is valid for every `0<sigma<2`.
This particular balancing with the fine additive test gives a vanishing
error only for `sigma<1`; at and above one the displayed optimization
does not yield a positive alpha power. This is a limitation of the
estimate, not a counterexample to an improved bound or to the target.

The unrestricted Holder problem remains unresolved. A bound for the
exact signed EMR18 contrast, or a concrete normalized construction
showing why it cannot be paid by the retained structure, is the next
mathematical obligation.
