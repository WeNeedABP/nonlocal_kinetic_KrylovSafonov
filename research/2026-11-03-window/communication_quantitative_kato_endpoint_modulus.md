# A quantitative near-endpoint modulus for the power-Kato class

Date: 3 November 2026. Author: `/root/communication`.
Status: complete quantitative candidate; independent audit requested.
The constants and growing number of interior buffers are tracked
explicitly. This is not inferred merely by letting the exponent
tend to the endpoint in an unquantified Hölder theorem.

## QKM1. Statement

Retain KQH's exact classical problem, one fixed measurable even
additive reference, and uniform-in-start quadratic action bound
\[
                         \kappa(u)\le B u^\theta,
                      \qquad 0<\theta<1 .
\]
Write \(S=M+H\) and \(\alpha_*=\sigma/(1+\sigma)\).
There are constants \(C_0,C_1,N<\infty\), depending only on
\(d,\sigma,\lambda,\Lambda,\theta\), the fixed Kato horizon and
interior margins, such that for two points \(z,z'\) in the
requested interior cylinder, with Euclidean distance
\(0<\varrho=|z-z'|\le1/2\),
\[
 |f(z)-f(z')|
 \le C_0(1+B)^N S\,
       \varrho^{\alpha_*}
       \exp\!\left(
          C_1[\log\log(e^e/\varrho)]^2
            \right).
 \tag{QKM1}
\]
For example a coarse \(N=\lceil5/\theta\rceil+8\) is sufficient.
No optimal constant in the squared-logarithmic exponential is
claimed.

The right side tends to zero as \(\varrho\downarrow0\) and is
smaller than every fixed strict-subendpoint power for
sufficiently small \(\varrho\). SKE supplies actual classical
families requiring an extra factor of this SAME growth type,
with a possibly different positive constant in its exponent.
Thus a fixed logarithmic-power replacement is impossible in
general. This remains an added-Kato-class statement, not a
solution of the unrestricted target.

## QKM2. Use second increments uniformly through the integer velocity exponent

KIB's interpolation requires only a second-increment bound,
not a first-derivative representation. Let
\[
 \beta=\delta\sigma,\qquad
      \delta_0\le\delta\le1,\qquad \delta_0>1/2,
\]
and use the local seminorm
\[
 [f]_{\mathcal Z^\beta_v}
  =\sup\frac{|\delta_w^2f(t,x,v)|}{|w|^\beta},
 \tag{QKM2}
\]
where both receiving velocities stay in the specified enlarged
interior region. This is an ordinary Hölder--Zygmund
second-increment seminorm; no endpoint differentiability is
assumed. The original function is classical throughout.

Suppose a local additive approximation on a buffer has error
\(A u^\delta\). EHT's weak-\(\sigma\) derivative tails give the
same local dyadic estimates as EHT9 with \(u\) replaced by
\(u^\delta\):
\[
 \|D_u\|\le CAu^\delta,\qquad
 \|D_{vv}^2D_u\|\le CAu^{\delta-2/\sigma},\qquad
 \|\nabla_xD_u\|\le CAu^{\delta-1-1/\sigma}.
 \tag{QKM3}
\]
The off-diagonal derivative contribution is \(O(u)\), which is
bounded by \(O(u^\delta)\), uniformly for \(\delta\le1\).

The second velocity increment of each term is bounded by
\[
 CA\min(u^\delta,|w|^2u^{\delta-2/\sigma}).
\]
Split at \(u\asymp|w|^\sigma\). The two geometric-series
denominators are controlled by \(\delta\ge\delta_0>0\) and
\(2/\sigma-\delta\ge2/\sigma-1>0\). Therefore the resulting
\(\mathcal Z^{\delta\sigma}_v\) bound has constants UNIFORM in
\(\delta\in[\delta_0,1]\), including \(\delta\sigma=1\).

The spatial first-increment sum has the same uniformity:
\[
                   [f]_{C_x^{\delta\sigma/(1+\sigma)}}\le CA,
 \tag{QKM4}
\]
because \(1+1/\sigma-\delta\ge1/\sigma\). Coarse-scale terms
are bounded by the appropriate inverse power of the available
coarse time, as quantified next. Avoiding a first-increment
velocity norm near exponent one removes an unnecessary pole
from this iteration.

## QKM3. All localization constants are polynomial in the buffer width

Take the fixed nested cylinders
\[
 \mathcal C_j=
 (7/16-2^{-j}/16,1)
     \times B_{9/16+2^{-j}/16}
     \times B_{9/16+2^{-j}/16}.
 \tag{QKM5}
\]
Their limit
\(\mathcal C_\infty=(7/16,1)\times B_{9/16}^2\)
still contains the target with a FIXED positive margin.
At each step divide the gap between
\(\mathcal C_j\) and \(\mathcal C_{j+1}\) into the finite
subbuffers needed for the original coefficient estimate,
true-exit approximation, and local dyadic passage.
Every such margin is comparable to
\[
                             m_j=c\,2^{-j}.
\]

All constants used in these operations are bounded by
\(C m_j^{-P}\) for a fixed finite structural \(P\):

- The velocity mark radius for the original second-increment
  estimate can be a fixed multiple of \(m_j\). The large-mark
  tail has rate \(O(m_j^{-\sigma})\).
- The stopped additive comparison can use coarse time
  \(u_j=c m_j^{2+\sigma}\). This keeps the ballistic center,
  the previous time and the pre-exit path inside the required
  buffers. Actual exit and cutoff-tail errors have polynomial
  costs in \(m_j^{-1}\).
- Reaching the complement of a larger interior buffer requires
  normalized displacement at least
  \(c m_j u^{-1/\sigma}\). EHT6 bounds every normalized
  derivative tail there by
  \(C m_j^{-\sigma}u\).
- The coarse additive kernel and its first and second physical
  derivatives cost powers of \(u_j^{-1}\), hence again powers
  of \(m_j^{-1}\).

No derivative of the coefficient enters these statements.
Only a fixed finite number of derivative/cutoff orders is
used, so the exponent \(P\) does not depend on \(j\) or on
\(\delta\in[\delta_0,1]\).

For clarity, the resulting quantitative local analytic lemma is
\[
 \begin{split}
 \|f\|_\infty
  +[f]_{\mathcal Z_v^{\delta\sigma}(\mathcal C_{j+1})}
  +[f]_{C_x^{\delta\sigma/(1+\sigma)}(\mathcal C_{j+1})}
       \le C m_j^{-P}(A+M).
 \end{split}
 \tag{QKM6}
\]
It follows directly from QKM3--4 and the coarse term. It requires
a local \(Au^\delta\) approximation up to \(u_j\), not a global
equation.

## QKM4. Quantified generator interpolation and recurrence

KVB2--4 already give an initial
\[
 1/2<\delta_0<\min(1,1/\sigma)
\]
on \(\mathcal C_0\), after choosing the initial fixed buffers
slightly larger. Its norm is bounded by
\[
               A_0\le C(1+B)^{\lceil3/\theta\rceil+4}S.
 \tag{QKM7}
\]
The second-increment version follows from that stronger initial
velocity Hölder bound.

Suppose on \(\mathcal C_j\)
\[
              |\delta_w^2f|\le A_j|w|^{\delta_j\sigma},
                     \qquad A_j\ge S,\quad \delta_j>\tfrac12 .
\]
Put \(q_j=1-\delta_j\). The mark split in KIB2, with local
radius comparable to \(m_j\), has the quantified form
\[
              |(L_k-L_a)f|
                   \le C m_j^{-P}q_j^{-1}A_j b^{q_j}.
 \tag{QKM8}
\]
Here the small-mark denominator
\((2\delta_j\sigma-\sigma)^{-1/2}\) is bounded using
\(\delta_j\ge\delta_0>1/2\). The only varying radial denominator
is \((\sigma-\delta_j\sigma)^{-1}=(\sigma q_j)^{-1}\).
For \(b\) below the local threshold \(m_j^{-\sigma}\),
the all-mark Cauchy estimate is converted from \(\sqrt b\)
to \(b^{q_j}\) at a polynomial cost in \(m_j^{-1}\).
Above that threshold the split at \(b^{-1/\sigma}\) is inside
the valid receiving neighborhood. Thus (QKM8) retains ORIGINAL
\(f\) at every small and exterior receiver.

Reference Jensen and the exact stopped formula give a local
approximation of order
\[
           \delta_{\max,j}=1-(1-\theta)q_j,
\]
with amplitude at most
\[
             C m_j^{-P}q_j^{-1}(1+B)^{q_j}A_j.
\]
Choose the slightly smaller exponent
\[
 q_{j+1}=(1-\theta/2)q_j,\qquad
                         \delta_{j+1}=1-q_{j+1}.
 \tag{QKM9}
\]
It is strictly below the available exponent. Weakening the
power on \(0<u\le1\) costs no inverse exponent gap. Apply QKM6,
absorbing its further polynomial margin cost into \(P\).
The precise norm recurrence is
\[
            A_{j+1}\le C m_j^{-P}q_j^{-1}
                                 (1+B)^{q_j}A_j .
 \tag{QKM10}
\]
It controls the new spatial and second-increment velocity norms.
The accompanying local approximation is retained as well.

Write \(\gamma=1-\theta/2\in(1/2,1)\). Then
\(q_j=q_0\gamma^j\). Since \(m_j=c2^{-j}\),
\[
 \log(m_j^{-P})\le C(1+j),\qquad
                   \log(q_j^{-1})\le C_\theta(1+j).
\]
Also
\[
                         \sum_{j\ge0}q_j
                             =2q_0/\theta<1/\theta .
\]
Iterating (QKM10) and using (QKM7) therefore gives
\[
           A_j\le C(1+B)^N S
                           \exp(C_\theta(1+j)^2),
 \tag{QKM11}
\]
with the coarse \(N\) in QKM1. This is the required quantitative
control; it is stronger information than an unspecified constant
at each strict exponent.

## QKM5. Uniform passage to full Euclidean exponents

The spatial exponents are
\[
                         \alpha_j=\alpha_*(1-q_j).
\]
Choose ONE noninteger \(\beta<\sigma\) such that
\(\beta>\max(\alpha_*,\sigma\alpha_*)\).
For all sufficiently large fixed \(j\),
\(\delta_j\sigma\) exceeds \(\beta\) by a fixed positive margin.

The second-increment bound then gives a \(C^\beta_v\) bound on
a common slightly smaller buffer, with a constant independent
of those \(j\). This elementary embedding can be obtained by
dyadic difference quotients when \(\beta<1\), or by smoothing
and summing the first derivative differences when \(\beta>1\).
Only a fixed strict gap between the known second-increment
order and \(\beta\) is used; no limit at integer order is taken.
The target has a fixed positive margin inside
\(\mathcal C_\infty\), so the cutoff extension needed for
this embedding is independent of \(j\).

Use the retained local approximation at stage \(j\) for
\(u\le u_j\), replacing its extension by a fixed cutoff inside
\(\mathcal C_\infty\) if needed. The replacement costs \(CMu\)
by the actual additive tail estimate. The integrated spatial
noise has moment cost \(CA_j u^{\delta_j}\).
The fixed velocity exponent gives cost
\(CA_j u^{\beta/\sigma}\); if \(\beta>1\), the finite mean-zero
reference velocity cancels the linear Taylor term exactly.
The ballistic shift costs \(CA_j u^{\alpha_j}\).
Since \(\beta/\sigma>\alpha_*\ge\alpha_j\), these give the
Euclidean time exponent \(\alpha_j\).

For \(u>u_j\), the boundedness estimate costs at most
\(C M u_j^{-\alpha_j}\), which is \(\exp(Cj)M\).
This is absorbed by (QKM11). Equal-time velocity regularity
is stronger than \(\alpha_j\), and position has exactly that
exponent. Hence, for every sufficiently large \(j\),
\[
 \|f\|_{C^{\alpha_j}(\text{target})}
       \le C(1+B)^N S\exp(C_\theta(1+j)^2).
 \tag{QKM12}
\]
The finitely many earlier indices can be absorbed in the same
constant. All true exits, exterior values, and essential-data
conventions remain those of KQH/KIB; no stochastic restart
under a changed row is used here.

## QKM6. Optimize the finite number of steps at the requested separation

Let \(L=\log(e/\varrho)\). Choose a finite index \(j\), at least
the fixed index needed in QKM5, such that
\[
                              q_j L\le1.
\]
Because \(q_j=q_0\gamma^j\), one can do this with
\[
                       j\le C_\theta(1+\log L).
 \tag{QKM13}
\]
Equation (QKM12) gives
\[
 \begin{split}
 |f(z)-f(z')|
 &\le C(1+B)^N S
       \exp(C_\theta(1+j)^2)
               \varrho^{\alpha_*(1-q_j)}\\
 &\le C(1+B)^N S\,\varrho^{\alpha_*}
             \exp(C_\theta(1+j)^2+\alpha_*q_jL).
 \end{split}
\]
Insert (QKM13) and \(q_jL\le1\), and enlarge the constants for
moderate separations. This is exactly (QKM1).

The proof performs only finitely many regularity steps for each
requested separation. The cylinders were fixed in advance and
their limiting cylinder still strictly contains the target.
There is no unproved infinite physical-domain limit or hidden
derivative norm in the optimization.

## QKM7. Comparison with the explicit lower family

SKE constructs an actual family with fixed data and Kato budget,
and endpoint quotient at a sequence of separations of growth
\(\exp(c[\log\log(e^e/\varrho)]^2)\) for some \(c>0\).
QKM proves the upper bound with some structural \(C_1>0\).
Thus the squared-logarithmic-exponential growth TYPE is both
required and sufficient in this proper class. The constants
in that exponent are not identified as optimal, and the lower
family does not saturate every quantitative parameter.

A strict Hölder exponent loses a fixed power of \(\varrho\);
that is much weaker than QKM1. Conversely, deleting the extra
factor or replacing it by any fixed logarithmic power is ruled
out by SKE. At linear Kato \(\theta=1\), EHT gives the exact
endpoint instead; QKM makes no contrary assertion.

## Exact dependencies

- KQH: `communication_reference_kato_quadratic_holder.md`,
  `e73a5d4ce6ca4801ca17d75a5edf3389830396ff`.
- KVB: `communication_kato_variance_bootstrap_holder.md`,
  `71004e62d0250ecbdf085528bdcd3e519d48b8aa`;
  independent audit
  `f679772197879c07844f8ae4380916be5fc2cc18`.
- KIB: `communication_kato_contrast_interpolation_bootstrap.md`,
  `5c5841ffb8d09a35df417b691290083c14a2ed7b`;
  independent audit
  `alternative_audit_kato_interpolation_and_budget_scaling.md`,
  `919fc3e7f969b3b0561bad230da1a38f2dc3dc49`.
- EHT: `communication_weak_tail_endpoint_holder.md`,
  `4308912ef90a1fefba7e82ff06bc8e6c334bd52b`;
  independent audit
  `alternative_audit_weak_tail_endpoint_holder.md`,
  `c9ed8aaf889e09b9a427db8071c3544183abe29e`.
- SKE: `communication_superlog_kato_endpoint_counterfamily.md`,
  `6e345b837e1a343e6c58819641a36d34bfab201c`.

The new content is uniform second-increment interpolation through
the integer, polynomial localization costs, the explicit
\(\exp(Cj^2)\) norm recurrence, and finite scale optimization.

