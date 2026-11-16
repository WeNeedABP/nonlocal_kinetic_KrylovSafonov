# Endpoint posterior energy is not controlled by the full kinetic noise energy

Date: 2026-11-16 UTC. Author: `/root`.
Identifier: **FEP26**, version 1.
Status: written auxiliary proof; independent audit requested.

This note tests one precise proposed fractional substitute for a diffusion
covariance estimate. It proves a positive comparison for small marks, but
disproves its full-tail version even for a genuine bounded posterior under
the constant stable kinetic smoothing kernel. It does not disprove the
repository target, an actual native-source estimate, or every possible
fractional variance argument. In particular the rare initial label below
is not the repository's two-color native sharp-family construction.

## 1. The exact comparison being tested

Fix `0<sigma<2`, first in space dimension one. Normalize the symmetric
stable measure `nu_sigma(dw)` to have symbol `|eta|^sigma`. In phase
space `z=(x,v)` put

    b_r w=(r w,w),        0<=r<=1,
    A phi(z)=int_0^1 int [phi(z+b_r w)-phi(z)]nu_sigma(dw)dr. (FEP1)

Symmetric principal values, or equivalently paired second differences,
are understood. This is a translation-invariant symmetric Levy generator
on phase space. Its probability convolution semigroup has density p_theta
and characteristic function

    hat p_theta(xi,eta)
       =exp[-theta int_0^1 |eta+r xi|^sigma dr].             (FEP2)

Here theta is the amplitude of an auxiliary noise, not physical elapsed
time in an inhomogeneous equation. At theta=1, p_1 is exactly the
time-one law of `(int_0^1 L_s ds,L_1)` for a symmetric stable velocity L.

For a positive integrable density g and a bounded function Q, define

    E_r(g,Q)=int g(z) int [Q(z+b_r w)-Q(z)]^2 nu_sigma(dw)dz,
    E_kin(g,Q)=int_0^1 E_r(g,Q)dr.                           (FEP3)

The hoped-for endpoint comparison would bound E_0 by a structural
multiple of E_kin, possibly plus `V(g,Q)=int g Q^2`. The unweighted
Fourier symbols do satisfy endpoint domination, since
`|eta|^sigma<=C int_0^1|eta+r xi|^sigma dr`. That fact does not prove
the weighted posterior comparison FEP3.

We prove that no structural constant C can make

    int_1^2 E_0(g_theta,Q_theta)dtheta
      <=C int_1^2 [E_kin(g_theta,Q_theta)+V(g_theta,Q_theta)]dtheta
                                                                  (FEP4)

hold for all finite-prior posterior pairs of the form

    g_theta=mu*p_theta,  h_theta=(I mu)*p_theta,
    Q_theta=h_theta/g_theta,  0<=I<=1.                    (FEP5)

Consequently the stronger pointwise-in-theta version also fails.
The failure persists with a positive bounded label `1+epsilon I` for
any fixed epsilon>0, after subtracting its constant mass contribution
from the variance potential. The coefficient contrast can therefore be
arbitrarily small. This is a statement about a proposed estimate, not
about regularity of solutions.

## 2. Exact primary kernel input

The only non-elementary kernel input is Hou and Zhang, *Heat kernel
estimates for nonlocal kinetic operators*, arXiv:2410.18614v2 (4 December
2024), Theorem 1.1 and Remark 1.3:
https://arxiv.org/html/2410.18614v2 .
The theorem is applied only to the constant symmetric velocity measure.
In dimension one it gives positivity on compact sets and

    p_1(z)<=C(1+|z|)^(-2-sigma),
    |grad_z log p_1(z)|<=C.                                (FEP6)

The first bound drops a factor at most one from their sharper profile.
Stable amplitude scaling gives
`p_theta(z)=theta^(-2/sigma)p_1(theta^(-1/sigma)z)`, so all these bounds
are uniform for `1<=theta<=2`. These are reference-kernel facts; no
rough state-dependent heat-kernel assertion is imported.

## 3. A rare two-atom prior produces the full-tail separation

Take R sufficiently large, set

    z_R=(0,R),  a_R=R^(-2-sigma),
    mu_R=(1-a_R)delta_0+a_R delta_(z_R),
    I(0)=0, I(z_R)=1,
    h_theta(z)=a_R p_theta(z-z_R),
    g_theta(z)=(1-a_R)p_theta(z)+h_theta(z).                 (FEP7)

This is a probability prior with an immutable binary label. Both
smoothed densities are honest positive convolution densities. The
posterior `Q_theta=h_theta/g_theta` belongs to [0,1]. In particular

    0<=V(theta):=int g_theta Q_theta^2<=int h_theta=a_R.      (FEP8)

Fix a small square Q around zero. Uniform compact positivity and FEP6
give, with constants independent of R and theta,

    g_theta(z)>=c,               z in Q,
    Q_theta(z)<=C a_R^2,         z in Q,
    Q_theta(z)>=c_*,             z in z_R+Q.                (FEP9)

For the last assertion the numerator is at least c a_R, while the
denominator is at most C a_R: the unshifted kernel at z_R+Q is bounded
by C R^(-2-sigma), and the shifted kernel is bounded on Q. The
second assertion uses the same tail bound at -z_R+Q.

For each z=(x,v) in a smaller square around zero, choose w in a fixed
length interval about R-v. Then `z+b_0 w` lies in z_R+Q, while
`nu_sigma(dw)>=c R^(-1-sigma)dw` on that interval. For large R the
posterior difference is at least c_*/2. Restricting the nonnegative
energy integral to these senders and marks proves

    E_0(g_theta,Q_theta)>=c R^(-1-sigma),  1<=theta<=2.      (FEP10)

Every mark used here has size comparable to R. There is no deletion
of the physical tail or torus wrap. The lower bound is uniform over
the whole fixed amplitude interval.

## 4. The actual kinetic smoothing energy is at most the rare mass

We now prove

    int_1^2 E_kin(g_theta,Q_theta)dtheta<=a_R.               (FEP11)

One can formally differentiate `int h_theta^2/g_theta` and obtain
`-V'=E_kin`. The following nonnegative conditional-variance argument
proves the sufficient inequality without assuming an integrable
pointwise amplitude score for p_theta.

Let Z have density g_theta and add an independent A-Levy increment Y
of amplitude h>0. The Markov relation for the initial label I gives

    E[I | Z+Y]=Q_(theta+h)(Z+Y),
    E[I | Z]=Q_theta(Z).

Since I, Z, Z+Y form a Markov chain, conditional variance gives exactly

    V(theta)-V(theta+h)
      =int g_theta(z) p_h(dy)
          [Q_theta(z)-Q_(theta+h)(z+y)]^2 dz >=0.           (FEP12)

In particular V is nonincreasing. Away from y=0 the rescaled measures
`h^(-1)p_h(dy)` converge vaguely to the Levy measure

    M(dy)=int_0^1 (b_r)_*nu_sigma(dy)dr.                    (FEP13)

This elementary small-time Levy fact follows by isolating one jump
outside a fixed small ball, whose probability is h times its finite
Levy mass plus o(h); the remaining small-jump increment converges in
probability to zero. It applies to continuous tests with compact
support away from zero, and permits exhaustion of the Levy measure.

At fixed theta in (1,2), Q_(theta+h) converges uniformly to Q_theta
on every compact set. Indeed the Fourier formula gives locally
uniform convergence of p_(theta+h), and g_theta is positive there.
Restrict FEP12 first to compact z and compact y away from zero,
using continuous nonnegative cutoffs. Vague convergence, followed
by exhaustion and nonnegativity, therefore yields

    liminf_(h downarrow0) [V(theta)-V(theta+h)]/h
                                   >=E_kin(g_theta,Q_theta). (FEP14)

For h<1, positivity and FEP8 imply

    int_1^(2-h) [V(theta)-V(theta+h)]/h dtheta
       =[int_1^(1+h)V(theta)dtheta
                         -int_(2-h)^2 V(theta)dtheta]/h
       <=a_R.                                               (FEP15)

Apply Fatou, extending the nonnegative integrand by zero on (2-h,2).
FEP14 and FEP15 prove FEP11. This argument retains the same prior,
label, Markov convolution and full kinetic Levy measure throughout.

Combining FEP8, FEP10 and FEP11, the left side of FEP4 is at least
`c R^(-1-sigma)`, whereas its proposed right side is at most `2C a_R`.
Their ratio grows at least linearly in R. This disproves FEP4.

For the positive label `B=1+epsilon I`, its posterior is
`1+epsilon Q_theta`; every energy is multiplied by epsilon squared.
The mass and first-moment terms in `int g(1+epsilon Q)^2` are constant
in theta, and its changing part is epsilon squared times V(theta).
Thus the countercalibration is also compatible with uniformly positive
bounded scalar coefficient labels. It does not assert that this label
is generated by a native nonlinear selector or by an actual rough row.

## 5. Small physical marks do admit a weighted comparison

Here is a complementary positive estimate, valid in every dimension d.
Retain `b_r w=(r w,w)` on R^(2d). Suppose the positive weight rho obeys

    rho(z+a)<=C_loc rho(z),   |a|<=1.                       (FEP16)

Then, for a fixed structural r_*>0, every measurable Q satisfies

    int rho(z) int_(|w|<=r_*) [Q(z+b_0w)-Q(z)]^2nu_sigma(dw)dz
                         <=C int_0^1 E_r(rho,Q)dr.          (FEP17)

The statement permits infinite energies. To prove it choose
`r in [1/4,1/3]`, `s in [2/3,3/4]`, and put

    c=s/(s-r),   b_0 w=b_r(cw)+b_s((1-c)w).                (FEP18)

Both c and |1-c| are bounded above and below by fixed positive
constants. Split the difference in FEP17 at `z+b_r(cw)` and use
`|a+b|^2<=2|a|^2+2|b|^2`. The first term becomes a constant multiple
of E_r after the mark change u=cw. In the second use
`z'=z+b_r(cw)` and FEP16; choose r_* so this shift has norm at most
one. Then change marks to u=(1-c)w. Homogeneity of nu_sigma gives
the factors |c|^sigma and |1-c|^sigma. Average r and s over their
fixed intervals. This proves FEP17. No derivative of Q is used.

FEP6 implies FEP16 uniformly for every g_theta in FEP7, since a
positive mixture inherits the same relative local translation bound.
Thus the small-mark endpoint energy of this example, integrated in
theta, is at most C a_R by FEP11. The violating energy in FEP10 is
genuinely in the retained large marks; it cannot be attributed to
failure of the small-mark directional comparison.

## 6. Scope and continuation point

This calculation rules out one tempting direct transfer of the
diffusion covariance method: full endpoint jump energy cannot be
controlled by amplitude dissipation of the kinetic stable observation
with a structural constant, even for its actual bounded posteriors.
The unweighted Fourier comparison and the bounded logarithmic gradient
do not repair that assertion. Both were compatible with the example.

The positive small-mark estimate remains available. Any proposed
fractional variance proof using it must pay the large-mark term by a
separate argument, preserving the relevant source chronology and
native field. A bound requiring the false full comparison FEP4 is
not a valid closure. Conversely this probe does not rule out a tail
estimate with additional native structure, an appropriately fixed
coarse observation, or a different potential.

The repository already has separate actual singular-phase examples
(HPS/SSP and AVS), so no general full-phase density conclusion should
be a presumed intermediate target. FEP26 adds this explicit genuine-
posterior test of an endpoint-energy step; it is not presented as a
new singular-law construction.
