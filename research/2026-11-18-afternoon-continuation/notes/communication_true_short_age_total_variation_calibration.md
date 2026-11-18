# True stable rows can change total variation at arbitrarily short ages

**TVC30 v2, 18 November 2026.** An exact admissible-row calibration. Uniform small phase displacement and even the same smooth initial velocity population do not imply total-variation closeness after a short continuation, uniformly over the original measurable coefficient class. This does **not** rule out a positive common component, and it is not a counterexample to the target classical estimate.

The point is to test a concrete possible synchronization shortcut: the two actual records share `(x-tc,c)`, their ages differ by a small amount, so perhaps their continued phase laws must be almost equal in total variation. The example invalidates that inference even for smooth scalar velocity amplitudes at a single fixed structural tuple. Section 4 strengthens the prescribed-birth calculation to **genuine first tagged receipts of fixed positive mass**, with exactly the same complete real characteristic-label distribution.

Version lineage: v1 was preserved as Git blob `5088db6eaaca53c90ea1216bdfd36e9ab85a806f`. Its original calculations are retained. Version 2 adds the genuine marked-cohort realization; no exact sharp native bit pair or counterexample to the target is claimed.

## 1. A full stable generator and a genuinely admissible process

Fix `0<sigma<2` and use the one-dimensional symmetric stable generator `L_sigma` normalized by

\[
                 L_\sigma\cos(\xi v)=-|\xi|^\sigma\cos(\xi v).
\]

Its density is `c_sigma |w|^(-1-sigma) dw`, with paired principal values. Fix `0<eta<1/2` and set

\[
 a_\pm(y)=1\pm\eta\cos(2\pi y),\qquad
 \mathcal A_\pm\phi(y)=a_\pm(y)L_\sigma\phi(y).                  \tag{1}
\]

For `epsilon=1/N`, the physical velocity row

\[
       K^\epsilon_\pm(v,v+w)
          =c_\sigma a_\pm(v/\epsilon)|w|^{-1-\sigma}             \tag{2}
\]

is smooth in its sender, increment even, and has the same fixed lower and upper constants `c_sigma(1-eta)` and `c_sigma(1+eta)` for every `N`. It includes every original mark size. There is no added drift or change of order.

For completeness an actual process with generator (2) exists by a bounded positive time change of a symmetric stable process. If `S_u` is the base stable process, put

\[
 t(u)=\int_0^u a_\pm((v_0+S_r)/\epsilon)^{-1}dr,
 \qquad V_t=v_0+S_{u(t)}.
\]

The inverse exists since the integrand is between two fixed positive constants. The time-changed martingale formula gives (2), with the usual symmetric characteristic convention. Then `X_t=X_0+int_0^t V_s ds` is the true kinetic flight. The unit torus phase `Y_t=V_t/epsilon mod 1`, run at physical time `epsilon^sigma tau`, has generator `A_pm` in its variable `tau`.

## 2. A bounded periodic test detects an order-one change

Start the physical velocity uniformly on `[0,1]`. Its torus phase is exactly uniform for every integer `N`. Write `phi(y)=cos(2pi y)` and `kappa=(2pi)^sigma`. Then

\[
 \int_0^1\mathcal A_\pm\phi(y)dy
                         =\mp\frac{\kappa\eta}{2}.             \tag{3}
\]

Both `A_pm phi` and `A_pm^2 phi` are bounded smooth periodic functions. Dynkin's formula applied twice gives

\[
 E_\pm\phi(Y_\tau)
       =\mp\frac{\kappa\eta}{2}\tau+O(\tau^2),                 \tag{4}
\]

with a remainder bounded by `tau^2 ||A_pm^2 phi||_infinity/2`. Fix a sufficiently small `tau>0`, depending only on `sigma,eta`, so

\[
 E_+\phi(Y_\tau)\le-c_*,\qquad
 E_-\phi(Y_\tau)\ge c_*,\qquad c_*>0.                          \tag{5}
\]

At the physical age `h_epsilon=tau epsilon^sigma->0`, test the velocity law with the bounded function `phi_epsilon(v)=cos(2pi v/epsilon)`. Its initial mean is zero. Therefore, using total variation as the mass of the absolute signed measure,

\[
 \|\operatorname{Law}(V_{h_\epsilon}^+)-\operatorname{Law}(V_0)\|_{\rm TV}
     \ge c_*,
\]

and the two continued velocity laws for `+` and `-` differ in total variation by at least `2c_*`. These lower bounds transfer to their full kinetic phase laws by projection.

On the other hand, the true maximal estimate gives, for every fixed `r>0`,

\[
 P\{\sup_{t\le h_\epsilon}|V_t-V_0|>r\}
                                  \le C h_\epsilon r^{-\sigma}\to0.
\]

Also `sup_{t<=h_epsilon}|X_t-X_0-tV_0|<=h_epsilon sup|V_t-V_0|`. Hence the genuine kinetic laws approach their free initial populations in probability and in bounded-Lipschitz distance, while the total-variation error stays bounded below. The oscillatory bounded test in (5) records the exact scale on which the distinction survives.

## 3. One common time-dependent row and asynchronous births

The same issue can be arranged using **one** coefficient field for both continuations. On the physical intervals `[0,h_epsilon]` and `(h_epsilon,2h_epsilon]`, respectively, use the rows `K_plus^epsilon` and `K_minus^epsilon`. Let population 0 start at time zero with the uniform velocity law, and population 1 start at time `h_epsilon` with that same uniform velocity law. To match their complete initial characteristic labels, choose any common independent distribution of `b` and set their starting positions to `b+t_i v` at their respective birth times `t_i`.

Both populations use the same actual row wherever they coexist. At the common terminal clock `2h_epsilon`, their velocity test expectations are

\[
 \begin{split}
 E_0\phi_\epsilon(V_{2h_\epsilon})
      &=\int_0^1 P_+(\tau)P_-(\tau)\phi(y)dy=O(\tau^2),\\
 E_1\phi_\epsilon(V_{2h_\epsilon})
      &=\int_0^1P_-(\tau)\phi(y)dy
         =\frac{\kappa\eta}{2}\tau+O(\tau^2).
 \end{split}                                                    \tag{6}
\]

Here the semigroups act backward on tests. The first-order contributions cancel in the first line by (3). A direct double Dynkin expansion, with all `A_plus A_minus phi` and same-sign second iterates bounded, controls the displayed remainders. Decrease the fixed `tau` once if necessary. The total-variation difference at this **same** physical clock is then at least `c_*>0`, independently of `epsilon`, although the birth lag tends to zero and their initial full characteristic-label laws agree exactly.

These are genuine conditional continuation experiments with prescribed birth times. The next section replaces those prescribed births by actual first tagged jumps. Neither construction identifies the two populations with the sharp native bit cohorts, so additional information from actual sharp work could still yield the positive common component that the original argument needs.

## 4. The births can be genuine first tags of nonvanishing mass

Use the same single time-dependent row from Section 3, and now start **both** original processes at physical time zero with

\[
 V_0=2\varepsilon,\qquad
 X_0\ \hbox{uniform on }[-1,1],
 \tag{7}
\]

independently. Each velocity process is independent of its initial position because the row has no `x` dependence. The actual time-inhomogeneous process exists by concatenating the two bounded time changes at the deterministic switch time `h_epsilon`.

Fix `0<delta<1/8` once. Population 0 will select a tag only in

\[
 I_0=[0,\delta h_\varepsilon],
\]

and population 1 only in

\[
 I_1=[h_\varepsilon,(1+\delta)h_\varepsilon].
 \tag{8}
\]

Before selection, require the predictable prehistory gate

\[
 \sup_{0\le u<t}|V_u-2\varepsilon|\le\varepsilon/4.
 \tag{9}
\]

On this gate the source velocity lies in `[7epsilon/4,9epsilon/4]`. Reserve a true postvelocity channel

\[
 j_\varepsilon(c)\,dc\,dt
  =j_0\varepsilon^{-1-\sigma}
                  1_{[0,\varepsilon]}(c)\,dc\,dt,
 \tag{10}
\]

only in the respective interval and before the first selected tag. It is dominated by the original landing density provided, for instance,

\[
 0<j_0\le\frac12c_\sigma(1-\eta)(9/4)^{-1-\sigma}.
 \tag{11}
\]

Indeed every relevant jump has `|c-V_{t-}|<=9epsilon/4`. The chosen channel need not be even; it only marks jumps of the original even process. No jump is suppressed or added.

For the fixed structural tuple the original maximal estimate gives

\[
 {\mathbb P}\{\sup_{t\le2h_\varepsilon}
                   |V_t-2\varepsilon|>\varepsilon/4\}
 \le C(2\tau\varepsilon^\sigma)(\varepsilon/4)^{-\sigma}
 =2C4^\sigma\tau.
 \tag{12}
\]

Choose the fixed `tau` small enough that this is at most `1/4`. Let `p_i(t)` be the probability of the predictable quiet and no-prior-selected-tag gate in the corresponding active interval. The full quiet event in (12) implies this gate, because every tag lands outside the quiet band. Hence `p_i(t)>=3/4` almost everywhere.

At the actual first tag, independently retain with probability `p_*/p_i(t)`, where `p_*=3/4`. Rejection terminates this selection experiment. First-point compensation then gives a retained birth law whose physical time is uniform on `I_i` and whose postvelocity `c` is uniform on `[0,epsilon]`, independently of the joint accepted birth time and velocity prehistory. All subsequent jumps retain the original row.

There is also an exact **real intercept** normalization, with no torus position. At a receipt let

\[
 b=X_t-tc
  =X_0+\int_0^t V_u\,du-tc
  =X_0+D.
 \tag{13}
\]

For every eligible receiving history,

\[
 0\le D\le(9/4)\varepsilon t
        \le(9/2)\tau\varepsilon^{1+\sigma}.
 \tag{14}
\]

Take `epsilon` small enough that the last expression is at most `1/2`. Retain the record also only when `b in[-1/2,1/2]`. Since `X_0` is uniform on `[-1,1]` and independent of the complete velocity and marking history, the conditional density of `b` on this interval is exactly `1/2` for every value of `D` in (14). Thus this additional retention gives, in each population, precisely the product record law

\[
  \hbox{uniform time on }I_i
  \ \otimes\ \hbox{uniform }b\hbox{ on }[-1/2,1/2]
  \ \otimes\ \hbox{uniform }c\hbox{ on }[0,\varepsilon].
 \tag{15}
\]

The two full characteristic-label laws `(b,c)` agree **exactly**. Their common unnormalized mass is

\[
 m=\frac{p_*}{2}\,
        j_0\varepsilon^{-1-\sigma}\,
         (\delta\tau\varepsilon^\sigma)\,\varepsilon
   =\frac38j_0\delta\tau>0,
 \tag{16}
\]

independent of `epsilon`. Both restrictions were measurable at each actual first receipt. The true futures after these receipts are unconditioned original continuations given their respective histories.

### The same-clock discrepancy survives this genuine marking

Let `a=t/epsilon^sigma` denote the rescaled actual birth time. The uniform birth phase `c/epsilon mod 1` has generator `A_+` before rescaled time `tau` and `A_-` afterward. At the one common physical terminal clock `T_epsilon=2tau epsilon^sigma`, the normalized early cohort has test expectation

\[
 \frac1{\delta\tau}\int_0^{\delta\tau}
     \int_0^1 P_+(\tau-a)P_-(\tau)\phi(y)\,dy\,da
 =\frac{\kappa\eta}{4}\delta\tau+O(\tau^2).
 \tag{17}
\]

The normalized late cohort has

\[
 \frac1{\delta\tau}\int_\tau^{(1+\delta)\tau}
     \int_0^1P_-(2\tau-a)\phi(y)\,dy\,da
 =\frac{\kappa\eta}{2}
          \left(1-\frac\delta2\right)\tau+O(\tau^2).
 \tag{18}
\]

The constants in these two remainder bounds are independent of `epsilon` and of the integrated birth time. For completeness, the mixed semigroup expansion follows from

\[
 \begin{split}
 P_+(u)P_-(v)\phi-\phi-uA_+\phi-vA_-\phi
 ={}&[P_+(u)\phi-\phi-uA_+\phi]\\
 &+P_+(u)[P_-(v)\phi-\phi-vA_-\phi]\\
 &+v[P_+(u)A_-\phi-A_-\phi],
 \end{split}
\]

whose three supremum norms are bounded respectively by

\[
 \tfrac12u^2\|A_+^2\phi\|_\infty,\qquad
 \tfrac12v^2\|A_-^2\phi\|_\infty,\qquad
 uv\|A_+A_-\phi\|_\infty.
\]

All displayed iterates are bounded smooth periodic functions. This proves (17)--(18) by a direct two-step Dynkin argument.

Their difference is

\[
 \frac{\kappa\eta}{2}(1-\delta)\tau+O(\tau^2).
 \tag{19}
\]

Decrease the fixed `tau>0` once more, compatibly with (12), to make (19) at least a fixed `c_{**}>0`. Therefore the two normalized **actual first-tag continuation laws** at `T_epsilon` differ in total variation by at least `c_{**}`. Their unnormalized selected sublaws differ by at least `m c_{**}>0`. Both lower bounds are independent of `epsilon`.

Every matched pair of birth records has physical lag at most `(1+delta)h_epsilon->0`. Their complete real labels agree, and their genuine future maximal displacements tend to zero in probability. In particular their final full phase laws have the same weak limit, namely uniform position on `[-1/2,1/2]` and zero velocity. Nevertheless their total-variation difference stays bounded below.

This strengthens the shortcut obstruction to genuine marked cohorts of nonvanishing mass. It still does not imply that their same-clock common measure vanishes. The processes start from the same random initial population; they are not the two exact unit sharp native anchors. Accordingly (19) is neither a native communication impossibility theorem nor a counterexample to any positive target Hölder exponent.

## 5. Scope, verification and next use

This note is an exact analytic calculation using a bounded smooth periodic test and true full stable rows. No numerical experiment is used. The time-change construction and Dynkin expansions were reconstructed directly; no external density or heat-kernel theorem is an input. The result leaves open every positive lower-overlap estimate and the original bounded-classical-solution target.

The next synchronization argument should therefore aim for a positive actual meet, a native overlap sum such as DCO30, or an exact unmatched-support estimate such as RSC30. It should not demand a total-variation error tending to zero uniformly merely because the lag and the maximal displacement are small.
