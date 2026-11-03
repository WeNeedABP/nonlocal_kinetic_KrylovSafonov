# Broad birth and age death cancel in the fixed PGC test gauge

Date: 2026-11-03. Author: /root/communication.
Status: exact original-law source/test identity; independent audit requested.

This is a direct bridge between BCM's mixed population and PGC's
linear additive-backward test. It prices the broad arrival and its
actual age death TOGETHER. It does not identify PGC's defect with
BCM's nonlinear copied-information current or with an MC-chart work.

## BDC1. Retain the actual source population on the full history

Use an actual original law P and a genuine source count N with
constant compensator nu dt. Let its true source marks and actual
POSTfutures be retained. Define
\[
 Z_\eta(t)=e^{-t/\eta}
   +(\nu\eta)^{-1}\sum_{s\le t,\ s\ {\rm source}}e^{-(t-s)/\eta},
 \qquad q_\eta(t)=E[Z_\eta(t)\delta_{\rm actual\ state}],
\]
\[
 \mu(t)=\operatorname{Law}({\rm actual\ state}),\qquad
 \mu_{\rm mix,\eta}=(1-\eta)\mu+\eta q_\eta.
\]
Keep immutable labels and every retained row/history mark in these
populations when necessary. In particular, for a history-dependent
test g,
\[
       \langle q_\eta-\mu,g\rangle
                   =E[(Z_\eta-1)g]
\]
is the literal same-law pairing. No unrecorded averaged row is used.

As in BCM, write A for the normalized true POSTarrival measure and
D_eta=dt q_eta for the actual age death. Their signed phase source is
\[
                         Q_\eta=A-D_\eta.             \tag{BDC1}
\]
Each population has mass one; |Q_eta| has total mass at most 2T.
The initial seed makes q_eta(0)=mu(0).

The fixed-test identity below only needs a finite genuine source clock
and admissibility of the tests. Unlike BCM's local-flux theorem, it
does not require a first source-mark moment: a bounded test at a true
source is integrable even when the source marks have heavy tails.

## BDC2. Exact source identity for an admissible physical test

Let phi(t,.) be a bounded adapted test whose actual kinetic Dynkin
drift G_k phi is bounded, and for which the indicated product formula
is valid. A fixed smooth physical test with bounded transport-generator
combination is an example. A test depending on a reference profile
already selected at the incoming history is allowed conditionally.

The age population eta q_eta has source Q_eta, whereas eta mu has
zero source. Subtract their exact weak equations and test against phi:
\[
 \boxed{\quad
 \int_{[0,T]\times{\rm state}}\phi\,dQ_\eta
 =\eta\langle q_\eta(T)-\mu(T),\phi(T)\rangle
   -\eta\int_0^T\langle q_\eta(t)-\mu(t),G_k\phi(t)\rangle dt.
 \quad}                                                \tag{BDC2}
\]
The initial face vanishes because the seeded initial populations agree.
On a subinterval [a,b], replace the terminal term by BOTH actual faces
eta[<q_eta-mu,phi>]_a^b. There is no general zero lower-time face after
restricting an already running age population.

The source term in BDC2 uses the true POSTvalue of phi at arrival.
The age-death term uses the actual later original state. The product
rule includes their simultaneous physical/source jump exactly as in BCM.

For a rigorous whole-space passage, localize the actual phase and
source count, use the product formula there, and then remove the
localizations. Bounded phi, bounded G_k phi, finite expected source
count and the unit masses of q_eta and mu dominate every displayed
term. This needs no full first velocity moment.

Since ||q_eta(t)-mu(t)||_TV<=2,
\[
 \left|\int\phi\,dQ_\eta\right|
 \le2\eta\|\phi(T)\|_\infty
          +2\eta T\|G_k\phi\|_\infty.                  \tag{BDC3}
\]
Thus the two finite-mass source signs cancel at rate O(eta) in this
FIXED admissible test gauge.

## BDC3. Apply this to the actual PGC backward test

Take one terminal f in C_b^2(R^(2d)), and one even additive reference
a_ref(t,w) chosen at the incoming history, then fixed. Let
\[
 u(t,x,v)=E_{\rm ref}^{t,x,v}f(X_T,V_T).
\]
It solves the reference backward equation. Along the ORIGINAL law,
\[
 G_k u=(\partial_t+v\cdot\nabla_x+L_k)u
                         =(L_k-L_{\rm ref})u=:g.       \tag{BDC4}
\]
The kinetic affine flow gives
\[
 \|D_{vv}^2u\|_\infty
 \le \|D_{vv}^2f\|_\infty
       +2T\|D_{xv}^2f\|_\infty+T^2\|D_{xx}^2f\|_\infty.
\]
Evenness and the small-mark second difference therefore yield
\[
 \|g\|_\infty\le C(\Lambda+\Lambda_{\rm ref})
     [\|f\|_\infty+\|D_{vv}^2f\|_\infty
        +2T\|D_{xv}^2f\|_\infty+T^2\|D_{xx}^2f\|_\infty]
                     =:C_f.                          \tag{BDC5}
\]
The transport and time derivatives are used in their bounded
COMBINATION BDC4. No integrability of v by itself is needed.

The exact source work is consequently
\[
 \boxed{\quad
 s_\eta(u):=\int u\,d(A-D_\eta)
   =\eta\langle q_\eta(T)-\mu(T),f\rangle
       -\eta\int_0^T\langle q_\eta-\mu,g\rangle dt,
 \quad}                                                \tag{BDC6}
\]
\[
                     |s_\eta(u)|
        \le2\eta(\|f\|_\infty+T C_f).                  \tag{BDC7}
\]
These constants are uniform over all original predictable rows with
the stated upper bound and all admitted reference profiles with the
stated reference bound. They depend on the derivatives of f.

A genuine incoming stopping history can be used instead of time zero,
provided the age is restarted with its equilibrium seed there and all
remaining-time bounds are retained. If it is not restarted, the lower
face in BDC2 must be kept.

## BDC4. The mixed PGC defect is close, but the original defect remains

Let the original scalar defect be
\[
 d(f)=E_P\int_0^T g(t)\,dt,
\]
and define its actual mixed-population counterpart by
\[
 d_{\rm mix,\eta}(f)
       =E_P\int_0^T[1-\eta+\eta Z_{\eta}(t-)]g(t)\,dt.
\]
The PREweight is the literal generator weight. Then exactly
\[
 d_{\rm mix,\eta}(f)-d(f)
       =\eta\int_0^T\langle q_\eta-\mu,g\rangle dt,
 \qquad
 |d_{\rm mix,\eta}(f)-d(f)|\le2\eta T C_f.              \tag{BDC8}
\]
The mixed population's own scalar Dynkin formula is
\[
 E_{\mu_{\rm mix,\eta}(T)}f-E_{\rm reference}f
                  =d_{\rm mix,\eta}(f)+s_\eta(u).      \tag{BDC9}
\]
Combining BDC6 and BDC8 recovers the original formula plus the exact
O(eta) terminal population difference. No original row or future was
changed.

For two experiments and PGC's common reference component m, the mixed
contrast therefore reads
\[
 m\le\epsilon_{0,\rm mix}+\epsilon_{1,\rm mix}
       +d_{1,\rm mix}-d_{0,\rm mix}+s_{1,\eta}-s_{0,\eta}.
                                                               \tag{BDC10}
\]
At a fixed admissible f, BDC7--8 reduce this back to PGC8 as eta tends
to zero. They do not bound the surviving original contrast d_1-d_0.

In particular, retaining only the broad birth contribution
\(\int u\,dA\) would introduce an unpriced order-one term:
the true death is precisely its matching term in BDC6. A positive
arrival count alone cannot improve PGC8 through this mixture.

## BDC5. The precise chart and sharp-family limitations

BCM13 transfers a nonlinear copied-information current between two
populations. BDC8 transfers a LINEAR scalar Dynkin defect for a
specified additive backward test. These are different functionals.
No equality follows merely because they use the same populations.

For a family f_eta or a moving physical/chart test, BDC3 gives
vanishing source work only when the actual displayed test bounds,
such as eta||G_k phi_eta||_infinity, are paid. A chart pullback may
not even be an admissible classical physical test without a separate
normal-current calculation. The weak death-to-arrival convergence
alone is also only a fixed-continuous-test assertion.

For the sharp original profiles f=U_alpha(T,.), BDC5 may grow with
alpha. No uniform derivative bound or lawful interchange of the
eta and alpha limits is inferred. To use this identity in the
research target, one must either pay the actual moving-test cost or
derive a separate signed identity that retains the original profile
martingale and all birth/death faces.

## Dependency ledger

* BCM: alternative_finite_clock_broad_cohort_mixture.md,
  207d3b3f9874271190e66aa64703f9c5b06465f9,
  independently audited in communication_audit_finite_clock_broad_mixture.md,
  2b80fcdf2e66f077a22c04601a244a3fe0c28f52.
* PGC: communication_profile_visible_generator_comparison.md,
  da1ca2b7a99d41fb75b4de470c12b09901ae22cc,
  with required scalar-composition scope companion
  communication_profile_generator_composition_scope.md,
  599256c61cfa10be930846125a46f1f77979f5a3.

