# The far mean-increasing power branch and exponential rarity

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **PFT37**.
Status: exact scalar far-mark limit and actual two-Gaussian rare-source
scaling. This is a diagnostic of a specific proposed current comparison,
not a native counterexample or a full integrated-current obstruction.

Version 2 retains the FULL favorable source from the added baseline,
as pointed out by the parent. Version 1, exact
`a3f1886cd8f9ff0bd20440a904bc0e2813fd6e0c`, allocated only its
Bregman part and is preserved at
`../versions/potential_power_far_receiver_branch_and_exponential_rarity_a3f1886c.md`.
The rare-source limit T15 is unchanged, but the common-source
baseline allocation must include the extra source in this version.

## 1. Literal paired current and a declared baseline allocation

Use PCD37, exact `2e21ffa379a03cbac562fd8ce7ea21861bb73f5a`, and its
full source-completed IPF receiving expression. PRL37,
`potential_equal_height_power_limit_and_reverse_entropy_copy.md`, exact
`016b1fecf835f8ea8c9fcdfa6e4f24676074ccab`, supplies the separate
fixed-covariance high-power interpretation. The new regime below is
not obtained by exchanging that note's excluded covariance/mark limits.

At one active source let u in (0,1), U=1/u, r>1, c>r,
ell=c-r and k=r+ell/p. Write the ACTUAL old backprojections as

    A=phi_*(z), B=u^(k-r)phi_i(z), P=rA+kB,
    A_+,A_-,B_+,B_->0,    eta=delta/q in (0,1].

For a multiplier M>=0 of the FIXED-c power Bregman, the coefficient
inside PCD's u^r normalization is

    m=M u^(c-r)=M u^ell.                              (T1)

It is not the same source-independent number M when heights differ.
The complete paired scalar, with that separately declared allocation,
is

    Phi_m(s_+,s_-)
       =sum_(sign) [A_sign s_sign^r+B_sign s_sign^k
                                             +m s_sign^c]
          -2(A+B+m)-(P+mc)(s_++s_--2)
          +eta(P+mc)|s_++s_--2|,
    0<=s_+,s_-<=U.                                   (T2)

The physical source-completed contribution is q u^r Phi_m/2.
The added baseline contributes both its full Bregman and the
favorable paired source eta mc|s_++s_--2|. Its linear term has
already been included in P+mc. Neither resource can be charged twice.
Keeping only eta P would be a weaker, legal Bregman-only allocation,
but is not the complete augmented source being tested here.

## 2. Exact far-mark reduction to one receiver

Suppose along a receiving direction

    B_bad -> infinity, A_bad stays bounded,
    A_good -> A_g>0, B_good -> B_g>0.                 (T3)

All old-source quantities and p are fixed during this far-mark
limit. The minimizing bad receiver tends to zero. Indeed the dual
multiplier stays in the compact interval
[(1-eta)(P+mc),(1+eta)(P+mc)]; its receiving derivative bounds
k B_bad s_bad^(k-1). Its receiving power value also tends to zero.
The exact limiting minimum is consequently

    min_(0<=s<=U) {G(s)-2(A+B+m)
                        -(P+mc)(s-2)+eta(P+mc)|s-2|},
    G(s)=A_g s^r+B_g s^k+m s^c.                       (T4)

This is a convex one-variable problem. If U>2, put

    ell_-=(1-eta)(P+mc),  ell_+=(1+eta)(P+mc).

Its branches are exactly:

* G'(2)>ell_+: a root G'(s)=ell_+ below 2;
* ell_-<=G'(2)<=ell_+: the cusp s=2;
* G'(2)<ell_-: the root G'(s)=ell_- above 2, capped at U.

In the last case the cap is reached precisely when G'(U)<=ell_-.
When U<=2 only the first-side derivative is relevant and the
minimizer is min(U,(G')^(-1)(ell_+)). These statements include
one-sided equality cases and the harmless zero-multiplier endpoint.

If U>2 and the upper cap is active, the EXACT far value is

    A_g U^r+B_g U^k-2(A+B)
        -(1-eta)P(U-2)
        +m[U^c-2-(1-eta)c(U-2)].                     (T5)

The coefficient -(1-eta)P(U-2) is the mean-increasing source-price
term. It is absent from a calculation restricted to s_++s_-=2.
For fixed p, it remains even after the literal positive paired-
curvature reserve has been included.

## 3. What the central exponential calculation actually controls

For the pure colored slot B_+=B exp(a.w), B_-=B exp(-a.w), the
mean-preserving constrained value is

    2B{cosh[(a.w)/(k-1)]^(-(k-1))-1}.                (T6)

For k>=2, the FULL stable integral of its debit is comparable to

    B |a|^sigma (k-1)^(-sigma/2).                    (T7)

To prove this, rotate the mark direction and scale y=(a.w)/sqrt(k-1).
The remaining profile is 1-cosh(y/sqrt(k-1))^(-(k-1)). It is bounded
above by min(y^2/2,1), and bounded below on a fixed annulus by a
positive constant uniformly for k>=2. Dominated convergence also
identifies its Gaussian-profile limit as k tends to infinity.

But the central multiplier in this example is

    kB cosh[(a.w)/(k-1)]^(-(k-1)).                    (T8)

It lies below the permitted lower dual endpoint as soon as the
cosh factor is below 1-eta. Thus T7 is an all-mark estimate for the
MEAN-PRESERVING RESTRICTED problem, not for the complete PCD minimum.
The actual mean-increasing branch and the upper cap must then be
handled as in T4--T5. A full-current proof may not use T7 after
discarding those marks.

## 4. Actual unequal-height two-Gaussian posterior

Take two atoms z_j,z_i, common Gaussian covariance Gamma, masses
m_j and epsilon, and own heights u_j,u_i in (0,1). The source
supports may be distinct spatial sheets so true velocity marks
stay on their own color sheet. No native field/history realization
is asserted by that frozen prior description.

Let K_j,K_i be the two Gaussian output densities and define the
ACTUAL weighted-base posterior

    P_r=m_j u_j^r K_j+epsilon u_i^r K_i,
    zeta_i=epsilon u_i^r K_i/P_r, zeta_j=1-zeta_i.

Because p(k-r)=ell, the old output tests are exactly

    T_*=(1-p)[u_j^ell zeta_j^p+u_i^ell zeta_i^p],
    u_i^(k-r) T_i=p u_i^ell zeta_i^(p-1).             (T9)

Along a physical mark direction on which the Gaussian likelihood
ratio tends to infinity and zero on opposite ends, the source-i
backprojections have the literal limits T3 with

    A_g=(1-p)u_i^ell,       B_g=p u_i^ell.            (T10)

The old source P can nevertheless be very large when color i is
rare. It must not be replaced by its limiting receiving value.

Let N_i be the actual i-th IPF slot value. Euler/Fubini gives the
particularly useful EXACT identity at this single occupied atom:

    epsilon u_i^r B=p N_i,
    epsilon u_i^r kB=kp N_i.                         (T11)

Let d_G^2=(z_i-z_j)^T Gamma^(-1)(z_i-z_j). The Gaussian affinity
and the concavity of t^(1-p) give

    R_p<=N_i<=R_p+epsilon u_i^c,
    R_p=epsilon^p m_j^(1-p) u_i^(kp) u_j^(r(1-p))
                                  exp[-p(1-p)d_G^2/2].          (T12)

No asymptotic posterior substitution is needed for this estimate.
It remains valid for p-dependent masses and covariances.

## 5. A rare-source scaling that activates the far cap

Now take

    epsilon=exp(-L/p),   d_G^2=A_*/p,
    m_j ->1,            L>ell log(1/u_i),
    u_i<1/2,            0<eta<1,                    (T13)

with L,A_*,u_i,u_j,r,c,eta fixed and M in T1 fixed. Equation T12
gives

    N_i -> N_*=exp(-L-A_*/2)u_i^ell u_j^r>0.          (T14)

Also 0<=A<=2, since T_* is bounded by two. Therefore
epsilon u_i^r P ->ell N_* by T11. The old P grows like
exp(L/p), while G'(U) grows at most like
exp[ell log(1/u_i)/p] times a polynomial factor. The strict
inequality in T13 consequently guarantees that the FAR limiting
problem is on its saturated mean-increasing branch for all small p.

Multiply the exact T5 by the source mass and q u_i^r/2. The good
receiver's colored value tends to zero after that multiplication:
its exponential rate is -(L-ell log(1/u_i))/p. The bounded base
terms and the entire fixed-M Bregman term are O(epsilon), while
epsilon u_i^r B=pN_i tends to zero. The resulting sequential limit
(far receiving mark FIRST, then p down to zero) is

    -[(q-delta)ell/2] N_* (1/u_i-2) <0.              (T15)

This is first order in the rare OBSERVED slot N_*, although the
unweighted rare mass and its own fixed-c baseline allocation tend
to zero. A calculation with fixed rarity, or with caps U<=2, need
not expose this branch.

## 6. Interpretation and limits of the diagnostic

T15 identifies a real source-price term that any proposed full
power/copy comparison must retain. It is not a proof that the
complete two-source physical current is negative. The common
source's current, its fixed-c Bregman birth, and the actual raw
optimizer/source constraint have not been dropped from that full
problem. In particular a fixed baseline multiplier can act on the
COMMON source even though its rare-source contribution in T15
vanishes. Its honest MPB/IPJ ledger must be used for such an
allocation.

Nor does a far-mark limit alone justify a lower bound on a full
stable integral uniformly in p. The location and width of the
asymptotic mark region must be tracked. T12 permits the shrinking
Gamma~p regime without approximation, but T15 retains its stated
sequential order. It does not silently exchange those limits.

Finally, the native entrance cohorts have fixed nonzero masses.
A globally rare color in this two-atom diagnostic is not a native
history. A rare conditional packet inside balanced cohorts would
need its own actual source/receiver and temporal construction.
No such realization is claimed here. The exact outcome is narrower:
the missing far mean-increasing branch, its cap/baseline coefficient,
and the correct rare-source scaling are explicit for further
analytic or numerical comparison.
