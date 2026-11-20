# Independent audit of the finite tempered heat-gain theorem

Date: 20 November 2026. Reviewer: `/root/native_challenge`.
Candidate: `notes/root_finite_gaussian_action_tempered_heat_gain.md`,
exact **9e2ed469c5f29797b93a8f265f149d08d5ff6035** (FCI34), read in full.
Result: **NO_GAP_FOUND in the stated finite-channel and nonnegative
all-scale scope.** This does not certify kinetic history absorption.

The underlying FCH34 v2, exact
**1ca0462642aaafe0772c3341afc44a5672f9162f**, has my full-source/delta
audit **c1243cc7d005a0ec8bdc1ea700dbf1f17cb337a1**. At the bounded
common-carrier cap all actual pre/post Hellinger tests are finite.

For the scalar source-subtracted receiver term, put r=u'/u and
eta=1/(p+1). Direct minimization gives

    r^(-p) S'+p T r >=(p+1)T^(1-eta)(S')^eta.

Its minimizer is r=(S'/T)^eta. Thus the inequality is valid for
the actual receiving value even though that value need not attain
this unconstrained optimum. The exact finite action before its
constant subtraction is the integral of this term, and its
constant is -(p+1)E, with no omitted mean-height factor.

After the source and original observation are integrated,

    a_i T_i^(1-eta)=2^(eta-1)e^(1-eta)a_i^eta.

Forward pushing the SAME common translation channel gives G_*b_i
against the actual post-tests S_i^eta. Their product is 4^(-eta),
so AM--GM contributes the inverse factor 2^(1-eta). The factors
cancel exactly, proving FCI2. This is a lower bound for the genuine
finite action B_G+C_G, not the pre-test infinitesimal tangent.
Data processing proves its last nonnegative sign. Symmetry and
Gaussianity are unnecessary for this part, as stated.

For Gaussian convolution of ACTUAL covariance l DD^T, the generator
is (1/2)Delta_D. Differentiation of Hellinger overlap gives exactly
one eighth of int e_l times the squared score difference. The
positive observation, cap and localization make the integration
by parts legitimate; nonnegative dissipation passes to the stated
limits. The underlying original kinetic law need not have a
Lebesgue density. This verifies the normalization in FCI6--7.

Finally

    int_(l/c_-)^infinity c_a Q^(-1-a)dQ
        =(c_a/a)c_-^a l^(-a)

and Tonelli prove FCI8 with its displayed coefficient. The actual
physical branch rate c multiplies both sides once. The full B_G+C_G
has been used for this lower bound and cannot simultaneously be
counted as an additional independent reserve. The candidate keeps
that allocation and its same-base-observer limitation explicit.
