# The actual reset scale can track the lowest Fourier feature

Date: 2026-10-26. Author: `/root/clock_hessian`.
Provenance: `/root` proposed the scaled physical reset interval below after reading JRC/MRR; the present author reconstructed the multiplier summation and the rate conversion. This is a separate strengthening, leaving the frozen inputs intact.
Status: proved scoped extension; independent audit requested.

Inputs read in full: JRC, `correlated_joint_riesz_code_reset_obstruction_20261026b.md`, d857d21084d4e31646cac5f35e153e2a8e6352ae; MRR, `moving_resonance_riesz_reset_budget_20261026b.md`, 1ce481fe745790989402bd066086f72cf08ea47b. Retain their one fixed epsilon torus, global unstopped actual common Markov law, original all-jump generator, and finite uniform-increment reset decomposition. Set sigma=2s in (0,2).

## SFC1. Scaled original component and its exact multiplier

Let n_*>0 be a lower bound for every first Fourier frequency or vector norm under consideration. Choose a deterministic L>=1 and

    P=2pi L epsilon/(n_* T),
    gamma=lambda 2^(-1-sigma)P^(-sigma).

As in JRC, the original kernel dominates the rate-gamma uniform increment on [P,2P]. The residual uses the original compensation with the finite removed drift adjustment, so all other original jumps remain. There is no scaling or replacement of the original kinetic path.

For theta=r/T, a torus mode (k,l) has reset multiplier of modulus

    |sinc(pi (L/n_*)[theta k-(1-theta)l])|.

The possible phase factor from the interval center has modulus one. The physical rate is therefore

    gamma=c_(lambda,sigma) [n_* T/(L epsilon)]^sigma.    (SFC1)

## SFC2. Axial-digit families: the true lowest-feature clock

Use the paired axial products of JRC, with n_j>4 sum_(i<j)n_i and n_1>=n_*. For a nonzero Fourier mode whose largest active digit is j, JRC's central-age geometry gives

    |theta k-(1-theta)l|>=n_j/6,
                     1/3<=theta<=2/3.

Consequently its squared multiplier is at most

    C n_*^2/(L^2 n_j^2).

The total squared coefficient mass in this largest-digit class is exactly eta^2(1+eta^2)^(j-1). Since n_j>=4^(j-1)n_*, Parseval gives

    ||R_r p_±-1||_2^2<=C eta^2/L^2                 (SFC2)

uniformly in the digit count, central age, phases, and allowed arrays. For actual priors within delta TV, the reset pair distance is at most

    q=2delta+C eta/L.

Choose L as a fixed sufficiently large structural constant so that q is small. The original reset-TV ledger on any central interval of length Delta then gives, whenever final phase separation is at least 1-e and e+q<=1/2,

    [n_* T/epsilon]^sigma Delta<=C e.             (SFC3)

For Delta=T/3 this is the lowest-feature intrinsic clock

    n_*^sigma T^(1+sigma)epsilon^(-sigma)<=C e.

It strengthens the prior fixed-reset conclusion. Large n_* is not needed merely to make the reset image close to Haar: L performs that role while the larger original reset rate retains n_*^sigma.

## SFC3. Oriented products and a finite refresh schedule

For z=(k,l) nonzero put A=L/n_* and D(theta)=theta(k+l)-l. Suppose |z|>=c n_* with fixed c>0. The scaled version of MRR2 is

    integral_(1/3)^(2/3) sinc^2(pi A D(theta))dtheta
                                  <=C_c/(A|z|).  (SFC4)

If |k+l|>=|z|/10, substitution u=A D and the finite integral of sinc squared prove the estimate. Otherwise |D|>=c_0|z| throughout the central interval. Its integral is bounded by C/(A^2|z|^2), which is at most C_c/(A|z|) because A|z|>=cL>=c. This addresses the nonresonant case even when A<1.

For strongly lacunary vector products, every largest-digit-j support mode has norm at least 3|q_j|/4, with |q_1|>=n_*. The exact squared mass is (eta^2/2)(1+eta^2/2)^(j-1). Hence

    (1/T) integral_central ||R_r p_±-1||_2^2dr
                                      <=C eta^2/L.

With J deterministic orientation segments the same upper bound summed over segments is C J eta^2/L. Time-dependent phases incur no new factor. Thus the average reset-pair distance for delta-close actual priors is

    q_bar<=2delta+C eta sqrt(J/L).                 (SFC5)

Choosing L=L_0 J with a sufficiently large fixed L_0 yields q_bar small and gives

    [n_* T/(J epsilon)]^sigma Delta<=C e           (SFC6)

on the full central interval Delta=T/3, provided terminal separation is at least 1-e and e+q_bar<=1/2. Equivalently n_*^sigma T^(1+sigma)/(J epsilon)^sigma<=C e. This sufficient estimate is not asserted optimal in J.

## SFC4. Scope

The common scale n_* is a deterministic lower bound over the complete interval being estimated. It is not chosen adaptively from a hidden label or a realization of the phase. Varying arrays or their first frequencies is allowed only with the same fixed underlying quotient and this common lower bound. The original reset kernel and rate stay fixed throughout the corresponding ledger.

The note does not address changing real lift cells, nonperiodic coefficients, physical killing that destroys the quotient, or general correlated phase priors. It proves neither a refresh cost nor the exact target. It removes an artificial scale loss in the existing specified-family bounds.
