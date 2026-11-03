# The paired PGC defect by physical age and velocity-mark scale

Date: 2026-11-03. Author: `/root/defect`.
Status: exact identities and quantitative decomposition; independent
audit requested. The remaining reference-occupation and smoothing-error
terms are not declared paid.

The new content is a common-state dual Duhamel formula, a sharp natural
age/mark decomposition, and an explicit identification of the part
controlled by the ORIGINAL profile jump energy. This does not establish
the unrestricted target.

## MAD1. Conventions and the two exact representations

Write `nu(dw)=|w|^(-d-sigma)dw`, `0<sigma<2`, and

\[
 L_k\phi(t,x,v)=\frac12\int\delta_w^2\phi(t,x,v)
                                    k(t,x,v,w)\nu(dw),
\quad \delta_w^2\phi=\phi(v+w)+\phi(v-w)-2\phi(v).
\]

All rows are even in `w`, with fixed bounds `lambda<=k<=Lambda`.
Let `a` be one fixed positive isotropic additive coefficient in that
interval. A fixed normalization constant for the stable generator
can be absorbed into `a,lambda,Lambda`.

Let `P_i`, `i=0,1`, be actual conservative kinetic laws on `[0,T]`,
with `X'=V` and the original predictable rows `k_i`. For a common
bounded smooth terminal payoff `f`, define

\[
 u(t,z)=P^a_{t,T}f(z),\qquad
 d_i(f)=E_{P_i}\int_0^T(L_{k_i}-L_a)u(t,Z_{t-})dt.
                                                               \tag{MAD1}
\]

The original Dynkin formula gives PGC's identity
`d_i=P_i f-Q_i f`, where `Q_i` is the additive reference started
from the ACTUAL incoming law. No actual future is replaced in MAD1.

There is a second exact representation under the EXTRA common-state
classical hypotheses: both rows come from the SAME Borel state kernel
`k(t,z,w)`, and a common classical `U` satisfies

\[
 (\partial_t+v\cdot\nabla_x+L_k)U=0,\qquad U(T)=f.
                                                               \tag{MAD2}
\]

Assume boundedness/admissibility sufficient for the displayed Dynkin
formulas; these hold directly for bounded classical profiles with
bounded requisite phase derivatives. Then

\[
 \boxed{\quad
 d_i(f)=E_{Q_i}\int_0^T(L_k-L_a)U(t,Z_t)dt.
 \quad}                                                        \tag{MAD3}
\]

Indeed the actual expectation of `f` is the incoming expectation of
`U(0)`. The reference Dynkin formula applied to the SAME `U` has
drift `(L_a-L_k)U`, giving MAD3 with exactly this sign.
Equivalently `e=u-U` solves

\[
 (\partial_t+v\cdot\nabla_x+L_a)e=(L_k-L_a)U,
 \quad e(T)=0,
\quad e(t)=-\int_t^TP^a_{t,r}(L_k-L_a)U(r)dr.
                                                               \tag{MAD4}
\]

For deterministic incoming time zero, let `q_i(t,z)` be the additive
reference phase densities at positive time. The common-state paired
defect is therefore

\[
 \boxed{\quad
 d_1-d_0=\frac12\int_0^T\!\int\!\int
  [q_1-q_0](t,z)[k(t,z,w)-a]\delta_w^2U(t,z)
                                  \,\nu(dw)\,dz\,dt.
 \quad}                                                        \tag{MAD5}
\]

This is a signed bilinear formula. Its measure is REFERENCE
occupation, whereas the already paid profile energy is ORIGINAL
occupation. Increment evenness permits the symmetric second
difference; it does not permit moving the measurable receiver
coefficient `k(t,z,w)` off `U` by a source-receiver integration by
parts. In the general history-dependent MRP setting, evaluating
that same state row along `Q_i` is not available; MAD3--5 must not
be asserted without the additional common-state interface.

## MAD2. The literal geometric action of one reference receiving mark

For a general terminal payoff, write the additive increment as
`(Y_h,W_h)=(int_0^h(h-r)dL_r,L_h)`, `h=T-t`. Then

\[
 u(t,x,v)=E f(x+hv+Y_h,v+W_h),
\]
\[
 \delta_w^2u(t,x,v)=E\,\delta_{(hw,w)}^2
                   f(x+hv+Y_h,v+W_h).               \tag{MAD6}
\]

Thus the transported spatial shift `h w` is part of the actual
additive backward curvature. It is not an original same-position
velocity increment of the terminal profile.

For a SPATIAL terminal payoff `f(x,v)=F(x)` and normalized isotropic
reference generator `a mathcal L`, MAD6 specializes to

\[
 u(t,x,v)=P^x_{a h^{1+\sigma}/(1+\sigma)}F(x+hv).
                                                               \tag{MAD7}
\]

The natural mark scale is `|w|~h^(1/sigma)` and the natural spatial
shift is `h^(1+1/sigma)`. MAD7 is exact, not a frozen-coefficient
approximation to the original future.

## MAD3. Reference derivative bound, with a direct proof

The fixed additive isotropic reference obeys, for bounded `f`,

\[
 \|D_v^2u(t)\|_\infty\le C h^{-2/\sigma}\|f\|_\infty,
 \qquad
 |\delta_w^2u(t,z)|\le C\|f\|_\infty
                  \min\{1,|w|^2h^{-2/\sigma}\}.     \tag{MAD8}
\]

Here is one direct justification of the derivative bound, avoiding
coefficient regularity assumptions. Realize isotropic stable noise as
Brownian motion subordinated by an independent positive
`sigma/2`-stable subordinator `S`. This has the stated stable
characteristic exponent because, conditional on `S`, the Brownian
characteristic exponent is quadratic and
`E exp(-q S_r)=exp(-c r q^(sigma/2))`.

Conditional on the entire subordinator path on `[0,1]`,
`(Y_1,W_1)` is a centered Gaussian vector with covariance, up to
fixed scalar factors, determined by

    int_0^1 |(1-r) xi+eta|^2 dS_r.

On the separated intervals `[0,1/4]` and `[3/4,1]`, put
`Delta_0=S_(1/4)-S_0` and `Delta_1=S_1-S_(3/4)`. For any choices of one point in each
interval, their affine coefficients are uniformly linearly
independent. Therefore the covariance is bounded below by
`c min(Delta_0,Delta_1)` times the identity on `R^(2d)`.
Gaussian second derivative kernels in any fixed direction have
`L1` norm at most `C/min(Delta_0,Delta_1)`. Its expectation is finite:

\[
 E \Delta_j^{-1}=\int_0^\infty E e^{-q\Delta_j}dq
           =\int_0^\infty e^{-c_jq^{\sigma/2}}dq<\infty,
\]

and `1/min(Delta_0,Delta_1)<=1/Delta_0+1/Delta_1`.
The reference kinetic scaling is
`(Y_h,W_h) law= (h^(1+1/sigma)Y_1,h^(1/sigma)W_1)`.
Differentiation in the initial velocity acts in the terminal
direction `(h e,e)` and thus contributes `h^(-1/sigma)` per
derivative. This proves MAD8 by Gaussian convolution and scaling.
The harmless notation for the two subordinator increments is local
to this proof and does not denote an original source clock.

## MAD4. A sharp two-sided annular age bound

Let

\[
 h_j=T2^{-(j+1)},\quad I_j=[T-2h_j,T-h_j],\quad
 A_{jm}=\{2^mh_j^{1/\sigma}<|w|\le2^{m+1}h_j^{1/\sigma}\}.
\]

The `I_j`, `j>=0`, partition `[0,T)` up to endpoints. The dyadic
mark index `m` is relative to the true remaining-age scale. Uniform
upper and lower stable bounds and MAD8 give, for either original law,

\[
 E_{P_i}\int_{I_j}\!\int_{A_{jm}}
 |k_i-a|\,|\delta_w^2u|\,\nu(dw)dt
       \le C\|f\|_\infty B_m,
\]
\[
 B_m=\begin{cases}2^{m(2-\sigma)},&m<0,\\
                   2^{-m\sigma},&m\ge0.
       \end{cases}                                  \tag{MAD9}
\]

Both mark tails are summable. There is NO decaying `j` factor.
For example MAD7 with `F(x)=(1+cos(x_1 h_j^(-1-1/sigma)))/2`
has order-one amplitude at remaining age `h_j`; natural receiving
marks have order-one curvature and total rate of order `h_j^-1`.
One age interval therefore has order-one absolute curvature charge.
The example changes the terminal frequency with `j`; it asserts
sharpness of the uniform per-band bound, not simultaneous saturation
for one payoff. AWO supplies the separate actual-law multiband
calibration with one finite terminal polynomial.

## MAD5. Exactly which coarse piece the original energy pays

Let `U` now be any common deterministic original profile for which
the following actual receiving energies are finite; classicality is
unnecessary for this finite-annulus estimate. Put

\[
 E_{ijm}=E_{P_i}\int_{I_j}\!\int_{A_{jm}}
      |\Delta_wU(t,Z_{t-})|^2 k_i(t,w)\nu(dw)dt.
\]

Evenness on each finite annulus gives

\[
 \frac12\int_{A_{jm}}\delta_w^2U(k_i-a)\,d\nu
                 =\int_{A_{jm}}\Delta_wU(k_i-a)\,d\nu.
\]

Actual-law Cauchy--Schwarz consequently yields

\[
 \left|\frac12E_{P_i}\int_{I_j}\!\int_{A_{jm}}
                    \delta_w^2U(k_i-a)d\nu dt\right|
             \le C2^{-m\sigma/2}\sqrt{E_{ijm}}.       \tag{MAD10}
\]

This uses only `int_(I_j) int_(A_jm) (k_i-a)^2/k_i <=C 2^(-m sigma)`.
Summing over `m>=m_0` and both branches gives

\[
 |C_{U,j}^{\ge m_0}|\le C2^{-m_0\sigma/2}\sqrt{E_j},
 \quad E_j=\sum_i\sum_{m\ge m_0}E_{ijm}.             \tag{MAD11}
\]

For the first `J` physical-age bands, if total original energy is
at most `E`, this proves

\[
                  |C_U^{J,\ge m_0}|
              \le C2^{-m_0\sigma/2}\sqrt{J E}.        \tag{MAD12}
\]

The finite marked decomposition itself is exact. Write `e=u-U`
and split marks at `r_j=2^(m_0)h_j^(1/sigma)`, with `m_0<=0`.
For the paired truncated PGC defect `D^J`,

\[
 D^J=C_U^{J,\ge m_0}+R_e^{J,\ge m_0}
                              +C_u^{J,<m_0},         \tag{MAD13}
\]

where every term is the original signed branch difference of its
literal half-second-increment integral on the indicated mark sets.
MAD8 and the exact small-mark second moment give

\[
                    |C_u^{J,<m_0}|
                \le C J\|f\|_\infty2^{m_0(2-\sigma)}.\tag{MAD14}
\]

The remaining term is explicitly

\[
 R_e^{J,\ge m_0}=\frac12\sum_{j<J}\sum_{i=0}^1(-1)^{1-i}
 E_{P_i}\int_{I_j}\!\int_{|w|\ge r_j}
                  (k_i-a)\delta_w^2(u-U)\,d\nu dt.   \tag{MAD15}
\]

No bound for MAD15 follows here from original `U` energy. Replacing
`u` by `U` discards this exact term. Extending MAD12 to infinitely
many age bands also requires new summability: finite `sum E_j`
does not imply finite, let alone small, `sum sqrt(E_j)`.
The AWO example shows that unrestricted absolute summation cannot
be repaired using one-color fidelity and bracket alone.

## MAD6. Source and genuine-exit bookkeeping

If the common-state equation has an admissible bounded source
`G_k U=g`, the dual formula becomes

\[
 d_i(f)=E_{Q_i}\int(L_k-L_a)U
             +E_{P_i}\int g-E_{Q_i}\int g.           \tag{MAD16}
\]

Thus each scalar source correction is at most `2T||g||_infinity`.
This does not permit evaluating an arbitrary history-dependent
source under a reference law without an actual supplied extension.

For an original genuine stopping time `tau<=T` and the nominal
terminal reference test `u=P^a_(.,T)U(T)`, the exact original identity is

\[
 E[U(0,Z_0)-u(0,Z_0)]
 =E\int_0^\tau(L_k-L_a)u\,dt
    +E[U(\tau,Z_\tau)-u(\tau,Z_\tau)]
    -E\int_0^\tau g\,dt.                             \tag{MAD17}
\]

The exit term uses the TRUE exit time, position and POSTovershooting
velocity. It vanishes at the nominal terminal face when the payoffs
match; it cannot be dropped on a genuine earlier exit. A correctly
matched stopped-reference boundary test can instead be used, but
its common positive survivor component is a separate obligation.

For a population with an actual signed birth/death source `Q`, its
linear test balance has the additional exact term `int u dQ`.
Births use the true POSTvalue, and genuine deaths retain their
specified PREweight at the true POSTphase. The bounds MAD9--14 do
not erase that source or change the common physical terminal clock.

## MAD7. What has and has not been gained

The reference occupation formulation MAD5 is available for original
common-state classical inputs, and the original-law formulation
MAD13 is available without silently importing reference density.
Both expose the same missing communication mechanism in different
places: reference occupation versus original receiving energy in
MAD5; additive backward smoothing error plus physical-age summability
in MAD13. The full geometric receiving shift is MAD6.

A successful signed estimate may use cancellation across receivers,
marks or ages. The bounds above do not justify an absolute-value
shortcut. Nor do they establish a lower original-law overlap or
an estimate for arbitrary Borel terminal labels.

Prior exact interfaces read in full: PGC and its composition companion;
MRP, `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
blob `24bf43568433987c8b6f000bae1ca60d227d8b25`; ROR,
`../2026-10-28-continuation/row_original_classical_martingale_realization.md`,
blob `e1d7c45d9de47a7899638bd64c6e40d005e209c3`; DSC,
`../../direct_same_time_contact_overlap_reduction_20261027a.md`,
blob `05030514477db8193b9b0181d14d1831ad114ec6`.
