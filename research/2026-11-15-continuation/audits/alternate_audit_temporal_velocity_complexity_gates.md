# Independent audit of the temporal and velocity complexity gates

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.

Audited source: `../notes/lag_temporal_and_velocity_complexity_gates_for_inverse_profiles.md`,
TCG version 1, blob `82fff29fd43adcd600803c1f3ac024986a9827ad`.

Verdict: **CHECKED / NO_GAP_FOUND in TCG1--14 and their stated scopes**.
The stationary theorem is an explicitly inherited input for Section 1.
The velocity-bandwidth estimate is independently elementary and does not
use that theorem. Neither conclusion is an unrestricted target result.

The auditor read TCG in full, had already read the complete stationary
source ST1--ST6 (`6284deb73f74ef832b40ac7e9d3773ce692776c7`), and now
reopened and read its complete independent audit
`research/legacy-root/notes/undated/stationary_holder_audit.md`
(`e296abd175f1835afc2514ec329a5ff978d87899`). That audit reconstructs
the fixed-set crossing, full-tail iteration, nonzero-velocity change
of variables and parabolic source interface. TCG's application changes
only the slice forcing; it does not import any moving-spacetime crossing
claim. The current auditor did not author TCG.

## 1. Frozen physical time and the actual normalization

For almost every time, Fubini leaves the stationary sandwich with error
H+T and the same complete velocity receiving values. ST allows arbitrary
measurable dependence of the row on the remaining variables and retains
essential norms. Thus its constants are uniform in the frozen time.
Classical continuity promotes the slice estimate to every interior time;
the direct time increment costs at most T|t-s|. This proves TCG3 with
the same spatial exponent decreased below one if necessary. No time
derivative of the coefficient or source appears.

For a real time polynomial on [0,1], the rescaled Markov derivative
bound is 2D^2 times its supremum. More directly, fixed-degree polynomial
interpolation supplies a finite constant depending only on D, so the
fixed-degree exclusion does not depend on a sharp polynomial theorem.
For Bernstein control values, differentiation gives

    partial_t f=D sum_(j=0)^(D-1) B_j^(D-1)(f_(j+1)-f_j).

Nonnegative partition of unity proves T<=2D M_B, where M_B is the
actual control-value normalization. Also M<=M_B. Hence TCG5 and its
necessary degree growth follow with the displayed factor 1+2D.
The claim concerns a sequence whose normalized oscillation is slower
than every fixed power; it does not reject a finite-scale calibration.

## 2. Full-mark velocity estimate

The trigonometric Bernstein inequalities apply at each fixed t,x before
taking a spatial coefficient. The same uniform real-polynomial bound
therefore gives |partial_v F_n|<=omega M. For the centered second
difference D_w f, Taylor's integral remainder gives omega^2 M w^2/2,
while the complete receiving bound gives 2M for every w.

The small-mark part of the resulting integral is

    c_sigma M omega^sigma 2^(2-sigma)/(2-sigma),

and the large-mark part is

    c_sigma M omega^sigma 2^(2-sigma)/sigma.

Their sum is exactly the C_sigma in TCG7. Thus both physical tails,
including all periodized copies, are retained. With c_1=1/pi and
omega=pi M_v/R, this becomes 4 M_v M/R before the upper row factor.
The omega=0 case gives zero collision term and is correctly separated.

Integration over one genuine spatial period in the original strip
converts v partial_x f into i n kappa v F_n without a boundary term.
The row need not be periodic: only f is integrated by parts. Its
collision integral is bounded pointwise before integration, so no
Fourier information about the row is used. The almost-everywhere
bound on G_n extends to the smooth profile's continuous G_n throughout
the equation region. The ell=2 case is paid by endpoint limits.

## 3. Characteristic rectangle and constants

For t>1/2, s<=1/4 leaves a genuine past interval inside the original
physical cylinder. The lower bound s>=2pi/K makes |delta_v|<=1/2.
Choosing its sign toward zero keeps v and v+delta_v strictly inside
the equation velocity interval for |v|<1/2, including the zero case.
Solving the scalar equation at these two velocities gives two exact
past-to-present formulas with errors at most sG. Their phase ratio is
exp(-iK delta_v s)=-1. Comparing at both ends costs at most two copies
of L|delta_v|. Therefore

    |F_n(t,v)|<=pi L/(Ks)+2sG

with precisely the factor two on the forcing in TCG10.

For a=pi L/K, b=2G, the clipped minimizer on [s_0,T_0] obeys

    min(a/s+bs)<=2 sqrt(ab)+a/T_0+b s_0.

Indeed the first term applies when the free minimizer is inside;
if it falls below s_0, a/s_0<=sqrt(ab), and if it is above T_0,
bT_0<=sqrt(ab). Taking s_0=2pi/K and T_0=1/4 yields exactly TCG11.
The interval is nonempty for K>=8pi. Zero L or G is covered directly
or by continuity. Negative spatial modes are complex conjugates of
the positive modes because the original profile is real.

## 4. Finite spatial sums and the genuine remaining scale

A half-fundamental-period difference kills the mean and all even
harmonics. Each positive odd mode and its conjugate contribute at
most 4|F_n|. Summing TCG11 gives TCG12 with the displayed constants.
The bounds S_(1/2)<=2 sqrt(N) and S_1<=1+log N are valid coarse bounds.
Dividing by M+H and using M/(M+H)<=1 gives TCG13 without any unlisted
coefficient norm. For fixed N,R at sigma=1 its leading bound is
C(1+M_v)/sqrt(kappa).

For general sigma, the leading product is omega^(1+sigma)/kappa
at large omega; hence omega comparable to kappa^(1/(1+sigma)) is
the stated scale where this necessary gate ceases to be small. It is
not a sufficiency claim and does not rule out more spatial modes.
The physical time gate and velocity gate are independent.

Finally the piecewise Bernstein derivative has the mandatory interval
factor h_j^(-1). Matching values and first time derivatives is necessary
for the stated classical time interface; one must still retain the
complete source bound on every interval and at every knot. TCG asserts
this requirement explicitly and does not discard any prehistory.
