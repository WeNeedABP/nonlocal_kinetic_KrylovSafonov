# The optimized scalar-defect certificate after tolerant thinning

Date: 28 October 2026. Author: `/root/entropy_approximation`.
Status: complete auxiliary estimate and certificate obstruction; author
checked, independent review requested. No lower bound on the actual
mixed current, and no target counterexample, is claimed.

## TCC1. Setting and a scale-local bound

Use CDT4's actual tolerant thinning and the standard reflected stable
copy in SFC. The full original multiplier is A+k, with additive copied
amplitude A>0 and lambda_*<=k<=Lambda_*; set Delta=Lambda_*-lambda_*>0.
Let E={r<=|w|<=R}, where 0<r<R<infinity. The classifier F_alpha itself
is unchanged by the thinning. Assume its initial defect is at most
D alpha, its original pointwise source satisfies |g|<=H_0 alpha, and
its sharp modulus is NBM1.2 with fixed C_0. Put a=L alpha in CDT4,
where L>0 is a parameter fixed before alpha tends to zero, and set

    kappa_omega=(Delta/2)int_E omega(w)nu(dw),
    D_t=D+H_0 t+L kappa_omega t.

The actual thinned law Q obeys E_Q U_t<=alpha D_t, with U=|F_alpha-I|.
On E its variable residual coefficient survives only on the event
U>a omega(w)/2. Markov's inequality therefore yields

    Q(retained at mark w and time t)
       <=min(1,2 D_t/[L omega(w)]).                    (TCC1.1)

For a copied horizon h>0, the centered passive utility of a [0,1] color
has the uniform estimate

    |E_G delta_w^2[2F(z)m_h(z+G)-m_h(z+G)^2]|
       <=C beta_h(w),
    beta_h(w)=min(1,|w|^2 h^(-2/sigma)).               (TCC1.2)

This is FMC2's exact relative second-derivative estimate. It holds for
the actual Q prior, even when that prior is singular. A predictable
coefficient retaining I may be averaged conditionally on current phase
for this current; the utility uses the single-valued F(z). Alternatively
keep the joint (Z,I) expectation throughout. Evenness is preserved.

The baseline constant residual multiplier lambda_* has nonpositive
passive current, as MC1 or the direct posterior square identity shows.
Its complement on E^c has the usual small/large-mark bounds. Thus

    [T_Q(t,h)]_+
      <=C Delta [r^(2-sigma)h^(-2/sigma)+R^(-sigma)
                    +(D_t/L)int_E beta_h(w)/omega(w)nu(dw)]. (TCC1.3)

This is a valid bound on the actual changed law. The final term is a
scalar-defect Markov bound on the remaining inward/tolerated channel,
not a replacement of its generator by a finite-bin testing operator.

## TCC2. Full positive-horizon rectangle

For 0<epsilon<H define

    beta_(epsilon,H)(w)=int_epsilon^H beta_h(w)dh,
    B_omega(epsilon,H)=int_E beta_(epsilon,H)(w)/omega(w)nu(dw).

Integrating TCC1.3 in t and h gives

    int_0^T int_epsilon^H [T_Q(t,h)]_+ dhdt
      <=C Delta T[r^(2-sigma)epsilon^(-(2-sigma)/sigma)+H R^(-sigma)]
        +C Delta [(D T+H_0 T^2/2)/L
                             +kappa_omega T^2/2] B_omega. (TCC2.1)

Constants can absorb sigma/(2-sigma) in the integrated small-mark term.
Every parameter in this bound is fixed before alpha tends to zero;
the inequality actually holds for each admissible alpha.

The microscopic interval (0,epsilon), with epsilon=exp(-S), is paid by
NBM. Its near-binary constant is at most D+H_0 T+L kappa_omega T,
while CDT supplies its actual integrated-source and all-jump energy
premises. Keeping NBM3--NBM4's dependence on the defect constant yields

    limsup_(alpha->0) int_0^T int_0^epsilon [T_Q(t,h)]_+dhdt
      <=C T[1+D+H_0 T+L kappa_omega T]S^(-gamma),
    gamma=sigma/(2d+3sigma+2).                         (TCC2.2)

The alpha-dependent tail term in NBM vanishes with the already fixed
L,omega,E. This gives a fully explicit certificate replacing FBH's
exponential likelihood loss by a drift/defect cost.

## TCC3. Optimizing the tolerance cannot remove its scale cost

For every admissible positive tolerance omega, Cauchy--Schwarz gives

    kappa_omega B_omega
       =(Delta/2)(int_E omega nu)(int_E beta_(epsilon,H)/omega nu)
       >=(Delta/2)(int_E sqrt(beta_(epsilon,H))nu)^2.     (TCC3.1)

The product is unchanged if omega is multiplied by a positive constant.
For a fixed finite annulus the infimum is attained, up to irrelevant
normalization, by omega(w)=sqrt(beta_(epsilon,H)(w)); all its integrals
are finite. Thus TCC3.1 is the exact optimum of this particular scalar
certificate, not merely a bound for the quadratic tolerance omega=|w|^2.

Suppose H>=2epsilon and E contains the annulus

    epsilon^(1/sigma)<=|w|<=2epsilon^(1/sigma).

For h in [epsilon,2epsilon], beta_h(w)>=2^(-2/sigma) there. Hence
beta_(epsilon,H)(w)>=c_sigma epsilon. The stable measure of that annulus
equals c_(d,sigma)epsilon^(-1). Consequently

    int_E sqrt(beta_(epsilon,H))nu>=c epsilon^(-1/2),
    kappa_omega B_omega>=c Delta epsilon^(-1).           (TCC3.2)

The unavoidable displayed drift-cost term on the right of TCC2.1 is
therefore at least c Delta^2 T^2/epsilon. Taking L large removes only
the initial/source term proportional to 1/L; it does not remove this
term. Making omega smaller merely moves the cost into B_omega.

To make both outside-annulus errors vanish while epsilon decreases to
zero with fixed H, one needs r/epsilon^(1/sigma)->0 and R->infinity.
The annulus in TCC3.2 is then included for all sufficiently small
epsilon. For fixed T>0 this particular sufficient certificate cannot
approach zero. In fact its optimized drift-cost term diverges.

This is a lower bound on a term in our UPPER BOUND, not on the actual
mixed current. It does not prove that tolerant thinning, adaptive
tolerances, or a signed current argument must fail. It identifies the
precise information discarded by using only E U_t in TCC1.1.

## TCC4. Interpretation of a convex velocity strictification

A nonnegative convex velocity potential psi on the retained compact
can enforce the same sign test with omega(w)=delta_w^2 psi. The source
cost is then a times its actual collision generator. The paired-increment
rule CDT4 avoids changing F and its sharp modulus but records exactly
that cost. The quadratic choice gives a polynomial dependence on the
inner mark radius; TCC3 shows that even optimizing over all scalar
positive tolerances leaves the critical copy-scale product.

The next possible gain must use actual signed cancellation, conditional
defect distributions, or propagation over physical time beyond their
first moment. It cannot be obtained by selecting a better scalar
tolerance in this Markov-bound calculation. Neither the full target nor
the fixed-time macroscopic mixed-current problem has been resolved.
