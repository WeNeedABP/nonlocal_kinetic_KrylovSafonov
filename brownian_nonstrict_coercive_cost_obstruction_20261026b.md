# Even a nonstrict global Brownian coercive cost is impossible near unit variance

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Provenance: the author proposed combining BCP's uniform polarity with a fixed-time moment lower bound to remove the strict drift premise; `/root/clock_hessian` observed that all positive growth exponents are covered by uniform Brownian moments and supplied the clean bad-event L2 payment.
Input read completely and independently audited: `brownian_high_contrast_cost_polarity_20261026b.md`, `c84aa4689a90b9a46fbc0cd85a5e345d3dc3c80d` (BCP). Its audit is `brownian_high_contrast_cost_polarity_audit_20261026b.md`, `fc12049a386cdc34a8fc63d8f5c0bc6ce77a01b9`.
Status: proved Brownian analog strengthening. No stable-jump or target counterexample is asserted.

## NBC1. Statement

Retain BCP's `rho(Y,W)=|Y|^(1/3)+|W|` and its fixed positive interval radius eps_*. Let I be any nonempty closed interval contained in `[1-eps_*,1+eps_*]`. There is no continuous nonnegative cost G, C1 in Y and C2 in W off the joint origin, such that for ANY fixed beta>0 and constants 0<a_G<=b_G,

    a_G rho^beta<=G<=b_G rho^beta,                 (NBC1)
    inf_(q in I)[W G_Y+q G_WW]<=0
                                      everywhere off zero.       (NBC2)

Homogeneity is not assumed. The conclusion includes arbitrary positive beta, not only beta<2. Compared with BCP4, the strict negative rate is removed entirely.

## NBC2. Smooth near-minimizers on each compact annulus

Fix a nonzero initial point z0, a deterministic time T, outer radius R>rho0, inner radius 0<r_in<rho0, and a generator error kappa>0. The same construction as BCP4 gives a smooth globally Lipschitz q=q_(r_in,R,kappa) with values in I and

    W G_Y+q G_WW<=kappa,       r_in<=rho<=R.      (NBC3)

For clarity, at D=G_WW use the interval midpoint minus its halfwidth times tanh(nD). Its affine objective excess above the exact minimum is at most C/n, uniformly in D. Choose n to spend kappa/2. Extend the resulting continuous coefficient with values in I to be constant outside a larger annulus, and mollify positively; its uniform approximation error on the original compact, multiplied by sup|D| there, spends the other kappa/2. A singleton I requires no choice. Its positive lower bound makes sqrt(2q) globally Lipschitz after this smoothing.

The resulting ordinary SDE

    dY=W dt,    dW=sqrt(2q(Y,W))dB

is globally defined. Stop it at tau, the minimum of T, first inner hit, and first outer hit. Localized Ito and nonnegativity give

    E G(Z_tau)<=G(z0)+kappa T.                   (NBC4)

No existence theorem for a rough optimizing selector or convergence of these different smooth controls is used.

## NBC3. Uniform fixed-time moments and lower growth

Write `q_min=min I>0`, `q_max=max I<infinity`. For every predictable q in this interval, M=W-W0 is a continuous martingale with bracket at most `2q_max T`. The exponential martingale maximal inequality gives

    P(sup_(s<=T)|M_s|>u)<=2 exp[-u^2/(4q_max T)]. (NBC5)

It follows by tail integration that every fixed positive moment of sup|W| is uniformly finite, independently of the selected smooth policy. Since

    sup_(s<=T)|Y_s|<=|Y0|+T sup_(s<=T)|W_s|,

all fixed positive moments of sup rho are also uniformly finite. In particular, for this fixed T there are finite constants C_T and D_T such that

    E[G(Z_T)^2]<=C_T^2,
    P(sup_(s<=T)rho_s>=R)<=D_T/R.                (NBC6)

The second bound uses just the first moment; any fixed higher power is available. These constants may depend on T, beta, the starting point and the cost bounds, but not on r_in,R,kappa or the chosen q.

There is also a uniform large-T LOWER bound. Ito gives

    E W_T^2=W0^2+2 E integral_0^T q_s ds>=2q_min T,
    E W_T^4<=W0^4+12q_max W0^2 T+12q_max^2 T^2. (NBC7)

For T>=1+W0^2, the second line is at most C T^2. Applying Cauchy--Schwarz to `W_T^2 1_(W_T^2>q_min T)` and using the first line yields

    P(W_T^2>q_min T)>=c>0,
    E|W_T|^beta>=c_beta T^(beta/2).              (NBC8)

For example, the contribution from `W_T^2<=q_min T` is at most q_min T, so the complementary second-moment contribution is at least q_min T; squaring and dividing by the fourth moment proves the probability estimate. This argument works for every beta>0, including beta>=2.

## NBC4. Remove bad stopping events without a limit process

The bad event B={tau<T} is contained in an inner hit before the outer boundary/time T, or an outer hit by time T. BCP's uniform polarity estimate and (NBC6) therefore give

    P(B)<=C(r_in/rho0)^p+D_T/R,                  (NBC9)

where p in (0,2) and C are the fixed potential constants, independent of the control. Boundary hits exactly at T need not be counted as bad, since then G(Z_T)=G(Z_tau).

On B^c the terminal and stopped costs agree. On B discard the nonnegative stopped cost and use Cauchy--Schwarz with (NBC6). From (NBC4),

    E G(Z_T)<=G(z0)+kappa T
                +C_T [C(r_in/rho0)^p+D_T/R]^(1/2).               (NBC10)

But (NBC1) and (NBC8), for every one of these smooth controlled laws, give

    E G(Z_T)>=a_G c_beta T^(beta/2).              (NBC11)

Choose a fixed sufficiently large T so that the latter lower bound is strictly larger than G(z0). Then choose R large, r_in small and kappa small enough that the two error terms in (NBC10) are below that fixed gap. This contradicts (NBC10)--(NBC11). Equivalently one may pass through these inequalities in that order; their uniformity removes any need for a limiting process or limiting coefficient.

This proves NBC1--2 impossible. The obstruction is not merely the lack of a strictly negative homogeneous dissipation rate: a globally nonincreasing coercive power cost already conflicts with polarity and unavoidable relative Brownian spreading.

## NBC5. Scope

By BCP1, sufficiently unequal constant Brownian marginal diffusivities have their entire coadapted relative-variance interval inside the above neighborhood after scaling. Thus the nonstrict obstruction applies to that analog. Matching marginal variances allow zero relative variance and are outside this neighborhood; successful reflection/synchronous couplings are not excluded.

As in BCP5, a singular-potential Brownian argument does not control stable-jump landings on or near the joint origin. No statement here rules out a stable-jump cost, the actual signed whole-remainder policies, noncoadapted methods, or the original kinetic Holder estimate. A sigma-to-two compactness consequence would require a separate uniform generator-limit and cost-compactness proof; it is not included in this note.
