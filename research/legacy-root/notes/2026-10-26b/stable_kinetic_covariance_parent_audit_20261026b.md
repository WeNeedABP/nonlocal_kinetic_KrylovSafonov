# Audit of the all-dimensional stable kinetic covariance lemma

Date: 2026-10-26. Reviewer: `/root/alternative_analysis`.
Candidate: `stable_kinetic_covariance_inverse_moments_20261026b.md`.
Frozen Git blob: `7f24f574abc657cc00cd179d038bf82a651df40f`.
Verdict: **NO_GAP_FOUND** for the stated independent Poisson covariance
lemma, all inverse moments, stretched-exponential lower-eigenvalue tail,
and exact kinetic scaling.

Provenance: the candidate author is this reviewer's child agent. Root
supplied the finite-frame idea and this reviewer relayed it; the candidate
author independently derived the net/trace proof. This is separate written
reconstruction and scrutiny, not blind intellectual independence. The
reviewer uses the lemma in the separate all-dimensional HCF extension.

## Reconstruction and checks

1. Finiteness uses int_0^1 q q^(-1-alpha)dq<infinity and finite intensity
   at q>1. It correctly avoids using a finite full expected trace.

2. With r_1=1/4,r_2=3/4 the frame matrix in each scalar phase coordinate
   is [[5/8,-1],[-1,2]]. Its trace is 21/8, determinant 1/4, and smaller
   eigenvalue (21-sqrt(377))/16>0. Thus max_j|xi dot p_j| is at least
   sqrt(mu/(2d)) for each unit xi. Robust positive-measure boxes exist,
   including at d=1, where their direction cap is a sphere atom and time
   intervals remain disjoint.

3. For each realization the same finite family of positive stable masses
   works for every direction: xi^T C xi is at least kappa^2 S_j/4 for one
   selected j and hence at least kappa^2 min_j S_j/4. Taking the infimum
   over xi is legitimate without applying an unconditional estimate to a
   random direction. No rotation-selection independence is used.

4. The intensity has dtheta/2, so the Laplace constant for a time/surface
   box is c_alpha Gamma(1-alpha)|B|/(2alpha), exactly as written. Equal
   box volumes can be chosen. The negative-moment Gamma integral gives
   Gamma(p/alpha)/(alpha Gamma(p)) times a_0^(-p/alpha). Independence of
   masses is true from disjoint boxes, although finiteness of their minimum
   inverse moments only needs the finite sum bound.

5. Chernoff optimization gives exponent alpha/(1-alpha). The finite union
   bound over frame masses yields the same exponent for lambda_min; tail
   integration then gives an exponential moment with a sufficiently small
   coefficient. This entails SPD almost surely rather than assuming it.

6. The optional independent check has the correct fixed-direction Laplace
   coefficient. The matrix [[1/3,-1/2],[-1/2,1]] has lower eigenvalue
   (4-sqrt(13))/6. Since |b-u a|<=sqrt(2), the displayed lower L^sigma
   factor follows with 2^((sigma-2)/2), in the stated direction.

7. The trace tail is obtained from 1-exp(-tr C/R), not Markov with infinite
   mean. On tr C<=R the quadratic form is 2R-Lipschitz on the sphere. The
   deterministic epsilon/(4R)-net has at most (9R/epsilon)^(2d) points,
   and its random minimizing direction is replaced by a deterministic
   point before a union bound. Dropping the trace event after this step
   is valid; no conditional stable Laplace law is presumed.

8. R=epsilon^(-m) with m alpha>p makes the lower-tail integral for the p-th
   inverse moment finite. The stronger choice R=exp(k epsilon^(-beta))
   with small fixed k also leaves enough exponential decay after the net
   cardinality. Both calculations are valid cross-checks of the primary
   finite-frame proof.

9. The u=hr, q=h^(1/alpha)z substitution exactly preserves the PRM intensity.
   Since (-u theta,theta)=D_h(-r theta,theta), the stated matrix scaling is
   correct. The inverse norm bounds follow by congruence and the smallest
   singular value of D_h. Determinant scaling is h^(2d/alpha+2d).

## Scope and useful consequence

The lemma concerns the explicitly specified copied covariance with
deterministic intensity. It supplies no decorrelation of a solution label,
no replacement of evolving priors, and no operational full-rank diffusion
for the original process. Those restrictions in the candidate are correct.

A direct consequence, which does NOT require independence of a bounded
label and the covariance, is the following. If 0<=Z<=1, EZ<=delta, r>0,
and p>1, Holder's inequality and the proved inverse moments give

    E[||C_h^(-1)||^r Z]
      <=C_(r,p) h^(-r/alpha)min(h^2,1)^(-r)
                                             delta^(1-1/p).

Indeed Z^(p/(p-1))<=Z. This statement pays for correlation by a power of
delta; it does not justify replacing Z by its mean inside the expectation
or yield an integral at h=0 without additional structure.

No amendment of the frozen candidate is required by this audit.
