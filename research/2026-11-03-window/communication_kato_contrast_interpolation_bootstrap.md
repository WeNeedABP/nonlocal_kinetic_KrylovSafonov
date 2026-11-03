# Bounded-contrast interpolation reaches every additive subendpoint exponent in the power-Kato class

Date: 3 November 2026. Author: `/root/communication`.
Status: complete new proper-class theorem; independent audit requested.
Root independently reconstructed the new mark-splitting estimate.

The added quadratic-reference Kato hypothesis is the same as KQH.
There is no new coefficient regularity or smallness assumption.
The improvement over KVB is to use the already known velocity
regularity when estimating the coefficient error: bounded contrast
on larger marks lowers the power of the local quadratic action.
Finite iteration reaches every exponent below the additive kinetic
endpoint, for EVERY positive Kato power.

## KIB1. Exact theorem

Put \(\sigma=2s\in(0,2)\) and
\(\nu(dw)=|w|^{-d-\sigma}dw\). Retain the exact target's bounded
classical solution, full measurable increment-even row \(k\in
[\lambda,\Lambda]\), and bounded forcing. Write
\[
 M=\|f\|_{L^\infty(D)},\qquad
 H=\|h\|_{L^\infty(Q)},\qquad S=M+H.
\]
The word classical and essential-data conventions are precisely
those of QHT/KQH: the local stopped jump formula is valid, for
example under their local \(C^1_{t,x}C^2_v\) convention. No norm of
these classical derivatives enters the conclusion.

Assume there is ONE deterministic measurable increment-even
additive reference \(a(t,w)\in[\lambda,\Lambda]\), independent of
\((x,v)\), such that after the same exterior extension and null-set
repair used in KQH,
\[
 b(t,x,v)=\int |k(t,x,v,w)-a(t,w)|^2\nu(dw)
\]
has the uniform-in-start reference Kato bound
\[
 \kappa(u):=
 \sup_{(t,z)}
 E_{\mathsf R^{t,z}}\int_0^u b(t-r,Z_r)\,dr
       \le B u^\theta,\qquad 0<u\le u_0,\quad 0<\theta\le1 .
 \tag{KIB1}
\]
Here \(\mathsf R^{t,z}\) is the EXACT backward additive kinetic
reference, \(X'=-V\), with row \(a(t-r,w)\). The supremum, permitted
times and fixed structural \(u_0\) are those of KQH. The discrepancy
is zero outside the original equation region after extension.
The incoming reference is not refitted along a path.

Then, for EVERY
\[
                   0<\alpha<\frac{\sigma}{1+\sigma},
 \tag{KIB2}
\]
there is a finite constant depending only on
\(d,\sigma,\lambda,\Lambda,\theta,\alpha,u_0\) and the fixed
interior margins such that
\[
 \|f\|_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
 \le C_{\alpha,\theta}(1+B)^{N_\theta}(M+H).
 \tag{KIB3}
\]
For example the deliberately nonoptimal finite exponent
\[
                       N_\theta=\lceil6/\theta\rceil+10
 \tag{KIB4}
\]
is sufficient. The constant in (KIB3), unlike this coarse exponent,
may depend on the requested \(\alpha\). A separate kinetic scaling
argument can improve the displayed dependence on \(B\); it is not
needed here.

More precisely, on an interior cylinder the argument obtains
spatial exponent \(\delta\sigma/(1+\sigma)\) and velocity
\(C^{\delta\sigma}\) for every \(0<\delta<1\) with
\(\delta\sigma\ne1\). If \(1<\delta\sigma<2\), the latter means
\(C^{1,\delta\sigma-1}\). The full Euclidean estimate follows by
the same mean-zero additive time comparison as VBA.

This remains a PROPER-CLASS theorem. General comparable even
rows need not satisfy (KIB1), as the action obstructions in this
window demonstrate. No unrestricted target resolution is asserted.

## KIB2. A new interpolation estimate for the ORIGINAL coefficient error

Work at one base \((t,x,v)\) inside a fixed cylinder. Suppose the
ORIGINAL \(f\), on a slightly larger velocity neighborhood, has
\[
 |\delta_w^2 f(t,x,v)|\le A|w|^\beta,\qquad |w|\le r_0,
 \qquad \frac{\sigma}{2}<\beta<\sigma,
 \tag{KIB5}
\]
where \(0<r_0<1\), \(A\ge M\), and
\(\delta_w^2 f=f(v+w)+f(v-w)-2f(v)\).
For \(\beta>1\), (KIB5) follows from the actual local
\(C^{1,\beta-1}\) bound by cancellation of the linear Taylor terms.
For every larger mark use the ORIGINAL exterior bound
\(|\delta_w^2f|\le4M\).

Set \(e(w)=k(t,x,v,w)-a(t,w)\), so
\(|e|\le\Lambda-\lambda\) and \(\int e^2d\nu=b\).
Evenness gives
\[
 (L_k-L_a)f=\frac12\int e(w)\delta_w^2f\,\nu(dw).
 \tag{KIB6}
\]
This integral is absolutely convergent whenever \(b<\infty\)
under (KIB5). It is the difference of the actual generators on
the SAME original \(f\), including all large-mark values.

For \(0<r\le r_0\), Cauchy--Schwarz only on the small marks gives
\[
 \int_{|w|\le r}|e\,\delta_w^2f|d\nu
       \le C_\beta A\sqrt b\,r^{\beta-\sigma/2}.
 \tag{KIB7}
\]
On \(r<|w|\le r_0\), bounded contrast gives
\[
 \int_{r<|w|\le r_0}|e\,\delta_w^2f|d\nu
       \le C_\beta A r^{\beta-\sigma}.
 \tag{KIB8}
\]
The strict inequalities \(\beta>\sigma/2\) and \(\beta<\sigma\)
are used in exactly these two radial integrals. On \(|w|>r_0\),
bounded contrast and the original exterior bound give \(C_{r_0}M\).

For \(b\ge r_0^{-\sigma}\), choose \(r=b^{-1/\sigma}\).
Both (KIB7) and (KIB8) are then bounded by
\[
 C_{\beta,r_0} A b^{1-\beta/\sigma}.
\]
The large-mark constant is absorbed because \(b\ge1\).
For \(0<b<r_0^{-\sigma}\), use Cauchy--Schwarz over ALL marks:
\[
 \left|\int e\,\delta_w^2f\,d\nu\right|
 \le \sqrt b
       \left(\int|\delta_w^2f|^2d\nu\right)^{1/2}
 \le C_{\beta,r_0}A\sqrt b .
\]
Writing \(q=1-\beta/\sigma\in(0,1/2)\), the inequality
\(\sqrt b\le C_{r_0}b^q\) holds on this bounded range.
At \(b=0\), the generator difference is zero. We obtain the
uniform pointwise interpolation estimate
\[
             |(L_k-L_a)f|
               \le C_{\beta,r_0}A\,b^q,
        \qquad q=1-\frac{\beta}{\sigma}\in(0,1/2).
 \tag{KIB9}
\]
This improves the previous \(\sqrt b\) estimate as soon as
\(\beta>\sigma/2\). No derivative of \(k\) or \(a\), no row
symmetry, and no independent residual approximation is used.

## KIB3. The reference Kato potential pays the smaller power

For every \(q\in(0,1)\), Jensen on the probability space formed by
reference paths and normalized time gives
\[
 \begin{split}
 E_{\mathsf R}\int_0^u b(t-r,Z_r)^q\,dr
 &\le u^{1-q}
       \left(E_{\mathsf R}\int_0^u b(t-r,Z_r)\,dr\right)^q\\
 &\le B^q u^{\,1-q(1-\theta)} .
 \end{split}
 \tag{KIB10}
\]
The same upper bound holds if the integrand is stopped before
the true interior exit, by positivity. This is an expectation
under the original additive reference in (KIB1). It is not an
inference from an unconditional action bound under some other law.

By (KIB9), the ORIGINAL classical equation can now be written
locally as
\[
  (\partial_t+v\cdot\nabla_x)f-L_af
                      =h+(L_k-L_a)f .
\]
Apply the exact additive stopped formula on a smaller buffered
cylinder. The true exit, its overshoot and the fixed cutoff tail
cost at most \(C(M+H)u\), as in QHT/KVB. The coefficient-error
integral costs at most the right side of (KIB10) times
\(C_{\beta,r_0}A\). Therefore, for the SAME fixed bounded cutoff
extension \(F\) used in the local additive approximation,
\[
 |f(t,z)-R_{t,u}F(t-u)(z)|
 \le C S u+C_{\beta,r_0}A B^q
                         u^{\,1-q(1-\theta)} .
 \tag{KIB11}
\]
The reference law has absolutely continuous positive-time phase
marginals, so the original essential forcing and the permitted
null-set repairs are legitimate. Any null-time exception can be
removed by the already admitted classical continuity/stopped
formula. All receiver values in (KIB9) were values of original
\(f\), not an altered residual evolution.

There is no small-\(Bu^\theta\) restriction in (KIB10)--(KIB11).
This stage uses the exact additive reference formula, after
regularity has been established; it does not re-estimate a
likelihood by an exponential bound in a large-action regime.

## KIB4. One strict improvement step

Suppose the current local velocity regularity is
\(C^{\delta\sigma}\), with
\[
 \frac12<\delta<1,\qquad \delta\sigma\ne1.
\]
Set \(\beta=\delta\sigma\) and \(q=1-\delta\). The new approximation
exponent in (KIB11) is
\[
                 \delta_{\max}
                      =1-(1-\delta)(1-\theta)
                      =\delta+\theta(1-\delta).
 \tag{KIB12}
\]
It is strictly larger than \(\delta\) for every \(\theta>0\).

For any \(\delta'<\min(1,\delta_{\max})\) with
\(\delta'\sigma\ne1\), (KIB11) is an \(A' u^{\delta'}\)
local additive approximation, where
\[
                 A'\le C_{\delta,\delta'}
                             [S+A B^{1-\delta}].
 \tag{KIB13}
\]
If \(\theta<1\), equality \(\delta'=\delta_{\max}<1\) is also
permitted away from the integer velocity exponent. Strict
inequality is convenient for iteration.

The local analytic lemma in VBA6 applies for every
\(0<\delta'<1\): its weighted additive derivative tails use some
\(p\) with \(\delta'\sigma<p<\sigma\). It gives the next
spatial exponent \(\delta'\sigma/(1+\sigma)\) and actual velocity
\(C^{\delta'\sigma}\), including \(C^{1,\delta'\sigma-1}\) above
one. The dyadic second-derivative argument and mean-zero velocity
Taylor cancellation are already part of that proved lemma.
Only a fixed smaller buffer is consumed.

No integer regularity statement is required: the next exponent
can always avoid the single forbidden value \(1/\sigma\).

## KIB5. Finite iteration and constants

KVB2--4, using the exact KQH likelihood variance and the original
payoff variance, already supply an initial exponent
\[
       \frac12<\delta_0<\min(1,1/\sigma)
\]
on an interior cylinder. Its amplitude is at most
\[
 A_0\le C_{\theta,\sigma}
          (1+B)^{\,\lceil3/\theta\rceil+4}S .
 \tag{KIB14}
\]
This initial step is independent of the new interpolation lemma.
Its velocity exponent is below one, so there is no initial
integer ambiguity.

Choose successive exponents in the nonempty intervals
\[
 \delta_n+\frac{\theta}{3}(1-\delta_n)
       \ \le\ \delta_{n+1}\
       \le\delta_n+\frac{\theta}{2}(1-\delta_n),
 \qquad \delta_{n+1}\sigma\ne1 .
 \tag{KIB15}
\]
They are strictly below the available exponent (KIB12) and below
one. Consequently
\[
 1-\delta_n\le(1-\theta/3)^n(1-\delta_0)
                           \longrightarrow0 .
 \tag{KIB16}
\]
For a prescribed \(\alpha\) in (KIB2), choose a finite \(n\) for
which \(\delta_n\sigma/(1+\sigma)>\alpha\). The number of steps
depends only on \(\theta,\sigma,\alpha\) and the chosen initial
structural exponent. It never depends on \(B\), \(f\), or its
classical derivative norms.

Choose in advance that finite number of nested cylinders between
a fixed interior enlargement of the target and the target itself.
Every step has a positive velocity/spatial/time margin. Constants
from these finite margins may depend on the requested exponents.
No infinite sequence of shrinking physical domains is needed.

Since \(A_n\ge S\), (KIB13) can be bounded by
\[
 A_{n+1}\le C_n A_n(1+B)^{q_n},
          \qquad q_n=1-\delta_n .
\]
The exponents satisfy
\[
          \sum_{n\ge0}q_n
             \le\frac{3(1-\delta_0)}{\theta}
             <\frac{3}{2\theta}.
 \tag{KIB17}
\]
Together with (KIB14), this is covered by the coarse exponent
(KIB4). The finite product of the \(C_n\) is absorbed in
\(C_{\alpha,\theta}\). Thus the bound is polynomial in \(1+B\);
its power need not grow as \(\alpha\) approaches the endpoint,
although its constant can and does deteriorate.

For the final time estimate, use the additive approximation at
the last noninteger exponent and the proved phase regularity.
Integrated spatial noise costs \(u^{\delta_n}\). If
\(\delta_n\sigma<1\), the velocity increment moment costs the
same power. If \(\delta_n\sigma>1\), then \(\sigma>1\); the exact
reference velocity has a finite zero mean, so the linear Taylor
term cancels and the remainder costs \(u^{\delta_n}\).
The genuine ballistic spatial shift costs
\(u^{\delta_n\sigma/(1+\sigma)}\), and the actual exit cost
\(O(u)\) is smaller. This gives the full Euclidean exponent
\(\delta_n\sigma/(1+\sigma)\), hence (KIB3).

## KIB6. Explicit strict examples and the scope gain

The concrete KQH soft-cutoff rows remain examples. For
\(0<p<\min(d,\sigma)\) and \(\sigma/2<\gamma\le\sigma\), their
bounded even coefficient differs from an additive constant by
\[
 \epsilon\,1_{\{0<|v|<1,\ |w|\le1\}}
         \min\!\left(
            \left(\frac{|w|}{|v|^{p/\sigma}}\right)^\gamma,1
              \right).
\]
They have \(b(v)\asymp\epsilon^2|v|^{-p}\) on the active region,
unbounded essential supremum of \(b\), and infinite unweighted
mark \(L^1\) discrepancy at every active velocity when
\(\gamma\le\sigma\). Their reference Kato power is
\(\theta=1-p/\sigma>0\). KIB now gives every
\(\alpha<\sigma/(1+\sigma)\) for this whole class, with constants
depending on \(p,\epsilon\) through the stated Kato data.

Likewise KQH's mixed-norm criterion
\(b\in L_t^qL_{\rm phase}^p\), with
\(1-1/q-d(1+2/\sigma)/p>0\), supplies a positive \(\theta\)
and therefore the same subendpoint exponent range.

These conclusions are substantially stronger than retaining the
one-step exponent \((1+\theta)\sigma/[2(1+\sigma)]\).
They do not admit arbitrary measurable even stable rows: a
uniform-in-start additive-reference Kato bound is still an
explicit extra hypothesis. The unrestricted target and the
original common-clock communication gate remain open.

## Exact dependency ledger

- KQH, `communication_reference_kato_quadratic_holder.md`,
  `e73a5d4ce6ca4801ca17d75a5edf3389830396ff`.
- KQD, `communication_reference_kato_dyadic_holder.md`,
  `5b2b6b9f3c92f63d13b9786ba39c952bc32364d0`;
  combined independent audit
  `alternative_audit_reference_kato_holder.md`,
  `1e94da29200c19acc5a2df31545ef23ae7d57dbb`.
- VBA, `communication_variance_bootstrap_quadratic_holder.md`,
  `936cac40116b754cb58a40648755773ddd6a4080`.
- KVB, `communication_kato_variance_bootstrap_holder.md`,
  `71004e62d0250ecbdf085528bdcd3e519d48b8aa`;
  combined independent audit
  `alternative_audit_variance_holder_bootstraps.md`,
  `f679772197879c07844f8ae4380916be5fc2cc18`.
- QHD, `root_local_dyadic_additive_holder_upgrade.md`,
  `d9d72ba92d94f6f17b1a8e6c1a011084a4dd6b5c`,
  independently audited in
  `communication_audit_local_dyadic_holder_upgrade.md`,
  `35f027907982adedd9eb6819b9b4f70c42a2426a`.

The new content is KIB2's bounded-contrast interpolation and its
finite recurrence KIB12--17. The preceding exact-law, true-exit,
essential-data, and local analytic facts are used in their
already audited scopes.

