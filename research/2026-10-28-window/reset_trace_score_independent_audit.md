# Independent reconstruction of reset scores and localized risk derivatives

Date: 28 October 2026, observed clock 10:09:53 UTC.
Reviewer: `/root/entropy_approximation/square_dini_audit`, an actual separate
worker, not an author of the score calculations.

CANDIDATE_VERSION:

- `reset_trace_projected_score.md` (PFS1--PFS5), local Git blob
  `9a86e98169e64019d939ea18a103b7a9f8c3dcee`.
- `reset_trace_score_defect_localization.md` (SDL1--SDL4), local Git blob
  `ad2e2c5a33b2111c96fb842ec3a96b53a2e59466`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read both complete candidate files,
the full FGR/FSD arguments, and PET's projected-likelihood setup and UI
criterion. Independently reconstructed the calculations below. This is
LLM mathematical scrutiny, not formal verification or external peer review.

SCOPE_CHECKED_AND_NOT_CHECKED: path and projected score calculus; local
quadratic-mean differentiation; the conditional finite-information-length
criterion; fixed-observation-radius Duhamel derivative and its clock bounds;
the exact binary-risk derivative, score exponential bound and entropy-tilt
estimate. No finite information length, projected Fisher decay, changing-law
trace, or unrestricted target theorem is proved by these notes.

VERDICT: NO_GAP_FOUND within this scope. One wording clarification about
the base trace is recorded in Section 7; it does not affect a proved formula.

## 1. Path score and Gaussian neighboring-law calculation

With receiving variable u and gamma_q the N(0,q Id) density,

    partial_q(q gamma_q(u))=gamma_q(u)[1-d/2+|u|^2/(2q)].

The bracketed random variable at u=sqrt(q)G has mean one and squared
mean 1+d/2. Since K+J_q>=J_q, the path score's predictable quadratic
variation density is at most (1+d/2)/q. Its absolute jump sum has finite
expectation because integral |partial_q J_q| is a finite deterministic
Gaussian moment, independently of current velocity. Thus both the
compensated expression and the uncompensated sum minus t are legitimate;
there is no unrecorded infinite-activity correction.

For R=dQ_q/dQ_p, its jump multiplier is (J_q-J_p)/(K+J_p), with the SAME
original predictable K functional in numerator and denominator. Direct
completion of the Gaussian square gives, for q<2p,

    integral gamma_q^2/gamma_p
       =[p^2/(q(2p-q))]^(d/2),

and hence exactly the C_(q,p) in PFS2.2. Taylor expansion around p gives
C_(q,p)=(1+d/2)(q-p)^2/p+O_p(|q-p|^3).

The stochastic integral equation for R and the deterministic compensator
bound imply E(R_t-1)^2<=exp(t C_(q,p))-1. Divide that equation by q-p.
The bare difference-quotient integrand converges in the compensated L2
norm by Gaussian domination on a sufficiently small parameter neighborhood.
The remaining product error is bounded by

    [C_(q,p)/(q-p)^2] integral_0^T [exp(s C_(q,p))-1]ds,

which tends to zero. This proves PFS2.3 without differentiating an infinite
product term by term. The square-root likelihood derivative follows from
(sqrt R-1)/(q-p)=[(R-1)/(q-p)]/(sqrt R+1), using the bounded final factor
and strong L2 convergence.

## 2. Projection, exactly observed time, and finite length

Conditional expectation contracts the L2 likelihood derivative. Since U
is independent and S_q is a martingale,

    E[S_q(T)-S_q(U) | U,F_U]=0.

This identity can be proved at each fixed value of U and then integrated;
it does not require an anticipation argument. Thus the projected score is
the conditional expectation of S_q(U), as in PFS3.1, and Jensen gives
J_X(q)<=(1+d/2) EU/q.

For the exact LSP label, I=chi(U,X_U) under every finite equivalent law.
Accordingly adding I to the unblurred observed variables does not change
the projected likelihood. This statement is not applied after Gaussian
blurring, where I need no longer be a deterministic function.

On compact q intervals the preceding chi-square estimate is uniform of
order |q-p|^2. Square-root projected densities therefore form a locally
Lipschitz, hence absolutely continuous, curve in L2 of the common base
projected measure. Its derivative norm is sqrt(J_X(q))/2. Integration
gives PFS4.1. Finite total length makes the square roots Cauchy; their
nonnegative L2 limit has norm one, and the densities converge in L1.
L1 convergence plus compact-interval continuity gives uniform integrability.
PET4's actual risk floor and vanishing base prediction error exclude that
UI for a putative failure law. The length condition is explicitly unproved.

## 3. Differentiated Duhamel formula at fixed r

At fixed finite q and r>0, the free test u_h^q is smooth in phase and has
bounded derivatives needed by the centered stable generator. Differentiating
its free-clock representation on a compact q neighborhood is justified by
Poisson moments and the fixed positive observation variance. The generator
L_K is retained with its original predictable functional.

Differentiate the exact FSD expectation of the time integral. The likelihood
derivative contributes the terminal score S_q(T), and conditioning on F_s
changes it to S_q(s), because the tagged integrand is F_s-measurable.
The explicit test derivative contributes L_K(partial_q u). This proves
PFS5.1. In particular, the first term cannot be dropped merely because K
has no explicit q parameter: it records the changed evolved law.

The score contribution is bounded by C sqrt(T/q) times the deterministic
FSD time-integrated generator bound, giving

    C_T[q^(-sigma-1/2)+q^(-sigma-3/2)r^(-sigma)].

## 4. Every clock branch in the free-test derivative

Condition on the free Poisson clock over h. Its density derivative is
(N_h-qh)/q. Conditional on those reset times, the spatial covariance is
Q_h Id, with Q_h=q sum ell_j^2, including all flights after the first reset.
Its q derivative at fixed times is Q_h/q. For variance a=r^2+Q_h,
the Gaussian heat equation and Gaussian derivative L1 estimates give

    |delta_z^2 partial_a(phi*gamma_a)|
       <=C a^(-1) min(1,|z|^2/a).

Multiplication by Q_h/q<=a/q and integration against the stable increment
kernel give the additional 1/q factor in PFS5.3. No reset has Q_h=0, so
its actual variance derivative vanishes; retaining 1/q there is harmless.

The no-reset branch has bound

    C r^(-sigma) integral_0^T e^(-qh)h^sigma(h+1/q)dh
       <=C q^(-sigma-2)r^(-sigma).

After a first reset at a, put u=h-a, z=qu and N~Poisson(z). Then
N_h-qh=(1-qa)+(N-z). The first-reset a^sigma factor integrates to
C q^(-sigma); with (|1-qa|+1)/q it integrates to C q^(-sigma-1).
FSD's variance integral pays the latter term by
C_T[q^(-sigma-1)+q^(-sigma-2)r^(-sigma)].

For the remaining centered count, on N=0 the extra factor is u and the
Poisson factor e^(-qu) pays its u integral by q^(-2)r^(-sigma). On N>=1,
Q_u^fresh>=q u^2/(N+1). With b=sigma/2,

    E[(N+1)^b|N-z|1_(N>=1)]<=Cz       (0<z<=1),
                              <=Cz^(b+1/2) (z>=1).

For the small-z bound one may sum the Poisson series after bounding each
factor by a fixed polynomial in N; for the large-z bound use
Cauchy--Schwarz, E(N-z)^2=z and E(N+1)^(2b)<=Cz^(2b).
After division by q and the covariance bound, the integrands are precisely
Cq^(-b)u^(1-sigma) and Cq^(-1/2)u^((1-sigma)/2). The first integral is
Cq^(-2+b), and the second is at most C_Tq^(-1/2). Multiplication by the
first-reset factor proves PFS5.4; its smaller terms are absorbed for q>=1.
Bounded-payoff duality gives the summed tagged L1 derivative in PFS5.2.

The derivative is at fixed r. At r=Lq^(-1-1/sigma) the displayed upper
bound contains L^(-sigma)q^(-1/2), which is not integrable in q. Evaluating
the bound there is valid; differentiating along that diagonal would need
the additional radius derivative, exactly as the candidate states.

## 5. Exact noisy-risk differentiation

For H(a,b)=ab/(a+b), its two partial derivatives are b^2/(a+b)^2 and
a^2/(a+b)^2, both bounded by one. The tagged-density L1 differentiability
therefore justifies the derivative of the integrated Bayes risk. With
eta=p_1/(p_0+p_1), direct algebra yields

    partial_q R=int p eta(1-eta)[eta s_0+(1-eta)s_1]
               =E[S_q(U)(I-eta(Z_r))^2].

The derivative of eta gives SDL1.1. Neither formula sets the noisy branch
scores equal. The three-point example correctly keeps the exact unblurred
label and its two masses fixed while giving a zero tag-one score and a
nonzero tag-zero score on an open set after blurring. It has only the
limited measure-theoretic scope stated in the source.

## 6. Complete-score MGF and defect-localized entropy tilt

Under FGR's independent jump marking, a reset at receiving u contributes
b(u/sqrt q)/q to the complete score. Conditional on the original path,
its reset-mark probability is J_q/(K+J_q), so its conditional mean is
exactly the original path-score jump contribution. The deterministic
receiving compensator gives a Poisson clock with iid standard Gaussian
receiving marks, also independent of the initial tag. This independence
does not extend to the future original dynamics, and none is used.

For b(G)=1-d/2+|G|^2/2,

    M_b(z)=exp((1-d/2)z)(1-z)^(-d/2), z<1.

The compound Poisson exponential formula gives the displayed centered
MGF. Its second derivative is bounded on [-1/2,1/2], yielding
log E exp(theta S_q(U))<=C_d T theta^2/q for |theta|<=q/2, after Jensen
under the conditional projection. Both signs and either initial tag are
covered. No velocity moment or coefficient derivative enters this bound.

Let e=(I-eta(Z_r))^2, R=Ee and F=log(1/R). The tilted density e/R has
relative entropy at most F. Applying the entropy variational inequality
to both signs of S gives

    |ESe|/R<=F/theta+C_d T theta/q.

If the unconstrained minimizer is <=q/2, this is bounded by
C_d sqrt(TF/q). Otherwise F>=c_d Tq, and theta=q/2 gives a bound C_d F/q.
This proves SDL3.1 with the stated sum of the two terms. The R=0 extension
follows from the exact score-loss formula and from R log(1/R) tending to
zero. It supplies no projected-score decay.

## 7. Osgood-type limitation and the base-rate wording

The differential bound for F=log(1/R) is correct:

    |F'|<=C_d[sqrt(TF/q)+F/q].

Even its square-root term permits F to decrease from F_0 to a fixed
positive floor on a parameter interval of length O(F_0) when T is fixed.
For example, until reaching that floor, the scalar function

    F(q)=[sqrt(F_0)-c sqrt(T)(sqrt(q)-1)]^2

has |F'|=c sqrt(TF/q), with c chosen below the displayed constant; extend
it constantly after the floor. This is an admissible absolutely continuous
profile for that differential inequality, not a constructed kinetic risk.
It demonstrates why the inequality alone does not propagate a merely
logarithmic-in-logarithm certified F value to inverse-power q scales.

Precisely, the known upper bound on the base risk yields only
F>=theta log log(1/r)-O(1), a certified lower bound. It is not a two-sided
order estimate for the true F, which may be much larger. SDL4's phrase
"available size ... only of order" should be read in this evidence sense;
the method limitation does not assert an upper bound on actual F or a
lower bound on actual risk. All substantive estimates retain that distinction.

ISSUES: no material gap in the formulas or conditional conclusions.
Clarifying the preceding base-rate wording would prevent a possible
misreading. The unresolved obligations remain actual projected-score
cancellation/finite length or another valid changing-law trace estimate.
