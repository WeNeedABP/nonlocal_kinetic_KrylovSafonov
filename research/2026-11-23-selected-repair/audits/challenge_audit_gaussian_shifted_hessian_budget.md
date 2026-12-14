# Audit of the Gaussian-averaged shifted Hessian budget

Date: 23 November 2026 UTC. Reviewer: `/root/proof_frontier`.

Exact source: `../notes/root_gaussian_averaged_shifted_hessian_budget.md`,
Git blob **b0047f89150fcaa3c35c8baf8fcbabf84549ba54** (GSH37).

Verdict: **NO_GAP_FOUND in the stated uniform Gaussian-shifted covariance
and negative-Hessian bounds**. No defective coercivity is inferred.

I read the entire source and reconstructed the relative-entropy proof.
The original unshifted posterior-root negative-Hessian observation was
my contribution in messages; its extension to the genuinely shifted
weight and the KL argument are the root's new work. This overlap is
disclosed rather than presented as independent origin of H7.

## 1. Entropy identity and signs

For compactly supported mu, change variables in the equal-mass
relative entropy to obtain

    D(h)=int P(x)[log P(x)-log P(x+Lh)]dx.

Its second derivative is therefore exactly

    D_h^2 D(h)=-int P_h(y)L^T D^2 log P(y)L dy.

The sign in H4 is correct. Translation leaves the self-entropy term
constant; compact support gives Gaussian tails and polynomial bounds
needed for differentiation. The joint source/noise comparison retains
the same source label and shifts only the Gaussian. Forgetting the
label reduces relative entropy and gives

    0<=D(h)<=M h^T Q h/2,
    Q=L^T Gamma^(-1)L.

This argument works with equal finite masses; no normalization factor
has been lost. H5 follows by adding M tr Q to the negative entropy
Laplacian.

## 2. Gaussian integration by parts is uniform in the variance

For W~N(0,r I_d), Gaussian integration by parts gives

    E Delta D(W)=E[(|W|^2/r^2-d/r)D(W)].

The nonnegative first term can be dropped. The quadratic upper
bound for D then gives

    E Delta D(W)>=-(d/r)E D(W)
                 >=-(d/2)M tr Q.

The second inequality has the correct direction because its
coefficient is negative. Substitution in H5 proves precisely
M(1+d/2)tr Q, independently of r. A smooth cutoff in h followed
by the quadratic entropy bound justifies the integration by parts
even without first proving a pointwise bound for Delta D.

For general finite mu, compact truncations have masses converging to
M. Gaussian densities and derivatives converge locally uniformly,
and the positive density makes the logarithmic Hessian converge
locally. The integrand P_h tr(L^T C_P L) is nonnegative. Fatou
over h,y therefore gives the claimed bound without a source moment
or finite differential entropy. This passage is applied to the
nonnegative covariance expression, not to separate signed entropy
derivatives.

## 3. Actual posterior root and spectral negative part

For f=(A/P)^(p/2), direct differentiation gives H7. Equivalently,
in whitened coordinates,

    D^2 f=(p/2)f(C_A-C_P)
             +(p^2/4)f d tensor d,
    d=grad log(A/P).

Both C_A and the last matrix are positive semidefinite. Hence
D^2 f>=-(p/2)f C_P. Since 0<=f<=G_max^(p/2), this implies
the stated trace bound for the spectral negative part after applying
L. No false monotonicity of the matrix negative part is needed:
if X>=-Y with Y>=0, the sum of negative eigenvalues of X in
absolute value is at most tr Y by testing the negative spectral
projection.

Combining that pointwise inequality with the shifted covariance
bound gives H8 exactly. The floor need only make the colored
measure nonzero; no quantitative lower floor or exponential
density-ratio bound occurs. Heavy priors are allowed by the same
truncation argument.

## 4. Limitation retained

The result is a Gaussian average of a shifted L1 negative-curvature
budget. It is not a pointwise shift estimate, a positive-Hessian
bound, or a comparison of the actual receiving/current copy. A
Taylor integration at variance of order 1/(p kappa^2) can still
multiply the Cp bound by that variance. The resulting order-one
error is explicitly left unresolved in the source. No correction is
requested.
