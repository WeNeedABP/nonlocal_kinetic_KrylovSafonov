# The native minimum defect pays its natural-scale phase location

Date: 2026-11-05. Author: `/root/receiving_pressure`.
Abbreviation: CML.

Claim status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
This strengthens the SPC/GMT/GBR interface. It supplies uniformly bounded
rescaled initial phase centers and a common receiving ball on good late
blocks. It does not establish spatial coverage or the target estimate.

## 1. Exact inputs and statement

Use the original native classical deficits and rows from SPC,
`native_overlap_scaled_power_confinement.md`, blob
`8c288a2bf43636b34d5ffd4afcc9c84c2ac4a302`; its root audit is
`../audits/root_audit_scaled_power_confinement.md`, blob
`38639c78b354f9ede4e4196aac8f6bd2bac5c7af`.
The minimum construction and essential-source passage are GMT,
`native_overlap_global_minimum_time_budget.md`, blob
`a06780d2e1010f836d7fdf24fc3ac23a3c4d737e`, with root audit
`../audits/root_audit_global_minimum_time_budget.md`, blob
`6cfe6acbf749ebf617d678f3e701de34a684f6ff`.
The good-block and actual selected relative-envelope construction is
GBR, `receiving_geometry_good_blocks_relative_envelopes.md`, blob
`3232220eba729bd41ffaa164cce58ae9296ce864`.

Write `sigma=2s`, fix `0<beta<sigma<2`, and put `gamma_j=2alpha_j<=beta/2`.
Choosing `beta=sigma/2` makes this choice structural. Use

\[
 r_t=(2+t)^{1/\sigma},\qquad
 y=\frac{x-tv}{1+t},\qquad
 R(t,x,v)=\left(1+\frac{|y|^2+|v|^2}{r_t^2}\right)^{1/2}.
                                                               \tag{CML1}
\]

The positive representatives are

\[
 H_{j,0}=W_j/\alpha_j+K B_{\alpha_j},\qquad
 H_{j,1}=(1-W_j)/\alpha_j+K B_{\alpha_j},
 \qquad H_{j,i}\ge B_{\alpha_j}\ge B_0\ge1,
                                                               \tag{CML2}
\]

with the fixed structural coefficient `K=K_beta` supplied by SPC.
No row or receiving value is changed. On each prescribed finite strip,
after the original classical and exterior diagonal, there are constants
`A,kappa>0`, independent of the strip and of `j`, and errors
`epsilon_j->0` for that strip, such that

\[
 T H_{j,i}+L_{k_j}H_{j,i}
       +\frac{\kappa}{2+t}R(t,x,v)^\beta
 \le\frac{A}{2+t}+\varepsilon_j.                       \tag{CML3}
\]

Consequently the actual global minima `m_{j,i}` and the defects

\[
 g_{j,i}(t)=\frac{A}{2+t}+\varepsilon_j-m_{j,i}'(t)
                                                               \tag{CML4}
\]

satisfy, at almost every time, at **every** minimizing phase point,

\[
 \lambda\int_{|q|\le R_*}
       [H_{j,i}(t,x,v+q)-m_{j,i}(t)]\nu(dq)
       +\frac{\kappa}{2+t}R(t,x,v)^\beta
 \le g_{j,i}(t),                                       \tag{CML5}
\]

for every finite receiving radius `R_*` chosen before the native index.
This is one joint budget: the receiving excess and phase location are
not each given a separate source allowance.

## 2. Keep the favorable power transport instead of discarding it

SPC7 gives the exact identity, with `a_t=1/[sigma(2+t)]`,

\[
 T(r_t^\gamma R^\beta)
 =r_t^\gamma a_t
       [(\gamma-\beta)R^\beta+\beta R^{\beta-2}]
  -\frac{\beta r_t^{\gamma-2}R^{\beta-2}|y|^2}{1+t}.
                                                               \tag{CML6}
\]

Use `gamma<=beta/2`, `R>=1`, and `beta<2`. The bracket is at most
`-(beta/2)R^beta+beta`, and the last term is nonpositive. The scalar
time part of `B_alpha` contributes `r_t^gamma/[sigma(2+t)]`.
SPC5 gives the full absolute velocity-operator bound

\[
 |L_k B_\alpha|
 \le C_{\beta,d,\sigma}\Lambda\,
          \frac{r_t^\gamma}{2+t}R^{\beta-\sigma}
 \le C_{\beta,d,\sigma}\Lambda\,
          \frac{r_t^\gamma}{2+t}.
\]

It includes every far mark and requires no derivative of `k`.
Combining these estimates yields

\[
 (T+L_k)B_\alpha
 \le \frac{r_t^\gamma}{2+t}
        \left[C_* -\frac{\beta}{2\sigma}R^\beta\right],
 \quad C_*:=\frac{1+\beta}{\sigma}
                        +C_{\beta,d,\sigma}\Lambda.
                                                               \tag{CML7}
\]

The original deficit equation has the same vanishing native source
error as SPC. Set `A=K C_*` and `kappa=K beta/(2sigma)`.
Because `r_t^gamma>=1`, the negative term in (CML7) is at most
`-kappa R^beta/(2+t)` after multiplication by `K`. On a fixed strip
`[0,H+1]`, the remaining positive discrepancy is bounded by

\[
 A\sup_{0\le t\le H+1}
       \frac{(2+t)^{\gamma_j/\sigma}-1}{2+t}
 \longrightarrow0.                                    \tag{CML8}
\]

Add this scalar error to the original source error to obtain (CML3).
The estimate of that error is uniform in phase; it does not remove the
negative phase term by a compact-dependent upper bound. The horizon
is fixed first, exactly as in SPC. No moving-horizon limit is asserted.

## 3. Every minimum retains the same coercive charge

Dropping the nonnegative phase term in (CML3) recovers GMT with source
`A/(2+t)+epsilon_j`. In particular its fixed-strip bootstrap supplies
global minima in one fixed classical compact, and

\[
 m_{j,i}(t)\le M_{0,i}+A\log\frac{2+t}{2}+\varepsilon_jt,
 \qquad
 \int_0^H g_{j,i}(t)dt
 \le M_{0,i}-1+A\log\frac{2+H}{2}+\varepsilon_j H.
                                                               \tag{CML9}
\]

At a time where `m_{j,i}` is differentiable, every minimizing point
has `partial_t H_{j,i}=m_{j,i}'` and `grad_x H_{j,i}=0`, as in GMT2.
Its full receiving excess above the global minimum is nonnegative.
For a pointwise source cap, this immediately proves (CML5).

For an essential source cap, use equation points `(s,z')` tending
to that minimum. Their possible adverse far-tail contribution beyond
the fixed radius is bounded below by

\[
 -\Lambda[H_{j,i}(s,z')-m_{j,i}(s)]\nu(|q|>R_*),
\]

which tends to zero. On fixed receiving compacts the lower Pucci
expression is continuous by the classical Hessian near zero and
ordinary continuity on finite annuli. The extra function
`kappa R(t,x,v)^beta/(2+t)` is continuous as well. Passing the
inequality to the minimum gives (CML5), with all its nonnegative
terms retained. Thus no representative of the Borel row is evaluated
on a null contact set.

The common epigraph limit also retains (CML3), since its new source
term is continuous. At a common differentiability time of the limiting
minima, GMT's justified `C1_t/C2_v` lower support and then monotone
convergence of the positive receiving excess give

\[
 \lambda\int_{\mathbb R^d}
       [H_i(t,x,v+q)-m_i(t)]\nu(dq)
       +\frac{\kappa}{2+t}R(t,x,v)^\beta
 \le \frac{A}{2+t}-m_i'(t)                             \tag{CML10}
\]

at every minimizing point. The scalar limiting defect remains the
full measure `mu_i=A(2+t)^(-1)dt-Dm_i`. Equation (CML10) concerns its
absolutely continuous density at differentiability times; the possible
singular downward variation of `m_i` is still paid and is not deleted.

## 4. Good late blocks now have uniformly bounded phase centers

Apply GBR's fixed-block selection to the fields (CML2), with the
source constant `A` just fixed. For arbitrarily late **fixed**
`T=4^k>=1`, after selecting a native subsequence,

\[
 \int_T^{4T}(g_{j,0}+g_{j,1})dt\le R_0,                 \tag{CML11}
\]

where `R_0` is independent of `T,j`. The block is chosen from a finite
range before the remaining native limit; it is not `T_j`.
At a set of common times of measure at least `T/2` in `[T,2T]`, both
minima are differentiable and

\[
 g_{j,0}(s)+g_{j,1}(s)\le\frac{2R_0}{T}.               \tag{CML12}
\]

Choose such a time `s_j` and any global minimizer `(x_{j,i},v_{j,i})`
of each color. From (CML5),

\[
 R(s_j,x_{j,i},v_{j,i})^\beta
 \le\frac{2R_0(2+s_j)}{\kappa T}
 \le\frac{8R_0}{\kappa}.                              \tag{CML13}
\]

Every minimizer obeys the same bound. Put `Q_T=T^(1/sigma)`. Since
`s_j<=2T` and `T>=1`, `r_{s_j}<=4^(1/sigma)Q_T`.
The definition of `R` therefore gives constants `V_*,X_*`, depending
only on the fixed parameters and initial anchor bound, such that

\[
 |v_{j,i}|\le V_*Q_T,\qquad
 \left|\frac{x_{j,i}-s_jv_{j,i}}{1+s_j}\right|
       \le V_*Q_T,\qquad
 |x_{j,i}|\le X_*TQ_T.                                \tag{CML14}
\]

For example one may take
`V_*=4^(1/sigma) max(1,(8R_0/kappa)^(1/beta))` and `X_*=5V_*`.
Unlike SPC's all-time confinement, (CML14) has no logarithmic factor.
It is a **good-time** result; it does not assert these sharper bounds
at every time or assume continuity of minimizing locations.

The integrated form is also available directly: the sum of the
largest `R^beta` among each color's minimizers has bounded integral
against `dt/T` on `[T,4T]`, by (CML5) and (CML11). Pointwise control
of every minimizer follows precisely on the common good-time set.

## 5. One actual receiving ball initializes both colors

Write the nonnegative relative profiles as

\[
 e_{j,i}(t,x,v)=H_{j,i}(t,x,v)-m_{j,i}(t).
\]

Fix a dimensionless `S>=1`. At the time in (CML12), all receivers in
the same absolute ball `Q_T B_S(0)` are at increment distance less
than `(S+V_*+1)Q_T` from either minimizing velocity. Choose that fixed
physical receiving radius before `j`. The stable lower density in
(CML5), followed by `v'=Q_Tu` and `Q_T^sigma=T`, gives

\[
 \int_{B_S}e_{j,i}(s_j,x_{j,i},Q_Tu)du
 \le \lambda^{-1}(S+V_*+1)^{d+\sigma}Tg_{j,i}(s_j)
 \le 2R_0\lambda^{-1}(S+V_*+1)^{d+\sigma}
 =:K_S.                                                \tag{CML15}
\]

Both bounds use the same receiving ball, and literal values on each
actual prelimit fiber. They do not identify the two spatial fibers.

For a common dimensionless center `c` with `|c|<=R_c`, choose
`S=R_c+1`, physical center `Q_Tc`, and quadratic strength `b=B/Q_T^2`,
where `B>=1` is fixed. The CFE averaging argument applied to (CML15)
initializes both envelopes

\[
 D_{j,i}(s_j,x_{j,i},Q_Tc)
 =\inf_v\{e_{j,i}(s_j,x_{j,i},v)+b|v-Q_Tc|^2\}
 \le C_d[K_S+K_S^{2/(d+2)}B^{d/(d+2)}].               \tag{CML16}
\]

Thus GBR's selected relative-envelope continuation now starts from
uniformly bounded rescaled phase centers and uses the **same center
parameter ball** for both colors. For each fixed `B,R_c`, it yields

\[
 0\le D_{j,i}(t)\le M_{B,R_c}
 \quad(s_j\le t\le s_j+T),                            \tag{CML17}
\]

with `M_{B,R_c}` independent of the late block and of `j`. All active
inputs have `|v-Q_Tc|<=Q_T sqrt(M_{B,R_c}/B)`. Together with (CML14)
this supplies one uniformly bounded phase region after rescaling
`(x,v)` by `(TQ_T,Q_T)`, for both selected families.

For every fixed dimensionless receiver ball `B_{S'}`, the same
finite-radius curvature argument as GBR13 consequently gives

\[
 \frac{1}{TQ_T^d}\int_{s_j}^{s_j+T}\int_{Q_T B_{S'}}
       e_{j,i}(t,X_{j,i}(t),u)\,du\,dt
 \le C_{B,R_c,S'}.                                    \tag{CML18}
\]

The constants in (CML18) now refer to a common absolute receiving
ball and are independent of the two original minimum velocities.
This removes the extra centering premise explicitly left in GBR §6.

## 6. The selected ledger can retain pressure along the whole path

There is a useful stronger version of the same continuation. Put

\[
 P_{j,R_*}(t,x,v)
 =\int_{|q|\le R_*}(\delta_q^2 H_{j,i}(t,x,v))_+\nu(dq).
\]

For the actual NET/GBR-selected active-input measure `mu_{j,t}`,
the source computation with (CML3) gives

\[
\begin{split}
 D_{j,i}(t)
 &+c\lambda\int_{s_j}^t\int P_{j,R_*}(u,X_{j,i}(u),v)
                                      \,\mu_{j,u}(dv)\,du\\
 &+\kappa\int_{s_j}^t\int
       \frac{R(u,X_{j,i}(u),v)^\beta}{2+u}
                                      \,\mu_{j,u}(dv)\,du\\
 &\le D_{j,i}(s_j)+\int_{s_j}^t g_{j,i}(u)du
       +C b^{\sigma/2}\int_{s_j}^t
                                  D_{j,i}(u)^{1-\sigma/2}du.
\end{split}                                                   \tag{CML19}
\]

Here `R_*` is fixed before the native index and covers only the
retained finite-radius positive curvature. At an active quadratic
contact, the full negative curvature is bounded by
`C b^(sigma/2) D^(1-sigma/2)`, exactly as in GBR9. Equation (CML3)
then has the displayed favorable pressure term. In the finite-mesh
proof keep the actual minimum increments exact, so they telescope
to the integral of `g_{j,i}`. The pressure term is continuous on the
fixed classical compact and therefore passes through the same
selected occupation limit. The zero-gap/bounded-excess far-tail
passage is unchanged. No pressure term is assigned to extra paths
of an arbitrary convexified active-velocity inclusion.

On the good block, (CML11), (CML16), and the usual Bihari bound make
the right side of (CML19) uniformly bounded. In the rescaled unit
time interval this controls the phase power along the selected
active occupation, as well as its original receiving curvature.

## 7. Exact remaining interface

The result supplies two simultaneously initialized families whose
rescaled source positions and velocities lie in one fixed compact,
whose relative heights stay bounded, and whose receiving averages
are bounded on one common velocity ball. It improves the geometry
of the input to a prospective interaction argument.

It still does not show that the endpoint correspondences cover an
open spatial set, that the two selected paths coincide for a positive
time set, or that an isolated collision has a receiving trace. The
known convexification and receiving-image countertests remain relevant.
Absolute heights still include the actual minima; subtracting them
from the relative envelopes does not automatically remove them from
the sharp two-color separation identity. Singular losses of the
minimum remain in the full defect measure.

The next concrete mathematical test is whether a loss of endpoint
coverage for these uniformly confined, common-ball selected families
forces a positive debit in the joint curvature/pressure ledger
(CML19). A proof must use that actual selected ledger and actual
receivers; a topological argument for an enlarged flow would require
its own height payment.
