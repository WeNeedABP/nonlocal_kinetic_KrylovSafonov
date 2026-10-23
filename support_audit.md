# Independent micro-audit of the open-box support argument

CANDIDATE_VERSION: `conditional_holder_bridge.md`, Git blob `bd9a5c4381c11aba9d8946d177b59503d5d382a3`, inspected 2026-10-23. The complete candidate was read for context; this audit concerns CB2 only.

VERDICT: **NO_GAP_FOUND in CB2's conditional open-box accessibility argument**, with the drift interpretation made explicit below. This is conditional on the actual process characteristics in E and on CB2's stated uniformly controlled path family. It does not construct E, prove PO, or certify CB3–CB6 or the target theorem.

SCOPE_CHECKED: the finite-intensity likelihood including zero intensity ratios; its mean-one property; the changed large-jump and unchanged small-jump compensators; full versus small-jump drift; deterministic tilted counts; the small martingale bound; the lack of any required independence between counts and small noise; and the final lower probability under the original law. The elementary three-jump cruise construction was also checked at the stated controllability interface.

## 1. The finite-intensity likelihood is legitimate

Write \(N(dt,dw)\) for the velocity jump measure and
\(\nu_t(dw)dt=k(t,Z_{t-},w)|w|^{-d-\sigma}dw\,dt\) for its compensator. Fix \(0<a<1\), smaller than the selected mark sizes. The original rate on \(|w|>a\) is at most a deterministic constant \(R_a=C_d\Lambda a^{-\sigma}\). The deterministic intensity \(q(t,w)\) is bounded, supported on finitely many compact mark and time windows away from zero, and has total integral \(n\). The lower kernel bound therefore gives a uniform finite bound on \(Y=q/\nu\) on this set; outside it, \(Y=0\).

The displayed likelihood in CB2.1 is the stochastic exponential of
\[
\int_{|w|>a}(Y-1)(N-\nu).
\]
It is nonnegative even when \(Y=0\): such a jump sets the likelihood to zero and it remains zero. Equivalence of the two laws is not required.

For the original large-jump count \(J_t\), the bounded intensity gives, for every \(c>0\),
\[
\mathbb E_P e^{cJ_T}\le
 \exp\big((e^c-1)R_aT\big).
\]
This follows directly by localization, the compensator formula, and Gronwall applied to \(e^{cJ_t}\). The likelihood, at any time or bounded-count localization, is bounded above by
\(e^{R_aT}\max(1,C_q)^{J_T}\). It consequently has a uniform \(L^p(P)\) bound for some \(p>1\), indeed for every fixed finite \(p\). The localized stochastic exponentials are uniformly integrable, so the likelihood is a true mean-one martingale and defines \(Q\ll P\).

Integration by parts with compensated jump tests gives large-jump compensator \(q(t,w)dt,dw\) under \(Q\). This uses an existing process and its random measure; it assumes no smooth dependence on the state or flow.

## 2. The path decomposition, and the drift point that must not be misstated

Under \(P\), the assumptions in E imply the pathwise decomposition
\[
V_t=V_0+M_t^{(a)}+
          \int_{(0,t]\times\{|w|>a\}}wN(dr,dw),
\quad
M_t^{(a)}=\int_{(0,t]\times\{|w|\le a\}}w(N-\nu)(dr,dw).
\tag{SA2.1}
\]
To obtain this formula from the usual truncation at one, subtract the annular integral \(\int_{a<|w|\le1}w\nu_r(dw)\,dr\). It is zero state by state by increment evenness; it is an ordinary absolutely convergent integral since \(a>0\). No first moment of the full large-jump tail is used. The uncompensated large-jump sum contains only finitely many finite jumps on the time interval.

The small-jump martingale and the likelihood have no common jumps: their jump marks lie in disjoint size ranges. They also have zero continuous quadratic covariation. Their quadratic covariation is therefore zero, and the product rule, followed by the change of measure, keeps the small compensated jump tests as local martingales under \(Q\). Equivalently, their compensator remains \(\nu_t(dw)dt\) on \(|w|\le a\). Localization where the likelihood is positive handles its possible zeros; those zeros carry no \(Q\)-mass at the terminal time. The uniform second-moment bound below then gives a true square-integrable \(Q\)-martingale.

Consequently (SA2.1) remains a pathwise identity under \(Q\), with \(M^{(a)}\) still compensated and with the prescribed large jumps supplying the controlled piecewise constant velocity.

**The full velocity drift under standard truncation generally changes under the tilt.** Its change is
\[
b_t^Q-b_t^P
 =\int_{a<|w|\le1}w\,[q(t,w)dw-\nu_t(dw)]
 =\int_{a<|w|\le1}wq(t,w)dw.
\tag{SA2.2}
\]
This is not an extra uncontrolled term in (SA2.1): it cancels the new compensation of the annular large jumps when those jumps are written as an actual sum. CB2 says that the *small* compensator and compensated drift remain unchanged, and uses the uncompensated large-jump path. That is correct. Reading it as saying that the full tilted process still has zero standard-truncation velocity drift would be incorrect, but is not needed or asserted by the proof.

## 3. Deterministic tilted intensity gives exactly the required count probability

The selected time windows can be disjoint. Write \(J_i\) for the number of marks in the \(i\)-th window and mark ball. Under \(Q\), its deterministic compensator has total mass one. There are no other large jumps under \(Q\), since their compensator is zero.

For \(0<s_i\le1\), apply the jump product rule to the bounded exponential generating-function martingale. Because the compensators are deterministic, it yields
\[
\mathbb E_Q\prod_{i=1}^n s_i^{J_i}
 =\exp\left(\sum_{i=1}^n(s_i-1)\right).
\]
The compensated generating function is bounded by \(e^n\), so no strict-local-martingale issue enters. These are exactly the joint generating functions of independent Poisson variables of mean one. Thus
\[
Q(A)=Q(J_1=\cdots=J_n=1)=e^{-n}=:p_0.
\]
This does not assert or require independence of these counts from the small-jump martingale. It also does not require the original point process to have deterministic intensity.

## 4. Small noise can be controlled after the tilt, uniformly in the kernel

The unchanged small compensator and the original upper bound give
\[
\begin{aligned}
\mathbb E_Q|M_T^{(a)}|^2
 &=\mathbb E_Q\int_0^T\int_{|w|\le a}|w|^2\nu_r(dw)dr\\
 &\le C_{d,\sigma}\Lambda T a^{2-\sigma}.
\end{aligned}
\]
Doob's inequality gives the stated supremum bound, with a factor at most four absorbed into the constant. The small-jump contribution to position is \(\int_0^tM_r^{(a)}dr\), or its negative for the backward convention, and has supremum norm at most \(T\sup|M^{(a)}|\).

The time and mark windows are fixed first so that every realized large-jump skeleton on \(A\) stays inside the ambient box and ends in the target, with a uniform margin. One should compare the process with this realized skeleton, not require it to match the nominal velocity at the exact nominal jump times. Then (SA2.1) makes its velocity and position errors precisely the errors just bounded. The prescribed mark balls stay away from zero while \(a\) is decreased. Since \(2-\sigma>0\), choose \(a\) so that the bad small-noise probability is at most \(p_0/2\). The union bound gives
\[
Q(A\cap\{\text{small error}\})\ge p_0/2.
\]
This is the decisive reason the proof does not compare a polynomial small-noise error with an original no-large-jump probability tending exponentially to zero.

## 5. Transfer back to the original law and uniformity

On \(A\), there are exactly \(n\) original large-jump marks in the likelihood product. Hence
\[
Z_T\le e^{R_aT}\max(1,C_q)^n=:L.
\]
For the successful event \(E_*=A\cap\{\text{small error}\}\),
\[
p_0/2\le Q(E_*)=\mathbb E_P[Z_T\mathbf1_{E_*}]
 \le L,P(E_*).
\]
Since \(E_*\) is contained in the desired open-box event, this proves exactly CB2.2. All successful paths stay in the original ambient region. Global extensions are used only to define the process and the tilt on unsuccessful paths, where the same structural bounds remain available.

For the stipulated compact family, the controlled path margins and a finite cover give uniform mark and time windows. A bounded time interval and a positive separation of jump times bound the number of jumps. The three-jump cruise construction can keep the jumps uniformly away from zero by choosing among three or more separated positive wiggle amplitudes: the initial and final transitions can each be close to zero for at most one choice, and the middle transition has size twice the chosen amplitude. The two opposite cruises have equal durations, so the endpoint-position equation determining their common mean velocity does not depend on the wiggle amplitude. Thus the choice of small cutoff and the resulting positive probability can be uniform over that controlled family.

## Final scoped finding

No material gap was found in the finite-intensity change of measure or in the support lower bound. The argument works for every \(0<\sigma<2\) under E's actual characteristics, without a full stable first moment and without independence between selected large jumps and small noise. It is an open-set support argument only. It supplies no measurable-set hitting estimate by itself and does not establish either outstanding premise E or PO.
