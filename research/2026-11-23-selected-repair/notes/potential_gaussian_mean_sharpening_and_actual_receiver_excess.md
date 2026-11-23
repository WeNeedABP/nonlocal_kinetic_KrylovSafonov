# Gaussian mean sharpening, endpoint score, and the true receiver excess

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **GMS37**.
Status: proved same-slice identities and inequalities. No complete physical
current comparison, defective Fisher coercivity, or regularity theorem is
asserted.

## 1. Exact sources and the current division of the problem

The complete sources used here are HGM37,
`potential_gaussian_negative_power_mean_and_source_weight.md`, exact
`c46c4a470a84fe00deda88d3d81a9c27f2b8c405`, audited at
`4feca3ba24f520d5762c3559e8f1a857fa573540`; GBF37,
`challenge_effective_height_gaussian_bridge_fisher.md`, exact
`5dbd13c471136738fe1439a6da5b4061959399d9`; and DGI37,
`root_deterministic_scaled_gaussian_current_criterion.md`, exact
`332f359e6954bc7e5f8a635f168da36dcbecfbbf`, audited at
`319abc5b9ed85fb877ac8f9a1a01f18ec5c65ecd`.

The Gaussian high-frequency diagnostic GRD37, exact
`ab8c9c389379817e742eb178ebe9ea26b749ebf0`, shows that the fully relaxed
current does not uniformly dominate its local Fisher without a defect.
Its small-amplitude example does NOT refute DGI's allowed absolute
`C p kappa^sigma` error. The exact true-receiver surplus below is retained
independently of that defective comparison. This surplus was communicated
to the other agents and is also recorded in GRD37; no independent origin
of that shared calculation is claimed.

All measures and fields below are at one actual calendar slice. Auxiliary
Gaussian integrations and source weightings are analytic calculations,
not new physical laws or posterior-resampled histories.

## 2. A negative mean of a Gaussian convolution sharpens its covariance

Let Gamma be a positive covariance on R^n, let S be positive semidefinite,
and let epsilon>0 with Gamma-epsilon S positive. For a nonnegative measure
T, put B=K_Gamma*T. Whenever the expressions are finite,

    (E_(W~N(0,S)) B(z+W)^(-epsilon))^(-1/epsilon)
        >= D_(Gamma,S,epsilon) (K_(Gamma-epsilon S)*T)(z), (M1)

where

    D_(Gamma,S,epsilon)
       =det(I-epsilon Gamma^(-1/2)S Gamma^(-1/2))
                                  ^((1+epsilon)/(2epsilon)). (M2)

The covariance on the right is SMALLER. Neither its direction nor the
determinant factor may be discarded.

Here is a direct proof, without an imported regularity theorem. For q<0,
the functional h -> (E h^q)^(1/q) is homogeneous and concave on positive
functions. To check concavity, normalize two functions to have negative
mean one, apply convexity of x^q to their convex combination, and then
raise to the negative power 1/q. Homogeneity gives the general statement.
Integration against T therefore gives the reverse Minkowski inequality

    (E_W [int K_Gamma(z+W-x)T(dx)]^(-epsilon))^(-1/epsilon)
       >=int (E_W K_Gamma(z+W-x)^(-epsilon))^(-1/epsilon)T(dx).

For a single x, completing the Gaussian square yields EXACTLY

    (E_W K_Gamma(z+W-x)^(-epsilon))^(-1/epsilon)
          =D_(Gamma,S,epsilon) K_(Gamma-epsilon S)(z-x).

This proves M1. Finite positive sums suffice first; positive truncation
and approximation give the stated convolution version. In the bounded
positive applications below, all integrals are finite. A single Gaussian
kernel gives equality, so M2 is not a dispensable proof loss.

## 3. Apply the sharpening to the actual relaxed power current

Use GBF's parameters and exact source relation

    m=2/p, n_m=m-2, Z=(u^k+e)^(p/2),
    P=K_Gamma mu, nu=Z^m mu=(u^k+e)mu,
    f^m=K_Gamma nu/P, a=f^(-n_m), B=K_Gamma*a,
    I=int P f^2, epsilon=1/(m-1), q=1+epsilon.

The kernel is centered and symmetric, so the same convolution convention
works in the source backprojection. For physical marks h=Lw set

    C_w(z)=B(z+Lw), I_w=int P(y)f(y+Lw)^2dy.

GBF's source-and-mark relaxed value is

    Bcal_w=I+(1-p)I_w-(2-p)int nu B^(1+epsilon) C_w^(-epsilon). (M3)

Let w be a centered Gaussian with covariance r I. Apply M1 with
S=r L L^T, then raise the inequality to -epsilon. This gives the honest
same-source comparison

    E_w int nu B^(1+epsilon) C_w^(-epsilon)
       <= D^(-epsilon) int nu B^(1+epsilon) B_minus^(-epsilon), (M4)

    B_minus=K_(Gamma-epsilon r L L^T)*a.

There is no factorization of the two correlated source functions in M4.
The right side uses the old decision a and the old measure nu.

For the scalar-block kinetic Gaussian geometry,
`L^T Gamma^(-1)L=kappa^2 I_d`, the exact factor becomes

    D^(-epsilon)=(1-epsilon r kappa^2)^(-d(1+epsilon)/2). (M5)

At r=t/kappa^2 with fixed t, M5 is `1+O_t(p)` as p decreases.
At the broad variance r=b/(p kappa^2), with fixed sufficiently small b,
the factor is instead bounded away from one in general. Its covariance
decrement is a fixed fraction of the directional old covariance.
Thus M4 does NOT prove a positive broad-Gaussian coercivity merely by
dropping the determinant loss. It is an exact endpoint comparison for
further analysis, including a possible defective comparison.

## 4. The endpoint Fisher has an explicit entropy and Renyi defect

Let M_mu=mu(1), assume f is bounded above and bounded away from zero,
and retain the exact source relation of Section 3. Define

    F_end=int nu(dz) B(z)|L^T grad log B(z)|^2,
    Q=m/(m-2)=1+2/n_m,
    S_Q=int nu B^Q.                                      (M6)

Jensen and the actual source/output identity give

    S_Q<=int nu K_Gamma(a^Q)
        =int (K_Gamma nu) f^(-m)=M_mu.                    (M7)

This is a bound for an analytic amplification of the SAME source. It is
not a pointwise bound for B or a replacement of nu by a probability law.

There are two useful endpoint score inequalities. First,

    F_end<=2 kappa^2 int nu [K_Gamma(a log a)-B log B].    (M8)

To prove it, at each source z normalize
`K_Gamma(y-z)a(y)dy/B(z)` to a probability. Its entropy against the
original source-centered Gaussian is

    D_z=K_Gamma(a log a)(z)/B(z)-log B(z).

The Gaussian exponential test implies that the squared mean of its
whitened noise is at most 2D_z. The corresponding directional mean is
`L^T grad log B`; the matrix inequality
`|L^T Gamma^(-1/2)xi|^2<=kappa^2|xi|^2` proves M8 after
integration with the literal weight B nu. For reference, its first term
can also be written exactly as `int P f^2 log(f^(-n_m))`.

Second, if F_max is an upper bound for f, then

    F_end<=n_m kappa^2 F_max^2 (M_mu-S_Q).                (M9)

For a proof let rho=a/B at a fixed source, normalized against its old
Gaussian. The elementary entropy/Renyi comparison is

    (Q-1) D_z <=log E rho^Q.

It follows by Jensen under rho times the Gaussian. Combining this with
the same Gaussian mean estimate and exp(x)-1>=x gives

    K_Gamma(a^Q)-B^Q
       >=(Q-1)/(2 kappa^2) B^Q |L^T grad log B|^2.

Since B>=F_max^(-n_m), we have B^(1-Q)<=F_max^2. Integrating and
using M7 proves M9, with exactly `2/(Q-1)=n_m`.

For the intrinsic floor e<=1, `F_max=(1+e)^(p/2)` and thus
`F_max^2<=sqrt(2)` on p<=1/2. The constant in M9 is independent
of the exponentially small lower floor. In the unfloored case f<=1,
the same inequality follows where finite, or by a justified positive
approximation, with F_max=1.

GBF's bridge identifies the actual copy Fisher as

    V_L=(2/n_m)F_initial,
    F_initial=F_end+int_0^1 int rho_s
                    ||Gamma^(1/2)D^2 log a_s L||^2.      (M10)

M9 therefore controls the endpoint part of M10 by an explicit source
mass defect. That defect need not be small on a native history. M9 does
not by itself supply a `C p kappa^sigma` error or a current reserve.
The internal nonnegative bridge dissipation is still present.

## 5. Restore exactly the receiving height discarded by relaxation

For a true physical receiver write Z'=Z(u(z+Lw)), and set

    Z_star=Z(z)(B(z)/C_w(z))^(1/(m-1)).

The sourcewise part depending on Z' before minimizing is
`p C_w Z'^m-p m Z(z)^(m-1)B(z) Z'`, plus terms independent of
Z'. Its derivative vanishes at Z_star. Consequently the exact
output-integrated constant-floor value in GBF G6 is

    Bcal_w+p int mu(dz) C_w(z) B_m(Z',Z_star),            (M11)

where `B_m(x,y)=x^m-y^m-m y^(m-1)(x-y)`.
This is an equality for the F-loss before the original convex
u-to-Z chain remainder. That original remainder is additional and
nonnegative; it has not been counted again.

For m>=2,

    B_m(x,y)>=(x^(m/2)-y^(m/2))^2, x,y>=0.              (M12)

For y>0 divide by y^m. The remaining inequality is
`2 t^(m/2)-m t+(m-2)>=0`, whose derivative changes sign at t=1.
The zero-endpoint cases follow directly. Thus M11 retains at least

    p int mu C_w [(u(z+Lw)^k+e)^(1/2)-Z_star^(m/2)]^2.   (M13)

This square contains the TRUE unsmoothed receiving cap, on every
physical mark. It is precisely information that is lost by allowing
an independent minimizer at each source and mark. It is not permissible
to optimize this square a second time and still claim a true-receiver
estimate. A source-dependent rough residual row also requires its
original scalar source-price and selected-optimality comparison; the
constant-floor identities above do not cancel its Euler term.

## 6. What has and has not been gained

M1--M5 give an exact Gaussian mean-to-sharper-covariance comparison,
including its determinant cost. M8--M10 give explicit endpoint entropy
and amplified-source defects in the actual analytic Fisher bridge.
M11--M13 restore a positive, quantified part of the actual receiving
current that sourcewise relaxation discards.

The open step is to combine these same-prior quantities with the
physical full stable measure and the actual selected rough row into a
complete lower current, for example DGI's allowed defective estimate.
No probability-weight factorization, independent posterior history,
uncapped-copy substitution, or positive-current conclusion is made here.
