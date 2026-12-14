# The intrinsic floor preserves the square-root critical parameter cost

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **CIF37**.
Status: proved analytic parameter/covariance continuation and moving
baseline ledger. No new full-current or copy-payment theorem is asserted.

## 1. Exact sources and parameters

Read CGI37,
`repair_critical_power_covariance_parameter_interpolation.md`,
exact `b79270d732c24020b45d82410706ca58920a54d4`, and IFL37,
`potential_intrinsic_posterior_floor_source_and_actual_law.md`,
exact `e627cd588e8adbd65ec8c1671442d770280ae0ad`. The exact
IPF, MPB and actual-law sources are recorded in those notes.

Fix L_0>0, B=exp(-L_0), and 0<p<=1/2. In the weighted case
take r>1 and ell=c-r>=1 (hence c>=2), and write

    e(p)=B^(1/p),
    ell=c-r>0, k=r+ell/p, b=u_0^r+u_1^r

for the weighted-base case. For the unweighted-base case take
c>=2 and put b=1, ell=c, k=c/p. Thus the original convex-baseline
and kp>=1 source hypotheses hold throughout the parameter path.
The two actual cap fields remain disjoint,
bounded by one, and fixed while taking the parameter derivative.

The actual arrays and values are

    P=K(b mu), a_i=K(u_i^k mu), U_r=int b dmu,
    N_e=sum_i int P^(1-p)(a_i+eP)^p-2B U_r,
    U_e=int sum_i b[(u_i^(ell/p)+B^(1/p))^p-B]dmu,
    Z_e=N_e-U_e.                                         (F1)

On the support of u_i, b=u_i^r in the weighted case, so U_e
is exactly IFL's disjoint-source baseline. The inactive term
in its sum is zero. In the unweighted case the same formula
uses b=1 and ell=c.

## 2. An exact finite-index analytic representation

Introduce, solely for the following calculation, the measure

    mu_star=b mu tensor(delta_real+delta_floor).

Its physical-coordinate pushforward is 2b mu. At the two
coincident indices define the bounded features

    v_i(z,real)=u_i(z),
    v_i(z,floor)=B^(1/ell),
    k_star=ell/p.                                        (F2)

The Gaussian depends only on the original physical coordinate z.
The new index is an analytic representation of a sum, not a new
physical cohort, process, or actual-law construction. Its base
array is 2P and its colored array is exactly a_i+eP. Therefore
its unweighted power sum obeys the exact identity

    N_star=2^(1-p) N_tilde,
    N_tilde=N_e+2B U_r.                                  (F3)

CGI's unweighted proof applies to arbitrary bounded features; it
does not require disjointness in that case. Its Gaussian own-noise
argument is unchanged by the finite index. The reference mass is
2U_r<=2M, independent of p.

Consequently, along Gamma=p Sigma+Gamma_floor with Sigma fixed
positive and Gamma_floor fixed positive semidefinite, CGI gives

    dN_star/dp<=C_n(2U_r)/sqrt(p).

Differentiate F3. Since N_tilde<=2sqrt(2)U_r,

    dN_e/dp=dN_tilde/dp
       <=log(2)N_tilde+2^(p-1)C_n(2U_r)/sqrt(p)
       <=C_n M/sqrt(p).                                 (F4)

Every occurrence of e(p), including its exponential derivative,
is included in this exact identity. The constant is independent
of L_0, c, r, the source rarity, and the covariance.

## 3. The genuine baseline derivative is favorable

For fixed A,B in [0,1], B>0, let

    Q_p(A,B)=(A^(1/p)+B^(1/p))^p.

If lambda_j are the two normalized summands inside the parentheses,
direct differentiation gives

    partial_p Q_p=Q_p[-sum_j lambda_j log lambda_j],
    0<=partial_p Q_p<=log(2)Q_p<=log(2)(A+B).              (F5)

The formula extends to A=0 by continuity and then has derivative
zero. In F1 take A=u_i^ell. Since B is independent of p, F5 proves

    0<=partial_p U_e<=C M.                               (F6)

Subtracting the actual baseline from F4 is therefore favorable:

    d/dp Z_e(p,p Sigma+Gamma_floor)<=C_n M/sqrt(p).         (F7)

In particular, for 0<p_1<p_0<=1/2,

    Z_e(p_1,p_1 Sigma+Gamma_floor)
       >=Z_e(p_0,p_0 Sigma+Gamma_floor)-C_n M sqrt(p_0).   (F8)

This is a one-sided variation estimate, not monotonicity. Its
analytic finite-index representation has not changed the actual
posterior or the actual physical row being optimized.

## 4. Exact cost of a decreasing calendar-time parameter

Let p(t) be predeclared, positive and nonincreasing on a closed
time interval, with p(0)=p_0<=1/2. Set e(t)=B^(1/p(t)) and use
the original source-feasible actual law with the current-time
functional F1. Its scalar u derivative still satisfies the IFL
bound 0<=g_(p,e)'(u)<=c u^(c-1), and its u Bregman is nonnegative.
The new explicit parameter derivative has the sign and bound
in F5--F6. It must be counted separately from the physical field
derivative.

Write G(t,z) for the baseline integrand in F1. The original
source inequality yields

    dU_e/dt>=p'(t)int partial_p G dmu-c C_s M/H
           +int[sum_i B_(e,i)^q
                     +(delta/H)sum_i g_(p,e)'(u_i)J_i]dmu. (F9)

At a fixed p, the largest baseline value at a complementary source
is g_p(1). By F5 it is nondecreasing in p, so along decreasing
p(t) the upper bound M g_(p(t))(1) is nonincreasing. If the
actual entrance defect is epsilon_0, integration of F9 gives

    int_0^S int[sum_i B_(e,i)^q
               +(delta/H)sum_i g_(p,e)'(u_i)J_i]dmu dt
       <=epsilon_0+c C_s M S/H+C M(p_0-p(S)).               (F10)

The last term is necessary: partial_p g_p(u) need not attain
its largest value at u=1. Thus one cannot simply reuse the
fixed-p O(1/H) ledger without accounting for the moving baseline.

The exact paired chain inequality from IFL still gives, at each
current p(t),

    J_G<=H^(-1)sum_i g_(p,e)'(u_i)J_i+sum_i B_(e,i)^1.

Because q>=a>=delta, F10 implies

    int_0^S int J_G dmu dt
           <=[epsilon_0+c C_s M S/H+C M p_0]/delta.        (F11)

The full baseline variation and material derivative likewise have
their original IFL bounds with an additional C M p_0. This follows
from F9, |p'|partial_p G<=C M|p'|, the nonincreasing upper
baseline, and the bound b_row J_G for its full physical generator.
Thus an actual raw-objective comparison using this baseline has
total cost O(Q/H+Q p_0), with the original row/headroom dependence
kept explicit. A different selected objective still requires its
own actual law; F10 does not identify two optimizers.

## 5. Calendar parameter/covariance interface and remaining obligations

If a declared observer admits the representation
Gamma(t)=p(t)Sigma(t)+Gamma_floor, then its joint p and isotropic
prefactor contribution to dZ_e is bounded below, by F7, by

    -C_n M |p'(t)|/sqrt(p(t)).                            (F12)

Its integrated cost is O(M sqrt(p_0)). This statement includes
the e(t) derivative and the actual baseline parameter derivative.
It does not include the separate normalized-covariance variation,
the actual physical/shared-receiver current, or a second copy.

Any use with a future Poisson observer must first prove the exact
law-level representation and identify F12 as part of its WHOLE
boundary copy plus parameter derivative. Adding F12 to an already
counted full copy would double count. On a fixed positive p band,
IFL's bounded current-time tests permit its usual continuity steps,
but a time-dependent objective must be declared before constructing
its actual selector. No old fixed-p optimizer is silently reused.

The new unconditional results are F7 and the moving-baseline
ledgers F10--F11. They leave the high-feature physical/copy
comparison and the normalized covariance shrink as genuine
remaining tasks.
