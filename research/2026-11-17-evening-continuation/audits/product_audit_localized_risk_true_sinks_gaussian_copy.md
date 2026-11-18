# Independent audit of LZR28 v2

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: notes/receiving_localized_risk_true_sinks_and_gaussian_copy.md.
Candidate git blob: 7ac8dcf64c8d7f5e12b830b94a311253ca73c6eb.
Verdict: **NO_GAP_FOUND in the stated receiving/copy/auxiliary-overlap scope.**

This audit reconstructs the finite receiving statement, the two exact
finite Gaussian-channel representations, their differential interface
signs, and the native mass premise. It does not promote these identities
to a complete physical-current inequality.

## 1. Finite receiving scope

For S=f0^2+f1^2<=1 and C>0, each signed candidate coefficient
x_i=f_i^2-C(1-S) obeys x_i<=(C+1)S-C. Consequently every actual receiving
submeasure on S<=C/(C+1) contributes nonpositively to BOTH candidates.
Removing it raises both X_i pointwise, and the map
max(0,min(X0,X1)) is coordinatewise nondecreasing. This is a finite
monotonicity argument, so it includes arbitrary receiving atoms and
simultaneous cohorts. The post-arrival phase and feature convention is
essential and is expressly retained by the source.

The true box statement is conditional on zero receiving features.
A direct high-to-high jump is not silently removed. The mass and
reservoir estimates use the separate same-law submartingale premise:
b(1-f0^2-f1^2)<=0 by the full jump square formula. Optional stopping
then gives (C+1) E r0 for the cap-stop probability and E r0 for the
remaining live reservoir. No original-color normalization is used.

## 2. Exact finite Gaussian-channel identity

For arbitrary real x0,x1,

    max(0,min(x0,x1))
      =(x0+x1-|x0-x1|)/2+max(0,-x0,-x1).

The common linear part has the same integral before and after a
Gaussian convolution. The absolute-difference part gives the positive
one-half L1 contraction; the convex maximum gives the negative Jensen
contraction. This proves LZR8 with its exact signs and factor.

Here max(0,-X0,-X1)=[CR-min(Q0,Q1)]_+ lies between zero and CR.
Its frozen monotone-channel drop is therefore bounded by its initial
value. The source correctly distinguishes this from controlling the
weighted variation when the actual population changes with time.

## 3. Differential interfaces

On the positive common region, min(X0,X1) has distributional Hessian

    -delta(X0-X1) grad(X0-X1) tensor grad(X0-X1).

At a zero crossing of the smaller candidate it has the additional
positive Hessian delta(X_i) grad X_i tensor grad X_i, restricted to
X_{1-i}>0. Combining the heat identity
partial_Gamma[A] X=(1/2) A:D^2X with integration by parts yields precisely
the positive active-minimum term and the two negative outer-zero terms
in LZR10.

At intersections, coincident levels, or nonsmooth zero sets, the
finite identity is the primary statement. The source does not require
undefined separate delta(0) terms. Its almost-every-channel-time
regularized/integrated scope is appropriate for finite Gaussian
observations at positive floor. The actual kinetic matrix A is retained.

The suggested candidate-space mollification remains monotone and has
an integrable O(epsilon rho) error. Its output-dependent derivative
terms are explicitly not discarded, so it does not silently change
the copy calculation.

## 4. Three-candidate potential

Let B=min(Q0,Q1) and H=min(Q0,Q1,CR). Directly,

    [B-CR]_+=B-H,    [CR-B]_+=CR-H.

All three channels are nonnegative linear observations of the same
population, with features fixed for the population argument. Thus H
is homogeneous and concave, H<=CR and H<=B. Under a frozen Gaussian
channel both integrated B and integrated H increase by Jensen, giving
LZR12. This is equivalent to the first finite-channel representation,
because the integral of CR is unchanged by that channel.

At regular active outputs H=CR; at regular inactive outputs H=B.
The branch statement is exact, but the note correctly retains finite
corner changes and does not infer any upper physical-current estimate
from smallness or concavity. LPC28's separate instantaneous diagnostic
is consistent with all these identities.

## 5. Audit conclusion

All displayed finite-secant, mass, copy and auxiliary-potential claims
follow under their stated premises. The remaining native weighted
evolution obligation is preserved, including actual live feature
transport and all receiver/optimizer/copy interfaces. No target
resolution is claimed by this audit.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
