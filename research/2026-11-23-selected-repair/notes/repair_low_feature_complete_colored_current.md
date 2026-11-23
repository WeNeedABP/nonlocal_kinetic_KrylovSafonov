# Low cap features have an exponentially suppressed complete colored current

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **LFC37**.
Status: proved full-mark sourcewise colored receiving/tangent estimate and
same-prior low-feature integration. The base current and literal observer
copy are separate allocations; no complete target theorem is asserted.

## 1. Exact sources, hypotheses, and scope

Use IPJ37, exact `dbab1a19e0c740898338632ca84c38be0a37c33e`,
IPG37, exact `fe04cee6ec0958b87c7891d4e7f4e89cbffe5197`,
and their full IPF35/MPB35 sources and matching audits. Read also
IFL37, exact `e627cd588e8adbd65ec8c1671442d770280ae0ad`, and
IPS37, exact `c103119baed43cb1f5f2a570e81fc4090db1ed8b`.
The following estimate does not depend on an unproved comparison
between live and frozen positive currents.

Fix a positive Gaussian K_Gamma, an actual source measure mu of
mass M, an actual cap feature 0<=u<=1, and

    0<p<=1/2, k>=2, kp>=1, beta=sigma/2 in (0,1),
    a=K(u^k mu), P<=P_0=K mu,
    0<=T(y)<=p P(y)^(1-p)a(y)^(p-1),
    phi(z)=int K(y-z)T(y)dy.                               (L1)

The ordinary intermediate-power colored Euler test has equality
in L1. IFL's intrinsic floored test also satisfies L1. The arguments
are valid first where phi and its Gaussian first moment are finite;
bounded-test regularization and monotone limits give the stated
nonnegative-weighted moment bounds. IPJ's fixed covariance floor
or IFL's intrinsic floor supplies the actual-law integrability when
needed. No different prior or posterior is fitted.

Let Lw be the actual phase jump, kappa=||Gamma^(-1/2)L||, and
let the actual even row obey 0<=q(z,w)<=b_row. All receivers obey
the TRUE cap 0<=u(z+/-Lw)<=1. No assumption on their pair mean
or their color is imposed. The other color's receiving birth is
nonnegative and is retained in the complete original current.

## 2. An all-mark scalar estimate with the true cap

At one source with u>0 define

    h=Gamma^(-1/2)Lw,
    m(z)=phi(z)^(-1) int K(y-z)T(y)Gamma^(-1/2)(y-z)dy.

The two actual colored receiving/tangent terms sum to

    B(z,w)=u_+^k phi_+ +u_-^k phi_- -2u^k phi
                   -k u^(k-1)phi(u_++u_--2u).              (L2)

Jensen applied to the SAME old tilted Gaussian law gives

    phi_+/phi>=exp(m.h-|h|^2/2),
    phi_-/phi>=exp(-m.h-|h|^2/2).                           (L3)

Minimizing each receiving power independently over [0,infinity)
is a legitimate lower bound for the true capped receivers. With
t=1/(k-1), its exact value proves

    B>=-2(k-1)u^k phi
            {exp(t|h|^2/2)cosh(t m.h)-1}.                  (L4)

If |h|^2(1+|m|^2/k)<=c_0 k for a sufficiently small universal
c_0, both exponential arguments in L4 are bounded. Expanding
only on that bounded set gives

    B>=-C u^k phi |h|^2(1+|m|^2/k).                        (L5)

For all marks, retaining nonnegative receivers in L2 and using
u_++u_-<=2 gives the different bound

    B>=-2k u^(k-1)phi.                                    (L6)

Combining L5 and L6, with u^k<=u^(k-1), yields the uniform
pointwise estimate

    [B]_-<=C k u^(k-1)phi
       min{kappa^2|w|^2(1+|m|^2/k)/k,1}.                  (L7)

For marks outside the small set in L5, the minimum in L7 is
bounded below by a fixed positive constant, so L6 applies there.
This is why no invalid extension of the quadratic expansion to
the cap crossover at very small u is needed. In particular the
power in the eventual low-feature estimate is kp-1, not kp-1+beta.

Stable radial integration of L7, with the full original measure,
proves

    int [B(z,w)]_-nu(dw)/2
       <=C k^(1-beta) kappa^sigma
            u^(k-1)phi(1+|m|^2/k)^beta.                    (L8)

At u=0 the tangent and sending terms vanish since k>=2 and the
receivers are nonnegative, so L8 extends by zero there. The constants
in L7--L8 depend only on d,sigma, not on p,k,u,phi or its posterior.

## 3. Exact same-prior low-feature Gaussian moment

Fix 0<theta<=1 and 0<lambda<1/2. Write
xi=Gamma^(-1/2)(y-z) and
B_lambda(y)=int K(y-z)exp(lambda|xi|^2)dmu(z).
On u<=theta, the assumption kp>=1 gives

    u^(k-1)<=theta^(kp-1)u^(k(1-p)).

Holder in the source variable therefore gives

    K[1_(u<=theta)u^(k-1)exp(lambda p|xi|^2)mu]
       <=theta^(kp-1)a^(1-p)B_lambda^p.

Multiplication by the LITERAL test bound in L1 cancels a^(1-p).
Integrating over y and applying Holder once more gives

    int_(u<=theta) int K T u^(k-1)
                      exp(lambda p|xi|^2)dy dmu
       <=p theta^(kp-1)(int P)^(1-p)(int B_lambda)^p
       <=p theta^(kp-1)(1-2lambda)^(-np/2) M.              (L9)

Jensen in the old tilted Gaussian conditional law at each source
replaces |xi|^2 by |m(z)|^2 without increasing the left side.
Since 1/k<=p, the fixed exponential in L9 dominates
(1+|m|^2/k)^beta. Hence

    int_(u<=theta) u^(k-1)phi(1+|m|^2/k)^beta dmu
                                  <=C p theta^(kp-1)M.     (L10)

This moment is paid under the actual low-feature Euler weight.
An unweighted Gaussian moment has not been substituted for it.

## 4. Full colored receiving current and original source

Multiplying L8 by the actual row, integrating the selected source
set, and applying L10 gives

    int_(u<=theta) int q(z,w)B(z,w)nu(dw)/2 dmu
       >=-C b_row (kp)^(1-beta)theta^(kp-1)
                                   p^beta kappa^sigma M.  (L11)

This bounds every mean-changing branch and every stable tail.
It is a sourcewise negative-part estimate before source integration;
it does not use actual raw optimality or discard a signed multiplier
shift. In particular it may be combined with an optimizer resource
without assuming that optimizer behaves as an arbitrary comparison row.

Under the original source inequality

    A_q u>=-C_s/H+(delta/H)J,

the colored contribution of the complete material-plus-physical
current is k u^(k-1)phi A_q u plus the receiving/tangent term L2.
Its favorable source

    (delta/H)k u^(k-1)phi J

is wholly unspent by L11. The unfavorable scalar source on u<=theta
is at most

    (C_s/H) int_(u<=theta) k u^(k-1)phi dmu
                   <=C_s (kp)theta^(kp-1)M/H.              (L12)

The source indicator in L11--L12 partitions the current at that time;
it is not differentiated as a new moving-cutoff functional. The
constant floor and other receiving resources elsewhere in the complete
current are not used in this proof.

## 5. Scaled-cap averaging and parameter dependence

For IPS's actual observer Gamma_p=p Gamma_*, including any allowed
fixed terminal floor, the bound is deterministic in the covariance
except for kappa. Averaging L11 and using IPS S5 yields

    E low-feature colored current
       >=-[C b_row (kp)^(1-beta)theta^(kp-1)M]/tau.          (L13)

For k=r+a_0/p, the factor (kp)^(1-beta)theta^(kp-1) is
exponentially small in a_0 for any fixed theta<1. This is a
proved suppression, independent of how rare the actual low-feature
sources are. Its displayed dependence on a_0, theta and b_row
must be kept when choosing H and the final logarithmic age.

The proof also applies to an unweighted base P=K mu and k=c/p;
it needs no live weighted-base feature. Establishing the native
fine face for that different objective is a separate task.

## 6. What this estimate does not allocate

L11 includes the entire colored receiving/tangent expression and
retains the original favorable delta J. It does NOT include the
live base-feature current when r>0, the receiving current at
u>theta, or the literal optimized covariance copy. In particular
one may not replace the full finite-copy adaptation by its possibly
divergent frozen positive Euler term and then charge that term to
L11. A complete proof still has to allocate those pieces exactly.

For an intrinsic posterior floor, its modified T_i satisfies L1,
so L11 remains valid; its exact baseline and actual-law clauses
remain those of IFL, not those of the unmodified objective.
