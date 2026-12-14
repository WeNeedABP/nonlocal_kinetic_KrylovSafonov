# A logarithmic gain for the complete physical current at small hinge amplitude

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **HLG37**.
Status: proved refinement of HPS37's physical-current estimate;
independent audit requested. No covariance-copy or closing estimate
is asserted.

## 1. Exact scalar input and statement

Read HPS37, `repair_hinge_full_physical_amplitude_score_bound.md`,
exact `bac7fefd83b3fa8a13a56a05e444b2670198c4dc`, and HCC37,
`cdac4e0e23ff24d79836323b9d8d1a80bf60df68`, with independent audit
`652943deb2e74e2d1736b35bb0d978ae25e29c83`. The exact same actual
row, old Gaussian decision, heights, full stable marks and source
completion are used. This note improves only HPS's negative majorant.

For one sender hinge amplitude 0<p<=2 let

    ell_p=log(2e/p)>=1,
    R_p(s)=ell_p^(-sigma/2)+s^sigma ell_p^(-sigma), s>=0. (L1)

Let xi be the physical directional Gaussian score, and kappa its
scale, as in HPS. The full scalar receiving remainder T in HPS P2
satisfies

    int [T(w)]_- nu(dw)
         <=C_(d,sigma) kappa^sigma p R_p(|xi|).          (L2)

The bound is uniform over every allowed raw receiver x_+,x_-<=2.
They may depend on w and may be arbitrarily negative. At p=0 the
left side vanishes and the right side is defined to be zero.

## 2. Proof with a genuine full-mark split

Scale the mark by kappa and write r=|kappa w|, s=|xi|.
HPS's exact completed-square and bounded-receiver estimates give

    [T(w)]_-<=min{2p^2[exp(r^2/2)cosh(kappa w.xi)-1],8p}. (L3)

Choose one fixed small numerical c0>0 and put

    r_0=c0 ell_p/(s+sqrt(ell_p)).                       (L4)

For r<=r_0, choose c0 so that r^2/2+sr<=ell_p/2. The elementary
paired Gaussian inequality then gives

    exp(r^2/2)cosh(kappa w.xi)-1
       <=C exp(ell_p/2) r^2(1+s^2).

The small-mark contribution in L3 is at most

    C p^2 exp(ell_p/2)(1+s^2) r_0^(2-sigma).           (L5)

Since p^2 exp(ell_p/2)=sqrt(2e) p^(3/2), the ratio of L5 to
p r_0^(-sigma) is bounded by

    C sqrt(p)(1+s^2) r_0^2
       <=C sqrt(p) ell_p^2.

The last expression is uniformly bounded for 0<p<=2. The last
inequality follows from (s+sqrt(ell_p))^2>=s^2+ell_p and ell_p>=1.
The large-mark contribution uses the second bound in L3 and is
at most C p r_0^(-sigma). Both parts therefore have this upper
bound. Finally

    r_0^(-sigma)
       =c0^(-sigma)(s+sqrt(ell_p))^sigma/ell_p^sigma
       <=C_sigma[ell_p^(-sigma/2)+s^sigma ell_p^(-sigma)].

Restoring the scale kappa proves L2. The small part uses sigma<2;
the complete large tail uses sigma>0. No physical tail is truncated.

## 3. Actual physical current and exact pair-margin formulation

Use HPS P7 before taking negative parts, and retain its entire
favorable source. With the actual upper row bound b,

    Physical_current(q)
      >=(2/L)int mu(dz)int K sum_i p_i(eta+delta_src J_i)dy
        -C b kappa^sigma int mu(dz)int K
                       sum_i p_i R_(p_i)(|xi_i|)dy.    (L6)

The source coefficient is unchanged. In particular the logarithmic
gain was not purchased by spending a fraction of delta_src J_i.
Covariance averaging of L6 is legitimate with all correlations kept.

Let Pi be HPE37's exact old balanced pair, with marginals Kp_i mu dy,
and let

    m=p_0(z_0,y)+p_1(z_1,y)
        =2-[h_0(z_0)+h_1(z_1)]/L in (0,2],
    ell_m=log(2e/m)>=1.                               (L7)

The pair risk density is m dPi. Since p_i<=m on every such pair,
ell_(p_i)>=ell_m. The error in L6 is consequently at most

    C b kappa^sigma int
       [2ell_m^(-sigma/2)
                  +( |xi_0|^sigma+|xi_1|^sigma)ell_m^(-sigma)]dPi. (L8)

The margin m, not an unrelated actual-history weight, occurs in L8.
This is an exact use of the old-pair marginals and the monotonicity
of the displayed logarithmic functions. It does not identify Pi
with two independent actual particles.

## 4. What the logarithmic gain does and does not change

For a pair whose scores are at most R and whose margin satisfies
ell_m>=R^2, the bracket in L8 is at most C R^(-sigma).
Thus a source receiver estimate whose cost is R^sigma can cancel
that power on this particular small-margin packet. This is stronger
than bounding every sender amplitude simply by one.

On the complementary packet the margin cannot be declared small
relative to its noise. If one combines L8 only with an available
native source gain proportional to log(1/age)/R^sigma, its typical
absorption condition is still of the form

    (R^2/ell_m)^sigma <=c log(1/age)/L.                (L9)

Equation L9 is recorded to prevent an incorrect conclusion that
L2 alone removes all score costs. The complementary packet, the
literal covariance copy and the required propagation lower bound
still need an argument. No improvement of the established parameter
range or resolution of the unrestricted target is inferred here.
