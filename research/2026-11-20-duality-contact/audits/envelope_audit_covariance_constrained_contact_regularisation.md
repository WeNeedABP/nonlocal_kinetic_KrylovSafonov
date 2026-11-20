# Audit — CGM35 v2 covariance-constrained native contact regularization

20 November 2026. Auditor: `/root/envelope`.
Candidate read completely, including the v2 clarification:
`../notes/root_covariance_constrained_native_contact_regularisation.md`,
exact blob `74b3aaa0edf322c59a05fc06c8de1bfe024c6031`.

**Verdict: NO_GAP_FOUND in the declared finite-mark, constructed
compatible-row scope.** This is not a complete physical-current or
spatial-overlap theorem.

## 1. The LMI, witnesses and all multiplier signs

For `Q=E(1,u) tensor (1,u)`, its upper left entry is one.
The Schur complement identifies `Q-diag(0,C)>=0` exactly with
`Cov(u)>=C`. The inequality is affine in the probability, despite
the nonlinear expression of covariance in its mean.

Mixing the actual pure endpoint mean witnesses at r+/-L e_k
does give mean r and covariance at least L^2 I/n. A fixed bounded
ball of r and a strict covariance margin give a uniform positive
lower eigenvalue of the full augmented block. The quartic witness
cost is bounded because all original witness atoms are already
bounded on the enlarged declared compact. This proves the stated
Slater family without assuming a covariance bound for nonlinear
features.

The soft spectral penalty has derivative
`M=rho(T(C)-Q)_+`, and spectral calculus gives C8 exactly.
Comparing its genuine support equality to a Slater witness gives
C10 with the signs as written: the matrix correction is
`+||M||^2/rho`, the mean term is `p.m=rho|m|^2`,
and the endpoint choice makes `eta(b-j)>=0`.

Taking r=0 gives C11. Taking r opposite p moves
`r_*|p|` to the left and proves C12. The bounded small-feature
term costs at most 2 theta P^2. Thus no large feature multiplier
or inverse-theta constant was concealed in these bounds.

At a genuine contact, the quartic dominates all the bounded
quadratic and linear matrix/mean terms in C13. The label term
has the favorable sign. This yields C14 for EVERY support point.
Only after that uniform original source radius is fixed is the
native transition-height estimate used to obtain binary labels.
The endpoint argument then bounds eta. It does not apply a native
plateau formula to a synthetic exterior label.

## 2. Mean and covariance approximation

The spectral penalty gives
`Q-T(C)>=-C_*/rho I`. Adding this error times the identity and
taking the Schur complement yields

    Cov(u)>=C-d I-[d/(1+d)]m tensor m.

Together with the uniform mean bound this is C16. The transported
target in C17 has the exact physical kinetic Gramian stated in the
candidate, because
`A_t^(-1)A_s=exp((t-s)B)`.

The mean and whole-phase covariance conclusions are correctly
distinguished from a kinetic path law and from conditional velocity
spread at one physical position.

## 3. Synchronous candidate and the static uniqueness price

A shared velocity translation of atoms and center keeps u, m, Q,
the relative quartic and every covariance penalty unchanged.
The unprojected label target changes by the same actual candidate
label increment. Projection onto [0,1] decreases the distance to
every admissible candidate label mean.

The static separating penalty changes by exactly

    xi.d_Psi+(theta/2)||d_Psi||^2.

Taking its true projected-target optimum gives C20. Strong convexity
of the label penalty gives the displayed lower bound for the actual
post-jump label mean; the extra benefit of projection remains in
the same gap. It is not discarded as an unrecorded jump regulator.

The small separating term makes the entire optimizing probability
unique because its bounded Hilbert features separate probabilities.
Its multiplier is bounded by theta P. The construction therefore
does not introduce a growing family of uncontrolled physical
multipliers merely to select a kernel.

## 4. Exact source, matrix reserve, and full tails

In transported coordinates, u and J have zero material derivative
under simultaneous free transport. The prescribed C target contributes
`+beta M:A_t Q_R A_t^T`. The residual original paired jump operator
of J is exactly the velocity covariance matrix, with no factor-two
loss. Its sign in the source is negative. The mean multiplier has
zero paired jump operator under the original even row.

Reconstructing the support-gap identity therefore gives C21.
The fixed separating term leaves the real source

    xi.E(D+L_(k,<R))Psi
        +(theta lambda_0/2)integral||d_Psi||^2nu,

which is O(theta); it has not been canceled by a nonexistent target.

The lower original row gives
`Q_res-bar>=(lambda-lambda_0)A_t Q_R A_t^T`.
The lower principal block of M is positive semidefinite, so the
matrix reserve in C22 is nonnegative with the claimed coefficient.
The quartic bounded-mark operator is bounded by
`C_R(a_0+E q)`; its full stable tail is never used.

The original far F receiver term remains
`T_R F>=0`, and the negative source subtraction is at most
`C_R F`. Hence the Gronwall form C22 is correct.

Version 2 now explicitly distinguishes the exact unreflected
continuous source in C21 from the actual reflected process.
The latter adds `-eta dL_h`, which is favorable at either endpoint.
Together with the projected jumps already in G_syn, this proves
the upper inequality C22 for the reflected experiment.

## 5. Actual finite-stage realization

Uniqueness, the uniform contact compact and the continuous atom
fields give continuity of the optimizing probability. The smooth
finite-stage penalties and the two competitor inequalities give
actual first derivatives of the value at legal states. Only an
ordinary C1 chain rule is needed on a finite shared annulus.

The asserted small-mark label radius is justified at each fixed
native stage. C14 and the harmonic relation put every active
original ratio uniformly away from the transition thresholds.
Uniform continuity on that fixed compact then supplies
r_stage>0 for which every active label receiving increment is zero.
No radius uniform in the native index is claimed or used.
This avoids a divergent projected-label small-jump drift.

The compatible-row construction uses continuous coefficients and
retains its explicit source error. The finite-annulus baseline
leaves the FULL truncated original drift unchanged, so all omitted
inner marks remain in the positive residual original gap. Its
matrix reserve also increases. The q and static-feature prices
are uniform in the annulus cutoff.

The fixed center laws converge, the label drift/jump bounds give
tightness, and the actual Poisson annuli identify the limiting
reflected feedback law. Costs are passed as nonnegative integrals
with buffered regular stops and a continuous/lower-semicontinuous
birth certificate. This supports the stated constructed-law
scope without an arbitrary rough-row realization claim.

At the fixed upper mark radius R, the contact and source buffers
can include every used original small receiver and every center
jump overshoot. Thus the native far-tail restoration does not
introduce an unnoticed kappa or rho multiplier; the auxiliary
receiver gaps only use |w|<R, while the far ORIGINAL F debit and
its actual approximation error remain explicit.

## 6. What the result still does not prove

CGM provides a concrete compatible experiment with uniform
all-contact localization, mean/covariance constraints and native
label retention. Its only all-feature gap is weighted by the
small uniqueness parameter theta. Consequently it does not
identify an unweighted complete physical current, and covariance
alone gives neither a density nor a common spatial component of
the two colours. Those are correctly retained as separate
obligations.
