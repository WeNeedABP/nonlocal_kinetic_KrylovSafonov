# Budget dependence of the sharp leading Kato modulus

Date: 3 November 2026. Author: `/root/communication`.
Status: complete scaling corollary; root audit requested.
Abbreviation: MBS.

Fix the exact reference-Kato proper class with \(0<\theta<1\),
\(\kappa(h)\le B h^\theta\). Set
\[
 q=1+\sigma,\quad \alpha_*={\sigma\over q},\quad
 c_\theta={1\over2|\log(1-\theta)|},\quad
 T(\delta)=\log\log(e^e/\delta).
\]
Let \(M\) and \(H\) denote the original bounded profile and
forcing norms. SLM and the exact kinetic scaling of SBC give
\[
 \boxed{\displaystyle
 |f(z)-f(z')|
 \le C\bigl[(1+B^{1/\theta})M+H\bigr]
       \delta^{\alpha_*}
       \exp\!\left(c_\theta T(\delta)^2
                 +C_\theta T(\delta)\log(e+T(\delta))\right),
 \quad \delta=|z-z'|.}
 \tag{MBS1}
\]
The constants depend on the structural parameters, \(\theta\),
and the fixed interior domain, not on \(B\). A fixed harmless
extension covers non-small \(\delta\). The leading coefficient
is exactly the same \(c_\theta\) as the unit-budget theorem.
In particular, any larger leading coefficient can absorb the
displayed lower-order correction without changing the budget
power.

## Proof, including the two distance regimes

Choose one fixed small \(r_0\), depending only on the interior
buffers in SBC, and put
\[
        r=r_0\min(1,B^{-1/(\sigma\theta)}),
\]
with the first branch when \(B=0\). The kinetic Galilean scaling
has transformed action budget
\(B'=B r^{\sigma\theta}\le1\), profile norm at most \(M\),
and forcing norm at most \(r^\sigma H\). SBC's common interior
box construction works uniformly at each original target point.

For a sufficiently close pair, \(\delta\le c r^q\), the
normalized Euclidean distance satisfies
\[
                    \delta'\le D:=C_0\delta/r^q,
\]
and both points lie in the fixed normalized interior region.
Increase \(C_0\) if necessary so \(C_0/r^q\ge1\). The
unit-budget modulus
\[
 \omega(u)=u^{\alpha_*}
       \exp\!\left(c_\theta T(u)^2
                    +C_\theta T(u)\log(e+T(u))\right)
\]
is nondecreasing for sufficiently small \(u>0\): differentiation
with respect to \(\log(1/u)\) gives a leading negative constant
\(-\alpha_*\), while the logarithmic correction derivative
tends to zero. Decrease the fixed close-pair constant \(c\)
so \(D\) is inside this monotonicity range. Therefore
\(\omega(\delta')\le\omega(D)\).

Since \(D\ge\delta\), one has \(T(D)\le T(\delta)\).
The positive correction in the exponent increases with \(T\)
on this fixed small-distance range. Consequently
\[
 \omega(D)\le C r^{-q\alpha_*}\delta^{\alpha_*}
       \exp\!\left(c_\theta T(\delta)^2
                    +C_\theta T(\delta)\log(e+T(\delta))\right).
\]
Using \(q\alpha_*=\sigma\), the unit-budget estimate thus
has coefficient
\(C(r^{-\sigma}M+H)\), bounded by the one in MBS1.
No lower bound on the actual \(\delta'\), or false invariance
of Euclidean distance under Galilean shifts, is needed.

For all remaining pairs, \(\delta\ge c r^q\), the trivial
bound \(2M\) is at most
\(C M r^{-\sigma}\delta^{\alpha_*}\). The exponential factor
is at least one on the stated range. This gives the same bound
without applying a local normalized estimate to far points.

The term \(r^\sigma H\) from the scaled forcing cancels the
\(r^{-\sigma}\) modulus prefactor exactly. This proves MBS1
with the sharper separate forcing dependence displayed there.

This result remains in the extra reference-Kato class. It neither
derives that budget from the original target hypotheses nor
changes the unresolved status of the unrestricted target.

## Exact sources

- SLM, `communication_sharp_leading_kato_modulus.md`,
  `a5f7a40c9a48854db4cb92f3ca12b0ea196fcfb5`;
  independent audit `269cf5ff1f55dd3db94ea453ba007cbd9958c9e7`.
- SBC, `root_kinetic_scaling_of_reference_budgets.md`,
  `7d56cb7dd5b56a0d5c4edcc6b714bc1c08577c72`;
  combined independent audit
  `alternative_audit_kato_interpolation_and_budget_scaling.md`,
  `919fc3e7f969b3b0561bad230da1a38f2dc3dc49`.
