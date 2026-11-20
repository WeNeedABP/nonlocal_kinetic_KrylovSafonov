# Independent audit: arbitrary-observer quadratic Stein currents

Date: 2026-11-19 UTC. Auditor: `/root`.

Candidate read completely: `../notes/challenge_quadratic_weighted_stein_currents.md`,
blob `3ae3d26ac5e716c49ea0f886889981985a5e7a92`. I reconstructed W3--W18
and reread the complete SDK and WIC inputs. The actual Stein realization,
reversible semigroup and its form-domain passages are the inherited
explicit inputs, not conclusions inferred from a marginal PDE.

**Verdict: NO_GAP_FOUND in the stated auxiliary scope.** The candidate
properly distinguishes arbitrary observation, base mass, squared-feature
mass, local mark capacity and coherent terminal chronology. Its final
physical communication implication remains open.

## 1. The arbitrary-observer covariance estimates

Write f=h-Eh, F=E[W|O] and Z=E[|W|^2|O]. Gaussian comparison gives
an exponential moment for |W|^2/v. Conditional Jensen gives the same
kind of bound for |F|^2/v and Z/v. Applying the entropy variational
inequality to the nonnegative weights f^2 or E[f^2|O] proves the
three estimates W5, including their mass terms. Data processing gives
`Ent(E[f^2|O])<=Ent(f^2)`.

The bounded-density comparison version of Gaussian logarithmic Sobolev
is valid without differentiating that density. The integrand in the
variational expression for entropy is nonnegative; bounding it by its
Gaussian multiple, applying Gaussian logarithmic Sobolev, then comparing
the gradient integrals back gives W6. The form-domain formulation and
truncation are appropriate.

For W3, expand

    Cov(W,h|O)=E[W f|O]-F E[f|O].

Conditional Jensen and W5--W6 prove the claim. For W4 let m=E[h|O].
Since E[W-F|O]=0, the exact factorization is

    Cov(W,h^2|O)=E[(W-F)(h-m)(h+m)|O].

Moreover E[(h+m)^2|O]=E[h^2|O]+3m^2<=4E[h^2|O]. Conditional
Cauchy-Schwarz proves W7 in the potentially small carrier E[h^2|O].
Expanding h-m=f-E[f|O] and W-F leaves the four weighted second moments
listed in the candidate. Each is bounded by W5 and conditional Jensen.
Thus the own-carrier estimate is valid with no conditional covariance
or conditional log-Sobolev assumption on O. This is the key distinction
from an unjustified posterior regularity argument.

## 2. Full-fraction scaling and current carriers

With t=-log s, the actual dilation variance is Q_j s, comparable to
q s. The covariance bounds divided by q s^2 therefore integrate as

    C int_0^infinity [Var(P_t b_j)
                           +int |grad P_t b_j|^2 p_j]dt.

The inherited spectral gap pays the first integral, and the exact
Dirichlet energy identity pays the second by Var(b_j). This verifies
both estimates W8, including the full interval down to s=0. The
observation is allowed to vary in this estimate; differentiating a
varying observer is correctly treated as a separate operation.

For J=p C grad h, conditional Jensen in the base mass and
`C^2<=C_1 q C` prove W9. For a squared feature, conditional
Cauchy-Schwarz instead uses `E[h^2|O]` in the denominator and gives
the candidate's own-carrier inequality. The covariance per fraction
is C=Q_j tau, so

    int_0^1 int p_s |grad_w h_s|_C^2 ds
           =int_0^infinity int |grad_z P_t b_j|_tau^2 p_j dt
           =Var(b_j).

This checks W10 without losing a q or s factor. A squared population
has a genuine positive quadratic source; the candidate expressly
does not call it conservative. Convexity of |J|^2/n justifies the
finite-mixture passage in each declared carrier.

## 3. Exact base-mass Brier identity

For the ordinary endpoint martingale weights, the complete weighted
equation is `partial_s(ph)=L^*(ph)-div(p C grad h)`.
Combining it with the actual Stein identity gives the one-half
coefficient on the added current in W11. The decreasing Gaussian
covariance supplies the negative heat operator in that equation.

For `E=int sum n_i^2/p`, differentiation and integration by parts
give exactly

    E'=(1/s)sum int (D_i-a_i D).L^T grad a_i
                    +sum int J_i.L^T grad a_i+c_obs q F_L.

Thus the Fisher sign in W12 is positive, corresponding to anti-heat
for this convex quadratic functional. It is not a favourable physical
diffusion sign. The sum of the added J_i is zero because the endpoint
weights form a simplex; no such cancellation is assumed for squared
weights.

The law of total covariance gives W13 with both an across-history term
and a within-component term. For the fixed Student observer, the cited
pointwise component-mean estimate bounds every |E_j W| by
`C sqrt(qs log(1+qs kappa))`. For a component feature A in [0,1],
`E|A-EA|<=2(EA)(1-EA)`. Squaring and using
`[a(1-a)]^2<=a(1-a)` proves W14 after summing the simplex coordinates.
Young's inequality can allocate half the c_obs q Fisher among the
history, within and added-current terms, giving W15 with exactly the
stated entropy edge and positive error orientation.

## 4. Reverse entropy and chronology are not interchanged

The scalar function x log x has second derivative at least one on
(0,1]. Its Bregman divergence with first argument a and reference b is

    a log(a/b)-a+b=a Phi(b/a).

It therefore dominates (a-b)^2/2, with lower semicontinuous endpoint
conventions. This is exactly W16, in the reverse orientation supplied
by ZDH. The ordinary conditional-variance inequality proves W17.
The candidate retains the local entrance mismatch E[b|pre]-a; local
capacity alone does not make that mismatch disappear.

For a fixed genuine terminal target, the conditional-clock martingale
bracket is bounded by the squared distance of its terminal value from
any initial measurable comparison I_i. Summing the contributions of
the actual bridges cannot exceed the full bracket; additional
martingale randomness only increases the latter. Averaging over the
actual clock proves W18. This uses conditional martingales, and does
not assert preservation of the original jump compensator after the
entire future clock is revealed.

The characteristic target tau=t(u)+r has derivative zero under
`partial_u-b partial_r`, and the variable change r to tau has Jacobian
one. On the stated finite unweighted rectangle this permits the
bracket to telescope target by target. The candidate correctly says
that an additional dr/r weight would require a different estimate.
The later coherent-target note supplies stronger short-window
versions; no such result is presumed here.

## 5. Fine-face and closure restrictions

Completing the two native features to a three-coordinate simplex is
legitimate because their sum is at most 1+delta. Its distance from
the own initial vertex is paid by the original fidelity bound.
However, the residual coordinate can have order theta t mass.
Consequently full base Brier risk need not have the exponentially
small native two-colour fine face. This limitation is correctly
identified. The own-carrier square-root estimates provide a way to
retain a homogeneous two-feature functional, but neither they nor
the base Brier calculation pay the across-history current or prove
the missing positive communication face.
