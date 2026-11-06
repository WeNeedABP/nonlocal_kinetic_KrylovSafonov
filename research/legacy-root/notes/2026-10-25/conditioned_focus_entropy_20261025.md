# Drift energy pays for repeated covariance-focus visits

Written by `/root/fresh_projected_mechanism`, 2026-10-25.

Status: author-checked auxiliary candidate. This strengthens the fixed-phase
clock by allowing repeated resets produced by a drift, and gives an exact
Doob-label entropy bound for that drift after a likelihood stop. It does
not identify arbitrary small receiving sets with small covariance, and it
does not close the original projected occupation problem.

## CFE1. An integrated covariance-focus inequality with drift

Work in d=1. Under a probability law Q let

\[
 dX_t=V_tdt,\qquad dV_t=b_tdt+dM_t,
\]

where M is a square-integrable martingale, the relevant second moments
are finite, and integral_0^T E_Q b_t^2 dt is finite. Define

\[
 A=\operatorname{Var}_Q X_t,\quad B=\operatorname{Var}_Q V_t,
 \quad C=\operatorname{Cov}_Q(X_t,V_t),
 \quad e=\operatorname{Cov}_Q(X_t,b_t),
 \quad g=(\mathbb E_Q b_t^2)^{1/2}.
\]

The exact first covariance equations are A'=2C and C'=B+e. Cauchy--Schwarz
gives C^2<=AB and |e|<=sqrt(A)g. Let B_max=sup_(0<=t<=T)B(t)<infinity.
Then, for every epsilon>0 and b_0>0,

\[
 \boxed{\quad
 |\{t\in[0,T]:A(t)<\epsilon^2,\ B(t)\ge b_0\}|
 \le {\epsilon\over b_0}
       \left[2\sqrt{B_{\max}}+\int_0^Tg(t)dt\right].\quad}
 \tag{CFE1.1}
\]

There is no bound on the number of focus visits in this statement. Their
total length, including any repeated visits caused by drift, is controlled.

**Proof.** For eta>0 set R_eta=sqrt(A+eta) and w_eta=R_eta'=C/R_eta.
Then |w_eta|<=sqrt(B_max), and

\[
 R_\eta''={B-w_\eta^2\over R_\eta}+{e\over R_\eta}
 \ge {B-w_\eta^2\over R_\eta}-g.
 \tag{CFE1.2}
\]

The quantity B-w_eta^2 is nonnegative. Consider the bounded absolutely
continuous function

\[
 F_\eta(t)=\min\{R_\eta(t),\epsilon\}\,w_\eta(t).
\]

Where R_eta<epsilon, differentiating cancels the w_eta^2 terms and gives
F_eta'>=B-epsilon g. Where R_eta>epsilon, it gives F_eta'>=-epsilon g.
The level set causes no extra measure: min is Lipschitz and the ordinary
AC chain rule applies. Therefore

\[
 F_\eta'\ge b_0\mathbf1_{\{R_\eta<\epsilon,\ B\ge b_0\}}
                  -\epsilon g.
\]

Integrate, use |F_eta|<=epsilon sqrt(B_max), and let eta decrease to zero.
Monotone convergence of the displayed open sublevel sets proves CFE1.1.
Using a slightly larger epsilon also bounds closed sublevel sets.
Finally integral g<=sqrt(T integral E_Q b^2).

The key distinction from an uncontrolled phase reset is that a drift which
repeatedly turns the population back into a narrow spatial covariance must
pay this integrated energy. No sign for the drift itself was assumed.

## CFE2. Exact Doob-label drift and its entropy charge

Let P carry a square-integrable pure-jump martingale velocity with increments
bounded by R, even predictable compensator k_t(w)dw dt, and

\[
 a_t=\int w^2k_t(w)dw\le a_1.
\]

The completed first-large-jump law of CCR is an example; after completion
its compensator vanishes. Additional mark types which do not move V may
be present, including the completion mark. They are included in label
entropy but contribute zero to the velocity drift below.

Let E be a terminal event with p=P(E)>0, and Q=P(.|E). Write
h_t=P(E|F_t), taking h_0=p for simplicity (a fixed initial state or an
initially trivial sigma-field suffices). At a velocity jump mark w let

\[
 q_t(w)={h_t(\hbox{post-mark }w)\over h_{t-}}.
\]

This notation means the predictable Doob jump ratio; in a state-based
caloric label it is the ordinary post-state/pre-state label ratio.
Under Q the jump compensator is q_t(w)k_t(w)dw dt. Relative to the original
zero-drift truncation convention, the Q velocity drift and quadratic rate are

\[
 b_t=\int w(q_t(w)-1)k_t(w)dw,
 \qquad a_t^Q=\int w^2q_t(w)k_t(w)dw.
 \tag{CFE2.1}
\]

With H_t=integral(sqrt(q_t)-1)^2 k_t dw, Cauchy--Schwarz gives

\[
 |b_t|^2\le2(a_t^Q+a_t)H_t.
 \tag{CFE2.2}
\]

Indeed write q-1=(sqrt(q)-1)(sqrt(q)+1). The entropy integrand dominates
the Hellinger integrand:

\[
 (\sqrt q-1)^2\le q\log q-q+1.
\]

The predictable relative-entropy identity for the Doob law therefore yields

\[
 \mathbb E_Q\int_0^T H_tdt\le\log(1/p).
 \tag{CFE2.3}
\]

This identity can be proved first with finite mark intensity and the label
bounded away from zero by the compensated jump formula for log h; localization
and monotone lower-semicontinuity then give the displayed upper bound for
the retained infinite-activity martingale. Any extra label randomness or
mark types contribute nonnegative relative entropy, so discarding them
only decreases the left side. Thus CFE2.3 is an upper bound and does not
require that the displayed velocity jumps carry all terminal information.

## CFE3. A likelihood stop makes the drift bound unweighted

Fix 0<eta<p and let tau_eta be the first time h_t<=eta. Under Q,

\[
 Q(\tau_\eta\le T)\le\eta/p.
 \tag{CFE3.1}
\]

This is the stopped density identity
Q(tau_eta<=T)=p^(-1)E_P[h_(tau_eta)1_(tau_eta<=T)].
It remains valid if the first crossing jumps below eta.

Stop the Q velocity at tau_eta, including its stopping jump, and continue
position by free flight thereafter. Before the stop the pre-jump label is
at least eta, the post-jump label is at most one, and hence q_t(w)<=1/eta.
The stopped process has drift 1_(t<=tau_eta)b_t, martingale part stopped at
tau_eta, and quadratic rate at most a_1/eta. Combining CFE2.2--3 gives

\[
 \boxed{\quad
 \mathbb E_Q\int_0^{T\wedge\tau_\eta}|b_t|^2dt
 \le 2a_1(1+\eta^{-1})\log(1/p).
 \quad}
 \tag{CFE3.2}
\]

The modification changes only the histories in CFE3.1. Its B_max is bounded
by the second moment of the original path supremum under Q, hence by
p^(-1)E_P sup_(t<=T)|V_t|^2 when that quantity is available. The completed
bounded-jump setting has this uniform bound.

Consequently CFE1.1 applies to the likelihood-stopped conditioned population,
with a concrete label-entropy price for all its covariance-focus resets.
The lower velocity-variance condition B>=b_0 remains explicit. A pair slab
estimate may pay times of small B, but such a step must retain the two-copy
likelihood and any completed-history losses; it is not silently added here.

## CFE4. Exact remaining interface

A future event may concentrate its conditioned population inside many
widely separated spatial pieces and still have large Var_Q X_t. Moreover,
conditioning separately on a new spatial piece at every observation time
creates different Doob populations and different entropy budgets. CFE1--3
do not authorize summing those budgets without a label-tree argument.

Thus the result controls repeated narrow-covariance focus for one fixed
future label, up to an explicitly small likelihood-stop modification. It
does not yet control concentration on arbitrary small spacetime sets.
The missing task is an actual, entropy-controlled selection of spatial
clusters over time, or a substitute which avoids that selection entirely.
