# Complete subcritical projected-prior current with an untouched constant floor

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **SCC37**.
Status: proved full physical/material current bound for an original prior
with subcritical physical-score projected diameter. It holds for every
source-feasible bounded row, including the declared actual optimizer.
It retains the entire allocated constant joint floor. No arbitrary-prior
localization or copy payment is asserted.

## 1. Exact sources, objective, and restriction

Read SDH37, exact `e01edb62ea0ea94839df8bc902ebe81a4084523b`,
PHR37, `c3e6befa130e3be442f415fcbaa1b2b8af151597`, with audit
`b945ff9e446801fdfb5e8201d00b2f02d374c004`, and LFC37,
`7254636af6f7e1bd2ce2bec8d16a02e6d3ea8b66`, audited in
`6035c1640bf0fd7a6622fda35a360d0f203139dc`. GBF37,
`5dbd13c471136738fe1439a6da5b4061959399d9`, audited at
`0679d6fd79ca4ca02fbd9bacde227825ab75d37c`, identifies a further
lower bound for the retained constant joint floor, but no coercivity
claim from that source is assumed here.

Use the original unweighted power objective N or its own intrinsic
posterior floor N_e, with

    0<p<=1/2, k=c/p, c>=2, e>=0,
    P=K_Gamma mu, a_i=K_Gamma(u_i^k mu), x_i=a_i/P,
    T_i=p(x_i+e)^(p-1), phi_i=K_Gamma^*T_i,
    T_*=sum_i[(x_i+e)^p-e^p-px_i(x_i+e)^(p-1)].          (C1)

The old prior mu has mass M. Its projected diameter D is exactly
SDH's diameter of `kappa^(-1)L^T Gamma^(-1)z`, where
`L^T Gamma^(-1)L=kappa^2 I_d`. Assume

    pD^2<=1.                                            (C2)

All posteriors and tests below belong to this ENTIRE original prior.
No localized or refitted mixture is substituted.

Let the actual even row satisfy `a_0<=q(z,w)<=b`, with a_0>0,
and the original active source feasibility

    A_q f_i+delta J_i<=C_s+eta, f_i=H(1-u_i).            (C3)

Choose a_0 and b before constructing the actual law. The result is
valid for the declared objective's optimizer but uses only C3 and
the bounded row, so no different optimizer is silently introduced.

## 2. The actual colored backprojection is log-Lipschitz

The physical score of a Gaussian convolution is its conditional
source mean minus the observation. The colored posterior and the
base posterior both take their projected means in the convex hull
of the same original projected support. Consequently

    |L^T grad log x_i(y)|<=kappa D.

For an intrinsic floor,

    L^T grad log T_i=(p-1)[x_i/(x_i+e)]L^T grad log x_i,

so the same bound holds for log T_i. Gaussian convolution preserves
this directional log-Lipschitz bound: translate T_i inside its
positive convolution and integrate its two pointwise exponential
bounds. Thus, for every source and physical mark,

    |log phi_i(z+Lw)-log phi_i(z)|<=D kappa|w|.           (C4)

This argument uses the literal old test. In the unfloored case it
may first be performed on positive slots and then passed by the
same finite-stage Gaussian integrability used in PHR. Zero slots
make no colored contribution.

Independently, every positive Gaussian convolution is log-semiconvex:

    delta_w^2 log phi_i(z)>=-kappa^2|w|^2.               (C5)

Both statements are about the same source backprojection; no
unweighted replacement of a tilted source moment is made.

## 3. Exact harmonic deficit and every true receiving mean

At a source with u=u_i>0 set C=u^k phi_i(z), r=kappa|w|, and

    ell_+=log[phi_i(z+Lw)/phi_i(z)],
    ell_-=log[phi_i(z-Lw)/phi_i(z)],
    b_phi=(k-1)log{[exp(-ell_+/(k-1))
                         +exp(-ell_-/(k-1))]/2}.         (C6)

Using C4--C5 and log cosh t<=t^2/2 gives

    b_phi<=r^2/2+D^2 r^2/[2(k-1)]<=r^2,
    b_phi<=D r.                                        (C7)

For the first last inequality, C2 and k=c/p>=2/p imply
D^2/(k-1)<=1. The second estimate follows directly from
ell_+,ell_->=-Dr. In particular `b_phi<=min(r^2,Dr)`.
The deficit may be negative; only its positive part can produce
the adverse estimate below.

Let the two ACTUAL receiving features be u_+,u_- in [0,1]. Their
colored receiving/tangent expression is

    B_col=u_+^k phi_+ +u_-^k phi_- -2u^k phi
                    -k u^(k-1)phi(u_++u_--2u).          (C8)

Minimizing the two nonnegative receiving powers independently over
[0,infinity) is a legitimate lower bound. The exact result is

    B_col>=-2(k-1)C[exp(b_phi/(k-1))-1].                (C9)

When min(r^2,Dr)<=c_1 k with a sufficiently small absolute c_1,
this gives `(B_col)_-<=C u^k phi min(r^2,Dr)`. For every mark,
the TRUE cap u_++u_-<=2 gives the separate bound
`(B_col)_-<=2k u^(k-1)phi`. Combining the two regions yields

    (B_col)_-<=C k u^(k-1)phi
                         min(r^2/k,Dr/k,1).             (C10)

No mean-preserving assumption is present. Inactive-color receiving
births are nonnegative and can be retained. At u=0 the sending and
tangent terms vanish, so the bound extends by zero.

## 4. Same-prior integration and the saturated-linear stable clock

The simple zero-noise-weight case of LFC's exact Holder estimate is

    int u_i^(k-1)phi_i dmu<=pM.                         (C11)

Indeed `u_i^(k-1)<=u_i^(k(1-p))` because kp>=1. Holder gives
`K(u_i^(k-1)mu)<=a_i^(1-p)P^p`; multiplication by
`T_i<=pP^(1-p)a_i^(p-1)` and integration gives C11. This is
an actual colored Euler weight, not an unweighted action estimate.

For fixed D with D^2<=k, full stable radial integration gives

    int_0^infinity min(r^2,Dr,k)r^(-1-sigma)dr
       <=C_sigma k^(1-sigma)D^sigma,                   sigma<1,
       <=C D[1+log(k/D^2)],                            sigma=1,
       <=C_sigma D^(2-sigma),                          sigma>1. (C12)

The split points are r=D and r=k/D. The true cap controls every
far mark; the quadratic expression is never integrated beyond
its valid region without the saturation.

Let W_sigma(p,D) be SDH's exact function

    (pD)^sigma,                              sigma<1,
    pD[1+log(1/(pD^2))],                     sigma=1,
    pD^(2-sigma),                            sigma>1.

Combining C10--C12, k=c/p, and both colors shows that for every
nonnegative residual row bounded by b_res,

    int mu int (residual row) B_col dm
        >=-C_(d,sigma)b_res A_(c,sigma)M
                              kappa^sigma W_sigma(p,D), (C13)

where the explicit fixed-power dependence may be taken as

    A_(c,sigma)=c^(1-sigma),                    sigma<1,
    A_(c,1)=1+log c,
    A_(c,sigma)=1,                             sigma>1. (C14)

The constants are independent of p,H,e and the original colored
feature masses. In particular no exponential intrinsic-floor
constant has appeared.

## 5. Complete current while retaining the global constant floor

Write the SAME actual row as q=a_0+r_q, with
`0<=r_q<=b-a_0`. The original constant-row Euler cancellation
gives the exact complete material/physical identity

    J_complete=S_q+a_0 B_joint
                   +int mu int r_q[B_base+sum_i B_col,i]dm. (C15)

Here B_joint is the complete nonnegative constant joint Bregman
floor with the true receiving heights and old-output decisions.
It is defined after the exact integrated Euler cancellation, not
by deleting a decision tangent sourcewise. All terms may first
be kept on common finite annuli and then passed in their combined
form; no separately infinite frozen reserve is subtracted.

The source term is

    S_q=-int sum_i pi_i A_q f_i dmu,
    pi_i=(k/H)u_i^(k-1)phi_i,
    S_q>=delta int sum_i pi_i J_i dmu
                         -2c(C_s+eta)M/H.               (C16)

The inactive sending cap has zero price. The total price bound
in C16 is C11 multiplied by k/H. Thus every original material
and source contribution has been retained.

Apply C13 ONLY to the residual row r_q. SDH's full passive-base
estimate similarly bounds its negative base current by
`C(b-a_0)M kappa^sigma W_sigma`. Consequently

    J_complete >= a_0 B_joint
             +delta int sum_i pi_i J_i dmu
             -2c(C_s+eta)M/H
             -C_(d,sigma)(b-a_0)[1+A_(c,sigma)]M
                                  kappa^sigma W_sigma(p,D). (C17)

The entire displayed constant floor is UNSPENT by the negative
estimate. In particular any independently justified GBF/GGR/GNR
or defective Fisher lower bound for that same floor may be applied
after C17, with its exact original scope. No such lower bound is
assumed here, and the literal observer copy is not counted twice.

For fixed c and `D sqrt(p)->0`, W_sigma=o(p^beta). For fixed D,
the rates are precisely p^sigma, p log(1/p), and p in the three
order ranges. They are compatible with SPO's selected logarithmic
calibration and are weaker than the false universal Cp assertion
at order one.

## 6. What remains before a native conclusion

C17 is a complete restricted physical-current estimate, not merely a
raw negative-part or material-capacity estimate. It applies to an
actual selected law whenever its ORIGINAL prior has the stated
projected diameter, and it requires no enlarged box beyond the
already declared bounded row.

The prior-diameter hypothesis is substantive. Stable kinetic histories
generally have unbounded phase tails, and an arbitrary prior may have
critical separation D comparable to p^(-1/2) even when its ordinary
mass is tight. One cannot partition or truncate that prior, refit the
posteriors, apply C17 to the pieces, and call the result the original
current. The actual mixture-label and tail terms must first be
retained and paid. The critical regime also requires a genuine
constant-floor Fisher comparison rather than the vanishing clock
of this note.

For a random observer a direct valid version averages the right
side with its literal correlated pair (kappa_N,D_N). A uniform
calendar estimate then requires that actual expectation to be
bounded; no factorization is inferred. For deterministic DGI/DGO
the displayed fixed-Gaussian statement is the immediate interface.

No native endpoint, global history, covariance copy, or unrestricted
regularity theorem has been supplied by the projected-diameter
assumption. Those are the remaining transfer obligations.
