# The signed positive Brier rectangle on the actual completed clock

Date: 2026-11-19. Author: regularisation_challenge.

Status: exact conditional integration lemma for the established coherent
bridge construction. The local positive action is independently audited.
A quantitative coarse/source comparison remains open. This note does not
claim that summable history errors alone solve the target.

## R1. Same law, target, and observation

Use the original Gaussian-tilt clock realization and its completed graph.
Operational time is u, physical time is t=t(u), and
\[
 a(u)+b_0(u)=1,\qquad a(u)b_0(u)=0,\qquad dt=b_0(u)\,du.
\]
The symbol b_0 here denotes the physical-time speed, not the observation
amplitude b>0 below. Let U(t) be the operational endpoint at physical t.
No new law or future-conditioned source is introduced.

Fix 0<epsilon<R and a physical horizon T, with all target fields defined
through T+R. At (u,r), the terminal target is
\[
 \tau=t(u)+r,\qquad {\cal D}=\partial_u-b_0(u)\partial_r.
\]
Thus D tau=0. Use the coherent square-root martingales
\[
 h_i^\tau(u)=E[\sqrt{g_i(\tau,Z_\tau)}
                    \mid\mathcal F^{op}_u,\hbox{complete clock}],
 \qquad i=0,1.
\]
Observe their squared populations through the same full-phase forecast
Gaussian as in the positive matrix note:
forecast M_r Z_u=(X_u+rV_u,V_u), and heat covariance
\[
 b\{q(1-s)D_rD_r^T+\Gamma_{t,r}\}
\]
on a current q-mark at fraction s. The complete clock is revealed and conditioned on throughout. The independent
Gaussian sample remains unrevealed except through the noisy output; revealing
that sample itself would change the observer and is not allowed.

Let E(u,r) be the resulting homogeneous two-feature Brier risk, and let
F(u,r) be its posterior Fisher in direction D_r=(rI,I)^T.
The total feature mass is at most a fixed M_0 (one may use M_0=2 for
two features bounded by one). Therefore
\[
 0\le E(u,r)\le M_0/4.                                        \tag{R1}
\]
All formulas are first used at fixed original classical parameters with
positive lag epsilon and the usual finite regularizations.

## R2. Local inequality and its exact carrier

The current local result is
notes/challenge_positive_matrix_brier_risk_log_coercivity.md,
blob **9f6b30714c5459e2fba91c0d312930702b77895d**.
Its mathematical formulas were independently audited by root at
**f567f3972a8b28f07617e2b52a4e7257bd70456c**.
Choose the observation amplitude as a fixed sufficiently small structural
number, for example b<=lambda/16.

On each actual q-mark the local lower action is
\[
 \partial_s E\ge c\lambda qF
       -Cq\kappa_s E\log(eM_0/E)-C{\cal B}(s,r),              \tag{R2}
\]
where B is the sum of the actual nonnegative square-root birth densities.
The Gaussian leverage is the literal one:
\[
 \ell=D_r^T(b\Gamma_{t,r})^{-1}D_r,\qquad
 q\kappa_s=\frac{q\ell}{2[1+bq(1-s)\ell]},
\]
\[
 \int_0^1q\kappa_s\,ds=\frac1{2b}\log(1+bq\ell).              \tag{R3}
\]
In the scalar clock case the matrices defining ell are scalar multiples
of the identity. The factor 1/(2b) is retained.

On physical-only parts of the graph, the forecast, its future covariance,
and the target tau are fixed along D. The actual velocity is constant and
dX=Vdt. Thus there is no additional unrecorded physical drift term.
An additional revelation can be treated as a nonnegative squared-martingale
birth only when the newly revealed information remains latent to the declared
observer, the observed centre and channel are unchanged, and its conditional
variance increment enters each observed population density. Under precisely
those conditions conditional Jensen increases each density, and the Brier
contribution is nonnegative because both first variations are nonnegative.
If the newly revealed information is instead added to the observer's sigma-field,
its Bayes risk can decrease; no favorable-birth assertion is made in that case.

The hypothesis needed to apply this integration lemma is the exact
coherent bridge equation with those declared births and current terms.
One may not insert a different target, a capped target lag, or a
different observation at one boundary.

## R3. Boundary calculation

Integrate over
\[
 U(0)\le u\le U(T),\qquad \epsilon\le r\le R.
\]
For an absolutely continuous regularization,
\[
 \begin{aligned}
 \int_\epsilon^R\!\!\int_{U(0)}^{U(T)}{\cal D}E\,du\,dr
 &=\int_\epsilon^R[E(U(T),r)-E(U(0),r)]\,dr\\
 &\quad-\int_0^T[E(t,R)-E(t,\epsilon)]\,dt.                  \tag{R4}
 \end{aligned}
\]
Here E(t,r) means the physical trace at the corresponding operational
endpoint. The identity uses exactly b_0du=dt. The operational noise
measure is not replaced by dt.

Define
\[
 {\cal F}_{\epsilon,R}
 =E\sum_{t_j\le T}\int_\epsilon^R\!\!\int_0^1q_jF(j,s,r)\,ds\,dr,
\]
\[
 {\cal H}_{\epsilon,R}
 =E\sum_{t_j\le T}\int_\epsilon^R\!\!\int_0^1
     q_j\kappa_{j,s,r}\,
        E(j,s,r)\log(eM_0/E(j,s,r))\,ds\,dr,
\]
\[
 {\cal Q}_{\epsilon,R}
 =E\sum_{t_j\le T}\int_\epsilon^R\!\!\int_0^1
          {\cal B}(j,s,r)\,ds\,dr.                            \tag{R5}
\]
The letter E inside the latter two integrands is the Brier risk; the
outer E is expectation over the actual complete clock and law.

Combining R2--R4 and then averaging the clock gives the exact signed
rectangle inequality
\[
 \boxed{\begin{aligned}
 &\int_0^T E\,E(t,R)\,dt
   +\int_\epsilon^R E\,E(0,r)\,dr
   +c\lambda{\cal F}_{\epsilon,R}\\
 &\quad\le
   \int_0^T E\,E(t,\epsilon)\,dt
   +\int_\epsilon^R E\,E(T,r)\,dr
   +C{\cal H}_{\epsilon,R}
   +C{\cal Q}_{\epsilon,R}.
 \end{aligned}}                                               \tag{R6}
\]
The initial age face is favorable and is retained. The terminal age face
is adverse. The positive original diffusion Fisher is also favorable.
No amplitude integration is needed for this sign.

For weak coherent populations, use finite operational/mark
regularizations in R4 and the exact positive birth terms. At fixed
epsilon the Gaussian observation makes the spatial pairings legitimate.
Then pass by the same bounded-risk and nonnegative-dissipation limits as
in the local result. If a proposed realization does not supply this
chain rule, R6 remains conditional on it; the formula is not a substitute
for constructing that realization. The established actual Stein and
coherent-martingale construction is the intended input.

## R4. The once-paid bracket and the real remaining gate

The characteristic-target bracket theorem
notes/duality_characteristic_square_root_features_and_once_paid_current.md,
blob **56f9d01231e3a51fda00c6efa620b396ecaf9e06**, with independent audit
**6e739f782d1de93f9a72a658926fb3c978a9e197**, gives in its declared native
source scope
\[
 {\cal Q}_{\epsilon,R}
 \le C R\{K_A(T+R)+c_0(T+R)\}.                                \tag{R7}
\]
Here K_A is the original total increasing source mass of the two native
features, and c_0 is their actual lower-drift parameter. The proof changes
variables r to tau=t(u)+r and counts the bracket window of each coherent
terminal martingale once. Its source inequalities are averaged back over
the clock before being applied. R7 is not a pointwise assertion
conditional on the full future clock.

The crude terminal age bound from R1 is
\[
 \int_\epsilon^R E\,E(T,r)\,dr\le M_0(R-\epsilon)/4.           \tag{R8}
\]
Thus, if the declared fine trace vanishes in the native limit, R6 gives
the necessary comparison
\[
 \int_0^T E\,E(t,R)\,dt
 \le M_0R/4+C{\cal H}_{0,R}
           +CR\{K_A(T+R)+c_0(T+R)\},                         \tag{R9}
\]
after harmless favorable terms are dropped. This inequality alone is not
a contradiction.

A common output component gamma on the same coarse channel yields the
receiver-height lower bound from
notes/root_coarse_coherent_receiver_height_gate.md,
blob **58a99412c04d04225f8c64b44404dbeb9cf37496**:
\[
 \hbox{coarse face}\ge(b_\gamma/2)
                         e^{-\vartheta H_\gamma}.           \tag{R10}
\]
The exact unresolved task is to make this lower bound strictly exceed all
the adverse terms in R6, with their true parameter dependence.
Summability of H near zero does not make its value at a fixed coarse R
arbitrarily small relative to this rare coarse mass.

In particular T+R in the source and target terms cannot be replaced by T
or capped without computing the resulting target derivative. Likewise
the small observation amplitude is fixed before its inverse factors are
called structural. The positive-principal sign is a concrete improvement;
the coarse/source comparison remains a separate mathematical obligation.
