# FNC30 — A complete finite-window comparison of the two native currents

**Version 2, 18 November 2026.** The added-clock current can be compared rigorously with the base tapered current, including its full true receiving reserve and its honest extra stop. This is an auxiliary comparison theorem. The added decision-clock work remains too small relative to the height taper to establish the original Hölder target.

The positive-polynomial native-measure estimate in Sections 3–4 was suggested independently by the repository-identity branch and checked here against the exact current. It avoids transferring an ordinary-output risk estimate to an unbounded native work measure.

## 1. Frozen sources and parameter scope

Use ETP30 `20486e40ead791c69f849ca896fa73d73ca697d1`, NAC30 `80d622fa635bf9a0ae336bf34f0a515d6bea29bb`, NMC30 `1d891b6a702d19a8ee362958e56a98bf8cf05385`, LDS30 `8e0eee66b4c41121506040b40890c4be270a79b4`, and TSC30 v2 `efe661a8d7eb89386d03aa78879d24ce9ef96ef9`. MHA30 `620e683e610a89420df4ab919f4f9122a00ad652` supplies one admissible decision-independent actual clock. The existing independent audits cover the individual source interfaces; this new comparison is submitted for its own independent audit.

Fix integer \(m\ge2\), integer \(q>2\), \(0<\chi\le1/2\), and fixed \(\delta>0\). Choose the finitely many powers \(m,\ldots,m+q\) and the FQS observation parameters so that **every one** of those powers satisfies the full-mark inverse-kernel hypotheses. In particular, merely choosing \(q\) large is not a substitute for checking the smallest power \(m\). This is a finite structural choice before the sharp sequence.

Set
\[
 \begin{gathered}
 L=\log(1/\alpha),\quad A=L^\theta,\quad 1/2<\theta<1,\quad
 g=\alpha A,\quad \kappa=\alpha A^c,\quad0<c<1,\\
 \epsilon=\alpha^{r_*},\quad0<r_*<1,\qquad
 1\le N,\quad N\kappa\le\epsilon/8,\qquad
 r_f=e^{-K_*A},\qquad b(r)=r^{-\nu},\quad\nu\ge0.
 \end{gathered}                                                \tag{1}
\]
All displayed constants and powers are fixed before \(\alpha\downarrow0\).
The observation age satisfies \(r\in[r_f,1]\). Any age weight \(r^{-\gamma}\) has a fixed \(\gamma\ge0\).

Use the SAME retained original law and randomized clock gate in both risks:
\[
 U\sim{\rm Uniform}[\kappa,2\kappa],\quad
 S=S_0\wedge\inf\{t:C_t\ge U\}.
\]
The clock is independent of the observation output and the minimizing decision. Its full true moment obeys
\[
 \mathbb E C_{S_0}\le m_C\le C\alpha(1+\log A).
                                                               \tag{2}
\]
The moment envelopes and positive-time clock-jump assumption are exactly those of TSC v2. Thus all live senders have
\[
 |H|\le2\kappa,\qquad C\le2\kappa.
                                                               \tag{3}
\]
All true receivers are retained, without any such bounds.

The base and augmented losses are
\[
 \begin{split}
 \ell_i(a,H)&=c_qg^{-m}\delta^{-q}(g-H)_+^m(a_i-H)_+^q,\\
 L_i^b(a,H,C)&=\ell_i(a,H)+
 b\,c_qg^{-m}\delta^{-q}(g-H)_+^m
       \int_1^N[(a_i-H)_+^q-(a_i-H-\zeta C)_+^q]\,
          \chi\zeta^{-1-\chi}\,d\zeta ,
 \end{split}                                                   \tag{4}
\]
with \(a_i=a,\delta-a\) and \(a\in[\epsilon,\delta-\epsilon]\).
Let \(a^{(0)}(t,y)\), \(a^{(b)}(t,y)\) be their two actual minimizing decisions.

## 2. Uniform actual decision change

Put
\[
 Z_1=\frac{\chi}{1-\chi}(N^{1-\chi}-1),\qquad
 d_*=\sup_{r\in[r_f,1]}2b(r)\kappa Z_1 .
\]
TSC's exact KKT bracketing gives
\[
 |a^{(b)}-a^{(0)}|\le 2b(r)\kappa Z_1\le d_* .
                                                               \tag{5}
\]
Moreover,
\[
 \frac{d_*}{\epsilon}
 \le C e^{\nu K_*A}(\kappa/\epsilon)^\chi
 \le C e^{CA}\alpha^{\chi(1-r_*)}A^{c\chi}
 \longrightarrow0.                                          \tag{6}
\]
Both own decision coordinates therefore remain positive and separated from \(g\) along the entire segment between the two optimizers.

## 3. Positive-polynomial control of the FULL base native measure

For any live own coordinate \(a_i>g\), write \(s=g-H\). The base loss has the exact positive expansion
\[
 \ell_i(a,H)=
 c_qg^{-m}\delta^{-q}
 \sum_{n=0}^q {q\choose n}(a_i-g)^n s_+^{m+q-n}.
                                                               \tag{7}
\]
At a genuine mark, set \(R=G'/G>0\), \(s'=g-H'\), and define the full power Fenchel reserve
\[
 {\cal F}_p(R;s,s')=
 R(s'_+)^p-p(s_+)^{p-1}s'_+
 +(p-1)R^{-1/(p-1)}(s_+)^p\ge0 .
                                                               \tag{8}
\]
If \(s'<0\), the native receiving formula has the usual additional nonnegative threshold-crossing contribution; equivalently one retains the complete hinge reserve from FNH. This extra is also independent of \(a_i\) and has the same nonnegative coefficient in (7). We use the complete hinge reserve throughout.

Consequently the complete base receiving reserve, before any integration, is a positive polynomial in \(a_i-g\):
\[
 {\cal R}_i(a_i)=
 c_qg^{-m}\delta^{-q}
 \sum_{n=0}^q {q\choose n}(a_i-g)^n
       {\cal F}^{\,\rm hinge}_{m+q-n}(R;s,s').
                                                               \tag{9}
\]
In particular, this statement includes arbitrarily large actual receiving heights, all original marks, and every observation output. No estimate on \(H'\) enters it.

The base positive continuous native clock coefficient has the same structure:
\[
 -\partial_H\ell_i=
 c_qg^{-m}\delta^{-q}
 \sum_{n=0}^q {q\choose n}(a_i-g)^n
     (m+q-n)s_+^{m+q-n-1}.                                   \tag{10}
\]
Each of (9) and (10), denoted by \(P(a_i)\), satisfies
\[
 0\le P'(a_i)\le \frac{q}{a_i-g}P(a_i).
                                                               \tag{11}
\]
Since every point of the decision segment has \(a_i-g\ge\epsilon-g\), integrating (11) proves
\[
 |P(a_i^{(b)})-P(a_i^{(0)})|
 \le \rho_*\,P(a_i^{(0)}),\qquad
 \rho_*=\exp\!\left(\frac{qd_*}{\epsilon-g}\right)-1
       \le C_q d_*/\epsilon .
                                                               \tag{12}
\]
This is a pointwise native-measure estimate. It remains valid after multiplication by any genuine nonnegative sender weight, integration against \(dK\), compensation over all original marks, or integration over output and terminal horizon.

## 4. A crude finite-window bound for the base positive native current

Write the exact base envelope identity, in the notation of NAC, as
\[
 dE_0=d{\cal N}_0-
       ({\cal M}_0+{\rm Dil}_0+{\cal S}_0)\,dt-dD_0,
 \qquad d{\cal N}_0=d{\cal C}_0+{\cal R}_0\,dt\ge0 .
                                                               \tag{13}
\]
The current includes the full hinge receiving reserve, the original continuous folded clock, all true stopping receivers, and the honest randomized gate.

For fixed \(r\ge r_f\), the raw moment bounds give
\[
 E_0\le C,\qquad
 |{\cal M}_0|+|{\rm Dil}_0|\le C/r .
                                                               \tag{14}
\]
The first bound follows from normalized observation mass and the fixed raw taper moments. For the inverse term, apply the legal FQS bound to each of the finitely many positive components in (7). For dilation, the normalized score has a uniform first absolute moment; the loss has a decision-independent fixed raw envelope. The complete base receiving loss at any one stopping event has expectation at most \(C\), even when its state or clock overshoots.

The source contribution is at most \(C e_j/g\) in expectation. Take the classical approximation limit at fixed \(\alpha\) and all fixed parameters as in the earlier sources, so \(e_j\) leaves at most \(C\alpha^2\). The resulting source is bounded by \(C\alpha/A\) before the age weight.

Multiply (13) by \(r^{-\gamma}\), integrate up to the fine face \(r_f\), and include a bounded terminal-horizon range if desired. The endpoint and stopping bounds, the integral of \(r^{-\gamma-1}\), and the source estimate give
\[
 \boxed{\qquad
 \int r^{-\gamma}\,d{\cal N}_0
 \le B_\alpha,\qquad
 B_\alpha\le C(1+A)e^{C A}.
 \qquad}                                                      \tag{15}
\]
Indeed the explicit weight derivative has the favorable nonpositive sign when it is moved to the right side, since \(E_0\ge0\). Keeping its absolute value instead would only reproduce the same crude bound.

Combining (12) and (15) gives
\[
 \int r^{-\gamma}
   |d{\cal N}_{0,\ a^{(b)}}-d{\cal N}_{0,\ a^{(0)}}|
 \le \rho_* B_\alpha
 \le C e^{CA}\alpha^{\chi(1-r_*)}A^{c\chi}(1+A)
 \longrightarrow0.                                          \tag{16}
\]
This controls the ENTIRE actual base native reoptimization, including its complete receiving reserve. It does not invoke an ordinary-output estimate under a native work measure.

## 5. Added native work and exact signed comparison

At fixed \(C\), the added loss in (4) also has a positive expansion with the same fixed threshold \(g\). Its coefficient of \(s_+^{m+q-n}\) is
\[
 b{q\choose n}
 \int[(a_i-g)^n-(a_i-g-\zeta C)^n]\,
       \chi\zeta^{-1-\chi}\,d\zeta\ge0.
                                                               \tag{17}
\]
For \(n=0\) this coefficient is zero. Positivity uses
\(N C\le2N\kappa\le\epsilon/4<a_i-g\) on live senders. Its fixed-\(C\) height-clock coefficient and complete hinge receiving reserve are therefore nonnegative.

There are additional nonnegative native terms:

* the continuous clock term \(\partial_C(L_i^b-\ell_i)\,dC^c\);
* at every actual clock jump, the full receiving birth
  \(G'[L_i^b(a,H',C')-L_i^b(a,H',C)]\ge0\);
* for \(b(r)=r^{-\nu}\), the exact envelope term
  \((\nu/r)(L_i^b-\ell_i)\,dt\).

The receiving birth uses the true \(C'\), including at a stopping jump. The true removal term is then retained separately, as in TSC. Let \(d{\cal A}_b\ge0\) be the sum of all these added native terms, including (17)'s positive fixed-clock current. The augmented exact native current is
\[
 d{\cal N}_b=d{\cal N}_{0,\ a^{(b)}}+d{\cal A}_b.
                                                               \tag{18}
\]

The ordinary optimized excess \(Q=E_b-E_0\ge0\) satisfies the static bound
\[
 Q\le C b\,m_C^\chi                                             \tag{19}
\]
by testing at the base optimizer, the Pareto mixture estimate, and the actual first clock moment. All raw weights are handled by the same \(2\chi\le1\) Cauchy estimate as TSC.

For completeness, the auxiliary differences can be paid directly in absolute value on this finite window. On the live decision segment, the total absolute change of the positive base components in (7) is the absolute change of their sum, and is at most
\(C b\kappa Z_1\) times a fixed raw envelope. The added component sum is bounded by \(C b C^\chi\) times another fixed raw envelope. The uniform FQS inverse bounds therefore give
\[
 |{\cal M}_b-{\cal M}_0|
 \le \frac{Cb}{r}[\kappa Z_1+m_C^\chi].
                                                               \tag{20}
\]
The same estimate for the explicit dilation follows from the uniform first absolute normalized score moment and the output-uniform displacement (5):
\[
 |{\rm Dil}_b-{\rm Dil}_0|
 \le \frac{Cb}{r}[\kappa Z_1+m_C^\chi].
                                                               \tag{21}
\]
These coarse bounds need no output-density lower bound. LDS gives sharper comparisons with the actual added risk when useful, but is not needed to make (20)–(21) vanish here.

The extra source is bounded by \(C(1+b)\alpha^2/g\), and all source differences vanish after the finite age weights. TSC v2 proves the full true gate-removal comparison
\[
 \|D_b-D_0\|_{\rm TV}
 \le C b_{\max}[\kappa Z_1+m_C^\chi],                           \tag{22}
\]
with its separate exact initial-atom argument. Other original stopping events are kept with their original exact secants. Their receiving differences satisfy the same raw-moment bound whenever evaluated at a positive-time current decision. For clarity, a positive-time atom of an original population-removal measure is at a deterministic time. The original mark compensator has physical \(dt\), so the probability of an original marked jump at that fixed time is zero; \(H\) and the stated \(C\) have continuous traces there. The receivers removed at such an atom consequently retain the live bounds \(|H|,C\le2\kappa\). Interpolate the finite removal between its two population measures. Every intermediate prior consists only of these same bounded live records, so (5) holds for that prior's own two optimizers. Integrating the resulting loss difference along the finite secant is legitimate. Across all such atoms the removed masses total at most one, while each record's clock is bounded by its original \(C_{S_0}\); the resulting summed difference is bounded by the same \(Cb_{\max}[\kappa Z_1+m_C^\chi]\) estimate. This argument never imposes a live bound on a general jump receiver. Initial gate atoms remain separately handled by TSC's \(Q_{\rm pre}-Q_{\rm post}\) argument. A fixed terminal population removal is likewise an endpoint face controlled by its optimized excess (19).

The original phase and opposite-event estimates are still available and are not weakened. Version 2 inserts this explicit finite-secant argument and updates the LDS source citation to its independently audited v2; the positive-polynomial estimate and all displayed comparison bounds are unchanged.

Subtract the TWO EXACT identities and integrate with the same weight:
\[
 \int r^{-\gamma}(d{\cal N}_b-d{\cal N}_0)
 =
 [r^{-\gamma}Q]_{\rm initial}^{\rm fine}
 -\gamma\int r^{-\gamma-1}Q\,dt
 +\int r^{-\gamma}(\Delta{\cal M}+\Delta{\rm Dil}
                    +\Delta{\cal S})\,dt
 +\int r^{-\gamma}d(D_b-D_0).                                 \tag{23}
\]
This is an identity, not a subtraction of one-sided inequalities. For an upper bound, the initial \(Q\) and the weight term have favorable signs. Equations (19)–(22), the finite age cutoff, and \(A=o(L)\) show that the right side is \(o(1)\).

Finally (16), (18), and (23) imply
\[
 \boxed{\qquad
 \int r^{-\gamma}d{\cal A}_b
 \le o(1)+\rho_*B_\alpha=o(1).
 \qquad}                                                      \tag{24}
\]
The positive extra native work is therefore rigorously controlled on the entire declared finite window, including original marks and true stopping receivers.

## 6. Why this comparison does not yet resolve the target

The loss is perturbed in its decision hinge, whose scale is fixed \(\delta\), while the base height taper varies at scale \(g=\alpha A\). Even the largest admissible finite-cutoff clock slope does not uniformly amplify the base taper clock.

For an own decision bounded below by a fixed fraction of \(\delta\) and a live height near zero, the base height-clock coefficient is of order \(\ell/g\), while the extra \(C\)-clock coefficient is at most of order \(bZ_1\ell/\delta\). Its ratio is at most
\[
 Cb\,gZ_1
 \le C e^{CA}\,
       \alpha^{\,\chi+r_*(1-\chi)}
       A^{\,1-c(1-\chi)}
 \longrightarrow0.                                          \tag{25}
\]
The fixed-\(C\) added height derivative is also a vanishing relative perturbation in that region. Thus (24) cannot be converted, merely by division by a uniform large factor, into a stronger budget for the base taper work. Such interior decision configurations are allowed by the native prior.

The precise remaining task is to find an augmentation or a different current whose paid positive work controls the necessary base height-scale work with a useful coefficient, while retaining its true receiving sinks and all age costs. A linear history weight or an entropy-based channel identity may change this tradeoff, but is not proved by the present note.
