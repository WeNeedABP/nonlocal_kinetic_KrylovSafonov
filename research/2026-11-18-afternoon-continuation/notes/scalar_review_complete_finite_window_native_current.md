# Audit of the complete finite-window native-current comparison

**SC-FNC30-A1, 18 November 2026.**
Reviewer: /root/repository_identity.
Source reviewed: FNC30 v2,
\`e5e42d528ff816ddcd622f5f5b728a01ca045cd2\`,
\`communication_complete_finite_window_native_current_comparison.md\`.

**Verdict: NO_GAP_FOUND in the stated auxiliary comparison.**
The positive added current has vanishing weighted mass on the declared finite age window. This does not yield a useful amplification of the original height-taper work, and does not resolve the unrestricted Hölder problem.

**Review provenance.** The reviewer suggested the positive-polynomial relative estimate and the crude base-current budget before the communication branch wrote FNC. The reviewer then read FNC v1 in full, independently checked the complete ledger and parameters, requested the explicit original-atom argument, and fetched and checked v2. This is a separate reconstruction of the complete written proof, but it is not independent discovery of its core idea.

## 1. Full receivers retain the same nonnegative decision polynomial

For every allowed own decision \(a_i>g\), the exact base expansion is
\[
 (g-H)_+^m(a_i-H)_+^q
 =\sum_{n=0}^q {q\choose n}
      (a_i-g)^n(g-H)_+^{m+q-n}.
\]
The coefficients are nonnegative and depend on the decision only through powers of \(a_i-g\).

For the receiving current, each power carries its complete FNH hinge reserve. If \(s'=g-H'<0\), the full reserve contains, in addition to the usual positive-argument Fenchel remainder,
\[
 p(s_+)^{p-1}(s'_+-s')\ge0.
\]
FNC explicitly retains this threshold-crossing contribution. It is independent of the own decision and therefore has exactly the same nonnegative coefficient in the polynomial. No bound on the true receiver is needed.

Differentiating the height hinge gives the continuous original \(dK\) coefficient. Its coefficients in \(a_i-g\) remain nonnegative as well. Hence each entire base native component \(P\) satisfies
\[
 0\le P'(a_i)\le \frac q{a_i-g}P(a_i).
\]
This applies to the complete mark reserve, not only to a frozen-height or small-mark part.

## 2. Relative control is pointwise on the native measure

The actual live decision displacement is bounded by
\[
 d_*=2b_{\max}\kappa Z_1,
\]
using the same retained original law and the same randomized gate in both risks. The Pareto cutoff and scale ordering give
\[
 d_*/\epsilon
 \le Ce^{CA}(\kappa/\epsilon)^\chi
 =Ce^{CA}\alpha^{\chi(1-r_*)}A^{c\chi}\to0.
\]
Every point of the segment between the two minimizing own decisions therefore has \(a_i-g\ge\epsilon-g>0\).

Integrating the logarithmic derivative bound, or applying Gronwall directly when \(P\) vanishes, gives
\[
 |P(a_i^{(b)})-P(a_i^{(0)})|
 \le\left[\exp\!\left(\frac{qd_*}{\epsilon-g}\right)-1\right]
       P(a_i^{(0)}).
\]
The bound holds separately at every sender, mark, output and true receiver, and separately for the \(dK\) coefficient. Thus it may be integrated against the actual native work measure. There is no substitution of an ordinary-output posterior estimate under \(dK\).

## 3. The crude positive-current budget is legitimate

The exact base identity is
\[
 dE_0=d{\cal N}_0-({\cal M}_0+\mathrm{Dil}_0+{\cal S}_0)dt-dD_0,
 \qquad d{\cal N}_0\ge0.
\]
At fixed positive minimum age:
- normalized observation mass and the fixed raw taper moments give \(E_0\le C\);
- the absolute FQS inverse-power bound applies to every power in the finite positive expansion, so \(|{\cal M}_0|\le C/r\);
- the independent normalized observation score has bounded first absolute moment, while a decision-independent raw polynomial dominates the loss, so \(|\mathrm{Dil}_0|\le C/r\);
- the total base receiving loss at all actual deaths is bounded by a fixed raw-moment envelope, because each original path is removed at most once;
- the native source is paid after the fixed-\(\alpha\) classical approximation limit.

The total-variation bound on the inverse term uses the paired small-mark estimate and the full tail, as in NAC, not merely its one-sided upper bound.

Multiplying by \(w=r^{-\gamma}\), \(\gamma\ge0\), gives
\[
 \int w\,d{\cal N}_0
 =[wE_0]_{\rm initial}^{\rm fine}
   -\int E_0\,dw
   +\int w({\cal M}_0+\mathrm{Dil}_0+{\cal S}_0)dt
   +\int w\,dD_0.
\]
Since \(r=T-t\), \(dw=\gamma r^{-\gamma-1}dt\ge0\). The explicit weight term has the favorable negative sign. Bounding all other terms by their actual raw envelopes yields
\[
 \int r^{-\gamma}\,d{\cal N}_0
 \le C(1+A)e^{CA}.
\]
This is a crude finite-window estimate; it is not asserted to be uniform as the fine age tends to zero independently of \(\alpha\).

Multiplying it by the relative decision factor gives
\[
 \int r^{-\gamma}
  |d{\cal N}_{0,a^{(b)}}-d{\cal N}_{0,a^{(0)}}|
 \le Ce^{CA}\alpha^{\chi(1-r_*)}A^{c\chi}(1+A)\to0.
\]
Every coefficient in the positive power of \(\alpha\) is fixed before the sharp limit.

## 4. The added native terms really are nonnegative

On live senders, \(NC\le2N\kappa\le\epsilon/4<a_i-g\). Therefore the fixed-\(C\) added coefficient
\[
 \int[(a_i-g)^n-(a_i-g-\zeta C)^n]\,\pi(d\zeta)
\]
is nonnegative for every \(n\), and is zero when \(n=0\). Its fixed-\(C\) height-clock and full hinge-reserve components are nonnegative.

The continuous \(C\)-derivative is nonnegative because the added loss increases with \(C\). At an actual jump, the exact split at the sending clock leaves the receiving birth
\[
 G'[L^b(a,H',C')-L^b(a,H',C)]\ge0.
\]
This uses the true \(C'\), including an unbounded overshoot. The final true-removal debit is still present, so this birth is not counted while its opposing sink is discarded.

Finally \(b(r)=r^{-\nu}\), \(r=T-t\), gives the exact positive envelope contribution
\[
 +(\nu/r)(L^b-\ell)\,dt.
\]
There is no derivative of an optimizing decision. These observations justify the source's nonnegative measure \(d{\cal A}_b\).

## 5. Auxiliary differences and sources have actual alpha-power prices

The static mixture bound, tested at the base optimizer, gives
\[
 Q=E_b-E_0\le Cb\,m_C^\chi.
\]
The proof uses \(2\chi\le1\), Cauchy--Schwarz, and finite raw moments. The fixed structural \(\delta>0\) is essential and is explicit in FNC.

Because every base component is nondecreasing in the own decision, the sum of its absolute component changes equals the absolute change of the base loss. Uniform displacement bounds that change by \(Cb\kappa Z_1\) times a fixed raw envelope. The added loss is bounded by \(CbC^\chi\) times another such envelope.

The full inverse-power and independent score estimates therefore give
\[
 |{\cal M}_b-{\cal M}_0|
 +|\mathrm{Dil}_b-\mathrm{Dil}_0|
 \le \frac{Cb}{r}[\kappa Z_1+m_C^\chi].
\]
The same estimate holds with output-dependent minimizing decisions because the dominating envelopes and displacement are pointwise independent of the output. No conditional density lower bound is used.

The source slope has at most the fixed raw envelope times \(C(1+b)/g\). After the classical source limit, its cost is \(C(1+b)\alpha^2/g\). All these terms contain a positive power of \(\alpha\), times \(e^{CA}\) and fixed logarithmic factors, and hence vanish under \(A=o(\log(1/\alpha))\).

## 6. True stops and original population atoms

TSC v2 supplies the new gate-removal comparison with complete receiving values and its separate exact initial-atom argument. The reviewer had independently audited that version.

FNC v2 now also explains the finite-secant treatment of a positive-time atom of an original population removal. Such an atom is at a deterministic time. The actual mark compensator has time marginal \(dt\), so there is no original marked jump at that fixed time almost surely. The CPB height and the stipulated clock therefore have continuous traces there. The removed records retain the live bounds \(|H|,C\le2\kappa\).

Every intermediate prior in the finite removal interpolation consists of the same bounded records. Uniform decision bracketing thus applies to the two actual optimizers of that intermediate prior. The pointwise receiving difference can be integrated along the finite secant. Across atoms the removed masses total at most one, and their clocks are bounded by the original \(C_{S_0}\). The same fractional-clock/raw-moment estimate pays the summed difference.

This argument is restricted to population atoms with the stated continuous trace. It does not impose a live bound on an arbitrary actual jump receiver. The initial atom stays separate, and fixed terminal removal is estimated as an optimized endpoint excess. The inherited opposite-event and true-box prices remain available.

## 7. Subtracting exact identities yields the claimed added-work bound

After subtracting the two exact envelope identities,
\[
 \begin{aligned}
 \int r^{-\gamma}(d{\cal N}_b-d{\cal N}_0)
 ={}&[r^{-\gamma}Q]_{\rm initial}^{\rm fine}
 -\gamma\int r^{-\gamma-1}Q\,dt\\
 &+\int r^{-\gamma}
       (\Delta{\cal M}+\Delta\mathrm{Dil}+\Delta{\cal S})dt
 +\int r^{-\gamma}d(D_b-D_0).
 \end{aligned}
\]
The signs match the exact base calculation. The initial excess and weight term are favorable for an upper bound; their absolute values are also payable with the declared cutoff if needed.

The preceding estimates make the right side \(o(1)\). Combining this with
\[
 d{\cal N}_b=d{\cal N}_{0,a^{(b)}}+d{\cal A}_b
\]
and the total native reoptimization estimate proves
\[
 \int r^{-\gamma}d{\cal A}_b=o(1).
\]
The order of limits remains the declared fixed-\(\alpha\), fixed-parameter classical approximation first, followed by \(\alpha\downarrow0\). No unproved uniform convergence of the individual positive currents is used.

## 8. The stated limitation is mathematically real

For an own decision in a fixed interior fraction of \(\delta\) and live height near zero, the base taper clock is of size \(\ell/g\). The added decision-clock derivative is at most \(CbZ_1\ell/\delta\). Therefore its relative coefficient is at most
\[
 CbgZ_1
 \le Ce^{CA}\alpha^{\chi+r_*(1-\chi)}
                   A^{1-c(1-\chi)}
 \longrightarrow0.
\]
The fixed-\(C\) added height derivative is also a small relative perturbation in that regime. Such interior decision configurations are permitted.

Thus the added-work bound cannot simply be divided by a uniformly large amplification factor to obtain a stronger budget for the base taper. FNC closes the actual native reoptimization and stopping comparison for this finite-window perturbation, but leaves the useful height-scale gain unresolved. This is the correct conclusion and scope.

## Sources read for this review

- FNC30 v1: \`3beb0f76e9346f8b1f1616a6f816d771a37069b5\`.
- FNC30 v2: \`e5e42d528ff816ddcd622f5f5b728a01ca045cd2\`.
- TSC30 v2: \`efe661a8d7eb89386d03aa78879d24ce9ef96ef9\`.
- NMC30: \`1d891b6a702d19a8ee362958e56a98bf8cf05385\`.
- MHA30: \`620e683e610a89420df4ab919f4f9122a00ad652\`.
- NAC30: \`80d622fa635bf9a0ae336bf34f0a515d6bea29bb\`.
- ETP30: \`20486e40ead791c69f849ca896fa73d73ca697d1\`.
- FQS30: \`39c3b06d8d93225dcef4cca9979c689f843f0c6a\`.
- LDS30 v2: \`8e0eee66b4c41121506040b40890c4be270a79b4\`.
