# Independent audit of the central power-mean midpoint identity

Date: 23 November 2026 UTC. Auditor: `/root/established_results`.
Audited source: CME37,
`notes/challenge_central_power_mean_observed_midpoint_identity.md`,
exact Git blob `d458ad0ce564e2c267169a5cfdb11c69d06f2ce0`.
Verdict: **NO_GAP_FOUND_IN_STATED_SCOPED_RESULT**.

The complete text was read and its exact local hash checked.
This audit covers the finite-annulus, source-independent-row,
central-mean statement and its scalar/Fourier calibration. It does
not extend that statement to rough source-dependent rows, a
mean-changing receiver, or the literal covariance copy.

## 1. Central minimum and Gaussian transfer

Minimizing phi_+ s_+^k+phi_- s_-^k subject to s_++s_-=2,
s_+,s_->=0, gives twice the power mean of order -1/(k-1).
Multiplication by u_i^k and subtraction of the two sending terms
give C2. Dropping the individual cap upper bounds lowers this
central minimum legitimately. It does not lower-bound the separate
minimum over all pair means; that limitation is explicit in CME.

The Hessian quadratic form of the power mean has the sign of
s-1 times a nonnegative weighted Cauchy bracket. Thus the negative
order mean is concave. Applying Jensen under the original Gaussian
probability kernel gives C3 in the stated direction. Translating
the source by +/-h is exactly translating each output Euler test
by +/-h inside that same Gaussian. No posterior is refitted.

When q is independent of the source, integration against u_i^k mu
and mu gives precisely a_i and P. This proves C4. A source-dependent
row would produce two distinct convolved row arrays, so the later
pointwise algebra could not be imported unchanged; CME retains
that restriction. Fixed positive covariance, a compact classical
stage, and a finite physical annulus justify the Gaussian integrals
without separating infinite full-tail gains and losses.

## 2. Exact positive observed decomposition

Substitution of T_i=p rho_i^(p-1) into the negative-order mean gives

    M_k(T_i^+,T_i^-)=p B^(-(1-p)/p),
    B=[(rho_+^b+rho_-^b)/2]^(p/b), b=(1-p)/(k-1).

The condition kp>=1 is exactly b<=p. The power-mean inequality
therefore gives B<=A, where A=(rho_+^p+rho_-^p)/2. Direct expansion
then yields C6 with no missing source or sending constant:

    Q_i=2P{(1-p)(A-B)
               +(1-p)B+p rho B^(-(1-p)/p)-rho^p}.

The bracket after the first term is the tangent defect of the
concave p power. Both terms are nonnegative. In particular at kp=1
the first term vanishes but the midpoint tangent defect remains.

For positive ratios, the logarithmic expression C7 is algebraically
equivalent. Minimizing its exponential expression over the mean m
gives cosh(ph)^(1-p)/cosh(bh)^(p(k-1))-1. Its sign follows from
the monotonicity of log cosh(t)/t and b<=p. This independent check
agrees with C6. Zero-ratio limits require the stated positive
regularization/extended-value interpretation; the finite Gaussian
slots of positive mass do not create zero ratios at finite outputs.

## 3. Local expansion and full stable scalar calibration

At fixed p,k and positive rho, Taylor expansion of C7 has no linear
term. Its m^2 coefficient before multiplication by 2P rho^p is
p(1-p)/2. Its antisymmetric h^2 coefficient is
p(1-p)[p-(1-p)/(k-1)]/2. This proves C8 exactly, including
Delta=(kp-1)/(k-1). No p-uniform remainder is inferred.

For the flat periodic calibration (constant base weight P), the
identities for a Fourier mode are

    int |delta_h^2 f|^2 nu
       =8(1-2^(sigma-2))|L^T xi|^sigma ||f||_2^2,
    int |f(.+h)-f(.-h)|^2 nu
       =2^(sigma+1)|L^T xi|^sigma ||f||_2^2.

They follow directly by writing the first multiplier as
4(1-cos t)^2 and the second as 4 sin^2 t. The resulting ratio
to the passive quadratic coefficient is
1-(1-Delta)2^(sigma-2), as stated. This is strictly positive
at every fixed sigma<2 even when Delta tends to zero. It is a
quadratic flat calibration, not a general weighted Fourier estimate
or an all-amplitude Gaussian-copy inequality.

## 4. Audited scope

No missing cap term, source-reserve term, mean constraint, or finite-k
correction was found in the central calculation. Its all-mark use
must preserve the nonnegative extended-reserve scope or a common
finite-annulus regularization. The source-dependent-row discrepancy,
mean-changing branches, and literal finite-copy adaptation remain
open in CME exactly as stated. The audit does not convert positivity
of the central midpoint functional into a completed native theorem.
