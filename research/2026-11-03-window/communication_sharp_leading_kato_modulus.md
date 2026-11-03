# The sharp leading squared-logarithmic coefficient in the power-Kato modulus

Date: 3 November 2026. Author: `/root/communication`.
Status: complete refinement; independent audit requested.
The exact exponent step and polynomial buffer allocation were
suggested and independently derived by root.

## SLM1. Quantitative upper statement

Retain QKM's exact extra class with \(0<\theta<1\). Set
\[
 \alpha_*=\frac{\sigma}{1+\sigma},\qquad
 \lambda_\theta=-\log(1-\theta)>0,\qquad
 c_\theta=\frac1{2\lambda_\theta},\qquad
 T_\varrho=\log\log(e^e/\varrho).
 \tag{SLM1}
\]
Then the upper modulus can be sharpened to
\[
 \begin{split}
 |f(z)-f(z')|
 \le C(1+B)^N(M+H)\,\varrho^{\alpha_*}
 \exp\!\left[
      c_\theta T_\varrho^2
              +C T_\varrho\log(e+T_\varrho)\right]
 \end{split}
 \tag{SLM2}
\]
for \(0<\varrho=|z-z'|\le1/2\) on the requested target cylinder.
All constants retain only the QKM structural/Kato/margin data.
In particular, for EVERY \(\varepsilon>0\),
\[
 |f(z)-f(z')|
 \le C_\varepsilon(1+B)^N(M+H)\,\varrho^{\alpha_*}
            \exp[(c_\theta+\varepsilon)T_\varrho^2].
 \tag{SLM3}
\]
The critical coefficient itself is accompanied in (SLM2) by the
displayed lower-order term. A bound with only
\(\exp(c_\theta T_\varrho^2)\) and a constant prefactor is not
claimed.

If additionally
\[
                         (1-\theta)\sigma\le d
 \tag{SLM4}
\]
and the ellipticity contrast is strict, then \(c_\theta\) is the
SHARP LEADING coefficient: no version of (SLM3) with a fixed
coefficient \(c<c_\theta\) can hold uniformly even at action
budget at most one and bounded-data norm at most one.
The statement means sufficiency for every \(c>c_\theta\) and
failure for every \(c<c_\theta\); it does not decide the exact
critical lower-order modulus.

Condition (SLM4) holds for all \(d\ge2\), for all orders
\(\sigma\le1\) in \(d=1\), and for
\(\theta\ge1-1/\sigma\) in \(d=1,\sigma>1\).
Outside that range the upper statement remains valid; the
available lower construction does not identify its coefficient
as sharp.

## SLM2. The exact exponent recurrence is lawful

QKM uses second velocity increments, so no integer-velocity
regularity point has to be avoided. At
\(\beta_j=\delta_j\sigma\), \(q_j=1-\delta_j\), the ORIGINAL
coefficient estimate and reference Jensen give approximation
order
\[
                   \delta_{\max,j}=1-(1-\theta)q_j .
\]
For \(\theta<1\) this order is still strictly below one.
Therefore the local second-increment smoothing lemma applies
at EXACTLY this exponent; no strict weakening is needed:
\[
                     q_{j+1}=(1-\theta)q_j.
 \tag{SLM5}
\]
All analytic constants in that lemma are uniform for
\(\delta_j\in[\delta_0,1]\), as proved in QKM2. The fixed
initial \(\delta_0>1/2\) comes from KVB and has no dependence
on the eventual separation \(\varrho\).

The coefficient interpolation has exactly ONE potentially
diverging exponent factor,
\[
                |(L_k-L_a)f|
                    \le C m_j^{-P}q_j^{-1}A_j b^{q_j}.
 \tag{SLM6}
\]
The small-mark denominator is bounded away from zero by
\(\delta_0>1/2\); the larger-mark radial integral contributes
\((\sigma q_j)^{-1}\). Reference Jensen has constant one.
There is no inverse gap between two approximation exponents.
The local Zygmund and spatial dyadic denominators are uniformly
bounded up to \(\delta=1\), including when
\(\delta_j\sigma=1\).

Thus QKM's quantitative recurrence remains valid with the
exact step (SLM5):
\[
                 A_{j+1}\le C m_j^{-P}q_j^{-1}
                                          (1+B)^{q_j}A_j.
 \tag{SLM7}
\]
No additional \(q_j^{-1}\) factor has been absorbed into the
unspecified constant.

## SLM3. Polynomial margins remove localization from the leading quadratic term

Choose a small fixed \(c_0>0\), and allocate the gap used at
step \(j\) as
\[
                           m_j=\frac{c_0}{(j+1)^2}.
 \tag{SLM8}
\]
The gaps are summable. For an explicit cylinder choice, let
\(r_j=c_1\sum_{k=j}^\infty(k+1)^{-2}\), with \(c_1\) small, and
take
\[
 \mathcal C_j=(7/16-r_j,1)
                 \times B_{9/16+r_j}^2 .
\]
They decrease to a cylinder still strictly containing the
target. Divide each gap into the same fixed finite number of
subbuffers as QKM3. The initial cylinder remains inside the
known initial-regularity region by choosing \(c_1\) small.

QKM3's localization proof gives a fixed power \(m_j^{-P}\):
the original receiving radius, exit/cutoff rates, normalized
kernel derivative tails, and coarse time
\(u_j=c m_j^{2+\sigma}\) all have only polynomial costs in the
inverse margin. Therefore
\[
                 \sum_{j<n}\log(m_j^{-P})=O(n\log(n+1)).
 \tag{SLM9}
\]
This is the purpose of using polynomial rather than geometric
gaps. There is still a fixed positive total physical margin,
and each finite step has a genuine positive local buffer.

## SLM4. Exact leading growth of the Hölder constants

By (SLM5),
\[
                   q_j=q_0e^{-\lambda_\theta j}.
\]
Taking logarithms in (SLM7), summing, and retaining the single
\(q_j^{-1}\) factor gives
\[
 \begin{split}
 \log A_n
 &\le \log A_0+C n
          +P\sum_{j<n}\log(m_j^{-1})
          +\sum_{j<n}\log(q_j^{-1})
          +\log(1+B)\sum_{j<n}q_j\\
 &\le \log[C(1+B)^N(M+H)]
       +\frac{\lambda_\theta}{2}n(n-1)
                       +C n\log(n+1).
 \end{split}
 \tag{SLM10}
\]
Indeed
\[
 \sum_{j<n}\log(q_j^{-1})
       =n\log(q_0^{-1})
                +\lambda_\theta n(n-1)/2,
 \qquad
 \sum_{j\ge0}q_j=q_0/\theta<1/(2\theta).
\]
The initial KVB action power is fixed, so a coarse
\(N=\lceil5/\theta\rceil+8\) still suffices.

QKM5's final time argument uses one FIXED noninteger
\(\beta<\sigma\) with
\(\beta>\max(\alpha_*,\sigma\alpha_*)\).
For large \(n\), the known second-increment order exceeds this
\(\beta\) by a fixed margin. Its embedding constant is therefore
independent of \(n\). The coarse-time price is now polynomial in
\(n\), since \(u_n^{-1}\) is polynomial in \(n\), and is included
in the \(O(n\log(n+1))\) term. The fixed target lies strictly
inside the limiting cylinder, so no additional target margin
shrinks in this final comparison.

Consequently, at
\(\alpha_n=\alpha_*(1-q_n)\), the full Euclidean norm satisfies
\[
 \|f\|_{C^{\alpha_n}(\text{target})}
 \le C(1+B)^N(M+H)
       \exp\!\left[
           \frac{\lambda_\theta}{2}n^2
                      +C n\log(n+1)\right].
 \tag{SLM11}
\]

## SLM5. Finite scale optimization and the leading coefficient

For \(\varrho\), write \(L=\log(e/\varrho)\).
Choose a finite integer \(n\), at least the fixed time-embedding
index, with
\[
               q_nL\le1,\qquad
                  n=\frac{\log L}{\lambda_\theta}+O(1).
 \tag{SLM12}
\]
The \(O(1)\) depends on the fixed initial \(q_0\) and on
\(\theta\), not on \(\varrho\).
Insert (SLM12) into (SLM11):
\[
 \frac{\lambda_\theta}{2}n^2
      =\frac{(\log L)^2}{2\lambda_\theta}+O(\log L),
 \qquad
 n\log(n+1)=O(\log L\log(e+\log L)).
\]
The exponent-loss factor is bounded:
\[
          \varrho^{-\alpha_*q_n}
                     \le\exp(\alpha_*q_nL)\le e^{\alpha_*}.
\]
Replacing \(\log L\) by \(T_\varrho\) changes only lower-order
terms, proving (SLM2). The elementary inequality
\(CT\log(e+T)\le\varepsilon T^2+C_\varepsilon\)
gives (SLM3).

Only finitely many steps are executed for each separation.
The leading coefficient in (SLM2) has been tracked rather than
read off from an unquantified limiting Hölder estimate.

## SLM6. Sharp leading threshold from the actual counterfamilies

SKE permits any
\[
 0<a<\min(1-\theta,d/\sigma),\qquad
                      0<c_{\rm low}<\frac1{2|\log a|}.
 \tag{SLM13}
\]
Its exact classical family has, after fixed budget/data
normalization,
\[
 \frac{|f_r(z_r)-f_r(z'_r)|}{|z_r-z'_r|^{\alpha_*}}
   =C\exp\!\left[
        c_{\rm low}T_{|z_r-z'_r|}^2
                              +O(T_{|z_r-z'_r|})\right],
 \tag{SLM14}
\]
where the fixed normalization is absorbed into one positive
constant prefactor \(C\). The conversion from \(r\) to separation
changes \(\log\log\) only by an additive constant, so it does
not change the leading squared coefficient.

Under (SLM4), choose \(a\) arbitrarily close to \(1-\theta\)
from below. This remains permissible even at equality
\((1-\theta)\sigma=d\), since the strict \(a\) still gives
\(a\sigma<d\). Hence
\[
                 \frac1{2|\log a|}
                                  \longrightarrow c_\theta .
\]
For any proposed coefficient \(c<c_\theta\), choose such an
\(a\) and then \(c_{\rm low}\) strictly between \(c\) and
\(1/[2|\log a|]\). Equation (SLM14) makes the ratio to the
proposed modulus diverge. All structural parameters, action
budget at most one, and bounded-data norm at most one remain
fixed along that family.

This proves failure for every \(c<c_\theta\), while SLM3
proves sufficiency for every \(c>c_\theta\). At the exact
threshold, only the upper bound with its displayed
\(O(T\log T)\) term is established. No sharper critical
lower-order assertion is made.

When \((1-\theta)\sigma>d\), the same lower construction yields
every coefficient below
\[
                         \frac1{2\log(\sigma/d)}
\]
by taking \(a\uparrow d/\sigma\), but that is smaller than the
general upper threshold \(c_\theta\). The leading coefficient
is not identified in that remaining parameter range.

## Exact dependencies and target scope

- QKM, `communication_quantitative_kato_endpoint_modulus.md`,
  `591ebd35b6b8b61cfb16a30721a64ccbddfa0bab`;
  independent audit
  `alternative_audit_quantitative_kato_modulus.md`,
  `e174203e457cc5c90c8e1f490f059839a2c8b0bb`.
- SKE, `communication_superlog_kato_endpoint_counterfamily.md`,
  `6e345b837e1a343e6c58819641a36d34bfab201c`;
  independent audit
  `alternative_audit_superlog_endpoint_counterfamily.md`,
  `ede28f764edf4c68094a8403a1cd8e838c065a98`.

The new content is the exact exponent recurrence, polynomial
buffer allocation, and retention of the sole leading
\(q_j^{-1}\) product. Every PDE, true-exit, source-free reference,
and exterior-value convention is unchanged from those audited
dependencies. The result concerns the added Kato class; the
unrestricted positive-exponent target remains unresolved.

