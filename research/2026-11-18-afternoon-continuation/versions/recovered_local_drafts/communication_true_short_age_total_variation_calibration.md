# True stable rows can change total variation at arbitrarily short ages

**TVC30 v1, 18 November 2026.** An exact admissible-row calibration. Uniform small phase displacement and even the same smooth initial velocity population do not imply total-variation closeness after a short continuation, uniformly over the original measurable coefficient class. This does **not** rule out a positive common component, and it is not a counterexample to the target classical estimate.

The point is to test a concrete possible synchronization shortcut: the two actual records share `(x-tc,c)`, their ages differ by a small amount, so perhaps their continued phase laws must be almost equal in total variation. The example below invalidates that inference even for smooth scalar velocity amplitudes at a single fixed structural tuple.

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

These are genuine conditional continuation experiments. Their birth times are prescribed; the example does not claim that they are the particular two first-mark subcohorts supplied by the sharp-anchor construction. Consequently it refutes only a general continuation principle based on common initial label and small lag. Additional information from actual sharp work could still yield the positive common component that the original argument needs.

## Scope, verification and next use

This note is an exact analytic calculation using a bounded smooth periodic test and true full stable rows. No numerical experiment is used. The time-change construction and Dynkin expansions were reconstructed directly; no external density or heat-kernel theorem is an input. The result leaves open every positive lower-overlap estimate and the original bounded-classical-solution target.

The next synchronization argument should therefore aim for a positive actual meet, a native overlap sum such as DCO30, or an exact unmatched-support estimate such as RSC30. It should not demand a total-variation error tending to zero uniformly merely because the lag and the maximal displacement are small.
