# Paired true receivers and full curvature pay a stiff mean clock

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **PJM37**.
Status: proved pointwise paired scalar reserve on the actual powered-cap
law. It is not a payment of every signed selected mean.

## 1. Inputs and the exact paid resources

Use VSL37 v2, exact `2e9f66627ea66e4c359768e9340fdaa44491b746`,
audited at `a82520906316c53dc24b79808e63cf842ae925ea`; RCD37,
exact `445f86586419687d3687c5f6a24e4fb1b6f72060`, audited at
`fbac3e00ba3dc07146bae90978323880661bb3d1`; RCL37, exact
`d7b4e7cc09fbd3a5bd4d2610c5500bb299409a88`, audited at
`cb3a10aa04886ba9085a759fb58fd866ae1f2da3`; and SMR37,
`challenge_paired_gaussian_base_reassignment_clock.md`, exact
`3e7b87fd599ed4f6ff4447963bf4e29df4ccc220`.

The repair worker proposed retaining the 1/p stiffness of the true
receiver remainder together with the literal paired J_v resource.
The exact reduction and uniform two-sided mean estimate below were
then derived by this author. The suggestion is credited; no independent
audit is claimed by this attribution.

At one source with v>0 fix p in (0,1/4], m=2/p, and its original
old backprojection B. For a paired mark write

    T_+=v_star,+/v=(B/B_+)^(1/(m-1)),
    T_-=v_star,-/v=(B/B_-)^(1/(m-1)),
    theta_+=v_actual,+/v, theta_-=v_actual,-/v,
    T=T_++T_->0, S=theta_++theta_->=0.                 (P1)

Both receiving fields are their actual original values. The even
physical row q(z,w) is at least a_0>0. The selected source retains
`delta_0 pi_v J_v`, with delta_0>0 and pi_v=2v^(m-1)B. Normalize
the two available resources by the original Euler weight v^mB:

    E_pair/(v^mB)
      =q p sum_(+,-) T_+ D_m(theta_+/T_+,1),
    delta_0 pi_v |delta_w^2 v|/(v^mB)
      =2delta_0 |S-2|.                                (P2)

In the summation each sign has its own T and theta. The stable
integration convention is paired `dm=nu_sigma/2`; P2 matches that
convention exactly.

Define the continuous nonnegative mean clock

    H_p(x)=min(|x|,x^2/p).                             (P3)

Then, uniformly in p, the posterior, the source height, both true
receivers, and their upper caps,

    E_pair+delta_0 pi_v |delta_w^2 v|
       >=[min(a_0,delta_0)/256]v^mB H_p(T-2).          (P4)

The zero sending v case has zero right side and nonnegative receiving
cost, as usual. This estimate uses no source-position moment.

## 2. Perspective convexity reduces the entire pair to one scalar

Convexity of x^m and the weights T_+/T,T_-/T imply

    sum T_+ D_m(theta_+/T_+,1)>=T D_m(S/T,1).           (P5)

The linear and constant parts in D_m have the same exact sums, so
P5 does not discard a paired material term. Equality in the relaxed
fixed-S problem occurs when theta_+/T_+=theta_-/T_-=S/T. True caps
may forbid that equality, in which case the actual reserve is larger.

It remains to bound, for T>0 and S>=0,

    a_0 p T D_m(S/T,1)+2delta_0 |S-2|.                (P6)

Since its first term is convex and minimized at S=T, and its second
at S=2, projecting S onto the interval with endpoints T and 2 can
only decrease P6. We may minimize on that interval without changing
the direction of the lower comparison.

## 3. Relaxed mean below two: the upward receiver stiffness is 1/p

Suppose T<=2, Delta=2-T, and S=T+x with 0<=x<=Delta. For t>=1,
the power Hessian gives

    D_m(t,1)>=m(m-1)(t-1)^2/2.

Consequently the first term of P6 is at least

    a_0(m-1)x^2/T>=a_0(m-1)x^2/2
                              >=(7a_0/(8p))x^2.       (P7)

For any A>0,

    min_(0<=x<=Delta)[A x^2+2delta_0(Delta-x)]
                           >=min(A Delta^2,delta_0 Delta).

This follows by the exact minimizer x=min(Delta,delta_0/A).
Together with P7 it proves P4 in this range, with considerably more
than the stated safe constant.

There is also a useful stronger crossed-mean statement. If the TRUE
receiving mean S>=2 while the relaxed mean T<2, the receiver term
alone satisfies

    E_pair>=a_0(m-1)(2-T)^2 v^mB/T
                       >=(7a_0/(8p))(2-T)^2 v^mB.     (P8)

No J_v resource is used in P8. This is the actual situation where
a relaxed downward receiving mean must be moved above the old mean
to produce true downward height curvature. The source selector's sign
classification must still be applied in its original variables.

## 4. Relaxed mean above two: the power Bregman has a linear tail

For every m>=2 and 0<=r<=1,

    D_m(1-r,1)>=(1/32)min(m^2r^2,mr).                 (P9)

For r<=1/m, integrate the lower Hessian bound
`m(m-1)(1-1/m)^(m-2)>=m^2/(2e)` twice. For r>=2/m,
`D_m(1-r,1)>=mr-1>=mr/2`. On the intervening interval use
monotonicity in r and
`D_m(1-1/m,1)=(1-1/m)^m>=exp(-2)`.
These inequalities prove the safe coefficient in P9 also for
noninteger m.

Now suppose T>=2, Delta=T-2, and S=T-x with 0<=x<=Delta.
Equation P9 gives

    a_0 p T D_m(S/T,1)
                    >=(a_0/16)min(x,x^2/(pT)).        (P10)

If x>=Delta/2, the right side is at least
`(a_0/64)min(Delta,Delta^2/(pT))`. If x<Delta/2,
the source term in P6 is at least delta_0 Delta. Thus P6 is at least

    min(a_0/64,delta_0)min(Delta,Delta^2/(pT)).

For Delta<=1, T<=3; for Delta>=1, p<=1/4 gives
`Delta/(pT)>=1`. Therefore

    min(Delta,Delta^2/(pT))
                   >=(1/3)min(Delta,Delta^2/p).        (P11)

This proves P4 with its safe constant 1/256. The argument retains
the linear tail of the true power Bregman; replacing it globally by
a 1/p quadratic would be false below the receiving optimum.

## 5. Interpretation at a critical symmetric receiving profile

If T_+=T_-=exp(-s) with 0<=s<=1, then |T-2| is comparable to s.
Thus P4 pays a structural multiple of

    v^mB min(s,s^2/p),                                (P12)

rather than only the unpaired quadratic s^2. For a specified critical
profile with s comparable to |t| near zero, the corresponding stable
integral over 0<|t|<1 scales as

    1,                    0<sigma<1,
    log(1/p),             sigma=1,
    p^(1-sigma),          1<sigma<2.

These are obtained by splitting the literal integral at |t|=p.
If the physical critical rescaling contributes p^(sigma/2), its
near-zero price is respectively p^(sigma/2), p^(1/2)log(1/p), and
p^(1-sigma/2). This is a diagnostic consequence only when that
profile and its same-source weight are actually present. It does not
assert such a shape for a general native law.

## 6. Allocation and the remaining signed problem

The two resources in P4 are actual nonnegative terms of VSL/RCD.
They may be integrated on finite common annuli and then monotonically
over all marks. The weight v^mB is retained exactly. The BRH analytic
constant floor uses neither the true receiving excess nor J_v, so
its positive Fisher reserve is still available.

To use P4 simultaneously with RCL's logarithmic backprojection clock,
split E_pair into two fixed fractions. Use one half with the full
delta_0 J_v resource in P4, and the other half with the retained
rho_v B_alpha resource in RCL. This simply replaces the lower row
a_0 in both scalar estimates by a_0/2. It avoids spending the same
receiver surplus twice.

The mean clock is a positive resource, not automatically a lower bound
for the complete signed selected current. Its coefficient can be
smaller than the rough contrast multiplying a remaining mean, and
the current includes original raw optimality and signed capacity.
SMR makes the fluctuation O(p), but its explicit mean terms still need
an honest allocation using the selector, true cap, native exterior,
and any additional birth. No target or full-current closure is claimed.
