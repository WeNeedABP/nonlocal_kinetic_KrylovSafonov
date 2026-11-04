# Independent audit of bounded-jump observation diffusion

Date: 2026-11-04. Reviewer: /root/core_response.
CANDIDATE_VERSION: root_bounded_jump_observation_diffusion.md,
Git blob 7a1983df2bb73ede502710dac10c5643bdd7f475.
Initial reconstruction was against 1ce0322dfbdcdb6bab990dc5caa9eaf692abe473;
the amended-version receipt is recorded in Section 7 below.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent reconstruction of the
segment matrix, quotient diffusion, one-time forward-law identification,
mixture estimate, and deletion likelihood. The primary-source hypotheses
and Theorem 2.7 statement were read directly; the entire external paper
has not been independently audited.
SCOPE_CHECKED_AND_NOT_CHECKED: BOD1--6 as an auxiliary theorem.
BOD5 now explicitly retains the repository's actual class: no continuous
velocity martingale part and zero symmetric-truncation drift.
No observed decoder, stopped-law transfer, unsmoothed density estimate,
or target Holder conclusion is certified.
VERDICT: NO_GAP_FOUND in that stated auxiliary scope. The measurable-time
forward identification is expanded below.

## 1. Coordinate change and exact segment coefficient

For Y_t=X_t-tV_t, the product rule gives dY_t=-t dV_t, hence
dZ_t=L_t dV_t with L_t w=(-tw,w). The terms V_t dt and V_(t-)dt
agree in the finite-variation integral.

Apply the compensated jump formula to p_delta(z-Z_t). Its integrand is

    p_delta(z-Z_--L_t w)-p_delta(z-Z_-)
                            +Dp_delta(z-Z_-).L_t w.

Taylor's integral formula writes this EXACTLY as the Hessian evaluated
along z-Z_--theta L_t w, weighted by (1-theta). It is bounded by a fixed
second-derivative norm times |w|^2, so the compensator's bounded second
moment justifies Fubini against compact tests. There is no discarded
third-order error.

The displayed G_t therefore satisfies
partial_t rho=(L_t grad)^2:G_t. In particular, its normalization is
correct: the theta weight integrates to 1/2, matching
A_t=(1/2)int ww^T n_t(dw).

For the heavy-tail observation kernel,
|grad log p_delta|<=C_m/delta. Thus every segment shift, whose
length is at most sqrt(2)epsilon, changes the density by factors between
exp(-C epsilon/delta) and exp(C epsilon/delta). Multiply the resulting
scalar inequalities by ww^T, integrate, and then take expectation.
The covariance bound applies INSIDE that expectation:

    E[p_delta(z-Z_-)A_t] between lambda_0 rho I
                                      and Lambda_0 rho I.

No conditional independence of A_t and the incoming state is used.
This verifies BOD5's matrix inequalities.

## 2. Quotient regularity and the physical diffusion

Every spatial derivative of p_delta is bounded in absolute value by
C_j delta^(-j)p_delta. The same segment comparison consequently gives

    |D^j rho|<=C_j delta^(-j)rho,
    |D^j G|<=C_j delta^(-j)rho.

Since rho>0, quotient differentiation yields globally bounded spatial
derivatives of a_delta=G/rho, for each fixed delta>0. Joint Borel versions
can be chosen; coefficients on a dt-null exceptional set can be set to
a fixed elliptic matrix without changing the equation.

The square root is smooth on a fixed compact positive-definite matrix
interval. Thus L_t sqrt(2a_delta(t,z)) is bounded and globally Lipschitz
in z on [0,1], measurable in t, and has bounded spatial derivatives of
every order. Picard iteration provides the usual unique strong SDE from
the observation's initial law.

For its solution, set x=y+tv. Product differentiation cancels the two
noise terms in dx and leaves dx=vdt. Its velocity covariance is precisely
a_delta(t,x-tv,v). The characteristic shear has determinant one.

The initial observation has finite second moment because m>d+2 and
the original initial law has finite second moment. The bounded diffusion
coefficient preserves the required finite-moment class.

## 3. Measurable-time forward-law identification

A direct argument makes this interface particularly transparent.
BOD's derivative bounds imply

    ||partial_t rho_t||_L1
       =||(L_t grad)^2:G_t||_L1 <=C delta^(-2).

Thus the particular observed rho curve is absolutely continuous in L1,
not merely a distributional probability solution. Its initial value is
the displayed convolution rho_0.

For a smooth bounded terminal test f with sufficiently many bounded
derivatives, let

    u(s,z)=E[f(Ztilde_T^(s,z))].

Spatial stochastic-flow differentiation is valid because the coefficient
has bounded derivatives of all needed orders; ellipticity in the full
2d phase is not required for this differentiation. It gives bounded
spatial derivatives of u. The Markov property and its integral equation
give a time-absolutely-continuous backward test satisfying

    partial_s u+(L_s a_delta L_s^T):D_z^2u=0

almost everywhere in s. The displayed operator places no derivatives
on a_delta.

Pair this backward equation with the L1-absolutely-continuous curve rho.
Spatial integration by parts moves the forward second derivatives off
G=a_delta rho. The two generators cancel, so

    int f rho_T = int u(0,.) rho_0.

The right side is the terminal expectation for the constructed diffusion.
This identifies its one-time law with rho.

For completeness, spatial cutoffs have errors bounded by the coefficient
bound times the bounded first/second derivatives of u and derivatives
of the cutoff, hence O(1/R) in probability integration. The cutoffs can
be removed. For the measurable-time coefficient, mollify u in time
on compact spatial sets; u and its required spatial derivatives are
continuous in time there, while its integral-equation derivative is
L1 in time. The residual tends to zero in L1_t uniformly on each
compact. This justifies the pairing if one starts from distributional
tests. The argument can also establish the stated uniqueness for other
weakly continuous finite-moment probability solutions by the same
backward-test approximation.

No uniqueness theorem for the original rough jump generator is invoked.
No equality of the observed path with the diffusion path follows:
only deterministic-time marginals have been identified.

## 4. External theorem and initial mixtures

Primary source read directly on 2026-11-04:
[Hao--Zhang, Harnack estimates for nondivergence kinetic equations,
arXiv:2609.15534v1](https://arxiv.org/html/2609.15534v1),
Section 2.1, assumptions (2.1), Theorem 2.7 and equation (2.19).

The cited result admits progressively measurable drift-free velocity
covariance between fixed positive matrices. Its space-time density
exponent lies strictly between 1 and 1+1/(2d); its bound on a unit
interval depends only on dimension and covariance bounds. Spatial
derivatives of the coefficient do not enter that bound. BOD's physical
diffusion satisfies these assumptions.

Condition on the INITIAL POINT OF THE CONSTRUCTED DIFFUSION. For
almost every such point its conditional density has the same structural
bound. The conditional initial point may be arbitrarily far away:
the theorem's constant is independent of that point. Joint versions
can be obtained as Radon--Nikodym derivatives of the time/phase transition
measure. Jensen gives

    int (int rho_t^(z0)(z)rho_0(dz0))^gamma dz dt
       <=int rho_0(dz0) int (rho_t^(z0)(z))^gamma dz dt
       <=C.

This verifies the random-initial-law step without identifying a
conditional original observation with a diffusion having an incorrectly
frozen conditional coefficient. The determinant-one shear preserves
the L^gamma norm. Delta>=epsilon keeps the matrix bounds structural.

A useful immediate consequence is the tagged observation estimate.
If rho_i=E[1_(I=i)p_delta(z-Z_t)], then rho_i>=0 and rho_0+rho_1=rho,
so int(rho_0^gamma+rho_1^gamma)<=int rho^gamma<=C.
This uses only domination of the actual tagged observed densities.
It supplies no faithful decoder.

## 5. Large-jump deletion is an actual paid change of law

Let q_t^R be the predictable rate of marks larger than R. Its stable
upper bound gives q_t^R<=C Lambda_1 R^(-sigma). The process

    M_t=1_(N_t^R=0) exp(int_0^t q_s^R ds)

solves dM=-M_-(dN^R-q^Rdt), including its jump to zero at the first
large mark. It is a bounded local martingale on [0,T], hence a true
martingale with mean one. In fact E[M_T|F_0]=1, so the initial law
and any initial tag distribution are unchanged by the tilt.

Under Q=M_T P, large-jump paths have zero mass. The small-mark
compensator is unchanged. One direct verification takes a bounded
predictable test H supported on |w|<=R. At such an atom M_t=M_(t-),
because the deletion density jumps only at a large mark. Bayes'
formula and original compensation therefore give

    E_Q int H mu
       =E_P int M_(t-) H k_t nu dt
       =E_Q int H k_t nu dt.

Truncation extends this to the compensated square-integrable small
martingales. The argument does not require Q and P to be equivalent.

With no continuous velocity martingale and the zero symmetric drift
convention, the original velocity decomposes into the compensated
small marks and the finite-activity large marks. The latter vanish
under Q. Evenness cancels the finite-annulus truncation drift, including
when sigma<=1 and the full stable tail has no first moment. Thus the
retained bounded-jump velocity is indeed a square-integrable martingale.

Finally M_T<=exp(C Lambda_1 T R^(-sigma)), so every nonnegative
path functional has exactly the one-sided domination in BOD11.
No old martingale identity is automatically transferred; only the
displayed expectation payment is available.

## 6. Scaling and the surviving decoder debt

The normalization b^2=T R^(2-sigma) sends the bounded-jump covariance
A_t to (T/b^2)A_(T tau). The isotropic second moment over |w|<=R is
a structural multiple of R^(2-sigma)I, so the normalized covariance
bounds are structural. The normalized jump cutoff is
R/b=(T/R^sigma)^(-1/2), as stated.

For R=1 and T=c log(1/alpha), the likelihood price is alpha^(-C Lambda_1 c).
Choosing the displayed small c makes its product with the nonnegative
AHB/TSC budget tend to zero. This transfers those path-functional
budgets with a genuine price and does not assert their original
semimartingale decomposition survives the tilt.

The observation remains indispensable: at normalized radius delta
comparable to the jump cutoff it has a controlled L^gamma density,
but its physical spatial displacement is of order T R. The raw
alpha modulus does not make its color error small. The theorem
supplies neither a faithful observed classifier nor a stopping-law
identification. These limitations are accurately retained in BOD.


## 7. Amended-version receipt and prior Gaussian provenance

The final candidate above was reread after the initial audit. It adds
the explicit pure-jump/zero-symmetric-drift conventions and the
L1-absolute-continuity observation used in Section 3. These amendments
agree with this reconstruction and introduce no new gap.

I also read the complete saved BMK source,
../2026-11-03-evening/comm_bounded_jump_mesoscopic_krylov.md
(frozen d9479933fac674a83de5cc395096947959744770), and its independent
audit defect_audit_bounded_jump_mesoscopic_krylov.md. Their existing
Gaussian observation theorem already gives mesoscopic L^p control
above the bounded-jump floor, with anisotropic spatial scale proportional
to the cube of the normalized jump maximum at that floor. BOD7
correctly limits its novelty to the exact positive segment-matrix
diffusion representation for the specified heavy-tail convolution.
It does not claim the first observed-density theorem or a better
spatial observation scale. The older decoder debt remains explicit.

## Integrator scope receipt

Root narrowed BOD5 explicitly to finite-second-moment initial phase, matching
BOD1 and the compact-initial scope already checked above. Corrected source
blob: `199e9398e258129e9e82cacc5b7d6aa37d68dfe5`. This assumption clarification makes no change to the proof or
application. The independent review above refers to its stated frozen version;
this final narrowing was checked by root during integration.
