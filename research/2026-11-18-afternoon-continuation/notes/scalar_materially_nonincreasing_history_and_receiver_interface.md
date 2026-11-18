# MND30 — Materially nonincreasing records preserve the original favorable clock

**18 November 2026, version 2.** A same-path modification of MTR30. It makes the continuous material part of each retained height nonincreasing, preserves every actual physical jump increment and the entire original increasing clock, and has a small unweighted SIGNED full-current comparison at large fixed exponential scale. Its height remains a retained-history variable; no new phase-field transport inequality is asserted.

Sources: MTR30 `663ec6c341155ddf4063b650fac89c33f2dc96d7`, independent audit `a3efa2e93392e753d1a48b49b3b8ba2af34ea4cd`; OHE30 `22396f724ac817ea087d852d3bdc975b38d33e93`; CRG30 `a7a235af107b99c5641faa48eea28534c9bb41eb`, audit `04cd0fc904ae8b96e4c068bb7388181c3191fbdb`. The variant and its exact common-receiver factoring were discussed with /root before freezing.

## 1. Declared original inputs

Use the actual original law and original box stop of MTR/OHE. For
each immutable tag let its source-free classical height satisfy
\[
 dH_i=dM_i-dK_i,\qquad dK_i\ge0,\qquad
 g_i(t,z)=e^{-H_i(t,z)/\delta_i}\le g_{*,i}
\]
at every original sender and receiver. The actual material derivative
is \(b_i=TH_i\), evaluated only on the original path. Assume
\[
 D_i=\mathbb E_i\int_0^{T_*\wedge\tau_{\rm box}}|b_i(t,Z_t)|dt<\infty.
\]
For equal OHE scales \(\delta_i=c\alpha\), \(D_i\le C_T\alpha\) and
\(g_{*,i}\le e^{C_T/c}\) on a fixed physical strip.

Define the continuous original-sender history variables
\[
 A_i(t)={1\over\delta_i}
       \int_0^{t\wedge\tau_{\rm box}}|b_i|\,ds,\qquad
 P_i(t)={2\over\delta_i}
       \int_0^{t\wedge\tau_{\rm box}}(b_i)_+\,ds,
 \qquad 0\le P_i\le2A_i.
 \tag{1}
\]
For a fixed \(k>0\), use the honest gate
\[
 \tau_i^k=\inf\{t:A_i(t)\ge k\}.
\]
It is independent of the observation age. Retain the actual subpopulation
up to \(\tau_{\rm box}\wedge\tau_i^k\), with weight
\[
 g_i^\downarrow(t)=g_i(t,Z_t)e^{P_i(t)},\qquad
 H_i^\downarrow(t)=H_i(t,Z_t)-\delta_iP_i(t).
 \tag{2}
\]
At the gate use the true receiving value in (2); do not clip or
recenter its phase or height.

## 2. Exact material and clock identities

The continuous material part along the retained record is
\[
 T_{\rm record}H_i^\downarrow
 =b_i-2(b_i)_+=-|b_i|\le0.
 \tag{3}
\]
Since \(P_i\) is continuous, every original physical jump satisfies
\[
 \Delta H_i^\downarrow=\Delta H_i,\qquad
 \log{g_i^\downarrow(t,Z_t)\over
                 g_i^\downarrow(t,Z_{t-})}
 =\log{g_i(t,Z_t)\over g_i(t,Z_{t-})}.
 \tag{4}
\]
In particular the full paired tails and the original increment-even
row are untouched.

The actual semimartingale ledger is
\[
 dH_i^\downarrow=dM_i-dK_i^\downarrow,\qquad
 dK_i^\downarrow=dK_i+2(b_i)_+dt\ge dK_i\ge0.
 \tag{5}
\]
This differs from signed material compensation \(H-\int TH\), whose
new clock need not be increasing.

If the original clock dominates a paired curvature at the actual
sender, that domination is preserved: at a fixed sending history
the offset \(\delta_iP_i\) is constant under the two instantaneous
marks, so
\(\delta_w^2H_i^\downarrow=\delta_w^2H_i\).
All original favorable clock terms remain available on the retained
population.

Before and at the continuous gate,
\[
 1\le e^{P_i}\le e^{2k},\qquad
 0<g_i^\downarrow\le e^{2k}g_{*,i}.
 \tag{6}
\]
The record inequality (3) does NOT define a single-valued function
of phase after forgetting the history. In particular it must not
be replaced by the assertion \(TH_i^\downarrow(t,x,v)\le0\) for a
new classical phase field.

## 3. Exact population and source costs

Let \(\nu_i\) be the original box-killed weighted input and
\(\nu_i^\downarrow\) the input in (2), retaining the history.
Since \(e^{P_i}-1\le2e^{2k}A_i\) before the gate and
\(P(A_i\ge k)\le D_i/(k\delta_i)\),
\[
 \boxed{\quad
 \|\nu_i^\downarrow(t)-\nu_i(t)\|_{\rm TV}
 \le g_{*,i}(2e^{2k}+k^{-1}){D_i\over\delta_i}.
 \quad}
 \tag{7}
\]
The ordinary continuous additional weighted-source mass is at most
\[
 2e^{2k}g_{*,i}D_i/\delta_i,
\]
and the expected genuine gate-receiver weight is at most
\[
 e^{2k}g_{*,i}D_i/(k\delta_i).
 \tag{8}
\]
These are mass bounds. They do not by themselves bound an unbounded
optimized first variation at a gate.

The total masses are bounded by
\[
 \nu_i(1)\le g_{*,i}M_i,\qquad
 \nu_i^\downarrow(1)\le e^{2k}g_{*,i}M_i.
 \tag{9}
\]
At time zero the two weighted inputs agree exactly.

## 4. The unweighted full-current comparison

Apply MTR's four-term concave source chain to the two actual input
pairs. Set
\[
 \varepsilon=\sum_i g_{*,i}(2e^{2k}+k^{-1})D_i/\delta_i,\qquad
 M=(1+e^{2k})\sum_i g_{*,i}M_i,
\]
and assume \(\varepsilon\le M\). At every physical time, the observed
risk difference is bounded by \(CM^{1-p}\varepsilon^p\). The
age-integrated absolute Gaussian-production difference has the same
bound, with the structural GMA covariance factor. The common latent
positive part is fixed before observation.

Under the SAME exact common classical/positive weak-current
interface declared in MTR Section 5, integration of the two full
balances therefore gives
\[
 \boxed{\quad
 \left|\int_{T_0}^{T_1}\int_0^{T-r_f}
       ({\cal N}^\downarrow-{\cal N})\,dt\,dT\right|
 \le C_{\sigma,T_*}M^{1-p}\varepsilon^p .
 \quad}
 \tag{10}
\]
For the actual seeded observation add
\(C_{p,\sigma,T_*}M\zeta^p\log(T_*/r_f)\).
Both currents in (10) include every genuine box and auxiliary-gate
receipt and every continuous history source. The claim is about
one SIGNED complete-current integral. It is not a bound for the
integral of its absolute integrand or for a separately retained
reserve.

For equal scales and fixed \(k\), at fixed physical horizon,
\[
 \varepsilon=O_T(c^{-1}),\qquad M=O_T(1),\qquad
 \text{error}=O_T(c^{-p})\quad(c\to\infty).
 \tag{11}
\]
One can also choose \(k=c^{-a}\), \(0<a<1\), after fixing \(c\):
then \(\log(g_i^\downarrow/g_i)\le2c^{-a}\),
\(\varepsilon=O_T(c^{a-1})\), and the error is
\(O_T(c^{-p(1-a)})\).
All these are fixed choices before the classical and alpha limits.

The initial coarse supply stays positive for large \(c\): the
original compact own-height mean is \(O(\alpha)\), so its
exponential Jensen lower bound tends to the original positive color
mass. The auxiliary fine own-height/score estimates remain valid
with an \(e^{2k}\) mass factor because this input is a bounded
positive history reweighting of a subpopulation of the original
one. No fine record is reclassified as a new physical color.

A coercivity theorem for the compensated experiment would still
need to include its genuine gate receipts, or pay them by an
independent legitimate argument. Equations (8) or (10) do not
authorize dropping the gate sink from such a theorem.

## 5. Common-receiver constraints survive exactly after factoring history

At a fixed physical time and an original physical mark, the multiplier
\[
 a_i(\text{history})=e^{P_i}
\]
is the SAME before and after the mark. Hence (4) uses the original
phase weight \(g_i(t,z)\), even though the total weight is
history dependent.

Define the positive reweighted sender measure
\[
 d\mu_i^a(z,h)=
 \mathbf1_{\rm alive}\,a_i(h)\,d\mu_i(z,h).
\]
Then \(\nu_i^\downarrow=g_i\mu_i^a\).
The exact incoming graph flux is
\[
 d\mathsf F_i^\downarrow
 =\omega_i\,g_i(z)C_i^\downarrow(z)\,
                  q_i(z,h,w)\,d\mu_i^a(z,h)\,\nu(dw),
 \tag{12}
\]
on a common finite mark block. The observed dual \(C_i^\downarrow\)
is computed from the ACTUAL modified input. Every row/history
dependence stays inside the flux.

The native jump-minus-height-tangent factor relative to the flux
(12) is exactly
\[
 e^{u_i+a_i^C}-1-u_i,\qquad
 a_i^C=\log[C_i^\downarrow(z_w)/C_i^\downarrow(z)],\qquad
 u_i=\log[g_i(z_w)/g_i(z)].
\]
Equivalently, relative to the flux without its factor
\(C_i^\downarrow(z)\), the factor is
\(e^{u_i}C_i^\downarrow(z_w)-C_i^\downarrow(z)-u_iC_i^\downarrow(z)\).
No dual factor is counted twice.
Thus CRG's common-physical-receiver disintegration applies verbatim
to the original phase weight \(g_i\) and the reweighted sender
measure \(\mu_i^a\). In particular, for OHE,
\[
 g_0(t,y)g_1(t,y)=\mathfrak k(t,y)
\]
remains an EXACT receiver relation in that representation.
The history multiplier is in the incoming coefficients \(A_i,B_i\),
not in the one receiver-dependent variable being minimized.

If one instead writes the total history-dependent receiving weights,
then for two incoming histories
\[
 \mathfrak k(t,y)\le
 g_0^\downarrow(t,y|h_0)g_1^\downarrow(t,y|h_1)
 \le e^{4k}\mathfrak k(t,y).
 \tag{13}
\]
This is a valid weaker formulation. It retains the \(1/\alpha\)
strength of the logarithmic reciprocal constraint. It must not be
misread as equality of total receiving weights across histories.

## 6. Exact useful reduction and remaining obligation

At large fixed \(c\), original-sender material variation can be
replaced, at a small unweighted signed full-current cost, by a
recordwise nonincreasing material component. Unlike signed MTR,
this construction preserves the whole increasing height clock and
every physical receiving increment. Its actual common-receiver
constraints can still be expressed through the original phase
field.

The remaining experiment is nevertheless an actual HISTORY
experiment with an extra genuine gate. It is not a classical
transport-monotone phase solution. A proof that uses such a phase
property, erases the gate, or spends the original clock on paths
no longer retained would be invalid.

No general moderate-risk or substantial-age native coercivity
theorem follows from this interface. The exact unrestricted target
remains open.

## Version record

Version 1 is blob `138167e2e2503660af69d036603a2f509b4ee80f`.
Version 2 makes the normalization of the Section 5 finite-flux
jump factor explicit; the measure in (12) includes the sending dual
\(C_i^\downarrow\), so its relative factor is dimensionless. No
estimate or declared scope changes.
