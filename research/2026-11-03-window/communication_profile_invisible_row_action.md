# A nonconstant original profile can be blind to arbitrarily large row action

Date: 2026-11-03. Author: /root/communication.
Status: exact actual-row calibration; independent audit requested.

This tests whether the original profile's fidelity or jump-energy budget
could pay the extra unweighted quadratic action in QGS. The answer is
negative for those data alone: one fixed nonconstant classical profile
has the same generator action, carré du champ, first two martingale
moments, and expected bracket under rows with arbitrarily large finite
quadratic action, and under a row with infinite action.

The construction is one-dimensional, works at every stable order, and
uses actual deterministic-time additive full rows. It is not a
normalized two-anchor counterexample. Its action is relative to a
SPECIFIED additive reference; QAR can choose each already-known
additive row as its own reference, so this does not obstruct QAR itself.

## PIR1. The fixed classical profile

Let \(0<\sigma<2\), \(\nu(dw)=|w|^{-1-\sigma}dw\), \(a_0>0\),
\(T>0\), \(k>0\), and \(0<\varepsilon\le1\). Use the generator
\[
 L_a f(v)=\int
 [f(v+w)-f(v)-w1_{\{|w|\le1\}}f'(v)]a(w)\nu(dw).
\]
Write \(c_\sigma=\int(1-\cos w)\nu(dw)\). For \(h=T-t\), put
\[
 A(h)=\exp[-c_\sigma a_0 k^\sigma h^{1+\sigma}/(1+\sigma)],
 \qquad \ell_t=k(T-t),
\]
\[
 U(t,x,v)=\frac{\varepsilon}{2}
       [1+A(T-t)\cos(kx+\ell_tv)],\qquad 0\le t\le T.       \tag{PIR1}
\]
Then \(0\le U\le\varepsilon\), \(U\) is nonconstant and classical,
and direct differentiation gives
\[
       (\partial_t+v\partial_x+L_{a_0})U=0.
                                                               \tag{PIR2}
\]
It is smooth for \(t<T\), with the required one-sided classical
derivatives at \(T\), and extends to all \(t\le T\).

The idea is to change the row on every small-mark annulus while
annihilating the few Fourier modes visible to \(U\).

## PIR2. Exact annular median cancellation, including measurability

For \(n\ge0\), let
\[
 A_n=\{2^{-n-1}<|w|\le2^{-n}\},\qquad
 r_-=2^{-n-1},\quad r_+=2^{-n}.
\]
For \(\ell>0\), the function
\[
 F_n(\ell,r)=2\int_{r_-}^{r}(1-\cos(\ell s))s^{-1-\sigma}ds
\]
is continuous in \((\ell,r)\) and strictly increasing in \(r\).
Indeed its integrand is positive except at a discrete set.
Its total \(F_n(\ell,r_+)\) is positive. There is a unique
\(\theta_n(\ell)\in(r_-,r_+)\) satisfying
\[
 F_n(\ell,\theta_n(\ell))=\tfrac12F_n(\ell,r_+).          \tag{PIR3}
\]
Continuity and strict monotonicity give continuity of
\(\theta_n\) for \(\ell>0\). At zero define it by
\[
 \theta_n(0)^{2-\sigma}
   =\tfrac12(r_-^{2-\sigma}+r_+^{2-\sigma}).
\]
Dividing the integrand by \(\ell^2\) and using dominated convergence
shows that this extension is continuous at zero as well.

Define an even function \(H^{\rm med}_t\), separately on each
\(A_n\), to be \(+1\) on \(|w|\le\theta_n(\ell_t)\) and \(-1\)
on its complement in \(A_n\). This is jointly Borel in \((t,w)\),
has absolute value one, and satisfies exactly
\[
 \int_{A_n}H^{\rm med}_t(w)(1-\cos(\ell_tw))\nu(dw)=0.  \tag{PIR4}
\]
At \(\ell_t=0\) the identity is immediate. Evenness cancels the
sine and canonical linear terms. Hence every finite-annulus
perturbation built from \(H^{\rm med}\), and its infinite-annulus
limit, annihilates \(L U-L_{a_0}U\) exactly.

This alone preserves the fixed profile equation and its uniform
martingale/fidelity bounds. To preserve the carré du champ and
the first two martingale moments exactly, rather than only their
bounds, use the following two-frequency strengthening.

## PIR3. A Borel annular nullspace preserving two frequencies

Partition each \(A_n\) into three fixed even radial shells
\(A_{n,1},A_{n,2},A_{n,3}\) of EQUAL \(\nu\)-mass.
For \(m=1,2\), form the continuous vector
\[
 b_{m,n}(\ell)_j
   =\int_{A_{n,j}}[1-\cos(m\ell w)]\nu(dw),
             \qquad j=1,2,3.                         \tag{PIR5}
\]
Choose a Borel vector \(a_n(\ell)\in\mathbb R^3\) with
\[
 \|a_n(\ell)\|_\infty=1,\qquad
 b_{1,n}(\ell)\cdot a_n(\ell)
 =b_{2,n}(\ell)\cdot a_n(\ell)=0.                     \tag{PIR6}
\]
An explicit selection removes any measurable-selection issue:

* If \(c=b_{1,n}\times b_{2,n}\ne0\), take \(a_n=c/\|c\|_\infty\).
* If \(c=0\) and \(\ell>0\), take
  \((b_{1,n,2},-b_{1,n,1},0)/\max(b_{1,n,1},b_{1,n,2})\).
  All entries of \(b_{1,n}\) are positive, and \(b_{2,n}\) is a
  multiple of \(b_{1,n}\), so this works.
* At \(\ell=0\), take \((1,0,0)\).

Each case is Borel. Define \(H_t(w)=a_n(\ell_t)_j\) on
\(A_{n,j}\), and \(H_t=0\) outside \(\{0<|w|\le1\}\).
This is a jointly Borel, even function with \(|H_t|\le1\), and
\[
 \int_{A_n}H_t(w)[1-\cos(m\ell_tw)]\nu(dw)=0,
                      \qquad m=1,2.                 \tag{PIR7}
\]
Since one entry of \(a_n\) has absolute value one,
\[
 \frac13\nu(A_n)\le\int_{A_n}|H_t(w)|^2\nu(dw)
                           \le\nu(A_n).              \tag{PIR8}
\]
No continuity or differentiability of the selected coefficients
in \(t\) is needed by the original measurable-row class.

## PIR4. Actual full rows and their exact quadratic action

Fix \(0<\eta<a_0\). For \(N\ge1\), set
\[
 a_t^{(N)}(w)=a_0+\eta H_t(w)1_{\{2^{-N}<|w|\le1\}},
 \qquad
 a_t^{(\infty)}(w)=a_0+\eta H_t(w).
                                                               \tag{PIR9}
\]
All of these rows are even and satisfy the SAME full bounds
\[
                 a_0-\eta\le a_t^{(N)}(w)\le a_0+\eta.
\]
They are deterministic time-dependent Lévy characteristics.
The corresponding original additive processes exist directly
by the usual compensated Poisson construction; no limiting
martingale-problem selection or feedback well-posedness premise
is used. Set \(X_t=X_0+\int_0^tV_sds\).

Their actions relative to the specified constant row \(a_0\) obey
\[
 \frac{T\eta^2}{3}\frac2\sigma(2^{N\sigma}-1)
 \le
 \int_0^T\!\int|a_t^{(N)}-a_0|^2\nu(dw)dt
 \le
 T\eta^2\frac2\sigma(2^{N\sigma}-1).                 \tag{PIR10}
\]
Thus the finite-annulus actions are finite and arbitrarily large.
For \(N=\infty\), the inner action is infinite at EVERY time,
by PIR8. The median version has equality with the upper expression.

All generator cancellations pass to the infinitely many annuli
by absolute convergence: the relevant even increment remainders
are \(O(w^2)\), and \(\int_{|w|\le1}w^2\nu(dw)<\infty\).
Infinite unweighted action therefore causes no divergence in the
classical profile equation.

## PIR5. The same profile, carré du champ, and martingale budgets

As a function of velocity, \(U\) has only frequencies \(0,\pm\ell_t\),
and \(U^2\) has only \(0,\pm\ell_t,\pm2\ell_t\). PIR7 and evenness
therefore give, pointwise in the entire physical state,
\[
 L_{a_t^{(N)}}U=L_{a_0}U,\qquad
 L_{a_t^{(N)}}(U^2)=L_{a_0}(U^2),\qquad
                         N\in\mathbb N\cup\{\infty\}.           \tag{PIR11}
\]
Consequently the literal full-row receiving jump energy is also
unchanged pointwise:
\[
 \Gamma_{a_t^{(N)}}U
 :=L_{a_t^{(N)}}(U^2)-2U L_{a_t^{(N)}}U
 =\int[U(t,x,v+w)-U(t,x,v)]^2a_t^{(N)}(w)\nu(dw)
 =\Gamma_{a_0}U.                                      \tag{PIR12}
\]
Under every one of these ACTUAL laws,
\[
                        M_t^{(N)}=U(t,X_t,V_t)
\]
is a bounded true martingale, with the same deterministic terminal
profile \(\varepsilon[1+\cos(kX_T)]/2\).

Fix the SAME initial phase law for all rows. There is an exact
stronger comparison than the uniform bound. Put
\[
 Z_t=X_t+(T-t)V_t
     =X_0+TV_0+\int_0^t(T-s)dV_s.
\]
The characteristic exponents of \(mkZ_t\), for \(m=1,2\), are
identical to the baseline exponents, by PIR7 at \(\ell_s=k(T-s)\).
This remains true after mixing the common initial law. Since \(M_t\)
is affine in \(\cos(kZ_t)\), its first and second moments agree
exactly with the baseline at every \(t\):
\[
 E M_t^{(N)}=E M_t^{(0)},\qquad
 E[(M_t^{(N)})^2]=E[(M_t^{(0)})^2].                    \tag{PIR13}
\]
Here superscript \(0\) denotes the baseline row \(a_0\).
The expected bracket is consequently identical:
\[
 E[M^{(N)}]_t=E\langle M^{(N)}\rangle_t
   =E[(M_t^{(0)})^2]-E[(M_0^{(0)})^2]
   =E[M^{(0)}]_t.                                    \tag{PIR14}
\]
This is equality of the pointwise bracket integrand and its
expected integrated value. The entire martingale path law, or
the distribution of its random bracket, is NOT asserted to agree.

For the retained label \(I=0\), every ordinary-time squared fidelity
\(E|M_t^{(N)}-I|^2\) is exactly the same. In particular,
\[
 E|M_T^{(N)}-I|^2\le\varepsilon^2,\qquad
 E[M^{(N)}]_T\le\varepsilon^2.                         \tag{PIR15}
\]
The same nonconstant profile and the exact data PIR11--15 coexist
with every action in PIR10, including the infinite-action row.

## PIR6. What this excludes and what it leaves open

No universal finite upper bound on the quadratic distance to the
SPECIFIED row \(a_0\) can follow solely from these profile,
martingale-fidelity, or receiving-energy data. Finite-annulus
versions already disprove such a bound; an appeal only to
qualitative infinite-action pathology is unnecessary.

This does not say that the rows have poor endpoint overlap.
They are additive rows, and QAR may take each whole time-dependent
row as its incoming-known reference, giving zero reference error.
Nor does this realize a normalized sharp two-anchor family:
the label is one-color and the amplitude can be small.

The relevant possible replacement for unweighted action must
therefore retain what the original profile actually sees, for
example profile-weighted row discrepancies or exact generator
cancellations. PIR11--12 show that both can ignore an infinite
amount of microscopic row information. Converting such
profile-sensitive information into communication for a normalized
two-anchor profile remains a separate mathematical obligation.

## Dependency ledger

* QTG: communication_inverse_covariance_profile_transport_gate.md,
  b5af91a03064fb72611d299eb348315645d6396e — original classical
  stable Fourier profile and the distinction from normalized
  two-anchor data.
* QGS: communication_quadratic_row_action_overlap.md,
  ad1d802c1564d3093962dcb832ca5fdcb73622fd — specified-reference
  quadratic action criterion.
* QAR: communication_additive_reference_action_overlap.md,
  0e7c06f7d9aa88af08e69251385b1afa9eebcd82 — incoming-known
  additive references and the precise limitation discussed here.

