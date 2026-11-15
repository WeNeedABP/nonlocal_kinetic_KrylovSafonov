# Regularly varying proper-entropy faces also have signed positive sources

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **RPE**, version 1.
Status: proved scoped extension of MSN; written audit requested.
The exact PDE target and its native time-structure obligation remain open.

This note closes a specific static source-repair family. It does NOT
claim a theorem about every proper score. The hypotheses on endpoint
curvature, including its exponent strictly below two, are explicit.
The complete small-opposite-color passage is proved after the finite
prior has been fixed.

Exact main input: MSN v1,
6c85c5498a6ccf7a064f6d43390b94508dceab8a, including its full critical
kernel bounds and the finite grid construction. KCO/NCD are needed
only for the final compensated-functional interpretation.

## 1. Normalized proper losses and the precise curvature hypothesis

Let w:(0,1)->(0,infinity) be continuous and assume

    int_0^1 u(1-u)w(u)du<infinity.                    (RPE1)

Define the normalized proper losses by

    ell_0(u)=int_0^u t w(t)dt,
    ell_1(u)=int_u^1 (1-t)w(t)dt.

Thus ell_0(0)=ell_1(1)=0, and

    ell_0'(u)=u w(u),
    ell_1'(u)=-(1-u)w(u).

Their Bayes entropy h(u)=(1-u)ell_0(u)+u ell_1(u) is continuous
on [0,1], vanishes at both endpoints, and has h''=-w<0 on (0,1).
Adding a positive constant loss at a perfectly correct prediction
would be a different normalization; it is not used here.

Assume there is a real curvature exponent kappa<2 such that w is
locally uniformly regularly varying at zero with index -kappa:

    w(tu)/w(u) ->t^(-kappa),     u->0+,

uniformly for t in each compact subset of (0,infinity).
Write

    r=2-kappa>0.                                    (RPE2)

This includes w(u)~C u^(-kappa), and slowly varying modifications
satisfying the displayed regular-variation assumption. The quadratic
entropy has kappa=0; Shannon entropy has kappa=1.

The elementary consequence needed below is

    ell_0(u)/(u^2 w(u))->1/r.                        (RPE3)

For completeness, choose 0<delta<r. Local uniform convergence gives,
for sufficiently small u, the dyadic ratio bound
w(u/2)/w(u)<=2^(kappa+delta), and a bounded ratio on t in [1/2,1].
Iteration therefore gives
w(ut)/w(u)<=C t^(-kappa-delta) for 0<t<=1.
In

    ell_0(u)/(u^2 w(u))
       =int_0^1 t w(ut)/w(u)dt,

the majorant C t^(1-kappa-delta) is integrable. Dominated convergence
proves RPE3. This also explains the strict inequality kappa<2.

## 2. The exact source derivative at a small opposite-color mass

Use the full stable/critical kernels of MSN in any fixed dimension
d>=1 and reference order beta in (0,2). Fix a finite compact
uncolored prior mu containing delta_s+2delta_y. Put

    P=K*mu,       Q=p*mu,
    mu_0=mu,      mu_1=n delta_y,
    P_n=P+nK_y,  q_n=Q+n p_y,
    u_n=nK_y/P_n,                  n>0.

The proper face loss evaluated at the CRITICAL posterior is

    B_h(mu_0,mu_1)
        =int [Q ell_0(u_n)+n p_y ell_1(u_n)].

It is finite for every fixed n>0: compact positive colored priors
give a posterior range inside a fixed compact subset of (0,1),
and the face densities are finite measures.

Adding the positive color-zero source delta_s gives exactly

    D_n:=d_(delta_(s,0)) B_h(mu,n delta_y)
       =int p_s ell_0(u_n)
          +int (K_s/P_n)u_n w(u_n)
                                 [n p_y-u_n q_n].    (RPE4)

Indeed the source derivative of the posterior is
-u_n K_s/P_n. Inserting the two displayed loss derivatives proves
RPE4. This identity keeps the entire source refitting term.

## 3. Full-space dominated small-n limit

For this FIXED finite mu, the ratio a(x)=K_y(x)/P(x) satisfies

    0<a_min<=a(x)<=1/2.

The upper bound uses the actual atom 2delta_y. The lower bound
uses the finite support and the critical translation comparisons:
each K(x-z)/K(x-y) is globally bounded for the finitely many
centers of the construction below. Thus

    u_n/n=a/(1+n a)

stays in one compact positive interval independent of small n.
Local uniform regular variation and RPE3 give, uniformly in x,

    w(u_n)/w(n)->a^(-kappa),
    ell_0(u_n)/(n^2 w(n))->a^r/r.

All limiting integrands are dominated on the FULL observation
space. The source atom at s gives K_s/P_n<=1. Uniform boundedness
of u_n/n and w(u_n)/w(n) then bounds the normalized positive
refitting term by C p_y and the normalized negative term by
C(Q+n_0 p_y). RPE3 bounds the first term by C p_s.
These are integrable, including every tail. The constants may
depend on the already fixed finite prior; they are not required
to be uniform as its grid size increases.

Consequently

    D_n/[n^2 w(n)] -> G_r(s,y;mu),                    (RPE5)

where

    G_r=int [
       (p_s/r)(K_y/P)^r
       +K_s p_y K_y^(r-1)/P^r
       -K_s Q K_y^r/P^(r+1)]dx.                     (RPE6)

The order of choices is essential: first choose one finite prior
for which G_r<0, and only afterwards take n sufficiently small.
No interchange of these two limits is asserted.

## 4. Both positive terms decay by a power of endpoint separation

Take s=0, y=L e_1 and assume mu>=delta_0+2delta_y.
For any a>0 define the truncated-moment scale

    Psi_a(L)=
      L^(-beta),                 beta<a,
      L^(-a)log(2+L),             beta=a,
      L^(-a),                    beta>a.

The first positive term of RPE6 has the bound

    int (p_0/r)(K_y/P)^r<=C_r Psi_(dr)(L).           (RPE7)

On |x|<=L/2, K_y/P<=C[(1+|x|)/L]^d; outside that ball
K_y/P<=1/2 and the stable tail has mass O(L^(-beta)).
The truncated moment of order dr proves RPE7. Its order is
strictly positive because r>0.

The second positive term satisfies

    int p_y K_0 K_y^(r-1)/P^r
                               <=C_r Psi_d(L).      (RPE8)

Here are the details including r<1. Since P>=K_0+2K_y, put
t=K_0/K_y and bound the kernel factor by t/(t+2)^r.
On x=y+u with |u|<=L/2 this is at most C_r t and hence at most
C_r[(1+|u|)/L]^d. This gives the truncated d-th moment in RPE8.

On |u|>L/2, if r>=1 the factor is uniformly bounded, so the
complete complementary stable tail is O(L^(-beta)).
If 0<r<1, use

    t/(t+2)^r<=C_r t^(1-r),
    t<=C(1+|u|)^d/(1+|u+y|)^d.

The remaining integrand is at most

    C_r (1+|u|)^(-beta-dr)
                            (1+|u+y|)^(-d(1-r)).

On |u+y|<=2L its integral is at most
C L^(-beta-dr) int_(|x|<=2L)(1+|x|)^(-d(1-r))dx
<=C_r L^(-beta), since r>0.
On |u+y|>2L, both distances are comparable and the integrand
is bounded by C|u+y|^(-d-beta), with the same tail bound.
This proves RPE8 for every r>0 without deleting an endpoint
neighborhood or a far receiver.

## 5. The same finite grid makes G_r strictly negative

Use the complete MSN grid:

    N=m^d,       L=m(log m)^2,
    mu_m=delta_0+2delta_(L e_1)
                   +L^(-d)sum_(j=1)^N delta_(z_j),

with the same interior cube and m points in each coordinate.
On its N disjoint unit balls, MSN10--13 give

    K_0,K_y asymp L^(-d),
    P<=C L^(-d),       Q>=c L^(-d).

Therefore the entire negative term in RPE6 obeys

    int K_0 Q K_y^r/P^(r+1)
                   >=c_r N/L^d=c_r(log m)^(-2d).     (RPE9)

All other parents are retained in P. The additional region of
this nonnegative integral may be dropped only for this lower
bound, exactly as in MSN.

RPE7--9 now give

    G_r(0,L e_1;mu_m)
      <=C_r[Psi_(dr)(L)+Psi_d(L)]
                                     -c_r(log m)^(-2d). (RPE10)

Because beta,d,dr are all strictly positive, the positive terms
decay as a negative power of m, with at most a logarithmic
factor. The negative polylogarithmic term dominates.
For some sufficiently large FINITE m, G_r<0.

Fix that m and then choose a sufficiently small finite n>0 in
Section 3. Since n^2 w(n)>0, RPE5 proves

    d_(delta_(0,0)) B_h(mu_m,n delta_(L e_1))<0.      (RPE11)

This is the promised positive-source counterexample in every
dimension and reference order for the stated curvature class.

If h is symmetric, the bit-reversed-copy argument of MSN Section 6
also yields a source with equal positive masses of both colors.
The finite posterior ranges bound the losses and w uniformly
during the separation limit, and inverse source-mass bounds pay
the full refitting tails. For a nonsymmetric h, this balanced
corollary additionally requires an applicable negative-source
construction at its other endpoint; it is not inferred here.

## 6. Finite entropy compensation does not change the conclusion

For a compact positive two-color prior with color fraction c,
define its centered entropy discrimination by

    D_a^h=int P_a[
       h(c)+h'(c)(u_a-c)-h(u_a)].

The integrand is nonnegative by concavity. At fixed positive
ages the posterior lies in a compact interval inside (0,1),
so its density is bounded by a constant times NCD's centered
quadratic density. Thus D_a^h is finite.

The same exact critical-age differentiation as SSN/MSN gives

    a partial_a D_a^h=B_a^h-M h(c),
    C_(a,b)^h=log(b/a)M h(c)+D_b^h-D_a^h
                              =int_a^b B_r^h dr/r>=0. (RPE12)

The centered first-moment contribution has integral zero, as
in NCD. The normalized losses are nonnegative, so the equivalent
difference of the two unscaled output entropy densities is
also pointwise nonnegative. No infinite uncentered entropy is
subtracted without this finite identity.

For the fixed finite counterexample in RPE11, source differentiation
is continuous in reference age around one. The posterior interval
stays compact and the full-face majorants of Section 3 apply
uniformly on that age interval. Hence its strict negative sign
persists on some [1,1+delta], and

    d_(delta_(0,0)) C_(1,1+delta)^h<0.               (RPE13)

Thus the static compensated-source repair fails for this explicit
proper-entropy class, even though the compensation itself is positive.

## 7. Scope, exclusions, and the return to native time structure

The strict bound kappa<2 is essential to the proof. It gives
r>0, the finite asymptotic RPE3, and the positive truncated-moment
order dr. At kappa=2, a slowly vanishing correct loss such as
a logarithmic one can have a different normalization; this note
makes no monotonicity assertion there. It also makes no claim
for endpoint curvatures outside the stated regular-variation
hypothesis. It is not a theorem excluding every proper score.

The proper-entropy extension was derived by the lag worker after
MSN's collaborative construction. Its full small-n domination,
the r<1 tail calculation, and the changed negative grid power
are new checks written here. MSN's actual priors, kernel tails,
and explicit finite choice order are unchanged.

These counterexamples are auxiliary statistical experiments.
They do not provide an original low-work kinetic family and
do not refute the target PDE estimate. After this scoped result,
the substantive open task returns to genuine native time
structure: the actual CVP5 signed dilation, or time-integrated
communication on the unchanged original law, with source,
receiving terms, and native limit order all retained.

