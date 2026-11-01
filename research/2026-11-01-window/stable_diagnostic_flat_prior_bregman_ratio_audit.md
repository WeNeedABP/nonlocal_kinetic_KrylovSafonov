# Independent reconstruction of the flat-prior Bregman ratio

Date: 2026-11-01.
Reviewer: `/root/stable_diagnostic`, separate from the author
`/root/stable_diagnostic/audit_entropy`.

CANDIDATE_VERSION: `stable_diagnostic_flat_prior_bregman_ratio.md`,
FBR1--FBR6, read in full after the author's completion message.
Frozen source Git-blob hash: `fbea4c0b47b72de150a9edadb52b9df0ee491c86`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent mathematical
reconstruction. The reviewer derived the Gamma/Beta evaluation
separately and checked the finite-prior approximation in the final
written note. No formal verification or numerical certificate.

SCOPE_CHECKED_AND_NOT_CHECKED: The exact auxiliary Gaussian heat
comparison ratio, finite strictly positive probability priors,
nonnegative bounded color conversion, dimension asymptotic, and
finite-upper-q/high-frequency coarse-error consequence. No claimed
positive universal lower bound is checked because none is supplied.
No kinetic target counterexample or full target proof is asserted.

VERDICT: NO_GAP_FOUND within the stated auxiliary scope.

## Reconstructed fragile calculation

For normal codimension c and `beta=alpha+c/2`, the stable conditional
clock at normal radius z is inverse Gamma. Its Laplace transform
gives `f(z)=E exp[-z^2/(4U)]`, `U~Gamma(beta,1)`. The direct jump
energy after minimizing the normal color extension is

    E=2^alpha Gamma(beta)/Gamma(c/2) k^(2alpha)
                integral_0^infinity z^(-1-2alpha)(1-f(z)^2)dz.

Introduce independent U,V. Tonelli applies because the integrand is
nonnegative. The radial integral gives

    I=Gamma(1-alpha)/(2alpha) 4^(-alpha)
                                      E(1/U+1/V)^alpha.

With `S=U+V`, `W=U/S`, independence and Gamma/Beta integration yield

    E(1/U+1/V)^alpha
      =Gamma(c+alpha)Gamma(c/2)^2
                              /[Gamma(c)Gamma(beta)^2].

Every required moment is finite because `beta-alpha=c/2>0`.
The independently computed loss is
`L=Gamma(1-alpha)k^(2alpha)/(2alpha)`. Thus

    E/L=2^(-alpha)Gamma(c+alpha)Gamma(c/2)
                                  /[Gamma(c)Gamma(c/2+alpha)],

exactly FBR2. In particular `c=1,alpha=1/2` gives
`E/L=pi/(2sqrt(2))`, and `c=2` gives `3/(2sqrt(2))`.
No Bessel-product integral or uninspected external theorem is used.

## Probability-prior and bounded-color passage

The infinite flat prior is only an intermediate calculation. For
`m_(R,epsilon)=g_(R^2)(x)g_(epsilon^2 I_c)(y)`, the proposed r is
uniformly bounded and globally Lipschitz for fixed k,c,alpha.
The condition `beta>1/2` ensures the radial derivative stays bounded
at zero; it decays at infinity. Smooth approximation with a common
Lipschitz constant is available by ordinary convolution.

Normal conditional expectations converge in L2 to the constant one
as epsilon tends to zero. The tangential Gaussian posterior is
explicit, and its phase discrepancy from `cos(kx)` has mean-square
size tending to zero as R tends to infinity. Gaussian phase averaging
gives the factor 1/2 in both limiting energies. Independence of normal
and tangential coordinates justifies multiplying those limits.

The common domination `0<=L_q,B_q<=J_q<=C min(q,1)` follows from
the bounded Lipschitz color and Gaussian displacement variance.
It is integrable against `q^(-1-alpha)dq` precisely for `0<alpha<1`.
Thus the full stable integral limit is justified, including both q
endpoints. Replacing r by `(1+r)/2` multiplies both B and L by 1/4
and makes the numerator positive with ratio in [0,1].

## Coarse-error conclusion

For a fixed upper q cutoff Q, changing variables `u=k^2q` shows that
the truncated energies scale as `k^(2alpha)` and approach the full
ratio as k tends to infinity. One chooses the finite Gaussian-prior
approximation AFTER fixing each k. Therefore a mass-only additive
coarse error, with coefficient independent of k and the prior, cannot
repair a gain coefficient larger than the displayed ratio.

This is a rigorous upper bound on any admissible gain constant in
the specified ambient dimension. The construction retains a strictly
positive ratio at each fixed c and does not refute existence of a
smaller positive structural coefficient.
