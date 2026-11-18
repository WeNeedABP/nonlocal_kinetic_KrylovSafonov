# TSC30 — True stopping comparison for the augmented native current

**Version 2, 18 November 2026.** This is a comparison of the two actual receiving sinks at the same honest clock stop. It retains unbounded stopping overshoots. It does not control the remaining frozen-height receiving reserve.

## 1. Frozen inputs and common actual law

Use ETP30 (`20486e40ead791c69f849ca896fa73d73ca697d1`), NAC30 (`80d622fa635bf9a0ae336bf34f0a515d6bea29bb`), NMC30 (`1d891b6a702d19a8ee362958e56a98bf8cf05385`), and LDS30 (`d6c8e59ac874c35dc1526406b0093507b1a6d673`). For the stronger clock use MHA30 (`620e683e610a89420df4ab919f4f9122a00ad652`).

All random variables below are carried by the original genuine stopped kinetic law, up to its previously authorized true stop \(S_0\). In particular, the clock is defined on that law before the extra gate is imposed; it does not depend on the observation output, terminal horizon, minimizing decision, or the new independent gate variable.

Let \(H\) be the own folded height and let \(C\ge0\) be an adapted nondecreasing càdlàg clock satisfying
\[
 C_t\ge \min(g,\sup_{s\le t}(H_s)_+)
       +\min(g,\sup_{s\le t}(-H_s)_+),\qquad t\le S_0,
                                                               \tag{1}
\]
and
\[
 \mathbb E C_{S_0}\le m_C,\qquad
 \mathbb E\big[(1+O_*/g)^P(1+O_*)^P\big]\le C_P
                                                               \tag{2}
\]
for every fixed polynomial power required below, where
\(O_*=\sup_{t\le S_0}(-H_t)_+\).
The full true value at \(S_0\) is included in these assumptions. In the MHA application,
\[
 C=K+J_++J_-+g(B_{\rm opt}+B_{\rm pred}),\qquad
 m_C\le C\alpha(1+\log A),\quad g=\alpha A.                     \tag{3}
\]
Both actual optional work and its predictable compensator are genuine increasing terms; their expectations are separately bounded by the native universal Bregman budget.

Assume additionally that every positive-time jump of \(C\) occurs at an original marked jump. This holds for (3): \(K\) and \(B_{\rm pred}\) are continuous, while record jumps and \(B_{\rm opt}\) occur only at original marks. An arbitrary adapted increasing clock with an extra deterministic-time jump is not covered by the atomlessness argument below.

Fix \(0<\chi\le1/2\), \(q>2\), \(m\ge2\), and fixed \(\delta>0\). Let
\[
 0<2\kappa<g,\qquad 2\kappa<\epsilon/4,\qquad
 a\in[\epsilon,\delta-\epsilon],\quad a_0=a,\quad a_1=\delta-a.
\]
Write
\[
 T(H)=((g-H)_+/g)^m,\qquad
 \ell_i(a,H)=c_qT(H)\delta^{-q}(a_i-H)_+^q,
\]
and, for finite \(N\ge1\),
\[
 \begin{split}
 \pi(d\zeta)&=\chi\zeta^{-1-\chi}1_{[1,N]}(\zeta)\,d\zeta,\\
 Z_1&=\int\zeta\,\pi(d\zeta)
     =\frac{\chi}{1-\chi}(N^{1-\chi}-1),\\
 P(s,C)&=\int[s_+^q-(s-\zeta C)_+^q]\,\pi(d\zeta),\\
 L_i^b(a,H,C)&=\ell_i(a,H)+
       b\,c_qT(H)\delta^{-q}P(a_i-H,C).
 \end{split}                                                   \tag{4}
\]
Here \(b\ge0\) may depend on physical time through the observation age. All constants below may depend on the fixed loss powers and \(\delta\), but not on \(N,b,\alpha\).

## 2. Independent gate and live bounds

At birth, independently of the whole original path, sample
\[
 U\sim{\rm Uniform}[\kappa,2\kappa],\qquad
 \tau=\inf\{t:C_t\ge U\},\qquad S=S_0\wedge\tau.                 \tag{5}
\]
This is an ordinary stopping rule on an independently enlarged filtration. It does not change the original predictable jump row. Equivalently, averaging only over \(U\), the retained population has the survival weight
\[
 w(C)=
 \begin{cases}
 1,&C<\kappa,\\
 (2\kappa-C)/\kappa,&\kappa\le C<2\kappa,\\
 0,&C\ge2\kappa.
 \end{cases}                                                   \tag{6}
\]
The original clock is still used on the right side.

Every live sender obeys
\[
 C_{t-}\le2\kappa,\qquad |H_{t-}|\le2\kappa.                    \tag{7}
\]
The second implication follows from (1) and \(2\kappa<g\). At the stopping jump neither \(C_S\) nor \(H_S\) is clipped. In particular, (7) is not asserted for a true stopping receiver.

Initial gate kills are retained. Their mass is at most
\[
 \mathbb P(C_0\ge U)\le \mathbb E C_0/\kappa.                  \tag{8}
\]
For the stated application this is \(O((1+\log A)/A^c)\) if
\(\kappa=\alpha A^c\), \(0<c<1\). Hence it does not destroy a fixed positive coarse population. Its augmented/base difference is an exact initial population secant, treated separately in Section 4; the untrimmed pre-gate prior need not satisfy the live bound (7).

The randomized gate also removes positive-time deterministic population atoms caused by a continuous clock crossing: conditional on the original path, a continuous crossing at a fixed time requires \(U=C_t\), an event of zero probability. The clock's jumps occur only at original marks, whose compensator has physical \(dt\), so there is no atom at a deterministic positive time from those jumps either. Continuous singular death measures are allowed; no absolute-continuity-in-time assertion about the record clocks is needed.

## 3. Uniform displacement of the two actual live decisions

At a fixed physical time, age, and output \(y\), let \(a^{(0)}(y)\) minimize the base objective and \(a^{(b)}(y)\) minimize the augmented objective on the same retained law (5), the same observation kernel \(G\), and the same trimmed interval.

For \(u(s)=s_+^{q-1}\), convexity gives
\[
 0\le u(s)-u(s-\zeta C)\le\zeta C\,u'(s).
\]
On the live population, therefore,
\[
 u(s)\le
 u(s)+b\int[u(s)-u(s-\zeta C)]\,\pi(d\zeta)
 \le u(s)+2b\kappa Z_1u'(s)
 \le u(s+2b\kappa Z_1).                                      \tag{9}
\]
Multiplication by the nonnegative taper and observation weights preserves these inequalities. The two constrained KKT signs then bracket the augmented optimizer between the base optimizer shifted by \(2b\kappa Z_1\) in either direction, with clipping at the common endpoints. Thus
\[
 \boxed{\quad
 |a^{(b)}(y)-a^{(0)}(y)|\le2b\kappa Z_1 .
 \quad}                                                       \tag{10}
\]
This uses only the live prior. It is uniform in the output and remains valid when one color is absent. If the entire live population is zero, use the same arbitrary decision for both objectives.

## 4. Full true receiving difference

Let \(H'\), \(C'\), and \(\Xi'\) be the actual receiving values at any one stopping event of (5), including its complete overshoot. This paragraph concerns positive-time gate deaths; the initial population atom is treated separately below. At a positive-time gate event use the two current live minimizing decisions. Let \(G_r(y-\Xi')\) be the same normalized observation density in both sinks.

For the base component, the mean-value theorem and (10) yield
\[
 |\ell_i(a^{(b)}(y),H')-\ell_i(a^{(0)}(y),H')|
 \le Cb\kappa Z_1\,R_1(O'),                                  \tag{11}
\]
where \(O'=(-H')_+\) and one may take
\[
 R_1(O')=(1+O'/g)^m(1+O')^{q-1}.
\]
If \(H'\ge g\), both sides' actual losses are zero. No restriction on negative \(H'\) is used.

The elementary Pareto-mixture estimate gives
\[
 P(s,C')\le C_{q,\chi}(C')^\chi s_+^{q-\chi},
\]
uniformly in finite \(N\). Hence the added actual receiving component satisfies
\[
 0\le L_i^b(a^{(b)},H',C')-\ell_i(a^{(b)},H')
 \le Cb(C')^\chi R_2(O'),                                    \tag{12}
\]
with \(R_2(O')=(1+O'/g)^m(1+O')^{q-\chi}\).

Since the decisions enter (11)–(12) only through their uniform displacement and fixed compact range, integrate the true receiving observation density:
\[
 \int_{\mathbb R^{2d}}G_r(y-\Xi')\,dy=1.                       \tag{13}
\]
No inverse-kernel moment or output-density lower bound is involved. Monotonicity of \(C\) and (2) imply
\[
 \mathbb E C_S\le m_C,\qquad
 \mathbb E R_j(O_S)^2\le C.
\]
For \(2\chi\le1\), Cauchy–Schwarz and concavity give
\[
 \mathbb E[(C_S)^\chi R_2(O_S)]
 \le(\mathbb E C_S^{2\chi})^{1/2}
       (\mathbb E R_2(O_S)^2)^{1/2}
 \le C m_C^\chi.                                             \tag{14}
\]
Combining (11)–(14) proves the total variation estimate for the difference of the two true gate-removal measures:
\[
 \boxed{\qquad
 \|D_b-D_0\|_{\rm TV}
 \le C b_{\max}\,[\kappa Z_1+m_C^\chi].
 \qquad}                                                     \tag{15}
\]
Here the measures include at most one gate death per path, and
\(b_{\max}\) is the maximum over the ages being compared. For the initial gate atom, use instead the exact difference of optimized excesses \(Q_{\rm pre}-Q_{\rm post}\). Each excess is nonnegative and bounded, by testing the augmented objective at its own base optimizer and using (12)–(14), by \(Cb m_C^\chi\). Therefore the absolute initial signed-removal difference is at most \(Cb m_C^\chi\), with an adjusted constant. This argument does not assume the pre-gate initial population obeys (7), and does not identify its finite secant with a post-gate decision. Adding this bound to the positive-time result gives (15) with the initial atom included.

The estimate concerns the signed comparison of two actual receiving sinks. It does not replace either individual sink by its probability, and does not use the false receiver bound \(C'\le2\kappa\).

## 5. Why these are the sinks in the exact currents

For a stopped càdlàg state, the exact pathwise product rule for a test loss is the unrestricted stopped evolution, including the full actual receiving value at the final jump, minus that same full value when the live indicator is removed. Taking expectations and applying the existing NAC envelope identity uses each optimized risk's own current minimizing decision.

For the extra gate, (6) is also a direct derivation: its jumps are the actual changes \(w(C')-w(C)\), and its continuous finite-variation part is evaluated at the current clock. The product rule retains the true post-jump loss when the weight decreases. Consequently (11)–(15) bound precisely the difference of these two removal terms.

One may first localize all states, use a finite mark annulus, a positive minimum age, and compact output sets. The coefficient functions are then continuous finite-variation expectation curves except for original jump compensators and continuous gate-death measures. The randomized threshold eliminates positive-time population jumps caused by the gate. On the compact decision interval, the strict convexity of the positive live power losses gives the usual continuous envelope chain rule, also against a continuous finite-variation death measure. Where the live population is zero all current losses vanish. Passing through the monotone localization and the moment bounds in (2) recovers the full identity. No finite-secant interpolation through a population of unbounded receivers is silently assumed.

Other pre-existing stopping boundaries remain those of the same exact NAC current. Any pre-existing population atom retains its original exact finite secant; it is not represented by a current live decision without a separate justification. A deterministic terminal removal is an endpoint face, whose optimized excess is bounded directly by the static estimate (12)–(14). No independent prior is substituted at the gate.

Version 2 incorporates the independent review's two clarifications: the clock has no added deterministic-time jumps, and the initial gate atom is handled by its exact difference of optimized excesses. The positive-time receiving estimate is unchanged.

## 6. The fixed-window parameter payment

Take
\[
 L=\log(1/\alpha),\quad A=L^\theta,\quad 1/2<\theta<1,\quad
 g=\alpha A,\quad\kappa=\alpha A^c,\quad 0<c<1,
\]
\[
 \epsilon=\alpha^{r_{\rm trim}},\quad0<r_{\rm trim}<1,\qquad
 N\kappa\le\epsilon/8,\qquad
 r_f=e^{-K A},\qquad b(r)=r^{-\nu},                            \tag{16}
\]
where every displayed exponent and \(K,\nu\) is fixed before \(\alpha\downarrow0\). Then
\[
 \kappa Z_1
 \le C\kappa N^{1-\chi}
 \le C\kappa^\chi\epsilon^{1-\chi}.                           \tag{17}
\]
Together with (3), the right side of (15) is a positive power of \(\alpha\) times \(\exp(CA)\) and powers of \(A,\log A\). It tends to zero.

More generally, integrate these two exact currents over any bounded terminal-horizon range and any fixed age weight \(r^{-\gamma}\), restricting to \(r\ge r_f\). Each path has at most one gate removal, and the crude upper bound on both the age weight and \(b\) costs only \(\exp((\gamma+\nu)KA)\). Thus the full weighted signed-removal difference still tends to zero. No smallness condition such as \(\gamma<1\) is required for this comparison, because its alpha-power bound pays the finite lower age cutoff explicitly.

The live displacement is also small compared with \(\epsilon\):
\[
 \frac{b_{\max}\kappa Z_1}{\epsilon}
 \le C e^{CA}(\kappa/\epsilon)^\chi\longrightarrow0.           \tag{18}
\]
This keeps the actual-decision comparability used by NMC and MHA. Their live-clock constants use \(2\kappa\) instead of \(\kappa\), which does not change the limiting ratios.

## 7. Remaining mathematical obligation

TSC closes the extra-clock true receiving comparison, subject only to the stated original-law first moment and raw moments already supplied by MHA/WFC. Combined with LDS, the actual time multiplier can pay the linear auxiliary dilation and inverse-kernel differences, and NMC retains the positive original \(dK\) comparison.

A complete signed inequality still needs the frozen-height receiving-reserve comparison and the observation-contrast term isolated in MHA. Those terms are not controlled by (15), and are not replaced by the ordinary-output optimized-risk gap.
