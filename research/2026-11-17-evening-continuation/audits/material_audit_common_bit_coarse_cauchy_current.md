# Independent audit of the common-bit coarse Cauchy calibration

Date: 2026-11-18 UTC. Auditor: /root/material_time.
Status: **NO_GAP_FOUND in the stated full vertical-current scope.**

Audited source: `../notes/receiving_common_bit_coarse_cauchy_current_growth.md`,
CCG28 v2, blob `7e1c62c83e49b224a09321ee9e75b60f516fa8b4`.
The exact prior v1 is preserved at blob
`aa890884c0a052485e4a8b051bbbd198b7d5ed96`.
The v2 change narrows the comparison-function sentence to functions
uniformly bounded on the declared coarse regime; no formula changes.

## 1. Full stable generator and scale derivatives

The normalized symmetric Cauchy generator has Fourier symbol -|xi|,
so L f_s=partial_s f_s for f_s(v)=s/[pi(s^2+v^2)]. This uses the
complete sigma=1 generator, with its actual compensated small marks.
For scales s-epsilon and s+epsilon, simultaneous dilation of all k
observations leaves binary conditional entropy unchanged and gives
H_k(s,epsilon)=h_k(epsilon/s).

The physical scale velocities are (a,c), and the common-copy scale
velocities are (theta,0). At s=1 this yields exactly

    J_copy-J_physical
       =[c-(a-theta)epsilon](-h'_k(epsilon)).

The scale scores are bounded by 1/s, and at fixed epsilon and k the
likelihood ratio is bounded above and below. The displayed full
vertical-current pairings are therefore absolutely integrable.

## 2. Exact binary-channel representation

With d=atanh(epsilon), b=sqrt(1-epsilon^2), the scales are
b exp(plus/minus d). The transform x=log(|v|/b) has conditional
density 1/[pi cosh(x-minus/plus d)]. Passing to T=tanh x gives
CCG5. Summing the two signs of T gives the common magnitude density
m_epsilon in CCG6; dividing one sign by that sum gives the binary
symmetric channel correlation epsilon R in CCG7.

The magnitudes R_j are independent of I and independent across
copies. The signs are conditionally independent given the SAME
original I and the magnitudes. The parameter-dependent change of
variables is invertible for each epsilon and is used to identify
the entropy function before differentiation; no Jacobian term is
lost in the derivative calculation.

The chain rule and the one-coordinate BSC capacity yield
I(I;all signs|R)<=C k epsilon^2, hence the coarse entropy floor.

## 3. Derivative centering

For one sign channel with correlation t_j, condition on all other
signs and let m be their posterior bit mean. Then

    H_after=H_without+h_B(t_j)-E h_B(m t_j),

where h'_B(t)=-atanh(t). Differentiation at fixed other channels
gives CCG9. The atanh series has nonnegative coefficients and
contains only even powers of m after multiplication by m. Therefore

    t_j(1-E m^2)<=-partial_(t_j)H<=t_j/(1-t_j^2).

Binary relative entropy to the balanced prior is at least m^2/2;
thus E m^2<=C k epsilon^2. Choosing the stated small eta_0 gives
the lower bound (epsilon/2) sum R_j^2 in CCG12.

The actual magnitude density also changes. Its log derivative is
exactly CCG13, is O(epsilon), and has mean zero. For each coordinate,
subtracting the entropy without that coordinate is legal because
that term does not depend on R_j. The remaining conditional mutual
information is at most the BSC capacity C epsilon^2. Thus this entire
law-change derivative is O(k epsilon^3), not O(k epsilon).

Finally E_(m_epsilon)R^2 is bounded below by a fixed positive constant,
using m_epsilon>=sqrt(1-epsilon^2)m_0 and E_(m_0)R^2=1/2. This proves
both derivative bounds in CCG4. All differentiations have bounded
scores and integrable finite entropy terms at fixed k and epsilon.

At epsilon=eta/sqrt(k), the entropy remains bounded below while
J>=c eta sqrt(k), and the common-copy contribution is O(eta^2).
The asserted failure of dimension-free coarse control follows.
The result leaves a possible sqrt(k) coarse estimate open.

## 4. Common-row kinetic realization

At distinct source slices x=-zeta and x=zeta, one smooth bounded
positive coefficient a_zeta(x) can equal A_0 and A_1 respectively.
The single row q(x,v,w)=a_zeta(x) is even and rank one, with bounds
independent of the separation and copy count.

For sigma=1, the SDE jump amplitude a_zeta(X) applied to a normalized
Cauchy driver produces exactly the intensity multiplier a_zeta(X),
not its square. Symmetry leaves zero canonical compensated drift.
The bounded globally Lipschitz coefficient admits the stated small-jump
L2 construction and successive finite-rate large jumps. Localizing
initial values if necessary handles the Cauchy initial law without
assuming a first velocity moment.

The initial velocity scales 1/2 plus/minus epsilon are positive in
the declared small-epsilon range. Convolution with f_(1/2) gives the
exact scales 1 plus/minus epsilon. The initial coefficient moments
are A_i P_i^zeta because all actual sources of color i lie on the
corresponding slice. The same one common phase law is used after
the snapshot, with conditional full-path copies of one immutable I.

For each fixed k, the Gaussian spatial factor tends to the same
factor as zeta tends to zero. Velocity likelihood ratios and scale
scores are bounded; the spatial Gaussian log ratio is linear in x
with coefficient O(zeta). Dominated convergence therefore applies
to both entropy and the vertical-current pairing. Choosing zeta_k
small preserves the displayed coarse floor and sqrt(k) debit.

This is a vertical jump-current realization at an initial snapshot.
It does not compute the kinetic transport current or a FRA rectangle,
and it does not supply a native near-bit future strip. Those limits
are stated explicitly and are essential.

## 5. Conclusion

The exact experiment demonstrates a genuine sqrt(k) adverse contrast
current while shared-bit information remains in a fixed coarse range.
The mean-zero magnitude score removes only the artificial larger law-
change term. It does not remove the channel-strength derivative.
No original-target counterexample or global-clock theorem follows.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
