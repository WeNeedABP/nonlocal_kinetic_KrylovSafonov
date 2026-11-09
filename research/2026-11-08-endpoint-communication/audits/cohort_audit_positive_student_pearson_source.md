# Independent audit of the positive Student Pearson source

Date: 2026-11-09 UTC. Reviewer: `/root/cohort_decoder`.
Candidate: `notes/positive_student_pearson_source_and_receiving_row.md`.
Audited corrected blob: `b977412115d5499523cc2c73fcad1b98b5ebd48a`.
Original reviewed blob: `40682b997fa72beae83a64977d3e833b279f8ad6`.

**NO_GAP_FOUND in the corrected kernel, source, full receiving-action
and stated scale-generator scope.** The first version had the sign
of the linear receiving-row covariance reversed in PSR20. Root and
this reviewer independently identified it. Version 2 changes that
term to +2h Delta b and the completed square to
(Delta b-h/(bar eta+c_s))^2. The positive covariance remainder is
unchanged. The original bytes are retained in the candidate's
versions directory.

The complete candidate and corrected formula were read. I also
read the complete LAR representation and previously independently
audited BYR. The actual-source construction is the same strict-prefix
CSP mechanism checked in that audit; no receiving row is substituted
for the physical law.

## 1. Primary formula and the exact positive mixture

I opened Ismail's publisher PDF, including its introduction and the
Stieltjes inversion argument in Section 4:

<https://doi.org/10.4153/CJM-1977-119-5>.

The extracted general display has ambiguous symbols, so I additionally
checked the precise index, sign and constant of the special case from
its boundary jump, using the primary DLMF connection and cross-product
formulas:

- <https://dlmf.nist.gov/10.27.E8>;
- <https://dlmf.nist.gov/10.5.E2>.

Put F(z)=K_a(sqrt z)/(sqrt z K_(a+1)(sqrt z)), a=sigma/2>0.
At z=-u^2+i0 the connection formula gives

    F(-u^2+i0)=H_a^(2)(u)/[u H_(a+1)^(2)(u)].

The Wronskian cross-product therefore gives

    Im F(-u^2+i0)
       =-2/[pi u^2(J_(a+1)(u)^2+Y_(a+1)(u)^2)].

The Stieltjes inversion in Ismail's proof thus has density exactly
2/[pi^2 t(J_(a+1)(sqrt t)^2+Y_(a+1)(sqrt t)^2)].
The zero-free right half-plane and endpoint growth needed for this
representation are the ones checked in that proof. In the present
a>0 case F has a finite limit at zero and vanishes at infinity;
no additional zero atom or constant term occurs. This independently
checks PSR4 rather than trusting the uncertain extraction of (2.1).

Multiplication by 2a and the change t=u^2 give precisely the
weight 8a/[pi^2 u^3(J_(a+1)^2+Y_(a+1)^2)] in PSR5.
The probability normalization follows from monotone convergence
and gamma(0)=1. The latter also follows directly from the ratio
of the two normalized Student characteristic functions at zero.
At a=1/2 the weight becomes 2/[pi(1+u^2)] and its Yukawa mixture
has multiplier 1/(1+q), providing a separate constant check.

Each mixed Yukawa density is positive and has mass one. Tonelli
therefore produces an ordinary radial probability Gamma_H in
every dimension. Its Fourier transform is the ratio gamma, so
p_H^+*Gamma_H=p_H^0 follows without an unproved characteristic-
function positivity assertion.

## 2. Near and far tails, gradients, and multiplier bound

The primary small-argument formulas in
<https://dlmf.nist.gov/10.7> and the large-argument expansions in
<https://dlmf.nist.gov/10.17> give
omega(u) comparable to u^(sigma-1) near zero and to u^(-2)
at infinity. The nonzero Wronskian excludes a common zero of J
and Y; continuity fills the intermediate compact range. These are
two-sided comparisons for fixed sigma, not uniform statements as
sigma approaches an endpoint.

For H=1 and U(r)=Y_1(r), the radial change of variables gives

    Gamma_1(r)=r^(-d-1)int omega(z/r)z^d U(z)dz.

For large r, the global upper bound omega(u)<=C u^(sigma-1)
gives the r^(-d-sigma) upper bound, and restriction to z in [1,2]
gives the matching lower bound. For d>1 and small r, the global
bound omega(u)<=C u^(-2) instead leaves the finite moment
int z^(d-2)U(z)dz. Its finiteness can be checked directly by the
Gaussian mixture: the d-dimensional Gaussian negative first moment
is finite for d>1, and the mixing integral of t^(-1/2)e^(-t) is
finite. Restriction to z in [1,2] gives the matching lower bound.
For d=1 the exact U(r)=exp(-r)/2 yields the logarithm by integration
over 1<=u<=1/r. This verifies all three cases of PSR10.

After differentiating, the corresponding formula has factor
r^(-d-2) and integrand omega(z/r)z^(d+1)|U'(z)|.
The two global omega bounds leave exactly the finite integrals
int z^(d-1)|U'| and int z^(d+sigma)|U'|. The first is finite by
integration by parts when d>1, and equals U(0)=1/2 when d=1.
The second is finite by the positive Yukawa moment. This proves
PSR11 and justifies the differentiations at nonzero radius.

Scaling now gives the exterior relative gradient bound and
int_(|w|<=H)|w||grad Gamma_H(w)|dw<=C. Positivity and the
near/far comparisons give the lower bound c_D H^(-d) on every
fixed punctured ball of radius DH. The comparison constant is
allowed to depend on D.

Finally, the integral representation
<https://dlmf.nist.gov/10.32.E9> implies K_(a+1)(q)>=K_a(q)
for q>0 and a>0. Thus q gamma(q)<=2a=sigma, as claimed.
The full stable domination follows separately from PSR10,
including the small-mark singularity. For sigma<=1 Gamma_H has
no required first moment; the original observation p_H^+ still
has one and supplies the finite commutator flux.

## 3. Pearson flux and the genuine added source

The ratio of the normalization constants in the two Student
densities is (d+sigma)/sigma. Hence

    (H^2+|w|^2)p_H^+(w)/(d+sigma)=(H^2/sigma)p_H^0(w).

Direct differentiation gives grad q_H=-w p_H^+ with the displayed
sign. Convolution with any common phase prior therefore yields
M_i=-(H^2/sigma)grad_v G_i and the same STP transport term
-2int(M_1-bM)grad_x b. The physical law remains unchanged by
this observation identity.

The source c_s H^(-sigma)Gamma_H is a true subchannel of the
original native row when c_s is small. The strict-prefix doubling
construction adds exactly that channel after thinning the doubled
flags; the finite prefix has a deterministic finite source clock.
At a critical varying scale the bounded stable characteristics
permit CSP's projective terminal extension. Native drift is paid
by the direct symmetric pairing and the original curvature margin,
not by a terminal likelihood transfer. These statements hold at
every sigma in (0,2). Large jumps of a finite-rate channel do not
require their first absolute moment.

At the observed P the source is exactly the common Markov channel
Gamma_H. Its information contribution is -c_s H^(-sigma)D_Gamma.
Conditional orthogonality gives D_Gamma=r_G-r_P+R_G, with the
true receiving posterior. No approximate birth comparison is used.

## 4. Full receiving action and the repaired covariance square

For the outer LAR remainder, nu(w) on |w|>=epsilon H is bounded
by C_epsilon H^(-sigma)Gamma_H(w). In the near region d>1 the
ratio is bounded by a multiple of (H/|w|)^(1+sigma); the cutoff
supplies a finite constant. The d=1 logarithm only improves that
comparison. In the far region the densities have the same stable
tail order.

The Laplace remainder has density bounded by

    C epsilon^(-1-sigma)H^(-1-sigma)
                         |w|^(1-d)exp(-|w|/(epsilon H)).

The near comparison with Gamma_H is immediate from PSR10; in
the far comparison the remaining polynomial times the exponential
is bounded. Thus both nonnegative remainders admit the same
finite mark law, with even coefficients 0<=eta_i<=C_epsilon.
The common stable floor, both color-dependent receiving rows,
and the entire original outer action are retained.

To check the repaired sign, put d_b=b(z+w)-b(z). Then

    sum_i P_i eta_i[(2i b'-b'^2)-(2i b-b^2)]
       =P[2b(1-b)(eta_1-eta_0)d_b-bar eta d_b^2].

This is +2h d_b with the candidate's definition of h. Adding
the true common source replaces bar eta by bar eta+c_s in the
quadratic part. Completing the square gives

    -(bar eta+c_s)[d_b-h/(bar eta+c_s)]^2
                      +h^2/(bar eta+c_s),

exactly as corrected in version 2. The last positive term has not
been paid by identifying the mark law. Its generic critical upper
bound remains an obstruction, as the candidate states.

## 5. Positive scale generator and the order restriction

Differentiating q^(a+1)K_(a+1)(q) gives
H partial_H log p_H^+-hat=-q^2 gamma(q)/sigma.
The positive density j_H in PSR22 has precisely this symbol:

    (1/sigma)int omega(u)u^2
                         [(1+q^2/u^2)^(-1)-1]du
                       =-q^2 gamma(q)/sigma.

Tonelli is justified on the nonnegative cosine deficit. Applying
the same radial mixture estimates with the extra u^2 gives the
near order H|w|^(-d-1) and the far order
H^(sigma+2)|w|^(-d-sigma-2). These are a legitimate Levy density
and verify PSR24.

The near comparison with H^sigma nu is equivalent to
(|w|/H)^(sigma-1)<=C. It holds for sigma>=1 and fails for
sigma<1 as w tends to zero. The far comparison always holds.
Thus the stated restriction in PSR25 is necessary, not cosmetic.
When it holds, multiplication by H'/H consumes at most
C H'H^(sigma-1) of a stable floor. For the stated critical or
logarithmically narrower increasing scales this is uniformly
small with epsilon. The scale subtraction and its physical-row
scope are preserved. At sigma<1 its positivity identity remains
valid but this particular stable-floor absorption is unavailable.

The completed result is therefore exactly the one claimed: a
positive Pearson receiving channel with full-tail control and an
exact common finite mark law for the observed full action. The
remaining receiving-row covariance still needs a separate native
temporal estimate.
