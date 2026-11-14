# Independent audit: the strict nonlocal adjoint profile

Date: 2026-11-14 UTC. Auditor: /root/independent_route.

**Verdict: PASS for the stated positive adjoint PDE example.**
The exact files checked are:

- SAP v1, `notes/strict_nonlocal_positive_adjoint_profile_outside_spatial_l2.md`,
  blob `133132c4adf5511321bd90a7a37951abe9ad6966`.
- Its local dependency LAP v1,
  `notes/local_angular_adjoint_profile_and_strong_norm_warning.md`,
  blob `f2cd11f637b3e1a9c143808fcaa250ede2de4f13`.

This audit does not construct an actual native source law or a
counterexample to the backward Holder target.

## 1. Local profile and both matching constraints

I reconstructed the local profile equations by the dilation ansatz.
The backward equation is 3a phi''-y^2 phi'-alpha y phi=0; the
adjoint equation for h=a f is 3a psi''+y^2 psi'+m y psi=0.
The positive U branch on the incoming negative half-line has
psi'(0)>0, while matching the regular M branches on the positive
half-line gives psi''(0)=0 and the two stated negative third
derivative limits.

The ratio identity

    R_m(1/R)=R R_(2-m)(R)

follows directly from the displayed sine formula. Its values at
alpha=-1 and alpha=-1/2 prove the required root for R=1000 by
continuity, independently of the quoted numerical approximation.
The M recurrence has the correct coefficients and puts both
integrals in their valid parameter ranges. The Wronskian argument
then proves positivity of the positive-side profile: the quotient
A/B decreases to its finite limit, and the matched polynomial
tail of A+kB is strictly positive. Thus no positivity claim relies
on applying the first M beta integral outside its hypotheses.

For beta=m-2 and tau=sigma-beta-1, Fourier transformation of the
cosine representation of |y|^beta gives the sign and order in

    integral |y|^beta L_sigma psi(y)dy
                         =-c_(sigma,beta)L_tau psi(0).

The local equal transported tails make the weighted integral of
psi_2'' vanish. Along with psi_2''(0)=0, these are precisely the
two residuals corrected in SAP6. Since tau tends to 3-m in (0,1),
the correction matrix tends to an invertible triangular matrix.
The residual estimates O(2-sigma), including the derivative in the
fractional order, are integrable at both zero and infinity.

## 2. Positivity is uniform through the velocity interface

The delicate point is not compact convergence away from zero,
but uniform positivity of the recovered transported profile there.
The note handles it correctly. The local psi_2' is strictly concave
on one entire interval across zero because its a.e. second
derivative is bounded above by a negative constant on both sides.
Consequently its small-mark paired curvature has a negative
contribution of fixed size after multiplication by c_sigma.
The marks outside that fixed interval cost O(2-sigma), and the
compact corrections cost O(2-sigma). This proves SAP9 uniformly.

The exact zero L_sigma psi_sigma(0)=0 then gives a linear crossing
of L_sigma psi_sigma. The two integral formulas SAP7 have the
same finite positive limiting value at y=0. Uniform convergence
to the discontinuous local phi_2 at that interface is neither true
nor needed. The compact corrections preserve positivity of psi
on their fixed support and leave both original tails unchanged.

## 3. Full tails and the global distributional equation

The small-mark tail estimate uses c_sigma/(2-sigma), which remains
bounded, and the receiving part of the large marks is bounded by
c_sigma |y|^(-1-sigma)||psi_sigma||_1. This proves SAP12 with all
physical marks retained. Its weighted tail integral is uniformly
small. The second matching condition makes the two leading
transported tails equal, positive, and of the same magnitude.
The remainder in phi is O(|y|^(-sigma-2)), as claimed.

For fixed nonzero v this remainder produces an x-error bounded by

    C |x|^[(sigma+2-m)/(sigma+1)] |v|^(-sigma-2).

The exponent in x is positive; its derivative is locally
integrable. Thus equal transported traces eliminate the spatial
delta face away from the phase origin. The v=0 interface is paid
by the matched fractional curvature and the continuous recovered
profile.

Both f and h are locally integrable since m<sigma+2. Their full
velocity tails make the nonlocal pairing with a compact spatial
test legitimate. The remaining distribution is supported at the
origin and is homogeneous of degree -(m+sigma). Since the
homogeneous dimension is Q=sigma+2, its excess degree over -Q
is -(m-2), strictly between -1 and zero. No derivative of a point
mass has that degree under the kinetic dilation. The residual
distribution therefore vanishes.

Finally the velocity change of variables gives exactly
rho(x)=C_sigma |x|^(-(m-1)/(sigma+1)). Its exponent is below one
and above one half. This verifies local L1 and failure of local
L2, while retaining the stated nontrivial near-L1 range.

## 4. Scope of the conclusion

For each fixed sigma in the stated interval the original row is
c_sigma a_sigma(x,v)|w|^(-1-sigma), with a strictly positive
finite ellipticity pair and original increment evenness. The
normalization c_sigma tends to zero as sigma tends to two; no
uniform lower original-row constant across that limit is claimed.

The constructed stationary density has infinite total spatial
mass and contains its singular spatial profile initially. The
argument proves a positive global distributional adjoint profile,
not its realization by the native product sources, a finite
invariant probability, or failure of a bounded-source projected
occupation estimate. In particular it cannot refute the exact
backward Holder target. The warning against assuming a universal
L2 premise from the adjoint PDE alone is justified.

No correction to either audited note is requested.
