# A strict arbitrary-prior heat gain in one dimension

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: candidate auxiliary theorem; independent audit requested.
Full stable q integration is essential in the theorem. The kinetic
target, actual terminal-weight comparison, and cutoff debt remain open.

## ODG1. Statement

Let `0<alpha<1`, and let `G_q` denote Gaussian convolution of covariance
`q` on the REAL LINE. Let m be any finite positive measure, r a bounded
measurable real function, and `n=m r`. Assume the total stable direct
jump energy `J_int=integral q^(-1-alpha)J_q dq` defined in ODG5 is
finite. Define the quadratic-perspective
heat loss and reverse Bregman change by

    L_q=integral m r^2-integral m_q r_q^2,
    B_q=integral m_q(r_q-r)^2,
    m_q=G_qm, r_q=G_q(mr)/m_q.

There is `delta_alpha>0`, independent of m,r, such that

    integral_0^infinity q^(-1-alpha)B_q dq
       >=delta_alpha integral_0^infinity q^(-1-alpha)L_q dq. (ODG1)

The same conclusion holds for the logarithmic entropy perspective,
with its corresponding heat loss and reverse Bregman difference,
when `0<=r<=C<infinity` and the underlying QUADRATIC total jump
energy J_int is finite. The resulting logarithmic integrals may
be infinite and are interpreted via nonnegative representations.
No Gaussian or invariant
prior is assumed. Singular finite priors are permitted in the
quadratic statement, with the raw field r specified everywhere.

The proof supplies `delta_alpha=lambda_(alpha,c)^(-1)-1`, where c>0
is any sufficiently small number satisfying

    lambda_(alpha,c)
      =E[(G_c |.|^alpha)(Z)^2]/E|Z|^(2alpha)<1,
    Z~N(0,1).                                          (ODG2)

## ODG2. Reduce to one pointwise estimator inequality

For a prior m, posterior conditional expectation minimizes mean square
error. Therefore the universal estimator `G_(c q)r(Y)` gives

    L_q<=integral m(dx) G_q[(r(x)-G_(c q)r)^2](x).       (ODG3)

At each x subtract r(x) and translate x to zero, writing
`f(y)=r(x+y)-r(x)`. Constants are preserved by G. It suffices to
prove the pointwise inequality

    R_c(f):=integral_0^infinity q^(-1-alpha)
                                  G_q[(G_(c q)f)^2](0)dq
       <=lambda_(alpha,c)
            integral_0^infinity q^(-1-alpha)G_q[f^2](0)dq
       =lambda_(alpha,c)J(f).                          (ODG4)

All quantities are nonnegative. No prior occurs in ODG4.

## ODG3. Positive homogeneous kernel and its exact Schur coefficient

The following calculation works in any dimension d>=1. Put

    w_alpha(y)=integral_0^infinity q^(-1-alpha)g_q(y)dq
                 =C_(d,alpha)|y|^(-d-2alpha),

    K_c(y,z)=integral_0^infinity q^(-1-alpha)
                  integral g_q(u)g_(c q)(y-u)g_(c q)(z-u)du dq.

Then `J(f)=integral w_alpha f^2` and
`R_c(f)=integral integral K_c(y,z)f(y)f(z)dy dz`, initially for
compactly supported test functions with finite J. The kernel is
nonnegative, symmetric, rotationally invariant, and satisfies

    K_c(a y,a z)=a^(-2d-2alpha)K_c(y,z), a>0.

With `phi(y)=|y|^alpha`, homogeneity and rotation imply

    integral K_c(y,z)phi(z)dz
                     =lambda_c w_alpha(y)phi(y), y!=0. (ODG5)

The integral is finite: after conditioning on y, the q integrand
has a Gaussian small-q cutoff for y!=0 and an integrable
`q^(-1-d/2-alpha/2)` upper tail. Thus this is an actual finite
ground-state identity, not only dimensional notation.

The coefficient in ODG5 is EXACTLY

    lambda_c=E[(G_c phi)(Z)^2]/E|Z|^(2alpha),
    Z~N(0,I_d).                                        (ODG6)

To verify the normalization without divergent homogeneous integrals,
multiply ODG5 by
`phi(y)[exp(-epsilon|y|^2)-exp(-|y|^2)]`, with `0<epsilon<1`, and
integrate y. On the kernel side use independent standard Gaussians
`Z_0,Z_1,Z_2`, so `Y=Z_0+sqrt(c)Z_1`, `Z'=Z_0+sqrt(c)Z_2`.
Scaling out q gives

    integral_0^infinity dq/q E[|Y|^alpha|Z'|^alpha
                    (exp(-epsilon q|Y|^2)-exp(-q|Y|^2))]
      =log(1/epsilon) E|Y|^alpha|Z'|^alpha
      =log(1/epsilon) E[(G_c phi)(Z_0)^2].

Tonelli applies; the elementary q integral is `log(1/epsilon)`
almost surely. The weight side similarly equals
`lambda_c log(1/epsilon)E|Z_0|^(2alpha)`. This proves ODG6.

Finally, the weighted inequality

    2f(y)f(z)<=f(y)^2 phi(z)/phi(y)
                              +f(z)^2 phi(y)/phi(z)

and ODG5 give `R_c(f)<=lambda_c J(f)`. Absolute-kernel domination
justifies passage from test functions to every f with finite J;
if J is infinite the inequality is interpreted in the extended sense.
This proves ODG4 with its displayed coefficient.

## ODG4. In dimension one the coefficient is strictly below one

Now take `d=1`, `phi(x)=|x|^alpha`, and
`F_c=G_c phi`, `b(c)=integral gamma(x)F_c(x)^2 dx`, where gamma is
the standard Gaussian density. At c>0, differentiating the heat
convolution and integrating by parts against gamma gives

    b'(c)=integral gamma F_c F_c''
          =-E_c+integral gamma x F_c F_c',
    E_c=integral gamma |F_c'|^2.                        (ODG7)

The factor is correct for covariance-c heat: `partial_c F_c=F_c''/2`
and the derivative of its square cancels that half.

If `alpha>1/2`, the derivative `phi'=alpha sign(x)|x|^(alpha-1)`
lies in `L2(gamma)`. Gaussian convolution converges in that weighted
space; this also follows directly by splitting near zero and using
`|F_c'(x)|<=C_alpha(|x|+sqrt(c))^(alpha-1)` for `0<c<=1`.
Consequently

    b'(0+)
      =-alpha^2 E|Z|^(2alpha-2)+alpha E|Z|^(2alpha)
      =alpha(alpha-1)E|Z|^(2alpha-2)<0.                 (ODG8)

The last equality uses Gaussian integration by parts,
`E|Z|^(2alpha)=(2alpha-1)E|Z|^(2alpha-2)`.

If `0<alpha<=1/2`, pointwise convergence of `F_c'` away from zero
and Fatou give `E_c->infinity` as c decreases to zero. On the other
hand `F_c(x)<=C_alpha(1+|x|^alpha)` for c<=1, so

    integral gamma x^2 F_c^2<=C_alpha,
    b'(c)<=-E_c+C_alpha sqrt(E_c)->-infinity.            (ODG9)

Thus for every `0<alpha<1`, `b'(c)<0` on some interval `(0,c_alpha)`.
Also `b(c)->b(0)=E|Z|^(2alpha)` by dominated convergence. It follows
that `0<lambda_(alpha,c)=b(c)/b(0)<1` for any sufficiently small c>0.
This proves the strict coefficient asserted in ODG2.

## ODG5. Close the arbitrary-prior quadratic and logarithmic comparisons

Integrate ODG3--4 against m and use the exact orthogonality identity

    J_q:=integral m(dx)G_q[(r(x)-r)^2](x)=L_q+B_q.

Then

    L_int<=lambda_c J_int=lambda_c(L_int+B_int),

which is ODG1 because the stated finite-J assumption permits this
algebra. If L is finite and J infinite, B is infinite by the exact
nonnegative identity and the inequality is also immediate. The case
`L=J=infinity` is NOT concluded from `infinity<=lambda*infinity`.
A full form-domain extension would require a separately justified
approximation; none is asserted here.

For logarithmic perspective, the exact identity

    n log(n/m)-n+m
      =integral_0^infinity [a/(1+a)^2]
                                  (n-m)^2/(n+a m)da

expresses its loss and reverse Bregman term as positive integrals
of quadratic-perspective losses and remainders. For each a the pair
`(n-m,n+a m)` evolves under the same heat, and the coefficient in
ODG1 is independent of that pair and of a. Integrating proves the
logarithmic comparison by Tonelli. More explicitly, suppose `0<=r<=C`
and the ORIGINAL quadratic J is finite. The transformed ratio is
`u_a=(r-1)/(r+a)`, with Lipschitz constant at most `(1+a)/a^2` on
`[0,C]`, and the transformed denominator is `(r+a)m<=(C+a)m`.
Its total quadratic jump energy is at most

    (C+a)[(1+a)/a^2]^2 J_int<infinity

for every fixed a>0. Thus every transformed pair is inside the
proved finite-energy domain. Integrating their nonnegative losses
and Bregman remainders proves the logarithmic comparison, including
possible infinite logarithmic integrals, without infinity subtraction.
Bounded ratios alone do NOT imply the required original quadratic
fractional energy. The weaker alternative assumption of finite
logarithmic J also works directly through its representation.

## ODG6. What a finite upper clock cutoff costs

The proved estimator inequality uses ALL q>0. For a cutoff Q, it
implies only

    B_(0,Q)>=delta_alpha L_(0,Q)-J_(Q,infinity).         (ODG10)

Indeed `L_(0,Q)<=R_(0,Q)<=R_all<=lambda_c J_all` and
`J_(0,Q)=L_(0,Q)+B_(0,Q)`. The tail term in ODG10 has coefficient
one after dividing by lambda_c. For a bounded quadratic color
`|r|<=M`, the elementary estimate gives

    J_(Q,infinity)<=4 M^2 mass(m) Q^(-alpha)/alpha.      (ODG11)

If the physical ratio bound is `M=1/h`, this is potentially expensive.
No h-uniform payment has been proved. For logarithmic entropy a
mass-only tail bound is not automatic when ratios can vanish.
Retain the exact tail debt or supply a separate observation/source
estimate before using a truncated-clock conclusion.

The theorem concerns common Gaussian smoothing of one actual pair
in its stated finite-production domain. An application at fixed
positive observation width must verify that domain before removing
the observation; the extended infinite-production case is not
silently included.
Moving future-clock terminal weights can produce a different incoming
pair at each q. ODG1 alone does not identify that pair with `G_q M`.
This interface and the kinetic space/time limits remain unresolved.

## ODG7. Why this estimator cannot supply a general-dimensional proof

For d>=2, `phi(y)=|y|^alpha` is strictly subharmonic in the
distributional sense:

    Delta phi=alpha(alpha+d-2)|y|^(alpha-2)>0.

The right side is locally integrable. Hence `G_c phi>phi` for every
c>0, so ODG6 gives `lambda_c>1`. The same positive-kernel argument
still holds, but it does not contract.

This is a genuine obstruction to this PARTICULAR universal estimator,
not merely an inconclusive upper bound. For `beta>alpha` approaching
alpha, use bounded fields

    f_beta(y)=1-exp(-|y|^beta), f_beta(0)=0.

For small q, Gaussian scaling gives uniformly for beta near alpha,

    G_q f_beta^2(0)
        =q^beta E|Z|^(2beta)+O(q^(3beta/2)),
    G_q[(G_(c q)f_beta)^2](0)
        =q^beta E[(G_c |.|^beta)(Z)^2]+O(q^(3beta/2)).

The stable integral of the leading term is its coefficient divided
by `beta-alpha`; all remainders and the q>=1 tails are bounded
uniformly. Therefore the integrated estimator-risk/direct-risk ratio
tends to `lambda_(alpha,c)>1`. Smooth bounded versions follow by
replacing `|y|^beta` with
`(|y|^2+epsilon^2)^(beta/2)-epsilon^beta` and then letting epsilon
decrease to zero at fixed beta. Dominated convergence follows from
the common bound by `min(|y|^beta,1)` and finite J at beta>alpha.

Thus no coefficient below one can hold pointwise in x for this
Gaussian-smoothed universal estimator in dimensions d>=2. The
Bayesian posterior may nevertheless do much better: a prior atom
at x=0 has zero posterior variance. This countertest does not
refute the arbitrary-prior Bregman comparison itself.

## ODG8. The proved one-dimensional gain is fiberwise in any ambient dimension

Let e be any fixed nonzero vector in `R^N`, and let
`G_q^e f(z)=E f(z+sqrt(q)Z e)` with scalar standard Gaussian Z.
Disintegrate an arbitrary finite prior m over the orthogonal projection
onto `e^perp`. The observation leaves that transverse coordinate
unchanged; on every fiber it is precisely a one-dimensional heat
observation, with a harmless q rescaling by `|e|^2` if unit coordinates
are used. Conditional numerator and denominator remain the SAME
pair on each fiber.

Fubini and the disintegration theorem identify the full L, B and J
with the corresponding fiber integrals. If total J is finite,
fiber J is finite almost everywhere. Apply ODG1 on each fiber and
integrate. The resulting gain constant is the SAME delta_alpha,
independent of ambient dimension and of e. For logarithmic entropy
use the same bounded-ratio/finite-quadratic-J hypothesis as ODG5.

Consequently the theorem applies to each fixed rank-one direction
`e=L_l theta=(l theta,theta)` in kinetic phase space, and can be
integrated over an observed direction parameter whenever its total
quadratic production is finite. This is a theorem about a family
of rank-one COMMON heat observations; it does not replace an
isotropic d-dimensional heat atom by rank-one atoms inside a
nonlinear entropy without constructing and retaining the appropriate
direction labels and actual endpoint law.

There is no contradiction with FBR's dimension-dependent upper
bounds for isotropic heat: an average of rank-one nonlinear Bregman
losses is not the Bregman loss of an averaged isotropic observation.
