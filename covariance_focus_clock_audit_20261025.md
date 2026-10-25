# Whole review of the covariance focus clock

Reviewer: `/root/kinetic_abp`, 2026-10-25.

**Verdict: NO_GAP_FOUND for CFC1--CFC4 in their exact fixed-population,
one-dimensional, finite-second-moment scope.** The result is not an
arbitrary-set occupation estimate and does not account for a repeated
population-selection tree.

Frozen source reviewed completely:
`covariance_focus_clock_20261025.md`,
`f189a3c10a4b11cd4eced932148b15b763d8035f`.
The relevant completion setting was read in
`completed_current_rigidity_interface_20261025.md`,
`4dbd7e759845b0249ad6e667d6fd61aacbfc5373`.

This is a written review by another project agent. The reviewer did not
author CFC, but has discussed other posterior-core and actual-path ideas
with its author. It is not an external expert or formal certificate.

## 1. Scope repairs made before the final verdict

The initial CFC version `425f6ecc126a3e815efa6dee7759301dbd76285a`
did not explicitly state that X and V were scalar or that the selected
initial X had finite second moment. The equations as displayed use both
facts. In particular, CCR itself only assumes a finite *first* initial
position moment, which does not by itself make Var(X) finite.

The author repaired the statement by specifying d=1, finite second
moments of the selected starting (X_s,V_s), and the additional finite
second initial-position moment when invoking CCR. Bounded initial
states suffice. The stopping-time version now explicitly uses the
shifted elapsed clock. The reviewed frozen version incorporates all
these repairs; no covariance algebra changed.

## 2. Conditional covariance equations

Conditioning on E in F_s preserves the martingale property after s:
for r>=q>=s, the tower property and `1_E in F_q` give the same
conditional mean-zero increment under the new probability. This
argument does not apply to an event determined by future receiving
positions. At a bounded stopping time, use the shifted filtration
F_(s+t) and shifted bracket density q_(s+t).

The conditional velocity mean is constant and the position mean is
affine. The product rules give

\[
 (\mathbb E X^2)'=2\mathbb E[XV],\quad
 (\mathbb E XV)'=\mathbb E[V^2],\quad
 (\mathbb E V^2)'=\mathbb E q.
\]

Subtracting the means gives exactly `A'=2C`, `C'=B`, and `B'=a`.
Finite second initial position and square-integrable martingale
velocity justify the first two product expectations by localization.
For example X has bounded second maximal moment on a bounded interval;
the stochastic integral X dV is integrable after the usual martingale
localization, using Cauchy--Schwarz and its bracket bound. No fourth
position moment is required.

For CCR's completed law, the omitted large jump never enters V, and
the bracket is that of the retained small jumps before the stopping
time. Thus its density is the displayed live indicator times the
retained quadratic jump moment. Its upper bound is uniform. Its lower
bound after conditioning is proportional to that population's live
probability; the source correctly requires that a later selected
population be live at selection and uses its own survival bound.
Completed/dead histories are not assigned a lower ellipticity bound.

## 3. Regression and Riccati identities

Where B>0,

\[
 (C/B)'=1-aC/B^2,\qquad
 (A-C^2/B)'=2C-2C+aC^2/B^2=a\theta^2.
\]

Where A>0, direct differentiation gives

\[
 (C/A)'=B/A-2C^2/A^2=-b^2+P/A,
 \qquad P'=a-2bP.
\]

Finally `(AB-C^2)'=2CB+aA-2CB=aA>=0`. All these identities are
valid almost everywhere for the absolutely continuous covariances.
The denominators are restricted exactly as stated; no division at
a zero-variance time is hidden.

## 4. The phase strip has one residence interval

On I, let `k(t)=a(t)/B(t)`, so `0<=k<=a_1/b_0` and
`theta'=1-k theta`. Under `ell a_1/b_0<=1/2`, this derivative is at
least 1/2 on theta<=ell and at least one on theta<=0. The linear ODE
also supplies an open buffer above ell where the derivative remains
positive, so an AC solution cannot return through the upper edge
from above. It cannot cross the lower edge downward either.

Hence the phase's occupation of `[-ell,ell]` is an interval up to
immaterial endpoints and has duration at most
`(2ell)/(1/2)=4ell`. Covariance positivity gives
`theta^2=C^2/B^2<=A/B`, so `{A<=ell^2B}` is contained in that phase
strip. It need not itself be an interval, exactly as CFC notes.

This controls concentration measured by total variance for a single
fixed population. A population supported on a very small but spatially
dispersed set can have large A and is not controlled by this condition.

## 5. Reselection and covariance-area inequality

For any fixed past-measurable partition, the ordinary conditional
covariance identity is

\[
 \Sigma=\sum_i p_i\Sigma_i+
     \operatorname{Cov}(\mathbb E[(X,V)\mid E_i]).
\]

The last term is positive semidefinite, but its off-diagonal entry is
not sign constrained. The parent regression phase therefore cannot
be inherited by each child population without additional accounting.

The stated determinant inequality is correct. Determinant is
monotone on positive semidefinite matrices. For positive definite M,
diagonalizing `M^(-1/2) N M^(-1/2)` reduces superadditivity of
`sqrt(det)` in dimension two to

\[
 \sqrt{(1+l_1)(1+l_2)}\ge1+\sqrt{l_1l_2},
\]

which follows from `l_1+l_2>=2sqrt(l_1l_2)`. Approximation covers
semidefinite matrices. Homogeneity handles the probabilities p_i,
finite iteration handles finite sums, and monotone partial sums
bounded by Sigma handle a countable partition. This gives
`sqrt(det Sigma)>=sum_i p_i sqrt(det Sigma_i)`.

This is a one-partition area budget. It is not an entropy bound and
does not pay an unweighted number or total length of repeated focus
windows under a newly selected partition at each time. The source
correctly leaves that reset accounting open.
