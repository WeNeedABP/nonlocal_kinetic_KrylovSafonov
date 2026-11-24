# Independent audit of TAR38

Date: 24 November 2026 UTC. Auditor: `/root`.

CANDIDATE_VERSION: `../notes/reserve_two_atom_complete_binary_enhanced_stable_bound.md`,
Git blob `9443197870f3d9825e2014edd976e887bb4e04bb`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent complete written reconstruction
of a collaborating analyst's proof, including its uniform rarity bound.
This is not formal verification. The root's earlier audit of FSR38 is a
separate dependency review, not a second independent discovery.

SCOPE_CHECKED_AND_NOT_CHECKED: the static complete binary TWO-ATOM prior,
constant physical row, arbitrary positive Gaussian covariance and isotropic
whitened physical map, all stable orders, arbitrary positive atom weights,
all separations, and genuine native receiving extensions with the declared
energy payment. No arbitrary-mixture, rough-row or native-history extension
is included.

VERDICT: NO_GAP_FOUND in the stated proper-class theorem.

## Most fragile steps reconstructed

For the color supported at z_i, R_i=s_i^m w_i K_i/P. The source value
is s_i=k/(k+chi_i), with chi_i=Acal_i/w_i. The inequalities
max(1,x^(1-p))<=(1+x)^(1-p)<=1+x^(1-p) and the exact Gaussian
affinity give max(1,M_i)<=chi_i<=1+M_i. Retaining only the second
term of the negative-power test gives, at every receiver h,

    B_i(z_i+h)/s_i^(2-m)
        >=M_i exp((1-p)(z_j-z_i)^T Gamma^(-1)h).

The exponent contains -p(1-p)|z_j-z_i|_Gamma^2/2 inside M_i; direct
Gaussian integration verifies that factor and its sign.

For the common color w_j>=1/2, M_j<=1 and therefore chi_j<=2 and
s_j>=1/3. Its actual shrink credit is bounded below on the full
half-space of marks beyond the threshold ell_j/(1-p)|b|. Integrating
out orthogonal mark coordinates yields the one-dimensional stable
measure with a fixed positive constant. The substitution
v=epsilon(1-p)|b|u gives the lower bound

    c k(p|b|)^sigma/(1+p ell_j)^sigma.

This is a genuine positive piece of the same regularized current;
BRH's separate nonnegative free-receiver piece remains unused.

At each output the Fisher score is exactly +/-theta_j b.
Because theta_j^2<=theta_j^(1-p), Gaussian affinity bounds the
Fisher by p(1-p)|b|^2 sum_i w_i s_i^2 M_i. This step remains valid
for arbitrarily rare weights and has no missing inverse mass.

For the rarity bound, write L0=log((1-rho)/rho), D=p|a|_Gamma^2.
Then the rare summand is at most

    exp(-p L0-(1-p)D/2)
       min(1,k^2 exp(-2(1-p)L0+(1-p)D)).

Below L0=D+2log(k)/(1-p), the denominator factor
(1+p ell_common)^sigma is at most C(1+D)^sigma, since p log k
is uniformly bounded for k<=c0/p. Above the threshold the second
term of the minimum is at most exp(-(1-p)L0), leaving exp(-L0)
to absorb the entire rarity polynomial. The common summand is even
smaller in L0. Thus T15 follows with exp(-3D/8), as p<=1/4.

Finally W=p|b|^2/kappa^2<=D is exactly the orthogonal-projection
inequality for Gamma^(-1/2)L/kappa. The comparison reduces to boundedness
of D^(1-sigma/2)(1+D)^sigma exp(-3D/8). It is bounded at both zero
and infinity because 0<sigma<2. QRR's exact debit is k+1, with its
factor c included. This reconstructs T1 without a Cp defect.

## Conventions and remaining scope

The positive constant in T1 scales with the chosen fixed normalization
of the stable measure. No uniformity over arbitrary rescalings of that
normalization is intended. All other claimed dependencies are as stated.
At a zero physical projection b the literal Fishers vanish and the
nonnegative global regularized comparison suffices.

The theorem does not license applying its pair-specific optimizer or
odds ratio to an arbitrary pair extracted from a larger prior. Such a
replacement changes B and s. A general lift must use the actual global
source/output/base-source joint and retain the rough-row and source
constraints. Those are still open obligations.
