# Record-gated decision bracketing and pointwise native clock absorption

**NMC30 v1, 18 November 2026. Author: /root/communication.**

This note proves that, after an honest record-clock gate and a small deterministic decision trim, the extra PCM curvature-clock coefficient survives the actual reoptimization. The proof is pointwise on the actual \(dK\)-weighted population. It does not transfer an ordinary posterior average to that measure.

The full receiving reserve has a separate exact positive-coefficient structure, recorded below. Its reoptimization is not automatically absorbed by the clock argument.

## 1. Exact setup

Use the early-gray taper
\[
 \ell_{i,a}(H)=T(H)c_q\delta^{-q}(a_i-H)_+^q,\qquad
 T(H)=((g-H)_+/g)^m,\quad a_0=a,\ a_1=\delta-a,
 \tag{1}
\]
with fixed integers \(m\ge2,q\ge3\), fixed \(\delta>0\), and an honest decision range
\[
 a\in[\varepsilon,\delta-\varepsilon],
 \qquad0<g<\varepsilon<\delta/2.
 \tag{2}
\]

Let \(K\) be the original continuous native curvature clock. Let \(J\) be FRC30's capped running positive-height record, and put \(C=K+J\). Thus \(C\) is increasing, its continuous increase contains \(dK\), and
\[
 C\ge H_+\quad\hbox{on live states}.
 \tag{3}
\]
Retain the honest first stop \(C\ge\kappa\), together with the original early-gray and true-box stops. Therefore every live sender satisfies \(C\le\kappa\), \(H\le\kappa\). All true stopping receivers remain actual; no condition \(C'\le\kappa\) is imposed on them.

Take a nonnegative finite shift measure \(\pi\), supported on \([1,N]\), of mass at most one. Set
\[
 Z_1=\int_1^N\zeta\,\pi(d\zeta).
\]
The PCM power-law measure is one example. Assume
\[
 g\le\varepsilon/4,\qquad
 N\kappa\le\varepsilon/4,\qquad
 \kappa<g.
 \tag{4}
\]

Augment the particle loss by
\[
 \ell^{\rm aug}_{i,a}(H,C)
 =T(H)c_q\delta^{-q}
 \left[s_i{}_+^q+
      \int_1^N\{s_i{}_+^q-(s_i-\zeta C)_+^q\}\pi(d\zeta)\right],
 \quad s_i=a_i-H.
 \tag{5}
\]
It is between the base loss and twice the base loss. Both functionals use the same actual law, the same honest stop, the same normalized observation and their own current constrained minimizing decisions \(a^0,a^1\).

## 2. An exact deterministic bound on the change of decision

Let \(u(s)=s_+^{q-1}\), and write the unnormalized own-color augmented gradient as
\[
 v(s,C)=u(s)+\int[u(s)-u(s-\zeta C)]\,\pi(d\zeta).
\]
Convexity and monotonicity of \(u\) imply
\[
 0\le u(s)-u(s-\zeta C)\le\zeta C\,u'(s).
\]
Since \(C\le\kappa\),
\[
 u(s)\le v(s,C)
 \le u(s)+\kappa Z_1u'(s)
 \le u(s+\kappa Z_1).
 \tag{6}
\]
This remains valid at a hinge zero by the ordinary one-sided derivative convention; \(q\ge3\) also makes it classically differentiable there.

Multiplication by the actual nonnegative taper weight and observation, followed by integration, preserves these inequalities for each own-color gradient mass. Let \(h=\kappa Z_1\). At \(a=a^0+h\), the augmented color-zero gradient is at least its base gradient at \(a^0\), while the augmented color-one gradient is at most its base gradient at \(a^0\). The base constrained KKT sign therefore puts the augmented minimizer to the left of this point. The symmetric comparison at \(a^0-h\) puts it to the right. If either point is outside the constrained interval, use the corresponding endpoint; the same ordering conclusion is immediate.

Thus
\[
 \boxed{\quad |a^1-a^0|\le\kappa Z_1.\quad}
 \tag{7}
\]
The estimate is channelwise and exact. It has no inverse posterior mass, no conditional clock moment and no prior regularity requirement. It also needs no small-risk approximation.

## 3. Pointwise absorption of negative base-clock reoptimization

At a fixed actual sender of color \(i\), define the own-decision gradient
\[
 d_i(a_i,H)
    =\partial_{a_i}\ell_{i,a}
    =T(H)c_q\delta^{-q}q(a_i-H)^{q-1},
\]
and the base native clock coefficient
\[
 b_i(a_i,H)=-\partial_H\ell_{i,a}.
\]
Every live own hinge is positive because
\(a_i-H\ge\varepsilon-\kappa>0\). Direct differentiation gives
\[
 \partial_{a_i}b_i
 =d_i(a_i,H)
       \left[\frac m{g-H}+\frac{q-1}{a_i-H}\right]\ge0.
 \tag{8}
\]

The additional \(C\)-derivative in (5) contributes to the actual \(dK\), because the continuous increase of \(C\) contains \(dK\). Its coefficient is
\[
 e_i(a_i,H,C)
   =T(H)c_q\delta^{-q}q
        \int\zeta(a_i-H-\zeta C)^{q-1}\pi(d\zeta).
 \tag{9}
\]
Under (4), \(a_i-H\ge3\varepsilon/4\) and
\(\zeta C\le\varepsilon/4\), hence
\[
 e_i(a_i,H,C)
       \ge(2/3)^{q-1}Z_1\,d_i(a_i,H).
 \tag{10}
\]

The augmentation's additional \(-\partial_H\) coefficient is nonnegative and may be retained separately. Its continuous \(dJ\) contribution is also nonnegative.

Suppose the own decision decreases under reoptimization, \(a_i^0>a_i^1\). By (7), its decrease is at most
\(h=\kappa Z_1\le N\kappa\le\varepsilon/4\). Along this interval,
\[
 d_i(a_i,H)\le(4/3)^{q-1}d_i(a_i^1,H).
\]
Integrating (8) therefore bounds the adverse base-clock change by
\[
 b_i(a_i^0,H)-b_i(a_i^1,H)
 \le \kappa Z_1(4/3)^{q-1}d_i(a_i^1,H)
       \left[\frac m{g-\kappa}
                   +\frac{q-1}{\varepsilon-\kappa}\right].
 \tag{11}
\]

Put
\[
 \vartheta_*=
 2^{q-1}\kappa\left[
            \frac m{g-\kappa}
             +\frac{q-1}{\varepsilon-\kappa}\right].
 \tag{12}
\]
Equations (10)--(11) show that the adverse change is at most
\(\vartheta_* e_i(a_i^1,H,C)\). If the own decision increases, (8) makes its base-clock change nonnegative, and no absorption is needed.

For \(\vartheta_*<1\), this proves, separately at every sender and output,
\[
 \boxed{\quad
 b_i^{\rm aug}(a_i^1,H,C)
   \ge b_i(a_i^0,H)
           +(1-\vartheta_*)e_i(a_i^1,H,C).
 \quad}
 \tag{13}
\]
Here \(b_i^{\rm aug}\) means the coefficient of the original \(dK\) in the actual augmented loss. Its other nonnegative \(-\partial_H\) and \(dJ\) terms have not been spent.

After integration, (13) is an exact comparison of the two current clock measures at their TWO ACTUAL minimizing decisions. No ordinary-measure estimate is substituted under \(dK\).

## 4. The full receiving reserve is monotone in each own decision

Because every allowed \(a_i\ge\varepsilon>g\), the taper expansion has one fixed threshold \(g\):
\[
 (g-H)_+^m(a_i-H)_+^q
  =\sum_{n=0}^q{q\choose n}
       (a_i-g)^n(g-H)_+^{m+q-n}.
 \tag{14}
\]
This is an identity for every real \(H\), including true stopping receivers. The associated full FNH remainder is the same nonnegative combination
\[
 {\cal R}_{i,a}
   =c_qg^{-m}\delta^{-q}
      \sum_{n=0}^q{q\choose n}(a_i-g)^n
        {\cal F}_{m+q-n}
            (G'/G;\ g-H,\ g-H').
 \tag{15}
\]
Every remainder in (15) is nonnegative, with its actual receiving \(H'\).

Consequently the full base receiving reserve is nondecreasing in each own \(a_i\), and
\[
 0\le\partial_{a_i}{\cal R}_{i,a}
       \le\frac q{a_i-g}{\cal R}_{i,a}.
 \tag{16}
\]
The same positive-coefficient observation applies to the base clock. Thus a negative total reoptimization contribution can only come from the color whose own decision decreases. There is no unexamined \(a_i\le g\) transition strip under (2).

For a fixed sending \(C\), assumption (4) also ensures
\(a_i-\zeta C\ge g\). The fixed-\(C\) augmented reserve is therefore obtained from (15) by replacing the coefficient
\((a_i-g)^n\) with
\[
 (a_i-g)^n+
  \int\left[(a_i-g)^n-(a_i-g-\zeta C)^n\right]\pi(d\zeta).
 \tag{17}
\]
The \(n=0\) addition is zero; all others are nonnegative.

At an actual record jump, \(C'\ge C\). Split its receiving current into the fixed-\(C\) part and the exact extra receiving value
\[
 G'\,[\ell^{\rm aug}(H',C')-\ell^{\rm aug}(H',C)]\ge0.
 \tag{18}
\]
This is FRC's actual record birth. At a true middle receiver, the taper vanishes, so (18) is zero there. At an added \(C\)-stop, its actual receiving value still participates in the true removal secant; (18) cannot be counted while that debit is omitted.

## 5. Why the receiving comparison is not yet the clock comparison

The fixed-\(C\) extra coefficient in (17) is of size
\(C Z_1\) times the decision derivative. Negative base reoptimization can instead be of size \(\kappa Z_1\) times that derivative. The clock derivative in (9) removes the factor \(C\); this is what enabled (13).

For example, if the sending \(C\) is much smaller than \(\kappa\), no pointwise dominance of (17) over the loss of base reserve follows from (7) alone. The positive record birth (18), a signed current identity, or another actual conditional estimate would be needed to repair that gap.

Therefore (13) does not imply a favorable sign for the entire native reserve-minus-dilation current. It establishes the native CLOCK part of the proposed amplification after reoptimization; the receiving part is explicitly still open.

## 6. Compatible parameters and stop accounting

One possible scale hierarchy is
\[
 \varepsilon=\alpha^r,\quad0<r<1,\qquad
 g=\alpha A,\qquad
 \kappa=\alpha A^\theta,\quad0<\theta<1,
\]
with \(A\to\infty\), \(A=o(\log(1/\alpha))\). Then
\[
 \kappa/g\to0,\qquad g/\varepsilon\to0,
\]
so \(\vartheta_*\to0\) for fixed \(m,q\). Any finite
\(N\le\varepsilon/(4\kappa)\) satisfies the declared shift gate.

FRC supplies \(E C\le C\alpha(1+\log A)\), so the actual \(C\)-stop probability is at most \(C(1+\log A)/A^\theta\). At outer power one and an integrable inverse-kernel exponent, its full receiving debit can be paid by the actual horizon integral, using the finite raw receiving moments. A Cauchy bound suffices for vanishing if no pointwise receiver bound is used. This source does not erase or improve that separately required debit.

Restricting decisions to (2) replaces an exact one-color fine zero by a residual of order \(\varepsilon^q\) times the actual raw taper moment. That is an \(\alpha\)-power and survives the declared subexponential fine-clock weight. The complete trimmed KKT/fine argument is being formalized separately by /root/forecast_energy.

## 7. Exact sources

- ETP30: `20486e40ead791c69f849ca896fa73d73ca697d1`.
- ETP audit: `e0ad9db06e7b13cb084caa4b8133bb1b7b708fcd`.
- NAC30: `80d622fa635bf9a0ae336bf34f0a515d6bea29bb`.
- PCM30: `9bbea091aa535bb5df6aa661aa952f50c62ba3b1`.
- FRC30 record clock: `4c2b5dc7289632d098e57b468e03d6ef31b0066c`.
- FQS30: `39c3b06d8d93225dcef4cca9979c689f843f0c6a`.

This new auxiliary comparison is pending independent audit. The unrestricted target remains unresolved.
