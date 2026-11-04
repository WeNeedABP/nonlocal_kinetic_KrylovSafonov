# Tagwise finite-core overlap needs no common-feedback likelihood change

Date: 2026-11-04. Author: `/root/defect`.
Status: complete auxiliary theorem and stopped classical interface;
independent audit requested. Abbreviation: TCO.

The final quiet-interval component in OJC/OAI uses a shared deterministic
additive baseline and a uniform finite potential proposal rate. It does
NOT require the two tagwise feedback rows to be equal. This removes
CFB's likelihood action from SOC's compact-anchor polynomial endpoint
gate. A separate actual stopping experiment with two selected baseline
jumps gives a stronger full-phase component in every dimension. Its
joint stopping-time/state law is used directly on FCS's literal law;
it is not transferred through a deterministic-marginal mimic.

## TCO1. The precise tagwise finite-proposal class

Suppose each tag i has a literal actual kinetic law with row

\[
       a_0(t,w)+b_i(t,Z_{t-},w),\qquad
       0\le b_i\le B1_S,\quad \nu(S)<\infty,          \tag{TCO1}
\]

where a_0 is the SAME deterministic even additive baseline in
`[l,u]`, `l>0`, and all complete rows have one fixed upper stable
bound. Each law is constructed by its additive baseline plus an
independent potential Poisson proposal clock of rate `M=B nu(S)`.
The two functions b_i may differ. A predictable-history version is
also covered when this literal independent driving construction has
actually been supplied. Compact initial phases, balanced immutable
tags, and fixed positive terminal time intervals are retained.

Every step of OJC's LAST quiet interval applies separately to these
two laws. Their current phase laws each put mass at least 3/4 in one
compact K by the uniform stable moments. Conditional on no potential
proposal in the last interval of length `s=c/(1+M)`, each future is
the SAME deterministic additive law. The common submeasure is uniform
over every phase in K. Therefore

\[
 E|F(X_T)-I|\ge c(1+M)^{-1-\sigma},                   \tag{TCO2}
\]

for every common Borel spatial F in [0,1]. In d=1 the same bound
holds for every common full-phase F(X_T,V_T). OAI likewise gives

\[
 E|F(X_T+hV_T)-I|
       \ge c(1+M)^{-1}[h+(1+M)^{-1}]^\sigma,
                       \qquad0\le h\le H.            \tag{TCO3}
\]

There is no common-row likelihood change in either statement. The
readout and baseline are common; the tagwise feedbacks need not be.

For an already existing SOC completed law, CFB's TWO separate
tagwise finite-proposal Markov mimics have exactly its respective
tagged one-time marginals. Applying TCO2--3 to those literal laws
therefore proves the same deterministic endpoint inequalities on the
completed law. This argument preserves only the stated deterministic
endpoint observables. It makes no claim about its arbitrary stopping
time/state law or its original path law.

## TCO2. The SOC compact-anchor gate drops the likelihood action

SOC's small-only completion has rate `M_r<=C r^(-sigma)`. Its
conditional centered added small noise gives, for a common smooth
spatial readout F with global Hessian bound H_F,

\[
 |E_Q|F(X_T)-I|-E_P|F(X_T)-I||
                              \le C H_F r^{2-\sigma}. \tag{TCO4}
\]

Here the two expectations are on the actual completed and original
laws, with their unchanged initial tags. Binary loss is linear in F;
the inequality is a second-order weak test estimate, not a quadratic
bound on the pointwise absolute path difference.

Combining TCO4 directly with TCO2 gives

\[
 \boxed{\quad
 e_{\rm old}+C H_F r^{2-\sigma}
                           \ge c r^{\sigma(1+\sigma)}.
 \quad}                                                 \tag{TCO5}
\]

For the outgoing readout F(X_T+hV_T), SOC's same centered coupling
has error at most `C_H H_F r^(2-sigma)` on a fixed time interval,
and TCO3 gives

\[
 \boxed{\quad
 e_{\rm old}+C_H H_F r^{2-\sigma}
                    \ge c r^\sigma(h+r^\sigma)^\sigma.
 \quad}                                                 \tag{TCO6}
\]

CFB's ambiguity-weighted action is absent from these COMPACT-ANCHOR
polynomial component gates. Its separate close-anchor semigroup
modulus still requires one common feedback row; the present argument
does not remove that premise or its associated likelihood comparison.
The weaker spatial logarithmic trace estimates remain compatible with
TCO5--6. Root's separate observed-risk corollary optimizes these exact
inequalities for Gaussian posterior readouts.

## TCO3. A bounded stopping experiment gains one macroscopic time factor

Now work DIRECTLY on a literal tagged law of the form TCO1, such as
FCS's Q^r. Fix a macroscopic interval `[T_a,T_b]` of positive length
inside the available horizon. Choose

\[
                   h=\frac{c_0}{1+M},                \tag{TCO7}
\]

where c_0 is small enough to fit all fixed time margins below.
Starting at T_a, split from the baseline the independent constant
channel

\[
 j_h(w)\nu(dw)=(l/2)1_{E_h}(w)\nu(dw),
 \qquad E_h=\{A_-/h\le|w|\le A_+/h\}.              \tag{TCO8}
\]

Its rate q_h is comparable with h^sigma. A_- and A_+ will be fixed
large constants. Let theta be its first event after T_a and eta its
second event. Define the bounded stopping time

\[
            \tau=\min\{\eta,\theta+h,T_b\},           \tag{TCO9}
\]

with theta=eta=infinity if the corresponding event has not occurred
before the cap. This is a stopping time in the actual augmented
driving filtration. No success condition is used to define a
renormalized or future-conditioned law.

The success submeasure uses `eta-theta in [h/2,h]`, no finite
potential proposal between theta and eta, and a small independent
additive remainder during that gap. Failure branches remain in the
actual stopped law and will simply be ignored in its lower bound.

## TCO4. Prefix mass and the exact two-mark joint density

Choose a fixed compact phase K such that at every deterministic
time in the macroscopic interval, each tag has current-phase
probability at least 3/4 in K. This follows from the same upper
stable moments. The probability of ANY selected-channel jump since
T_a is at most `q_h(T_b-T_a)`. Thus, for small fixed c_0,

\[
 P(Z_{t-}\in K,\ \hbox{no selected jump before }t\mid I=i)
                                      \ge1/2          \tag{TCO10}
\]

uniformly in the relevant deterministic t and each tag. This estimate
uses a union bound, not independence of the current phase and absence
of past selected jumps. Predictable compensation applies the first
selected jump to this genuine prefix subprobability.

Condition on that prefix and its first mark w_1 at time theta. Write
`u=eta-theta in [h/2,h]`. No potential proposal in this gap has
conditional probability `exp(-Mu)>=exp(-c_0)`. Between the two
selected jumps the remaining baseline is deterministic and additive.
Its independent remainder `(R_x,R_v)` satisfies, with probability at
least 1/2,

\[
          \sup_{\theta\le t<\eta}|R_v(t)|\le\varepsilon/h,
                   \qquad |R_x|\le\varepsilon,         \tag{TCO11}
\]

by the upper stable maximal bound `C epsilon^(-sigma)h^(1+sigma)`.
This estimate is uniform in the prefix and both selected marks.
The second selected jump itself is not part of the remainder.

For prefix `(x_0,v_0)`, the terminal phase at the second jump is

\[
 X_\eta=x_0+u v_0+u w_1+R_x,
 \qquad V_\eta=v_0+w_1+w_2+R_v.                       \tag{TCO12}
\]

Take a fixed small ball D_x around `A e_1` and a fixed small ball
D_v around `-4A e_1`, with A large compared with K. The common phase
target is

\[
                         D_x\times h^{-1}D_v.          \tag{TCO13}
\]

For every target point, every prefix in K, every u in [h/2,h] and
every retained remainder, the inverse marks are

\[
 w_1=(X-x_0-u v_0-R_x)/u,
 \qquad w_2=V-v_0-R_v-w_1.                            \tag{TCO14}
\]

The first is positive in the e_1 direction with size comparable with
A/h; the second has negative e_1 direction and comparable size.
A single sufficiently wide fixed EVEN annulus E_h contains both
inverse marks with uniform margins. Each mark density is at least
`c h^(d+sigma)`. The absolute determinant of the map
`(w_1,w_2)->(X,V)` is u^d.

Choose a fixed interior terminal-time interval J inside (T_a,T_b),
independent of h, and reduce c_0 so that for every eta in J the
entire first-time interval
`theta in [eta-h,eta-h/2]` lies after T_a. The no-intermediate-selected-
jump factor is `exp(-q_h u)`, uniformly positive. Combining the two
actual Poisson mark densities, the inverse Jacobian, the good
remainder, quiet potential-clock factor and prefix mass gives joint
stopping-time/phase density at least

\[
 c h^{2d+2\sigma}h^{-d}h
       =c h^{d+1+2\sigma}
       \quad\hbox{on }J\times D_x\times h^{-1}D_v.     \tag{TCO15}
\]

The final factor h is the integration over the allowed FIRST jump
times for each fixed SECOND time eta. It must not be discarded or
replaced by a fixed-time endpoint assumption. The target velocity
volume is of order h^(-d), while J and D_x have fixed volume.
Hence the two tagged JOINT laws of `(tau,Z_tau)` have a common
component of mass at least

\[
                         c h^{1+2\sigma}.              \tag{TCO16}
\]

The component is joint in time and phase, so it applies to every
common time-dependent readout G(t,x,v) in [0,1]:

\[
 \boxed{\quad E|G(\tau,Z_\tau)-I|
                         \ge c(1+M)^{-1-2\sigma}.\quad} \tag{TCO17}
\]

All jumps and failure paths belong to the original literal tagged
law. No deterministic-marginal mimic transfers this stopping law.

## TCO5. Direct consequence for FCS, without JMT

On FCS's literal Q^r, its actual decomposition is
`Y=Y_0+N+B-C`, with `E B_T=H_r` and nonnegative C. The inherited
range envelope gives directly at EVERY bounded stopping time rho

\[
 E_{Q^r}|\operatorname{clip}U(\rho,Z_\rho)-I|
                         \le C b_\alpha+H_r.           \tag{TCO18}
\]

Indeed `clip(Y)<=Y+dist(U,[0,1])`, optional sampling gives
`E Y_rho<=E Y_0+E B_rho`, and the range envelope controls the final
overshoot. FCS's clock bootstrap justifies the true UI martingale.
Thus its opposite-tag fidelity does not need to be transferred to
a common feedback in order to use TCO17.

For `M_r=C r^(-sigma)`, TCO17 and TCO18 prove in EVERY dimension

\[
 \boxed{\qquad
 b_\alpha+H_r\ge c r^{\sigma+2\sigma^2}.
 \qquad}                                                 \tag{TCO19}
\]

In d=1 the stronger deterministic full-phase bound from TCO2 still
gives `b_alpha+H_r>=c r^(sigma(1+sigma))`. TCO19 recovers the FSR
exponent in higher dimensions directly, without a growing receiver
or a finite core-hole estimate. JMT and FSR remain valid distinct
bridges; they are no longer prerequisites for this particular gate.

## TCO6. The stopped prelimit classical interface has an explicit ledger

The global classical premise can be realized BEFORE the MRP limit,
with all source-cylinder and true-exit costs visible. Fix alpha and
take MRP2's common global smooth bounded realization W on a cylinder
of radius L, with

\[
 \begin{gathered}
 |W-U_\alpha|\le\varepsilon\quad\hbox{on the source cylinder},\\
 \|W\|_\infty\le C(1+L)^\alpha,\qquad
 |TW+L_kW|\le\eta_L\quad\hbox{there},
 \qquad\eta_L\le C L^{\alpha-\sigma},                \tag{TCO20}
 \end{gathered}
\]

up to the separately chosen arbitrarily small realization errors.
MRP2 supplies the common time shift and receiving margins; no exact
sharp modulus of W is asserted. Let zeta_L be the TRUE first exit
of the actual finite-core sign law of W from that cylinder. Its
global sign row is defined by W even after exit, but the PDE source
identity is used only before exit. The stable maximal bound gives

\[
                       P(\zeta_L\le T_b)\le C L^{-\beta}
                                                        \tag{TCO21}
\]

for a fixed `0<beta<min(1,sigma)` and sufficiently small alpha.
The actual post-exit value of W is retained in the stopped formula.
Before exit its overshoot is controlled by the original sharp range
plus epsilon; at exit its global bound costs at most
`C L^alpha P(zeta_L<=T_b)`. Thus its maximal stopped range debit is

\[
                  C\alpha+C\varepsilon+C L^{\alpha-\beta}.
                                                        \tag{TCO22}
\]

Define the OWN stopped positive CORE work, excluding the already
bounded source, by

\[
 H_{r,L,\varepsilon}^{\rm core}
   =E\int_0^{T_b\wedge\zeta_L}
       \left[\frac12\int_{|w|\le r}
              (l-k)e_I\delta_w^2W\,\nu(dw)\right]_+dt.
                                                        \tag{TCO23}
\]

The same localized increasing-clock argument as FCS now gives at
the genuine stopping time `tau wedge zeta_L`

\[
 \begin{split}
 E|\operatorname{clip}W(\tau\wedge\zeta_L,Z_{\tau\wedge\zeta_L})-I|
 \le C\alpha+C\varepsilon+T_b\eta_L
              +C L^{\alpha-\beta}+H_{r,L,\varepsilon}^{\rm core}.
 \end{split}                                           \tag{TCO24}
\]

There is no conditioning on survival. Remove from each tag's common
joint-time component the trajectories that exited before tau. At
most `C L^(-beta)` mass per tag is removed, by TCO21. The remaining
component belongs to the actual stopped law, with the SAME common
time-dependent readout clip W. Therefore

\[
 \boxed{\quad
 \alpha+\varepsilon+T_b\eta_L+L^{\alpha-\beta}
       +H_{r,L,\varepsilon}^{\rm core}
       \ge c r^{\sigma+2\sigma^2}-C L^{-\beta}.
 \quad}                                                 \tag{TCO25}
\]

At each fixed r and alpha<min(beta,sigma), choose L sufficiently
large AFTER r so the explicit tail/source/exit debits are as small
as required compared with the displayed communication component;
then choose the common classical realization error epsilon small.
These choices are permitted by MRP2 and keep all true receiving
tails. The positive core work remains that of this actual prelimit
law and is NOT identified with the full TSC-law curvature budget.

Thus continuous-limit classicality need not be added as an unproved
premise to the prelimit route. Its remaining analytic obligation is
a suitably uniform positive-core estimate for these actual stopped
classical realizations, with the stated order of limits. No such
estimate is proved here.

## Exact scope and provenance

OJC `666f7db8ca258d4d48e317c5272a918585fd1b8a` and OAI
`b36fdf7ac51bc6d10f082b8a3b68926d1d68f938` supply the deterministic
quiet-interval component. CFB supplies only the legitimate tagwise
one-time mimics used in TCO1--2; its pathwise likelihood theorem is
not used. FCS `2a9c626655b5929c81a4107d760de85779d94f20` supplies
the actual sign law and source bootstrap. MRP2--3 in
`../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
frozen `24bf43568433987c8b6f000bae1ca60d227d8b25`, supplies TCO20--22.

The stopping two-jump experiment was proposed by `/root/counterexample`,
with the joint-time density and prefix bookkeeping independently
reconstructed by `/root`, `/root/communication2` and this author before
this complete write-up. The unrestricted mathematical target remains
unresolved. The compact-anchor endpoint gates now avoid an unnecessary
likelihood action, while close-anchor common-semigroup comparisons
retain their original hypotheses.
