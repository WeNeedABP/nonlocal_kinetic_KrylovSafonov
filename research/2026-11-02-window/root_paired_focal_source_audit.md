# Root audit of paired cohorts, the focal clock, and the affine-tag balance

Date: 2026-11-02. Auditor: /root.
Verdict: NO_GAP_FOUND in the explicit auxiliary scopes. No overlap,
absolute-continuity propagation or signed entropy closure is claimed.

Frozen sources:
- PEC, direct_paired_even_source_currents.md:
  f8dd41d1682ea3719c062cbb7f69eeb4091239cd.
- FSI, direct_focal_source_clock_interface.md:
  ccad54eb529e6ea33e84f3f44f9fce2c343b0871.
- ATC, direct_affine_tag_covariance_balance.md:
  8dcd2ae831b128470e1f46d800e37e4482601e64.
- PSC ddaf3f6b138e1f3a59ef70a3fd73aac5aa059cdc and the
  earlier root_partial_current_and_tag_payment_audit.md.

## PFA1. Even birth pairing is exact and does not pair the future noise

The retained incoming eta core and all prehistory cutoffs are the same
for both source signs. The even annular compensator therefore gives
exactly the same birth measure after retaining the prehistory and
absolute mark. Disintegration couples the two TRUE conditional future
laws over this common birth, preserving each marginal. No equality of
these future laws and no independent common residual are asserted.

Subtracting the stopped lower current from the upper current cancels
its birth boundary. The surviving boundary is the difference of the
two actual exit laws. The spatial chart flux is positive and dominates
the sum of both time occupations and both count fluxes, with the stated
band margin. The physical spatial flux is positive as well. Reversing
the lower arm only represents this current; it licenses no backward
martingale computation.

The source-band selection is an explicit condition on the available
annulus and cutoff. In particular the later focal monotonicity needs
B-delta>L, not merely B>max(M,C). FSI now states that extra selection.
Birth cancellation and positivity do not remove the singular current
or justify a normal restriction to the critical set.

## PFA2. Short-time fan bounds have a precise limitation

I reconstructed the martingale estimates in PEC6: the post-source
velocity has its exact conditional initial mean, quadratic increment
bound O(h), and integrated position error O(h^3). Fixed band and
buffer margins give O(h) short-time exit probability, and Cauchy--
Schwarz gives the O(h^2) killed centered-position bias.

On the good position-error event, an interval target restricts the
true annular mark to an interval of length |I|/h+2e. The ACTUAL mark
density pays that term; the bad event costs C h/e^2. Optimizing e
at h^(1/3) gives C|I|/h+C h^(1/3). This is interval concentration with
an additive error, not a total-variation overlap theorem. Unbiased
small-variance perturbations can still produce singular output laws.
No exact receiving density follows from these moment estimates alone.

## PFA3. The focal change and full phase birth density

PSC gives |Q_t|<=L and 0<=Q_y<=1. For c>L, Q(t,y)-ct is strictly
decreasing in t with a uniform slope gap. Comparing first t at fixed
y, then y at fixed t, proves the stated inverse Lipschitz bound.
Its Jacobian is c-Q_t, bounded above and below. This is a genuinely
bi-Lipschitz change in (t,y), although the physical projection (t,Q)
can still collapse ambient volume.

Retain the mark BEFORE averaging the incoming histories. Translating
w to W=V_pre+w-c has Jacobian one and preserves its density bound.
On eta(V_pre)>=eta_* the incoming measure is bounded by eta_*^{-1}
mu_eta. PSC pushes this to (1-q)dy. The focal bi-Lipschitz Jacobian
then gives a bounded full phase birth density in (y,z,W). No derivative
of the Borel incoming velocity is taken.

## PFA4. The actual time change is paid, the ambient density identity is qualified

The upper cohort y clock is continuous strictly increasing and obeys
y_t-y_s>=b(t-s). Its inverse is therefore Lipschitz and consists of
actual stopping times. Before its genuine terminal cap it is strictly
increasing, although its derivative a can vanish on a set of positive
external-clock measure. An interval on which it is constant would
contradict strict increase of the original continuous inverse pair.

Change of variables yields dz=W a dy. Optional time change of the
actual stopped velocity martingale gives even row aK and bracket
bounded by B a dy. These identities are valid on singular trajectories
as well and retain the original conditional source continuations.
The derivative a has a predictable representative for the time-changed
filtration; it is not automatically a phase-state function.

Only at paid differentiability points can one apply the ambient
Lipschitz chain rule to obtain a=q/(c+W-Q_t). The denominator is
separated from zero in the stated band. A singular trajectory can
charge the nondifferentiability set, so this formula is not substituted
there. Whole ordinary graph support constrains the a-weighted physical
time occupation, not all unweighted y occupation. The full phase birth
density alone does not prove propagation of absolute continuity under
these degenerate rough dynamics.

## PFA5. The affine tag equations and the factor two

For the actual source labels, b_T=ell-kappa T and
b_(VT)=V(ell-kappa T). These are actual drift statements, including
jump covariance. In observed rank coordinates the same posterior
has b=a u+q j and momentum flux p_T+u j. Substituting these into the
tagged first-moment equation, using q_t=u_m and u_t=-pi_m, gives

 q j_t+2u_m j+pi a_m+(p_T-a pi)_m=-kappa q j.

One u_m j comes from differentiating qj and the other from the flux;
the injection ell cancels exactly. Weighted Cauchy--Schwarz in T dnu
gives q j^2/a<=p_T, hence q j^2/(aD)<=2 sigma_T. The affine source
injection is ell=lambda/h for BOTH ASP and BCR. Their deaths are kappa=1/h and kappa=1/h+lambda respectively. The earlier ATC BCR application had omitted 1/h in ell; that display and the earlier blanket match assertion are corrected here. The displayed covariance equation is unchanged because ell cancels exactly.

This control degenerates at q=0. The equation contains pi a_m, not
the entropy current j a_m, and the stress derivative cannot be discarded
from an L1 bound on the stress. The remaining nonlinear chain rule is
still a distinct obligation. These exact paired/focal/covariance objects
are useful inputs for that next calculation, not a completed argument.

## Application-normalization correction

The original audited ATC blob 8dcd2ae831b128470e1f46d800e37e4482601e64 had an incorrect explicit BCR injection ell=lambda. The corrected ATC blob is 37bb0dc399c61475e7bab29791f9d46d49a8476d, with ell=lambda/h. The general aligned affine equations and the factor-two calculation above are unchanged. This correction was identified by the direct worker at 15:29 UTC and independently recomputed by root from the true reset.
