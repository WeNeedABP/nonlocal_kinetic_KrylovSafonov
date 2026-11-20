# Independent audit: original-mass entropy rectangle and its fine-face debt

Date: 2026-11-19. Reviewer: `/root/adjoint_duality`.

CANDIDATE_VERSION: `../notes/challenge_original_mass_background_entropy_rectangle.md`,
Git blob `8a5b81f5933f96e5f5bd4b48c1a191ab48f2ff2a`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the complete candidate and
reconstructed R1--R23. The exact finite-matrix Bessel source
`8a6002d80add612cf5c4febb6b79dec46162d6fd` and the earlier shift-flux
source `17c91d6757853117d5e2172c1a5c98baca459756` were already read and
independently audited by me in this window. The complete kinetic-Cauchy
source `4a9168ad1eb25196cc028315b507eab448b079a3` is my separate note,
with independent challenge audit `4078b05850304751302387eb58609d5b50a1f765`.
Read the complete subscale Cauchy payment
`d0821129d649ddee93f9388dbfb7c63505110de8` and its independent kinetic
audit `179bf97ec07b8727811f26079b2e49a7c9e50eca` before relying on it.

SCOPE_CHECKED_AND_NOT_CHECKED: the smooth/compact actual-population
physical ledger, its compact honest-source extension, the arbitrary-prior
auxiliary bounds, and the explicit point-prior divergence of the
unweighted score error. The candidate does not infer an original-law
phase density, an unweighted fine-face estimate, or an actual-law
counterexample. Its statement that the known weighted budget is
insufficient is checked; no optimality of that weight is inferred.

VERDICT: **NO_GAP_FOUND in this stated scope.** Mathematical reconstruction,
not formal verification.

## 1. The backgrounds retain the directly paid potential carrier

Pointwise log-sum for the identical unit background gives
`Phi(1+f,1+g)<=Phi(f,g)`, with the generalized entropy subtraction
terms included. Thus its integral is finite and bounded by KC's
reverse entropy. At positive h both background ratios are bounded
above and below by finite constants, while the entropy itself has
finite integral; the constant background is never integrated as a
finite population.

The common Gaussian-plus-positive-Cauchy flow annihilates constants.
Its Hessian is exactly `(1+g)|grad ell_f-grad ell_g|_B^2`.
Consequently the auxiliary integration gives R6 with the ACTUAL
background potential carrier. The kinetic metric comparison gives
the h^k factor in R7. The passive quadratic matrix perspective has
the same common evolution, giving R8 without a physical derivative
of the rough coefficient label.

## 2. Original matrix work and the three Young inequalities

R9 follows by observing the original mu equation. No equation for
g is substituted, so no Bessel transport term belongs in this
physical equation. Integrating the matrix flux once gives the exact
expression in R10. Write `s_g=grad_v ell_g`, `e=s_f-s_g` and
`grad_v g=(1+g)s_g`. Expanding gives the negative term
`-c_m int(1+g)A_h s_g.s_g` and three cross terms:

    (1+g)A_h s_g.e,
    g div A_h.s_g,
    g div A_h.e.

Two Young inequalities absorb half the elliptic negative term;
the last is bounded directly by L_v+E_v. In each coefficient term
the relevant ratio is `g^2/(1+g)<=g`. In each score term the exact
carrier is 1+g. This yields R10 with no hidden f/g comparison.

The source test contains only log(1+f) after the common observation.
The determinant of Q_R gives the stated Gaussian supremum
`C R^(-d)h^(-d(p+1))`; positive Cauchy convolution does not increase
it. This proves the logarithmic source bound R11 for bounded mass.

## 3. Tuned negative-auxiliary matrix and mass comparison

Differentiating Q_R gives its displayed positive B_R. Substituting
`kappa=1/[2(p+2)R]` yields the matrix in Section 4 exactly:
the xx entry is R h^(p+1)/2, the cross entry is
`-(p+3)h^p/[4(p+2)]`, and vv is
`-p h^(p-1)/[4(p+2)R]`. Completing the square pays one half of
the xx block and costs C_p h^k/R in the v block, proving R13.

The conditional Gaussian v covariance given x is h^p/2, independent
of R. Adding a Gaussian v variance at most h^p/2 decreases its
density by at most 2^(-d/2). The Gamma mass of these variances is
at least c m^b h^(pb) when mH^p is bounded. This pointwise Gaussian
inequality survives every common positive convolution. Since
pb=p-1=k, it gives R14, including its unit-background extension.

Using `s_f=s_g+e` then gives R15. The product c_m c_* is independent
of m, so one structural choice of sufficiently large R absorbs the
I_gv contribution. No small coefficient contrast is required.

## 4. Full Cauchy charge, source and boundary bookkeeping

The parent Cauchy lemma applies to Q_R with constants depending on
the fixed structural stretch. Its full-mark translation split gives
the displayed `h^(-1/sigma)(1+|log h|)` entropy production. The total
variation of the actual signed commutator/auxiliary weights is of
order h^(a-1), so R16 is integrable precisely under the declared
strict inequality a>1/sigma. No negative generator is assigned a
favorable entropy sign.

Combining these terms gives R17. For compact actual populations,
the proposed anisotropic transport cutoffs are legitimate: on the
velocity support |v|<=C R_cut, a spatial cutoff at R_cut^2 has
transport derivative bounded by C/R_cut. The entropy integral is
finite, so this boundary term vanishes. The actual finite signed
source remains paired with the logarithmic R11 test; true exits
are not replaced by sending states.

## 5. Fine-face sign and the limitation of the payable weight

Integrating `h^omega(partial_t-kappa partial_h)H_f` gives R18 with
the POSITIVE fine-face term `kappa h0^omega int H_f(t,h0)dt` and
the positive w' entropy term. For omega=k+theta, theta>0, R7--R8
pay the matrix errors and all other displayed sources are integrable.
The conclusion is a uniform weighted fine-face estimate.

The factor h0^omega vanishes. The candidate correctly refuses to
divide by it and claim a uniform unweighted entropy. Its baseline
Gaussian-score comparison is also correct: background Fisher is
bounded by ordinary Fisher, and ordinary Gaussian Fisher decreases
under common positive convolution. This gives the two estimates in
R20 for every finite prior, showing why their mere finiteness does
not establish an unsmoothing gain.

For a different Gaussian exponent, the comparison g>=c h^(pb)f
would charge the adverse velocity block by h^(p-1-pb). A fixed
structural stretch cannot absorb a negative exponent at zero. The
condition p>=2/sigma stated in Section 6 is therefore the correct
condition for this particular comparison-and-absorption mechanism.

## 6. Reconstructed point-prior score divergence in every dimension regime

Under the kinetic dilation `(x,v)=(h epsilon y,epsilon u)`,
epsilon=h^(1/sigma), the Gaussian becomes fixed and the Cauchy
noise is multiplied by h^(a-1/sigma), which tends to zero. Its
convolution is an approximate identity without a moment assumption.
Gaussian derivatives give locally uniform convergence of f and its
rescaled first derivatives.

The Bessel kernel origin regimes yield exactly R21. After dividing
by t_epsilon, their Gaussian convolutions and first derivatives are
uniformly bounded; Gaussian derivative widening also gives uniform
local moduli. Convolution by the vanishing Cauchy noise consequently
preserves the same local limits. For alpha<d the limit is the velocity
Riesz potential of the fixed Gaussian. For alpha>=d it is the spatial
Gaussian marginal times a constant in the conditional velocity.

These limiting velocity scores differ from the original Gaussian
score on an open bounded set. Both physical densities tend to infinity
there after restoring the phase Jacobian, so unit backgrounds do
not remove the difference. Integrating only over a compact subset
of that open set gives R22 with a strictly positive constant.

The exponents then are:

    alpha<d: t_epsilon epsilon^(-2)=epsilon^(-sigma)=h^(-1);
    alpha=d=1: epsilon^(-1)log(1/epsilon)=h^(-1)log(1/h);
    alpha>d: necessarily d=1,sigma<1, giving h^(-1/sigma).

All three are nonintegrable at zero. A constant passive matrix label
does not change this score calculation, so it is independent of
coefficient-gradient roughness. The candidate correctly confines
the example to an auxiliary prior and does not claim that the
point prior persists under the actual physical evolution.

ISSUES: no material issue found within the stated scope. The
unweighted physical-error/trace interface remains a real obligation;
the audited rectangle does not itself supply it.
