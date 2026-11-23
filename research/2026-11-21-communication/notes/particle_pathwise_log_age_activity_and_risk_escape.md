# LAR36 — Finite bad logarithmic time on each path and necessary risk escape

21 November 2026. Author: `/root/height_particles`.
**Actual-law occupation fact and conditional closing criterion;
independent audit requested.**

Every actual finite-height HSP path spends only finite logarithmic
age in FSP36's bad-activity set. This does not make its normalized
Brier posterior good. It does identify a precise sufficient
uniform-integrability condition and a necessary concentration
mechanism for a surviving native configuration.

## 1. Pathwise finite relative activity

Work on one compact physical strip [s,T_*] of the actual HSP law.
Let H be its finite nonnegative cadlag height, let g(H)>0 be one
fixed continuous weight, and let a_t be the predictable physical
square-root activity from ARC/FSP. Assume the proved actual reserve

    E integral_s^(T_*) a_t dt<infinity.                         (L1)

Then, almost surely,

    J=integral_s^(T_*) a_t/g(H_t) dt<infinity.                  (L2)

Indeed a finite cadlag real path is bounded on a compact interval.
Continuity and strict positivity of g give a strictly positive
PATHWISE minimum on its height range. L1 makes the unweighted
activity integral finite almost surely. No expectation of the
height supremum or of J is claimed.

Fix gamma>0. For any endpoint T in (s,T_*], define the bad event
at t<T by

    B_T(t)={(T-t)a_t/g(H_t)>gamma}.

The elementary pointwise comparison gives

    integral_s^T 1_(B_T(t)) dt/(T-t)
       <=(1/gamma) integral_s^T a_t/g(H_t)dt
       <=J/gamma<infinity.                                  (L3)

This holds pathwise for all endpoints for which the displayed
integrals are taken; it does not introduce a future-dependent
physical control. At a fixed T, put h=T-t and tau=log(1/h).
Each actual path therefore has zero asymptotic logarithmic-time
density of bad ages. There can still be infinitely many bad ages,
and no pointwise bound on a_t/g(H_t) follows.

## 2. The same original path law and the Brier risk density

Combine the two original color path laws into one fixed probability
P, retaining the color label I. Let m be their original total
mass. At t=T-h use the SAME weighted Brier posterior and its
frozen integrated first variation B_i(t,z,h). For D(t,h)>0 put

    R_h(omega)=m g(H_t)B_I(t,A_t,h)/D(t,h),
    E_P R_h=1,
    pi_bad(h)=E_P[R_h 1_(B_T(t))]=D_bad/D.                  (L4)

The expectation identity is exactly Euler homogeneity. It does
not refit the posterior on the bad or good sources. If an actual
application has exits, births, or loss of live mass, use the same
fixed original path base with the corresponding indicator/weight;
its additional balance terms must still be supplied separately.

Suppose, as an EXTRA premise, that the family {R_h:0<h<=h_0}
is uniformly integrable under P. Then

    (1/N) integral_(tau_0)^(tau_0+N) pi_bad(exp(-tau))dtau
                          ->0.                           (L5)

To prove this, first truncate R_h at a fixed K. Its contribution
is at most K times the P-average logarithmic bad-time occupation.
By L3, for almost every path that occupation over an interval of
length N, divided by N, tends to zero and is bounded by 1.
Bounded convergence therefore sends its P-average to zero even
when E J is infinite. The remaining part is bounded uniformly
in h by sup_h E[R_h 1_(R_h>K)], which tends to zero by uniform
integrability. Send N to infinity first, then K to infinity.

Uniform integrability of R_h is not inferred from its unit mean.
Even smooth observation of separated spatial populations can
make ambiguity concentrate near a boundary of vanishing original
source mass. The premise is a genuine additional native condition.

## 3. Consequence of the exact FSP bad-source ledger

Assume a complete same-law decreasing-age balance supplies FSP36
F18 and its original source, with all additional faces paid in
the stated favorable direction. Write

    L=1+log(m/D)>=1,       0<eta<1,
    pi=D_bad/D.

Since M_bad<=m and D_bad=pi D, the bad-source entropy obeys

    pi[1+log(M_bad/D_bad)]
       <=pi L+pi log(1/pi)
       <=pi L+1/e.                                         (L6)

Using dt=h dtau on the true characteristic, FSP therefore gives
the scalar upper inequality

    d_tau log L
       <=C L^(eta-1)+C pi+C/(eL)+C epsilon A h.             (L7)

The same integrated comparison holds with additional favorable
singular measures; their effect is to decrease L. This statement
assumes the complete balance, not just an isolated generator.

Suppose the actual native fine face, with the hard-cap noise
retained, gives for all sufficiently large tau

    L(t,T-t)>=c exp(nu tau),      nu>0.                     (L8)

Then the first, third, and fourth terms on the right of L7 are
integrable over the infinite tau interval. Hence

    log L(t,T-t)<=C+C integral_(tau_0)^tau pi(s)ds.          (L9)

If the extra uniform-integrability premise in Section 2 holds,
L5 and L9 imply log L=o(tau), contradicting L8. This gives a
conditional closure criterion strictly different from FSP's
pointwise uniform bound on a/g.

Without uniform integrability, L8--L9 still force

    liminf_(N->infinity) (1/N)
       integral_(tau_0)^(tau_0+N) pi_bad(exp(-tau))dtau
          >=nu/C>0.                                       (L10)

For every fixed K, the part of this average carried by R_h<=K
tends to zero by L3 and bounded convergence. Thus the positive
mass in L10 must escape to arbitrarily large risk densities
R_h on the original path space. This is a necessary mechanism,
not a contradiction: a moving normalized posterior can in
principle select different rare bad paths at different ages.

## 4. Scope and next action

L3 uses the actual finite cadlag height and the actual physical
activity compensator. It does not impose finite E sup H, selected
receiver traces, or a new law. L5 is a direct Fubini/truncation
consequence on that same original path law. L7--L10 retain the
entire FSP bad-source entropy and assume its complete native
balance before making a closing comparison.

The remaining possible action is now precise: prove a native
condition preventing the persistent non-uniform-integrability
mechanism in L10, or use the actual joint native receiving excess
to pay it. Merely knowing finite total activity or small bad-source
mass does not establish that condition.

## Exact inputs

- HSP35 v2, blob `fe42198eb3ab21c7ab8715666a791b6ec58385e8`,
  supplies finite cadlag height on the declared compact strip.
- ARC36, `particle_actual_receiver_annular_height_consistency.md`,
  blob `68bd1d02038f387a3ab02e8ad6e334d7c266a85e`, with audit
  `a46c42c852ad8f9699a6f0213c8fd78640805c33`.
- FSP36, `direct_original_row_far_score_packet_and_activity_gate.md`,
  blob `d2b9744e915a36cac07abac8cdf38f4420c0a508`, independently
  reviewed in `../audits/particle_audit_original_row_far_score_packet.md`,
  blob `69a943beae31c4c505323f9025597c366a8b0788`.
- The actual square-root reserve and native fine-height weight
  used by FSP are DHC36 at `a2bf61c777c231a1b5c5f92b8d54f568c185e086`,
  with scoped independent audit `df59e3823658458ec4c20679d2920fcecbcc605b`.

