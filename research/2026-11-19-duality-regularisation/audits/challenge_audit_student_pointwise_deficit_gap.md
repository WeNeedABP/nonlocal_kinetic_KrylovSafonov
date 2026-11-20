# Independent audit: pointwise Student-observed killed-cohort deficit

Date: 19 November 2026 UTC. Reviewer: `/root/regularisation_challenge`.

CANDIDATE_VERSION: `../notes/duality_student_killed_pointwise_deficit_gap.md`,
Git blob `5a3b1f2763a069d56cbe84c3d8d6daf82438089a`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the complete candidate, the complete
Student conditional-moment note `53de48491cca197fec21a7b1fc1d045650522173`,
and reread my frozen adaptive-normal instantaneous proof
`6131e5f1148e904ea850258aa46e565b4fc030ab`. Reconstructed the relative
Student derivatives, compact-mark point-prior gain, negative-part
estimates, true killed-source cancellation, and quotient dynamics.
The original-history killed equations are my separate source
`53f86b5832e0701e60a8f23cdbc1385388faf3ae`, independently audited at
`b414519d473f8a3444a11af50136d993164fbe8f` and
`e28ae5b36406a2226ad0ba921389c1f458e4b2d0`.

SCOPE_CHECKED_AND_NOT_CHECKED: J1--J21, including the pointwise truncated
generator estimate, every-output quotient gap, and the stated covariance
consequence when the birth velocity is in its prescribed epsilon cell.
The actual law is the honest original no-large-mark cohort. Extra
spatial heat is permitted, but the base Student blur remains fixed. No
uniform unsmoothing, terminal-density theorem, longer-history renewal
or unrestricted target conclusion is covered.

VERDICT: **NO_GAP_FOUND in this scope.** Mathematical review, not formal
verification.

## 1. Relative kernel estimates and fixed-output scalar structure

The Student score is `-N x/(delta^2+|x|^2)`, whose norm is bounded by
`N/(2delta)`. Its log Hessian is bounded below by `-N/delta^2`; its
absolute ordinary Hessian is bounded by `C_N delta^(-2)P`. Under positive
convolution the score is a posterior mean, and the log Hessian is the
posterior mean log Hessian plus score covariance. Thus all three J1
estimates survive additional spatial heat with the same constants.
Integrating the score gives J2.

At a fixed output y, the weighted original velocity prior is simply the
positive finite measure `nu_y`. Its scalar perspective is homogeneous,
and its point maximum is independent of its mass and scalar center.
Consequently `d=P_z(F_delta-u_y)` is the exact variation of D_y,
`d>=0`, and its integral against the original prior is D_y. The spatial
factor does not enter the scalar component Bregman identity after
normalization by P_z.

An original mark w shifts the scalar Gaussian mean by `eta.w` and the
spatial likelihood by cw. On a bounded mark ball, J2 bounds the latter
ratio uniformly. Gaussian likelihood Holder and its first two Hermite
derivatives then give J6 with the correct source factor C0 P_z. Source
velocity differentiation does not differentiate the normal at the
output. These statements are pointwise at y, rather than an integration
by parts in a possibly irregular direction field.

## 2. The positive gain is genuinely supported inside the retained marks

Choose the scalar Gaussian mark width R_0 from the audited decay of
A(s), then choose a finite S so its mass in `|w|<=S epsilon` is at least
15/16. The choice `L>=4NS` makes the Student likelihood ratio on this
ENTIRE compact ball lie between exp(-1/8) and exp(1/8).

The receiving reference term is consequently larger than
`exp(-1/8)(15/16)F_delta P_z`. The point-alpha debit is no greater than
`exp(1/8)F_delta P_z/64`. Under J10, the alpha-transfer error is at most
`F_delta P_z/16`, using `F_delta>=2^(-1/2)C0`, and the sending deficit
is at most `F_delta P_z/8`. The receiving beta term is nonnegative.
The net margin is therefore greater than `F_delta P_z/2`, proving J11.

The Gaussian is restricted to the compact ball before it is compared
with the actual generator. Its retained mass is not silently set to one,
and its discarded tail is not an available physical mark. Every physical
cutoff `R>=S` contains the whole useful mark ball.

## 3. Negative paired parts are paid before multiplying by a rough row

Because d is globally nonnegative, its negative paired part is at most
2d at every mark. For the small core, compare alpha with its point
profile. Since `A(eta.w)<=A(0)`,

    delta_w^2(F_delta P-qW alpha_*)
                             >=-a_q F_delta delta_w^2 P.

The adverse part of this last expression is bounded by J1--J2 and
`|c|/delta<=1/(L epsilon)`. J6 pays the alpha comparison Hessian.
The source kernel `P_z phi_epsilon(s-eta.V)` has a lower log Hessian
bounded by `-C epsilon^(-2)Id`. Its positive convolutions, including beta,
therefore satisfy the paired lower bound
`-C min(|w|^2/epsilon^2,1)` times their source value. The exact source
identity bounds that beta value by
`C0P_z[(3/2)a_q+E_z]`. This reconstructs J13.

Splitting at `r_s epsilon` pays the core by
`C Lambda r_s^(2-sigma)[a_q+E_z+(E_z/a_q)^(a_q/q)]` and every other
negative mark by `C Lambda E_z r_s^(-sigma)`, with the common factor
`C0P_z epsilon^(-sigma)`. These are absolute negative-part estimates;
there is no cancellation with a differently weighted row.

The stable measure minorizes the Gaussian on the compact positive ball.
Use lambda on positive paired work and Lambda on the negative part.
First choose r_s small enough to absorb the fixed a_q term, then E_z
small enough to absorb the other terms. This proves J14 for every
retained radius R>=S, with constants independent of R.

For general E_z, the decomposition in Section 5 consists of two positive
convolutions minus `c_aP`. The same lower paired bounds control the two
positive terms; the absolute Hessian of P controls the last term on the
core. Outside the core, global nonnegativity again pays all adverse
work. The resulting affine lower bound combines with J14 exactly as
claimed in J5. There is no hidden Student likelihood comparison over
arbitrarily large physical marks.

## 4. Exact actual killing and moving-focus cancellation

For a linear test at the current prior, the original full generator
minus the true postjump receiver exit is identically the retained-mark
generator minus the sending killing rate. This algebra also applies to
the nonlinear functional's first variation at that time. The candidate
uses this equivalent representation, rather than bounding an uncharged
far-receiver likelihood.

The killing rate is bounded by `C Lambda R^(-sigma)/h`. Since d>=0 and
`int d dmu=D_y`, its debit is at most this rate times D_y itself. Thus
the source estimate is relative to the exact pointwise deficit, without
a global-mass or inverse-spatial-blur error.

The choice `c(t)=s+h-t` cancels free transport in `X+c(t)V` exactly.
At each fixed y the finite-scale tests and their first two source
velocity derivatives are bounded and continuous. The retained-original-
history finite-jump approximation therefore supplies the same positive
segment chain rule as in the earlier actual-law proof, including the
unchanged alive event. Finite endpoint minimizers of D_y have the
correct lower chain direction. Passing to a countable dense set of unit
directions uses compactness and continuity; no derivative of an optimizing
normal is introduced. This proves J16.

## 5. The reference density has the correct one-sided derivative

On every actual retained mark, `|cw|/delta<=R/L`. The additional choice
`L>=NR` therefore controls the relative Hessian along the entire
receiving segment. The retained stable second moment is
`C(R epsilon)^(2-sigma)`, so

    |L_tr Q|<=C_N Lambda R^(2-sigma)L^(-2) Q/h.

Sending killing is nonpositive for the reference density and can be
dropped in its UPPER derivative bound. This proves J17. The alive mass
is positive by its bounded hazard, and Q is strictly positive, so the
quotient denominator never vanishes.

When differentiating `D_y^star/(F_delta rho_y)`, the upper bound on rho_y'
has precisely the adverse sign needed in J18. The coefficient of the
positive term is actually `nu_* C0/F_delta>=nu_*`; weakening it to
nu_* is legitimate. Integration from a nonnegative initial deficit gives
the positive structural gap after time h. Uniform kernel continuity and
compactness of the direction sphere extend the conclusion from a dense
countable set of outputs to every y.

## 6. Geometric and moment consequences

For q=2, the scalar point-deficit upper estimate by truncated squared
distance applies to each conditional prior nu_y/rho_y. Since the minimum
deficit over directions is positive, EVERY direction and EVERY affine
center has a structural amount of truncated spread. This gives J20
without conditioning the original dynamics on a terminal output.

The Student conditional-moment note derives its numerator and denominator
estimates on the original alive histories before division, using
polynomial translation comparisons and conditional small-mark moments.
At the terminal focus, its Galilean output differs from the present raw
X output only by a deterministic translation. It therefore supplies the
same-output upper second moment around the fixed incoming velocity
center. Choosing conditional means in J20 gives the lower covariance
bound, while that upper second moment gives the upper covariance bound.
The additional heat convolution preserves all kernel inequalities.

The result concerns the positive-width Student observation of the honest
h-long cohort. Removing that width, renewing the cohort without its
source faces, or converting its conditional gap into a fine spatial
capacity estimate remains separate. No issue was found in the written
pointwise theorem or in those stated limitations.
