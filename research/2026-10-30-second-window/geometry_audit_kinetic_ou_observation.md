# Independent audit of the kinetic OU observation and exact current

Date: 2026-10-30. Reviewer: /root/label_geometry.
Reviewed file: flux_kinetic_ou_observation_exact_current.md.
Frozen reviewed blob: 8ef57490f0e0b9359131734c724c56787332b265.
Verdict: NO_GAP_FOUND in KOU1--KOU11 and the stated entropy scope.
The global tail and relative-derivative claims were reconstructed,
not inferred from compact-set smoothness.

## 1. Stationary sum and its Levy measure

For the upper triangular A in KOU1, the explicit off-diagonal entry of
exp(-At) is (exp(-t)-exp(-(1+sigma)t))/sigma. Thus its norm is at most
C_sigma exp(-t), while exp(At) has norm at most
C_sigma exp((1+sigma)t). The trace is d(2+sigma), as used.

The random sum has finite expected total absolute jump size because
Gamma has a first moment and the matrix norm is integrable in time.
This proves its absolute convergence directly. The corresponding Levy
measure has finite first absolute moment. It is the integral of the
linear pushforwards of c Gamma, yielding precisely KOU4, including its
Jacobian exp(t tr A). Symmetry gives zero mean; the covariance formula
follows by the Poisson second-moment identity and is positive definite.

Every moment below tau is finite. For moments at least one, one may split
the driver into unit time intervals, use its finite compound-Poisson
moment on each interval, and sum the exponentially decreasing Lp norms.
For powers below one, subadditivity and the Levy p-moment suffice.

## 2. Global large-jump tail bounds

The inverse matrix norm bound implies
|exp(At)z|>=C_sigma^(-1) exp(t)|z|. Therefore, outside the unit ball,

    nu_P(z)<=C |z|^(-2d-tau)
                    integral_0^infinity exp((d sigma-tau)t)dt.

The strict tau>d sigma hypothesis is exactly what makes this upper
bound finite. Restriction to t in [0,1] gives the lower comparison
there. Thus the Levy density's large part is finite and bounded above
by a constant times Gamma.

The elementary split |y|<=|z|/2 or |z-y|<=|z|/2 proves
Gamma*Gamma<=C Gamma. Applied term by term to the compound-Poisson
series, the factorial weights show that its non-atomic density is at
most C Gamma. Its possible atom at zero is retained in the later
convolution; it does not invalidate the density estimate for P.

## 3. Why the small-jump density and its derivatives have all needed tails

Let N=c/[2(1+sigma)]. The large-frequency interval in KOU2 indeed has
length log(1+|xi|)/(1+sigma) up to an additive constant: use
|exp(-A^Tt)xi|>=C_sigma^(-1)exp(-(1+sigma)t)|xi| and the
Riemann--Lebesgue bound for hat Gamma. It follows that
|hat P(xi)|<=C(1+|xi|)^(-N).

Removing a finite large-jump exponent changes this modulus estimate by
at most a constant factor. For the remaining small-jump exponent, every
positive-order derivative is bounded because

    integral_(|z|<=1)|z|^j nu_P(dz)<infinity, j>=1.

The first of these follows from the already proved finite first absolute
Levy moment; higher powers on that ball are smaller. Differentiating the
exponential therefore shows that every fixed Fourier derivative of the
small-jump characteristic function has the SAME polynomial decay order
N, with a derivative-dependent constant.

Choose N>2d+4, strictly as in the file. For every j<=4 and every finite
number of Fourier integrations by parts, the derivatives of
(i xi)^j hat q(xi) remain integrable: the polynomial factor has degree
at most j and the characteristic derivatives still decay as -N.
Fourier inversion consequently gives a C4 density q whose derivatives
through order four decay faster than any prescribed spatial polynomial.
No increasing choice of c for each spatial decay power is required.

Convolving these rapidly decreasing derivatives with the large
compound-Poisson atom and its Gamma-bounded density gives
|D^j P|<=C_j Gamma globally, including j=0. The convolution estimate
follows from the same radial split, using a sufficiently high polynomial
decay power for |D^j q|.

For the lower bound, exactly one driver jump in [0,1] has positive
probability. Its time and increment have the stated conditional laws,
and the remaining sum is independent exp(-A)Z'. Restricting Z' to a
fixed positive-probability ball makes every translated/transformed
Gamma density uniformly comparable from below to Gamma(z), for all z.
This proves P>=c0 Gamma globally. Together these estimates imply every
relative derivative and shift bound in KOU6--KOU7. They are genuinely
global polynomial bounds.

## 4. Dilation signs and construction from age zero

The stationary equation is

    c(Gamma*P-P)+(1+sigma)div_x(xP)+div_v(vP)-v.grad_x P=0.

Under delta_R, the two diagonal divergences equal -R partial_R P_R,
and the last term becomes -R^sigma v.grad_x P_R. Rearrangement gives
KOU8 with its positive kinetic transport sign. Setting
h=R^sigma/sigma gives partial_h=R^(1-sigma)partial_R.

The forward auxiliary process can also be read directly from KOU2.
Change variables s=h exp(-sigma t). Then an old driver jump contributes

    delta_(R_s) W,  followed by the kinetic displacement
    (h-s) R_s W_v in position,

because the off-diagonal matrix entry gives exactly
R^(1+sigma)(exp(-t)-exp(-(1+sigma)t))/sigma.
The transformed intensity is c R_s^(-sigma)ds. This is the claimed
positive full-phase jump evolution with ordinary kinetic motion.
Its first absolute increment moment is integrable at s=0, so the
infinite total rate there does not obstruct construction from a point
mass. Its position and velocity scales and finite variances follow
directly from dilation of P.

## 5. Exact cancellation and collision scope

The current identity J_R=y m_R-A_R has the correct sign: latent velocity
equals displayed velocity minus observation velocity noise. Convolving
KOU8 gives

    R^(1-sigma)partial_R m_R+div_x A_R=K_R^*m_R.

Substitution into the convolved physical equation yields KOU10. For a
recent cohort, differentiating its R(h) observation adds exactly the
same scale derivative. Thus both equations in KOU11 have the standard
current y times their observed mass, with no residual transport term.

Convolution by P_R commutes with every original vertical jump translation.
Its posterior rows therefore remain the exact even nonnegative rows,
with the inherited stable upper bound and common cutoff in GMS. The
global vertical score/shift estimates have scales R^(-1), R^(-2) and
polynomial exponent 2d+tau. OCE and the conservative PCE calculation
therefore apply with structural constants for this kernel. The
additional full-phase observation generator is common to both priors
and has favorable convex-perspective entropy sign.

## 6. What this audit does not pay

The observation has nonzero position width R^(1+sigma), equal to the
natural kinetic age scale when R=(sigma h)^(1/sigma). Its zero-position-
blur limit cannot be taken independently while retaining KOU11.
HSC/TSE were proved only after fixed-age, fixed-velocity-scale removal
of base observation, and this audit provides no rate for that passage.

Thus the joint-source entropy budget is still a real obligation. No
unrestricted phase entropy bound, singular-source contradiction,
readable-label exclusion or Holder theorem follows merely from the
exact current cancellation. The reviewed file keeps this distinction.
