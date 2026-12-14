# True receivers and the retained chain birth pay a logarithmic shift clock

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **RCL37**.
Status: proved pointwise receiving/resource inequality for the new
powered-cap law. It does not yet control the signed rough-row covariance.

## 1. Same-law inputs and notation

Use VSL37 v2, `potential_powered_cap_source_law_and_chain_birth.md`,
exact `2e9f66627ea66e4c359768e9340fdaa44491b746`, audited at
`a82520906316c53dc24b79808e63cf842ae925ea`; and RCD37,
`challenge_rough_row_covariance_and_true_receiver_decomposition.md`,
exact `445f86586419687d3687c5f6a24e4fb1b6f72060`, audited at
`fbac3e00ba3dc07146bae90978323880661bb3d1`.

Work with VSL's unfloored positive slot on its new actual law. Fix
alpha>=2, v=u^alpha, 0<p<=1/4, m=2/p, and the same actual Gaussian
observer. Set

    R=K(v^m mu)/(K mu), B=K(R^(p-1)),
    pi_v=2v^(m-1)B, epsilon=1/(m-1)=p/(2-p).

At one original source z with v(z)>0 and one oriented mark h=Lw,
let v'=u(z+h)^alpha be the TRUE receiving field. Write

    theta=v'/v>=0,
    s=epsilon log[B(z+h)/B(z)],
    v_star/v=exp(-s).                                  (L1)

The source q(z,w)>=a_0>0 and the fixed retained-birth coefficient
rho_0>0 are the same ones in the complete current. In VSL one may
take rho_0=rho_v. Their two available resources are

    E_rec=p B_h D_m(v',v_star),
    pi_v D_alpha(u',u),                                (L2)

where the power Bregman D_m and the original chain birth D_alpha
have their literal true receivers. They are nonnegative. No scalar
source budget or receiving value is recomputed under an auxiliary
posterior.

Define the nonnegative clock

    W_alpha(s)=(exp(-s/2)-1)^2,                   s<0,
    W_alpha(s)=min(s^2,s,alpha),                 s>=0. (L3)

Then the following uniform estimate holds:

    q E_rec+rho_0 pi_v D_alpha(u',u)
       >=[min(a_0,rho_0)/64] v^m B W_alpha(s).          (L4)

The constant is independent of p, alpha, v, posterior rarity, the true
upper cap, and the mark. A zero sending v contributes zero on the right
and only nonnegative receiving terms on the left.

## 2. Normalize only after retaining the true receiver

For x>=0 define

    D_m(x,1)=x^m-mx+(m-1),
    d_alpha(theta)=theta-1-alpha(theta^(1/alpha)-1).

Direct substitution in L2 gives the exact formulas

    E_rec/(v^m B)=p exp(-s)D_m(exp(s)theta,1),
    pi_v D_alpha(u',u)/(v^m B)=2d_alpha(theta).         (L5)

The second identity uses u'=u theta^(1/alpha); it is not an
approximation for a small field increment. At theta=0 the continuous
value is d_alpha(0)=alpha-1.

For fixed theta, d_alpha is increasing in alpha>=1. Indeed the
derivative of alpha(theta^(1/alpha)-1) is
`exp(x)(1-x)-1<=0`, where x=log(theta)/alpha. It follows that

    d_alpha(theta)>=d_2(theta)=(sqrt(theta)-1)^2.        (L6)

The endpoint theta=0 follows directly or by continuity.

## 3. A uniform square for either sign of the backprojection shift

For every m>=2 and x>=0,

    D_m(x,1)>=(m-1)(x-1)^2.                            (L7)

Subtracting the right side gives
`x[x^(m-1)-(m-1)x+(m-2)]>=0`, which is the tangent inequality
for the convex power x^(m-1). Combining L5 and L7 gives

    E_rec/(v^m B)
       >=(2-p)exp(s)(theta-exp(-s))^2
       >=(2-p)(sqrt(theta)-exp(-s/2))^2.               (L8)

The second inequality uses
`exp(s)(sqrt(theta)+exp(-s/2))^2>=1` and is valid for BOTH signs
of s. Since 2-p>=7/4, quadratic completion with L6 yields

    q E_rec+rho_0 pi_v D_alpha
       >=[min(a_0,rho_0)/2]v^mB(1-exp(-s/2))^2.       (L9)

The safe coefficient 1/2 is smaller than the exact harmonic square
coefficient obtained from 7/4 and 2. For s<0 this proves more than
L4. In particular a large downward backprojection ratio is paid with
an exponential-in-|s| square, not an unweighted source tail estimate.

For 0<=s<=4, the inequality
`1-exp(-s/2)>=[(1-exp(-2))/4]s` and L9 give at least
`min(a_0,rho_0)v^mB s^2/64`. This also dominates L4 on that interval.

## 4. Deep receiving suppression has a truncated logarithmic price

For ell=-log(theta)>=2 and alpha>=2,

    d_alpha(exp(-ell))
       =exp(-ell)-1+alpha(1-exp(-ell/alpha))
       >=(1/8)min(ell,alpha).                          (L10)

For 2<=ell<=alpha, use
`1-exp(-ell/alpha)>=(1-exp(-1))ell/alpha` and subtract at most one.
For ell>=alpha, use the value at ell=alpha or monotonicity in ell;
`alpha(1-exp(-1))-1>=alpha/8` for alpha>=2. These checks also
include alpha=2 and the endpoint theta=0.

Now let s>=4. If theta<=exp(-s/2), L10 gives

    2rho_0 d_alpha(theta)
                     >=(rho_0/8)min(s,alpha).          (L11)

If theta>exp(-s/2), the receiver is above its unconstrained optimum
exp(-s). The convex expression in L5 is increasing there, so

    E_rec/(v^mB)
       >=p exp[(1/p-1)s]-2exp(-s/2)+(2-p)exp(-s)
       >=s.                                           (L12)

For the last inequality, `p exp[(1/p-1)s]` is decreasing in p on
0<p<=1/4 when s>=4, and its value at p=1/4 is exp(3s)/4. This
already dominates s+2 on that interval. Thus either the actual cap
falls enough to incur its literal chain birth, or the actual receiving
surplus is large. L11--L12 prove L4 for s>=4.

## 5. Honest full-current use and its remaining gate

The inequality is pointwise in the original source and receiver.
It can first be integrated on the same finite symmetric annulus as
the original current. Since the two allocated resources and the
right-hand side are nonnegative, their full stable interpretation
uses monotone convergence and retains every small and large mark.

The normalized weight is exactly `v(z)^m B(z)mu(dz)`, the original
old Euler source weight. It is not the physical unweighted height
measure. Its occurrence is legitimate here because both paid resources
carry the same original material/receiving coefficient before division.

RCD's analytic constant floor and its nonnegative excess source piece
do not use E_rec or the retained VSL birth. They can therefore remain
available while L4 spends these two resources ONCE. Conversely, an
argument that uses L4 cannot spend those same full resources again
without an explicit fractional allocation. Multiplying L4 by a fixed
fraction gives the corresponding partial allocation when desired.

The shift s is the scaled change of the same old Gaussian
backprojection B. This is a concrete controlled clock, but the signed
rough-row covariance still involves the different output quantity
`delta_h^2(R^p)` and the difference of base and colored posterior row
averages. No comparison between that covariance and W_alpha(s) has
been proved here. The source price, raw optimization, native geometry,
and remaining chronology stay exactly those of VSL. There is no
claim of complete-current closure or of the main regularity result.
