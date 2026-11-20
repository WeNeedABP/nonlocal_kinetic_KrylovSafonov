# Independent audit: centered scores and the signed matrix residual

Date: 20 November 2026. Reviewer: `/root`.

Reviewed source: `../notes/duality_hellinger_centered_score_no_log.md`,
exact Git blob `b4f1effbab70812ee7018ccef8cd7cf6eda44092` (V).
Also read completely the preserved actual-KW Hellinger source
`../versions/challenge_hellinger_power_height_source_action_e4c6b27.md`,
blob `e4c6b27eb6437c15eac3222a37ea1e15f36af68d` (HH).

Verdict: **NO_GAP in V1--6 at the declared common-Gaussian finite-prior
scope**, with the existing actual bridge/source hypotheses for the action
consequence. The signed estimate in V6 is preferred to V4's Young estimate.
V7 is a valid substitution into its stated weighted-feature action; this
audit does not independently reconstruct that action's separate source
lemma. No strict history/coarse comparison or target theorem is proved.

## A1. Posterior Hessian and the exact integrated variance budget

Use actual covariance `2C`, fixed derivative directions `D=L^T grad`,
`Kappa=L^T(2C)^(-1)L`, and finite nonzero priors `mu_i`. Derivatives of
the Gaussian convolution can be taken under each finite measure: at a
fixed output point, each Gaussian derivative is bounded as a function
of the latent centre. With posterior score `Xi`, direct differentiation
gives

    D^2 log n_i = -Kappa+Cov_i(Xi|y) = -Kappa+V_i.

This includes all latent row labels in the posterior; it never
differentiates a rough coefficient. For `e=sqrt(n_0 n_1)` and
`g=D log e`,

    D^2 e=e[-Kappa+(V_0+V_1)/2+g g^T].

Integrate this identity against a smooth spatial cutoff `chi_R`.
On its compact support everything is finite. HH5--6 provide finite
integrated posterior second scores on the Hellinger carrier, hence finite
`int e|g|^2`. The cutoff identity is

    int chi_R e(V_0+V_1)
      =2Kappa int chi_R e-2int chi_R e g g^T
                                   +2int e D^2 chi_R.

The last term tends to zero, bounded by `C ||L||^2 E/R^2`. Choose
nonnegative cutoffs increasing to one. Taking traces and monotone
convergence first proves finiteness of the nonnegative variance integral;
the matrix entries then pass by domination by its trace. Consequently

    int e(V_0+V_1)=2Kappa E-2int e g g^T.             (A1)

This gives a direct cutoff justification of V4 without any latent phase
moment and without assuming finiteness of two cancelling positive terms.
In particular `int e|g|^2<=tr(Kappa)E`.

## A2. Matrix-label differentiation and the optional squared bound

Let `lambda_* I<=A_lat<=Lambda_* I` and write
`Delta_L=Lambda_*-lambda_*`. The same posterior derivative gives

    div_D A_i=E_i[(A_lat-A_i)(Xi-s_i)|y].

Since both matrices lie in the same ordered interval,
`||A_lat-A_i||_op<=Delta_L` and `||A_1-A_0||_op<=Delta_L`.
Thus `|div_D A_i|^2<=Delta_L^2 tr(V_i)`; summing and using A1 gives
the V8 norm bound. For `G=int e|g|^2` and `K=tr(Kappa)E`,

    ||R||_(L2(e)) <=Delta_L[2sqrt(K-G)+sqrt(G)]
                 <=sqrt(5)Delta_L sqrt(K).

The last inequality is ordinary two-dimensional Cauchy--Schwarz.
This confirms V9, including the absence of a hidden matrix-dimension
factor in the contracted divergence. It is auxiliary to the stronger
signed calculation below.

## A3. Signed integration preserves all of the completed Fisher term

Put `B=A_1-A_0` and `d=s_1-s_0`. By the product rule,

    eR=div_D(eB),       Dd=V_1-V_0.

Integrating by parts with `chi_R`, the boundary term is bounded by
`C Delta_L ||L|| R^(-1) sqrt(E int e|d|^2)`, which vanishes by HH7.
The integral of `B:Dd` is absolutely finite by A1 and bounded B. Hence

    int eR dot d=-int e B:(V_1-V_0).

For positive semidefinite `V_i`,
`|B:(V_1-V_0)|<=Delta_L tr(V_0+V_1)`. A1 therefore proves

    |int eR dot d|
       <=2Delta_L[tr(Kappa)E-int e|g|^2].            (A2)

The cancellation of the common `Kappa` in `Dd` is essential. No Young
inequality, covariance-coordinate integration, or separately estimated
coefficient-gradient term is used in A2.

## A4. Actual-current coefficients and antiheat normalization

I independently recomputed HH10--12. With
`c_p=p/(p+1)` and retained source fraction `eta_p=1/[2(p+1)]`, the
two current square completions leave

    1-c_p/(1-eta_p)=1/(2p+1).

Thus the actual source-completed action before covariance change is

    dE >= Q/[8(2p+1)] int e d^T Abar d ds
                           +(Q/8)int eR dot d ds+eta_p dS.

Inserting A2 gives exactly V17:

    dE >= Q/[8(2p+1)] int e d^T Abar d ds+eta_p dS
                 -(Q Delta_L/4)[tr(Kappa)E-G]ds.

This confirms that the coefficient debit is linear in contrast and
independent of p. For `I=(1/4)int e|d|^2`, the favorable first term is
at least `lambda_* Q I/[2(2p+1)]`. A heat-matrix derivative
`-bQ LL^T` contributes exactly `-bQ I`. Therefore
`b<=lambda_*/[4(2p+1)]` leaves at least
`lambda_* Q I/[4(2p+1)]`, as stated in V18. The Gaussian covariance is
twice the heat matrix throughout; this checks the factor of two.

The source `S` is the actual observed curvature, with the KW orthogonal
part and initial filtration germ included. Singular positive increments
use the original exact entropy secants. A2 only changes the absolutely
continuous matrix work and therefore does not alter these conventions.

## A5. Limits and the claim that remains open

The estimate allows arbitrary finite latent priors and arbitrary bounded
matrix labels on the same independent Gaussian channel. It does not
require receiver symmetry, regularity of the kinetic coefficient, or a
Markov realization of the selected actual bridge. For the source action,
the HH common-carrier cap/localization hypotheses are still required.

The error can be retained in its sharper centered-variance form A2.
In particular it vanishes for two point priors, even when their Gaussian
observations have positive overlap. Replacing it by `tr(Kappa)E` may
therefore lose useful spatial or within-population information.

The incoming finite-frame heat cost is relative Fisher, which A1 does
not bound linearly by overlap: separated point priors are already a
counterexample to that inference. The original incoming-heat debit and
its own carrier must remain. The new signed estimate removes the
logarithm from the actual matrix history; summability alone does not
make either surviving history a strict fraction of coarse communication.
