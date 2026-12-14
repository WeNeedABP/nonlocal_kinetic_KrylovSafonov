# An intrinsic posterior floor with a convex paid baseline and actual selector

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **IFL37**.
Status: proved functional, full source/baseline ledger, endpoint comparisons,
and fixed-stage actual-law interface. No complete receiving/copy comparison
or target regularity theorem is asserted.

## 1. Exact law inputs and the new functional

Read IPJ37, `repair_intermediate_power_actual_law_and_jensen_gap_clock.md`,
exact `dbab1a19e0c740898338632ca84c38be0a37c33e`; its full IPF35 and
MPB35 sources; HSL37, exact `7a6ca0eca9566c36bd31aef0cc2f789ce284c7c5`,
with audit `5bb9e6ad83dddf869c5579cc4162cdb3a7a9b043`; and the actual
PGC/DCC source ledger recorded there. All receiving tails, cap values,
and the common source-feasible law remain literal.

Fix r>1, c>r, ell=c-r, 0<p<1/2, and

    k=r+ell/p, kp>=1,     e=exp(-L_0/p), L_0>0.        (I1)

All these parameters, including e, are constant in calendar time and
fixed before selecting the physical law. Define

    f_e(x)=(x+e)^p-e^p,        x>=0.

For the original complementary cap features
u_i=1-f_i/H in [0,1], u_0u_1=0, put

    b=u_0^r+u_1^r, P=K(b mu), a_i=K(u_i^k mu), x_i=a_i/P,
    N_e(K)=int P sum_i f_e(x_i),
    g_e(u)=u^r f_e(u^(k-r)),
    G_e(z)=g_e(u_0(z))+g_e(u_1(z)), U_e=int G_e dmu,
    Z_e(K)=N_e(K)-U_e.                                (I2)

At a positive base mass, P>0 for every output and 0<=x_i<=1,
sum_i x_i<=1. The floor is intrinsic: its added slot is eP, not
an independent source population or a substituted posterior.
The subtraction e^p is included in each perspective in I2.

## 2. Concavity, exact Euler tests, and boundedness

The perspective F_e(P,a)=P sum_i f_e(a_i/P) is concave and
one-homogeneous. Its derivatives are

    T_i=p(x_i+e)^(p-1),
    T_*=sum_i [f_e(x_i)-x_i f_e'(x_i)].               (I3)

They obey the GLOBAL bounds

    0<T_i<=p e^(p-1),
    0<=T_*<=(1-p)sum_i x_i^p<=2(1-p).               (I4)

For the base derivative use
f_e(x)-x f_e'(x)=-int_0^x s f_e''(s)ds. Since
|f_e''(s)|<=p(1-p)s^(p-2), I4 follows. This argument also
handles x=0; no positive colored-slot mass is required.

At a disjoint original source vector, the perspective value is
exactly G_e(z). Thus the true old-Euler loss

    L_e(z,y)=b(z)T_*(y)+sum_i u_i(z)^k T_i(y)-G_e(z)>=0,
    int mu(dz)K(y-z)L_e(z,y)dy=Z_e(K)>=0.             (I5)

The Euler tests are bounded at fixed p,e, even for arbitrarily
rare posteriors. Their bounds may grow like exp(L_0/p); no
parameter-uniform Euler bound is asserted.

## 3. The disjoint-source baseline is convex with a uniform slope

Put m=k-r>0 and x=u^m. For u>0, direct differentiation gives

    g_e'(u)=u^(r-1)[r f_e(x)+m x f_e'(x)],
    g_e''(u)=u^(r-2){r(r-1)f_e(x)
             +m x f_e'(x)[2r-1+mp
                              +m(1-p)e/(x+e)]}.                 (I6)

Every term in the second expression is nonnegative. Also
f_e(x)<=x^p and x f_e'(x)<=p x^p. Therefore

    g_e is convex, 0<=g_e'(u)<=c u^(c-1),
    0<=g_e(u)<=u^c,       0<=g_e(u)<=g_e(1).          (I7)

The values at u=0 follow by continuity. Near zero g_e behaves
like p e^(p-1)u^k, so the ordinary cap-stage regularity used in
IPF suffices. No bound uniform in p is asserted for g_e''.
Indeed its large curvature near u^m comparable to e is part
of the resource retained by the full Bregman ledger.

## 4. Complete actual source, birth, and curvature ledgers

Use IPJ's actual unshifted source convention

    A_q u_i>=-C_s/H+(delta/H)J_i,
    A_q u_i>=0 at u_i=0,       0<delta<=a<=q<=b.       (I8)

The symbol b in the ellipticity bound denotes its fixed upper
endpoint; the feature b(z) in I2 is distinct. For each cap define
the full receiving Bregman

    B_(e,i)^q=int q(z,w)[g_e(u_i')-g_e(u_i)
                           -g_e'(u_i)(u_i'-u_i)]nu(dw)>=0.

Since only one source feature is positive, I7--I8 give

    A_q G_e>=-c C_s/H
        +(delta/H)sum_i g_e'(u_i)J_i+sum_i B_(e,i)^q.             (I9)

If U_e(0)>=M g_e(1)-epsilon_0, integration proves

    int_0^S int [sum_i B_(e,i)^q
              +(delta/H)sum_i g_e'(u_i)J_i]dmu dt
                       <=epsilon_0+c C_s M S/H=:E_e.             (I10)

The maximal baseline is the CONSTANT M g_e(1), not M. The
native entrance error can be bounded by c times its own-height
error divided by H, using I7. This part needs no k-dependent
birth approximation.

Let J_(G_e)=int |delta_w^2 G_e|nu(dw)/2. Pair the exact chain
rule before taking its absolute value. It gives

    J_(G_e)<=(1/H)sum_i g_e'(u_i)J_i+sum_i B_(e,i)^1.

Because q>=a>=delta, I10 yields

    int_0^S int J_(G_e)dmu dt<=E_e/delta.             (I11)

Likewise A_qG_e>=-cC_s/H and U_e(S)-U_e(0)<=epsilon_0 imply

    int_0^S int |A_qG_e|dmu dt<=epsilon_0+2c C_s M S/H,
    int_0^S int |YG_e|dmu dt
                 <=epsilon_0+2c C_s M S/H+b E_e/delta.         (I12)

All these estimates retain the entire original stable measure.
Their constants are independent of p and e at fixed c,r and the
declared row/source tuple. A multiplier M_b of this baseline costs
M_b times these displayed quantities; it is not free.

## 5. The complete scalar forcing remains uniformly small

For the current backprojections phi_j=K^*T_j, the nonnegative
height-source coefficient is

    pi_e(z)=[r u_i^(r-1)phi_*(z)
                        +k u_i^(k-1)phi_i(z)]/H

at the one active source. The SAME estimate as IPJ remains valid:

    int pi_e dmu<=2cM/H.                              (I13)

Here is a direct check. The base part is at most
2r(1-p)M/H by I4. Write P_0=K mu. Holder gives
K(u_i^(k-1)mu)<=a_i^(1-1/k)P_0^(1/k). Since p-1/k>=0,
a_i<=P<=P_0, and the floored T_i is no larger than its
unfloored counterpart at a_i>0, each colored contribution is
at most kp M/H. A zero colored slot contributes zero. Adding
the two parts gives 2[r(1-p)+kp]M/H=2cM/H.

Thus the scalar source debit is at most 2c C_s M/H. The
favorable pi_e delta J and all true receiving remainders remain.
They are not absorbed into that debit or silently discarded.

## 6. Literal full copy and exact receiving scope

For ANY positive receiving kernel K_b on the same prior, concavity
and the old Euler tests give the finite identity

    N_e(K_b)-N_e(K)
       =int mu(dz)dy [K_b-K](y-z)
                         [b(z)T_*+sum_i u_i(z)^kT_i]
                                      -D_b,      D_b>=0.        (I14)

D_b is the complete concave adaptation gap at the receiving
arrays. It is counted once. The baseline U_e has no covariance
copy. The actual RTO mark still adds the literal capped variance;
no independent-copy replacement or observer truncation is made.

The bounded tests imply a Lipschitz bound
|N_e(K_b)-N_e(K)|<=C_(p,e) M ||K_b-K||_1. For a Gaussian
variance mark this is at most C_(p,e) M min(s kappa^2,1).
It is integrable over the full beta-stable variance measure,
beta=sigma/2<1, including the cap atom. The CFC positive-age
inverse moments justify the actual observer average.

The physical source-completed IPF receiving identity is unchanged
in form: at a source use A=phi_*, B=u_i^(k-r)phi_i, and P=rA+kB
in its shared two-receiver scalar, with the actual upper cap and
eta_src=delta/q. I3 changes those tests; it does not authorize
dropping a mean-changing branch. If M_b G_e is added to the raw
objective, retain its exact receiving function M_b g_e(u_i s),
its derivative M_b g_e'(u_i), and its favorable source as well
as its Bregman. Replacing it by a power u_i^c is not an identity.

One immediate frozen-height bound follows from I5. Subtract G_e
inside the paired Gaussian kernel increment, whose integral is
zero, and apply the Gaussian cosh lower bound. It gives

    int [D_(K,e)(z,w)]_-nu(dw)/2
       <=C kappa^sigma int K(y-z)L_e(z,y)dy.          (I15)

After actual covariance averaging and source integration, Poisson
association bounds this by C E[kappa^sigma] E[Z_e]. The constant
in I15 is independent of p,e. This is NOT a small-p improvement;
the stronger complete comparison remains open.

## 7. A bounded-Euler actual-law construction

Fix a native classical stage, a finite PHYSICAL control annulus,
and a closed positive-age band. Keep the full constant stable
background and the full capped RTO observer at a fixed positive
intensity chosen before the law. The raw objective is the
covariance average of N_e, Z_e, or N_e+M_b U_e, whichever is
declared in advance. These are different objectives if optimality
is used. The following construction applies separately to each.

The actual own-height ledger gives, for sufficiently large H,

    int b(z)dmu_t>=M-r int D(t,z)dmu_t/H>=M/2.        (I16)

No individual colored feature mass is needed. For trial priors
outside this band, choose a fixed compact source probability
nu_ref and regularize the observed BASE alone by

    P^zeta=P+zeta(K*nu_ref),       a_i unchanged.

Then a_i/P^zeta<=1 and all Euler tests still obey I4. This
regularizer is used only to define trial-prior objectives. The
original source constraints and fields remain unchanged.

At a fixed positive covariance, weak convergence of priors on
the positive-base band gives pointwise convergence of the arrays
and their Euler tests. I4 supplies a global dominating constant.
Gaussian backprojection and its first two mark derivatives thus
converge locally uniformly at the source. The derivative bounds
are at most C_(p,e)(1+kappa^2). Their observer averages are finite
and uniformly integrable on the positive-age band by CFC.

This also proves the required averaged-objective continuity for
the UNFLOORED RTO covariance. Its almost-sure positive covariance
and polynomial inverse moments suffice; no exponential inverse-
covariance moment or separate positive colored-slot band is used.
The original active fields have compact support at the declared
stage, and the finite physical annulus restricts relevant source
points to a compact enlargement. Standard compactness then makes
the continuity uniform over the actual tight positive-base family.

Apply the finite-annulus SLO/HSL lagged-prior construction to
this bounded objective and the unchanged source constraints.
Evaluate the CURRENT-time fields at every lagged trial prior.
Fixed-stage time continuity and I16 preserve a positive base band
for sufficiently small lags. Source feasibility is closed, the
same ordinary Markovization is affine in the row, and the uniform
value-gap argument passes the actual raw optimum to the limit.
Finally let zeta decrease to zero on the actual positive-base
band. The same continuity gives an ordinary source-feasible law
optimal for the declared averaged objective.

All observer averaging occurs BEFORE this row optimization.
Construction constants may depend on p,e, the classical stage,
and the chosen positive-age band. No uniform continuity constant
as p tends to zero is claimed. Crucially the full observer need
not be removed or given a p-dependent artificial covariance floor
to make its Euler tests integrable.

## 8. Exact comparisons for coarse and fine interfaces

For every x>=0,

    x^p-e^p<=f_e(x)<=x^p.

Let N and U_c be the corresponding UNFLOORED IPF value and
baseline, and U_r=int b dmu. Then on the SAME actual prior,

    N-2e^p U_r<=N_e<=N,
    U_c-e^p U_r<=U_e<=U_c,
    Z-2e^p U_r<=Z_e<=Z+e^p U_r.                     (I17)

Since e^p=exp(-L_0), these comparisons keep their parameter cost
explicit. Any certified upper fine face for N transfers directly
to N_e. A fixed positive coarse excess for N loses at most
2exp(-L_0)M. A fine comparison for Z transfers with the displayed
additional exp(-L_0)U_r unless a sharper direct estimate is proved.
One may choose L_0 after H when that error must be below 1/H,
but every later constant depending on L_0 must then be retained.

The subtraction in f_e is essential: the disjoint-source value
is exactly g_e, not u^c and not a free constant. No derivative of
e or L_0 is present, because they are fixed before the actual law.
The native/classical parameter order can be chosen after p,L_0
as in IPF; no previous optimizer is silently reused.

## 9. Remaining current question

This floor removes the unbounded rare-posterior Euler tests and
provides an exact convex baseline whose full birth and curvature
cost is O(1/H). It suppresses sufficiently rare conditional slots
and adds a strongly curved transition baseline, while preserving
the stated source and endpoint interfaces.

It does NOT yet prove the desired full physical/capped-copy lower
bound at intensity of order p^(sigma/2). The shared receiving
minimum, all mean-changing branches, any allocated baseline
source, and the literal finite-copy adaptation still have to be
compared on this newly constructed actual law. Bounded Euler
tests alone are not such a comparison.
