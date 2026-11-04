# A transport-invariant weighted barrier and inward logarithmic contacts

Date: 2026-11-04. Author: `/root/core_challenge`, from `/root`'s proposed
velocity-weighted invariant barrier. Abbreviation: IWB.

Status: the barrier estimate and the fixed-strip spatial contact estimate
below are proved. The initial-time face remains open. In particular this
does not establish the target Hölder theorem.

This is a different barrier from the spatial-power ansatz excluded in
`challenge_natural_scale_contact_barrier_cancellation.md` (NSC). Its
transport derivative is exactly zero; no time exponential is inserted.

## IWB1. Parameters and the exact global generator bound

Write \(\langle z\rangle=(1+|z|^2)^{1/2}\). Choose

\[
\max(0,\sigma-d)<\beta<\min(1,\sigma),\qquad
\max(1,\sigma)<M<d+\beta,\qquad m=M-\beta\in(0,d).
\tag{IWB1}
\]

Such choices exist for every \(d\ge1\), \(0<\sigma<2\). One convenient
choice is \(\beta=\sigma/2\) and any
\(\max(1,\sigma)<M<1+\sigma/2\).

On a fixed time strip \(|t|\le H\), set

\[
y=x-tv,\qquad V=\langle v\rangle,\qquad Y=\langle y\rangle,
\qquad
\Psi(t,x,v)=Y^M V^{-m}+V^\beta.
\tag{IWB2}
\]

Then

\[
(\partial_t+v\cdot\nabla_x)\Psi=0,
\qquad
\Psi\ge c_H\langle(x,v)\rangle^\beta,
\tag{IWB3}
\]

and, uniformly over all original comparable increment-even rows,

\[
\int_{\mathbb R^d}|\delta_w^2\Psi(t,x,v)|
                    |w|^{-d-\sigma}\,dw
\le C_H\Psi(t,x,v)V^{-\sigma}.
\tag{IWB4}
\]

In particular \(|L_k\Psi|/\Psi\le C_H V^{-\sigma}\). The constant may
depend on the fixed horizon; no uniformity as \(H\to\infty\) is claimed.

For IWB3, if \(Y\ge V\), then \(Y^M V^{-m}\ge Y^\beta\); if \(Y<V\),
the second term is at least \(Y^\beta\). Also
\(|x|\le |y|+H|v|\). This proves coercivity and the lower bound. The
transport identity follows by differentiating \(x-tv\).

Here is a proof of IWB4 that includes the potentially dangerous receivers
near zero velocity. The second summand \(V^\beta\) satisfies the usual
centered-difference estimate \(C V^{\beta-\sigma}\), by splitting marks
at a fixed fraction of \(V\). For the first summand write
\(a(v)=\langle x-tv\rangle^M\) and \(b(v)=\langle v\rangle^{-m}\).
On \(|w|\le cV\), denominators at \(v,v\pm w\) are comparable to \(V\).
The exact product second-difference expansion bounds the integral by
the sum of three terms:

1. \(C V^{-m}\int_{|w|\le cV}|\delta_w^2 a|\nu(dw)\);
2. \(C Y^M V^{-m-2}\int_{|w|\le cV}|w|^2\nu(dw)\);
3. \(C_H V^{-m-1}\int_{|w|\le cV}|w|^2(Y+|w|)^{M-1}\nu(dw)\).

For the first term, if \(Y\ge V\), the bound is
\(C_H V^{-m}Y^{M-2}V^{2-\sigma}\), with the harmless modification of
the splitting constant when \(H>1\). If \(Y<V\), split also at a fixed
multiple of \(Y\). The smaller marks contribute \(C_H Y^{M-\sigma}\)
before multiplication by \(V^{-m}\); the larger marks contribute
\(C_H V^{M-\sigma}\). The strict inequality \(M>\sigma\) is used here.
Equivalently, uniformly in both cases,

\[
\int_{|w|\le cV}|\delta_w^2 a|\nu(dw)
\le C_H\{Y^M V^{-\sigma}+V^{M-\sigma}\}.
\]

The second and third terms are bounded by
\(C_H(Y^M V^{-m-\sigma}+V^{\beta-\sigma})\), using separately
\(Y\ge V\) and \(Y<V\). Thus all small marks have the required bound.

For \(|w|>cV\), the unshifted value costs
\(C\Psi V^{-\sigma}\). Put \(v'=v+w\) in each shifted-value integral.
When \(|v'|\le c'V\), the mark has size comparable to \(V\), and

\[
\begin{split}
&\int_{|v'|\le c'V}
 \langle x-tv'\rangle^M\langle v'\rangle^{-m}
                     |v'-v|^{-d-\sigma}\,dv'\\
&\qquad\le C_H (Y+V)^M V^{-d-\sigma}
             \int_{|v'|\le c'V}\langle v'\rangle^{-m}\,dv'
\le C_H (Y+V)^M V^{-m-\sigma}.
\end{split}
\]

This is precisely where \(m<d\) is needed. The estimate is valid also
for bounded \(V\), after changing the constants. On the remaining
region, \(\langle v'\rangle\gtrsim V\). Marks of size comparable to
\(V\) give the same bound; for \(|w|\gg V\), use

\[
\langle x-tv'\rangle^M\langle v'\rangle^{-m}
\le C_H\{Y^M |w|^{-m}+|w|^\beta\}.
\]

The resulting integrals are bounded by
\(C_H(Y^M V^{-m-\sigma}+V^{\beta-\sigma})\), since \(\beta<\sigma\).
This proves IWB4 without differentiating the row.

## IWB2. Native positivity and the paid source ratio

Use the native classical failure interface NCI on a fixed strip, with
\(TW_n+L_{k_n}W_n=g_n\), the polynomial receiving envelope, and its
slow diagonal. The argument of NPL1--2, using IWB3 instead of its former
barrier, gives one fixed \(K\) such that

\[
u_{n,0}=W_n+K\alpha\Psi,\qquad
u_{n,1}=1-W_n+K\alpha\Psi,
\qquad u_{n,i}\ge\alpha\Psi
\tag{IWB5}
\]

on all receivers, for large \(n\) at fixed \(\alpha\). The same original
Borel exterior values are retained. On valid classical sources,

\[
\frac{|(T+L_{k_n})u_{n,i}|}{u_{n,i}}
\le C_H V^{-\sigma}+\frac{\|g_n\|_\infty}{\alpha\Psi}.
\tag{IWB6}
\]

The last term tends to zero in the native index before alpha is sent to
zero. This estimate does not introduce a global time exponential, whose
constant source would destroy the velocity decay. After reversing time
and position to the original forward convention, the same absolute
source ratio applies to \(Tu-L_ku=h\).

At the NSC inward natural-scale far geometry
\(x_0=-x_1=(R/2)e\), \(v_0=-v_1=-A R^{1/(1+\sigma)}e\), with fixed
\(A,H\) and \(R\to\infty\),

\[
\Psi_i\asymp A^{-m}R^{E},\qquad
E=\frac{M\sigma+\beta}{1+\sigma},\qquad
\frac{|L_k\Psi_i|}{\Psi_i}
\le C_H A^{-\sigma}R^{-\sigma/(1+\sigma)}.
\tag{IWB7}
\]

Consequently, strict far coercivity for the inward logarithmic penalty
requires \(C_0<2E\), while its leading favorable transport is
\(2AC_0R^{-\sigma/(1+\sigma)}\). There is no opposing source term
linear in \(A\). This removes the particular cancellation in NSC7--8.
It does not control the natural-center derivative errors in NSC2.

## IWB3. Fixed inward centers avoid that derivative error

There is a cleaner fixed-strip calculation. Put

\[
R=|x_0-x_1|>0,\quad e=(x_0-x_1)/R,
\quad P=B\{|v_0+Ae|^2+|v_1-Ae|^2\}-C_0\log R.
\tag{IWB8}
\]

For inward centers, the exact paired transport derivative is

\[
T_{\rm space}P
=\frac{2BA}{R}|(v_0-v_1)_\perp|^2
 -\frac{C_0}{R}(v_0-v_1)\cdot e.
\tag{IWB9}
\]

Thus if \(|v_0+Ae|+|v_1-Ae|\le A\), it is at least \(C_0A/R\).
This holds in every dimension, with no first-order radial relocation
error. For each velocity variable, the receiving quadratic has Hessian
\(2BI\); the standard paired exponential estimate gives the logarithmic
collision upper bound \(C B^{\sigma/2}\), independently of its linear
term. Indeed the paired exponential is at least
\(e^{-B|w|^2}\cosh(2Bq\cdot w)\ge e^{-B|w|^2}\).

The following placement calculation is conditional only on a high score
being available at the time under consideration. It records all powers.
Use \(\beta=\sigma/2\) and \(\max(1,\sigma)<M<1+\beta\). Let
\(F_i=-\log u_i\), so IWB5 gives
\(F_i\le\log(1/\alpha)-\log\Psi_i\). Assume the global spatial/velocity
maximum of \(F_0+F_1-P\) is at least

\[
2\log(1/\alpha)-(2\sigma+\varepsilon)\log A-C_\varepsilon.
\tag{IWB10}
\]

Here \(A\ge2\), and the finite constants are independent of \(\alpha\)
and the native index. At the original sharp anchors, IWB10 is available
using the VFC receiving estimate on balls of radius \(\delta A\) around
the inward centers: the average native deficit is at most
\(C_\delta\alpha A^\sigma\). The barrier there is \(O_H(A^\beta)\).
The anchor spatial separation has a structural positive lower bound:
first use VFC/DSC on ONE fixed common positive-volume receiver ball.
Its low and high average deficits are \(O(\alpha)\). The sharp same-time
modulus at the SAME receiving velocity therefore gives, with
\(p=1+\sigma\),
\[
1-C\alpha\le R_{\rm anchor}^{\alpha/p}.
\]
For small alpha, this implies
\(R_{\rm anchor}\ge(1-C\alpha)^{p/\alpha}\ge e^{-2Cp}>0\).
The normalization also bounds it above. The native approximants inherit
the estimate in their native-index limit. Thus the candidate term
\(C_0\log R_{\rm anchor}\) has only a fixed debit; it is not silently
dropped when establishing IWB10.
Choose \(B=K_1\log A/A^2\), first fixing a large \(K_1\), and then a
small fixed \(\delta\), so that the candidate quadratic loss
\(O(K_1\delta^2\log A)\) is absorbed in \(\varepsilon\log A\).
This only supplies IWB10 at those anchor times, not at every time freely.

Take \(0<C_0<\beta\). The coarse lower bound
\(\Psi_0\Psi_1\ge c_H(1+R)^\beta\), and the nonnegative logarithmic
penalty at \(R\le1\), imply at a high maximum

\[
B\{|v_0+Ae|^2+|v_1-Ae|^2\}\le C\log A+C_H.
\tag{IWB11}
\]

After fixing \(K_1\) sufficiently large and then \(A\) sufficiently
large, this gives the required relative closeness to the two inward
centers. In particular \(|v_i|\asymp A\). If \(R\ge C_H A\), then
at least one \(|x_i-tv_i|\ge cR\), whence

\[
\Psi_0\Psi_1\ge c_H R^M A^{2\beta-M}.
\]

IWB10 therefore improves the separation bound to

\[
R\le C_H A^\gamma,\qquad
\gamma=\frac{M+\sigma+\varepsilon}{M-C_0}.
\tag{IWB12}
\]

Choose \(\varepsilon,C_0>0\) so small that
\(\varepsilon+(1+\sigma)C_0<\sigma(M-1)\). Then
\(1<\gamma<1+\sigma\). For a fixed strip, IWB9--12 give

\[
T_{\rm space}P\ge c_H A^{1-\gamma},\qquad
B^{\sigma/2}+A^{-\sigma}
=o(A^{1-\gamma}).
\tag{IWB13}
\]

The native source remainder in IWB6 is sent to zero afterwards. Thus a
high global contact in the original forward convention cannot be an
interior or terminal spacetime maximum: the favorable transport exceeds
both its logarithmic collision allowance and its actual source ratio.
Equivalently, the high spatial maximum has a strictly negative forward
upper time derivative, wherever the envelope derivative is tested.
The standard fixed-compact viscosity/envelope argument supplies this
formulation without assuming a smooth maximizer selection.

An essential source bound does not require choosing an exceptional row
value at the contact. On a fixed finite receiving ball, use the continuous
classical positive field in the logarithmic upper Pucci expression and
pass from ordinary sources to the contact. On the exterior, positivity
alone gives the upper bound
\(1-u(v+w)/u(v)\le1\), so its upper contribution is at most
\(C R_0^{-\sigma}\). The explicit barrier-source bound IWB6 is continuous
as an upper bound in the source. Send \(R_0\to\infty\), after the native
domain limit if needed. This is the same finite-radius contact repair as
NET, with positivity making the exterior upper bound particularly simple.

## IWB4. The remaining initial-time face is not paid

A global spacetime maximum may occur at the EARLIEST available forward
time. At that face the time derivative has the opposite one-sided
inequality, and IWB13 gives no contradiction. The native future buffer
becomes an ancient forward interval; it does not by itself exclude this
face.

The constants in IWB4 and IWB12 depend on the strip. Taking a longer
strip after choosing \(A\), or inserting a time tilt large enough to
move the maximum away from its initial face, must be quantified afresh.
Neither operation is free. In particular the barrier is cheap on
\(x\approx tv\); two inward characteristic centers can have separation
of order \(A|t|\) on the ancient face. The term \(-C_0\log R\) then
favors that face in the contact score. No claim of contradiction is
made by dropping it.

The new executable obligation is to pay this initial face, for example
by a source-controlled time or contact-set argument. The former far
spatial-power cancellation has been removed; the original theorem and
the temporal boundary obligation remain open.
