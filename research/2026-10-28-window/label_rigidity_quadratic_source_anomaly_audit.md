# Independent reconstruction of the whole-occupation quadratic anomaly

Date: 2026-10-28. Auditor: `/root/mixed_current`.
Source: `label_rigidity_quadratic_source_anomaly.md`, blob
`0457857c602737b0d97683748c45b621afe84807`.
Verdict: **NO_GAP_FOUND within the stated whole-monokinetic scope.**
The auditor had previously checked the conservative factor 2 with the
author; the full approximation and potential arguments were reconstructed
from the frozen text for this audit.

1. **Conservative centered identity.** Write P=p u^2+pi and
   Q=p u^3+3u pi+J_3. The first two moment equations give
   p D_t u=-pi_x and D_t p=-p u_x. Subtracting the equation for p u^2 from
   the P equation gives D_t pi+3pi u_x+(J_3)_x=a. Since
   D_t pi=partial_t pi+partial_x(u pi)-u_x pi, the coefficient in the
   conservative identity is exactly 2.

2. **No unproved regularity of the Borel graph.** At a good time approximate
   V=b(t,X) in L3 by a bounded continuous function g(X). The competitor
   g(X+epsilon G) approximates V in L3; conditional expectation changes
   this error by at most a factor 2. Finite third moments dominate the
   time-integrated error. Thus pi and J_3 vanish in L1. Moreover
   int |u|pi is bounded by ||u||_3 ||V-u||_3^2 and also vanishes. This
   directly justifies discarding every flux term stated in QSA2.

3. **The global Airy representative.** For a smooth convex approximation
   F_delta of |.|/2, let phi_delta(t,x)=E F_delta(x-X_t). Then
   phi_delta,xx=E F_delta''(x-X_t),
   phi_delta,tx=-E[V_t F_delta''(x-X_t)], and
   phi_delta,tt=E[V_t^2 F_delta''(x-X_t)].
   The last identity follows by applying the actual generator to
   V F_delta'(x-X): its velocity generator is zero because L V=0,
   while transport differentiates F_delta'. Moment bounds justify the
   martingale expectation and the limit delta down to zero. Therefore
   Hess phi=[[P,-j],[-j,rho]], a positive matrix-valued measure, and
   phi=(1/2)E|x-X_t| is convex locally in the time-space domain.

4. **Determinant and multiplier.** After full time-space smoothing the
   first two equations still hold. The same conditional-expectation
   approximation applies to the Borel graph on the pair (t,X_t), on
   compact time intervals. Algebra gives det Hess phi_e=p_e pi_e and
   2pi_e u_e,x=(2u_e,x/p_e)det Hess phi_e. The factor is a spatial
   derivative divided by observed mass; no uniform bound or convergence
   for it is established or used. Thus weak determinant convergence
   alone cannot imply source domination.

5. **Primary source check.** Independently opened the author-hosted
   Trudinger--Wang manuscript
   https://maths-people.anu.edu.au/~wang/publications/MA.pdf .
   Lemma 2.2 on manuscript page 11 states the local-uniform continuity
   of convex-function Monge--Ampere measures in the weak topology.
   Its hypotheses apply to the local convex smooth approximations used
   here. The citation supports determinant-measure convergence only;
   it supplies no bound on the multiplier in the preceding item.

6. **Scope.** The passage to a=lim 2pi_e u_e,x uses monokineticity of the
   WHOLE occupation. Multiplication by a singular-support indicator is
   not justified. The actual source comparability a_*rho<=a<=a^*rho is
   retained. The separate deterministic Cantor split in DCS shows why
   unqualified source domination would be false without further source
   hypotheses, but it does not refute a theorem using this comparability.

No change to the source was requested. This audit validates an exact
unclosed anomaly identity, not a proof that the positive actual source
vanishes or that the unrestricted kinetic target has been resolved.
