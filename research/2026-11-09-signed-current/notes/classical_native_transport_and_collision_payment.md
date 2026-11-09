# Classical native transport and collision drifts are separately paid

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: CTP.
Status: **conditional exact classical-field ledger; independent audit requested**.

FPR pays a raw absolute velocity-curvature clock on its own selected common
law. If the same field is classical and retains its original backward
equation on the visited domain, this also pays its deterministic kinetic
transport derivative. The two drift terms are then small separately, rather
than only after cancellation in the field semimartingale.

The classical hypothesis and the source/exit condition below are explicit.
They are not transferred to FPR's merely continuous ancient limit profile.
Recovering a suitable original classical prelimit, with its own complete
range and true-exit estimates, is a separate task.

## 1. Precise classical input and orientation

Fix \(0<\sigma<2\) and \(\nu(dw)=|w|^{-d-\sigma}dw\). Use the native
forward-path convention \(X'=V\), with

\[
T=\partial_t+v\cdot\nabla_x,\qquad
L_kU(t,z)=\frac12\int\delta_w^2U(t,z)k(t,z,w)\nu(dw),
\]
\[
\delta_w^2U(t,x,v)
=U(t,x,v+w)+U(t,x,v-w)-2U(t,x,v).
\]

Let \(U\) be the SAME classical native field, \(C^1\) in time and position
and \(C^2\) in velocity locally, with the full tail integrals used below
well defined. On an open region where the original equation holds, assume

\[
TU+L_kU=f,\qquad
\lambda\le k(t,z,w)\le\Lambda,\qquad k(t,z,w)=k(t,z,-w).
\tag{CTP1}
\]

This is the backward martingale orientation appropriate to FPR's reflected
ancient profile. Reversing the original PDE changes the source sign but
does not change any absolute estimate below.

The field must be defined at every receiving velocity used by its full
nonlocal integral, including velocities outside the equation region.
Let \(\zeta\) be a bounded stopping time no later than exit from that
region. The exit value is always the true postjump value \(U(\zeta,Z_\zeta)\);
there is no killed value or truncated receiving tail.

Put

\[
H(t,z)=\min(U(t,z),1-U(t,z)),\quad
A_U(t,z)=\int|\delta_w^2U(t,z)|\,\nu(dw),\quad
r(w)=\min(|w|^2,1).
\]

Choose a positive continuous \(\varepsilon(t)\), and use FPR's exact
folded row

\[
q(t,z,w)=\frac{\Lambda+\lambda}{2}
-\frac{\Lambda}{2}
 \frac{\delta_w^2H(t,z)/[\varepsilon(t)r(w)]}
 {\sqrt{1+\{\delta_w^2H(t,z)/[\varepsilon(t)r(w)]\}^2}}.
\tag{CTP2}
\]

It is even and satisfies
\(\lambda/2\le q\le\Lambda+\lambda/2\).
Let \(Q\) be an actual common Hunt family with this pointwise generator
on the required region, stopped at \(\zeta\). Its existence is an explicit
input, obtained by FPR's construction when that construction's all-birth,
continuity, localization and full-field premises hold for this same
classical profile. No law is imported from a different profile.

Define the deterministic smoothing rate
\[
\eta(t)=\frac{\Lambda}{4}\varepsilon(t)
               \int r(w)\nu(dw).
\]

Assume that the usual localized classical martingale formulas are valid
on \(Q\), and that their stopped passage is justified by the displayed
initial, source, smoothing and true-exit costs. For instance the
corresponding uniform-integrability/range envelope on increasing
localizations is sufficient. This hypothesis is retained when only a
local classical blowup is available.

## 2. The folded supermartingale, including the real source

Concave Tanaka, with the same left subderivative
\(s(u)=1\) for \(u\le1/2\) and \(s(u)=-1\) otherwise, gives the native
folded decomposition

\[
H(t,Z_t)=H(0,Z_0)+M_t^H-K_t
        +\int_0^t(|f(s,Z_s)|+\eta(s))\,ds,
\quad t\le\zeta,
\tag{CTP3}
\]
where \(K\) is continuous increasing and
\[
dK_t\ge\frac{\lambda}{4}A_U(t,Z_t)\,dt.
\tag{CTP4}
\]

Here and below the time integrals stop at \(\zeta\). The replacement of
\(s(U)f\) by \(|f|\) adds the nonnegative clock
\(|f|-s(U)f\); it does not discard a signed source.

To reconstruct the coercivity, write the nonnegative concavity remainder
\[
R_H(u,u')=H(u)+s(u)(u'-u)-H(u'),\quad
R_{\rm pair}=R_H(U,U_+)+R_H(U,U_-).
\]
Then
\[
\delta_w^2H=s(U)\delta_w^2U-R_{\rm pair},\qquad
|\delta_w^2U|\le|\delta_w^2H|+R_{\rm pair}.
\]
The jump part of the folded drift equals
\[
\frac12\int
 \bigl[(q-k)\delta_w^2H-kR_{\rm pair}\bigr]\nu(dw).
\]
FPR's pointwise comparison
\[
(q-k)\delta_w^2H
\le-\frac{\lambda}{2}|\delta_w^2H|
+\frac{\Lambda}{2}\varepsilon(t)r(w)
\]
therefore gives CTP4, with a further favorable nonnegative remainder.
Any continuous concavity local-time term is also favorable and remains in
\(K\). For a classical field of the present pure-jump kinetic path it
vanishes, but its removal is not needed for the inequality.

Let \(I\in\{0,1\}\) be the actual initial tag and define the paid stopped
budget
\[
\begin{aligned}
\Delta_\zeta={}&
\mathbb E|U(0,Z_0)-I|
+\mathbb E\operatorname{dist}(U(\zeta,Z_\zeta),[0,1])\\
&+\mathbb E\int_0^\zeta|f(t,Z_t)|dt
+\int_0^{\|\zeta\|_\infty}\eta(t)dt.
\end{aligned}
\tag{CTP5}
\]

Since \(H_0\le|U_0-I|\) and
\(H_\zeta\ge-\operatorname{dist}(U_\zeta,[0,1])\), optional sampling in
CTP3 gives
\[
\mathbb E K_\zeta\le\Delta_\zeta,\qquad
\mathbb E\int_0^\zeta A_U(t,Z_t)dt
\le\frac4\lambda\Delta_\zeta.
\tag{CTP6}
\]

The localized version uses the true overshoot at each localization before
passing to the limit. A finite expectation only at the final unstopped
time is not silently substituted for that localization premise.

## 3. Absolute transport is paid before any copied-observation estimate

The original pointwise classical equation and evenness give
\[
|TU(t,z)|
\le |f(t,z)|+\frac{\Lambda}{2}A_U(t,z).
\tag{CTP7}
\]
This inequality uses the original row \(k\), while its expectation is taken
directly on the selected \(q\)-law. That is legitimate because CTP7 is a
pointwise statement about the SAME field on the equation region.

Likewise the actual row bound gives
\[
|L_qU(t,z)|\le\frac{\Lambda+\lambda/2}{2}A_U(t,z).
\tag{CTP8}
\]

Combining CTP5--8 proves the separate native payments
\[
\boxed{\quad
\mathbb E\int_0^\zeta
  \bigl(|TU(t,Z_t)|+|L_qU(t,Z_t)|\bigr)dt
\le C_{\lambda,\Lambda}\Delta_\zeta .
\quad}
\tag{CTP9}
\]

Thus the small actual finite-variation drift
\(TU+L_qU\) is not the only controlled quantity in this classical setting.
Transport and collision mean each define a signed occupation measure of
total variation \(O(\Delta_\zeta)\).

This conclusion is independent of any derivative of \(k\) or \(q\), and of
the size of the classical derivatives of \(U\). Those derivatives enter
only the validity of the pointwise equation and the localized formula.

## 4. Exact weighted identity and what it does not transfer

For any bounded predictable \(a_t\),
\[
\left|\mathbb E\int_0^\zeta a_t\,TU(t,Z_t)dt\right|
\le C\|a\|_\infty\Delta_\zeta.
\tag{CTP10}
\]
In particular one may retain the signed transport term while testing
against a bounded observation conditional expectation, instead of
absorbing it through a separate generic score bound. This is still an
expectation on actual occupation. If a copied expression contains a
different receiving prior, an unbounded score, or a singular crossing
weight, CTP10 does not identify that expression with this one.

For a smooth bounded phase test \(\phi\), the ordinary product formula is
\[
\begin{aligned}
d\,\mathbb E[U(t,Z_t)\phi(t,Z_t)]
={}&\mathbb E\bigl[
 U(T\phi+L_q\phi)+\phi(TU+L_qU)
 +\Gamma_q(U,\phi)\bigr]dt,\\
\Gamma_q(U,\phi)
={}&\int\Delta_wU\,\Delta_w\phi\,q(t,z,w)\nu(dw).
\end{aligned}
\tag{CTP11}
\]
Bounded stopped endpoints are understood by localization if necessary.
The native jump-square budget, when supplied by the same folded ledger,
controls the last term by Cauchy--Schwarz against the actual test energy
\(\int q|\Delta\phi|^2\nu\). If \(\phi=\phi(t,x)\) is independent of
velocity, that term is exactly zero. In this case CTP11 retains the
ordinary spatial transport identity with both actual drift measures
separately paid by CTP9.

For a velocity-independent smooth field \(U=g(t,x)\), \(A_U=L_qU=0\),
so CTP1 reduces pointwise to
\(\partial_tg+v\cdot\nabla_xg=f\) on its equation region. This illustrates
the deterministic transport obstruction to a persistent sharp spatial
label. It does not provide a quantitative conclusion for fields only
approximately independent of velocity under a changing occupation law.

## 5. Remaining native and copied obligations

The exact unconditional statement proved by CTP is the implication from
the stated classical common-law/source/exit premises to CTP3--11.
Applying it to the target failure sequence requires a source record for
the original classical prelimit, including:

- the equation region after blowup and the full receiving extension;
- the common \(q\)-law constructed from that SAME profile;
- the true stopped range/overshoot and source costs in CTP5;
- the authorized limit order before replacing the classical profile by an
  ancient continuous limit.

An occupation bound on \(TU\) is not automatically a bound for
\(TU\) on a source birth measure, a copied receiving measure, or an
artificial free flight. In particular it does not yet pay the copied
prior refit \(\mu\to\mu G\), and it does not identify ordinary-time
spatial posterior values on singular crossing traces.

The next test is an exact joint transport/current identity whose actual
transport factor is bounded, or whose excess weight is controlled by
OPRT/OPE. Such an identity must preserve the actual prior of every term.
No complete target resolution is asserted.

Exact frozen inputs:

- FPR, `research/2026-11-08-endpoint-communication/notes/pointwise_folded_pucci_row_native_realization.md`,
  blob `7c1ff7b4ed5a69584c75f81e158f04698308def3`: folded row, coercive comparison, common-family and native ledger mechanism.
- AHB, `research/2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
  blob `1f03dfed40ed048469ae409ca9921d6bc36be82c`: an example of a whole-profile range envelope and true actual-law moment payment. Its continuous ancient profile is not itself assumed classical here.
- CBRF, `research/2026-11-08-endpoint-communication/notes/native_clipped_curvature_and_relative_birth_refit.md`,
  blob `6f50d7b5b3974bedba713b407994f87787f7adf0`: separate clipped absolute-curvature consequences, when needed. CTP9 concerns the raw classical field.
