# Exact capped-source freezing of the complete residual tail action

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **SFS34**.
Status: exact original-source identity and a vanishing weighted native
transfer. The genuine signed residual-tail action has no asserted
favourable sign.

Complete inputs read at this use: VSB34 v2
**462a7f83638590d849d77dd1b12a590759237a51**; SFG34
**e2ee7ca3bf540b79bc180e7ff3d541058da119d3**; QMT34
**7bf5c6334bb2b4c6e899d802caa505eacb2f694b** and its full audit
**077c71f42a2561f748e98c3e3899ec49f4c60921**; SFT34
**a78684d3e91389a9ccc6af7344cdf0954485da12**; and the complete
conservative native-face note TNF34. The stopped original native
heights and the original drift-preserving row are not replaced.

## S1. The full capped composition has an original once-paid birth

For a nonnegative actual native height H put

    rho_M(H)=M H/(M+H),
    u=1+tau rho_M(H),
    F(u)=u^(-p),       G(H)=F(1+tau rho_M(H)),
    g=G(H),           0<g<=1.                       (S1)

Here M is the genuine height cap, not an added colour floor. The
increasing map rho_M is concave and 0<=rho_M'<=1. Since F is
convex and decreasing, G is convex. For H,H'>=0 write

    D_G(H',H)=G(H')-G(H)-G'(H)(H'-H),
    D_F(u',u)=F(u')-F(u)-F'(u)(u'-u).

Their exact relation is

    D_G(H',H)=D_F(u',u)
       +F'(u)tau[rho_M(H')-rho_M(H)-rho_M'(H)(H'-H)]
       >=D_F(u',u)>=0.                            (S2)

The sign of the cap remainder is favourable because both displayed
factors in its product are nonpositive. The standard inverse-power
identity gives

    D_F(u',u)>=[sqrt(F(u'))-sqrt(F(u))]^2,
    |g'-g|^2<=4D_G(H',H).                         (S3)

For the first inequality divide by F(u), set r=u'/u, and subtract
the square: the difference is
2[r^(-p/2)-1+(p/2)(r-1)]>=0 by convexity. The second uses g,g'<=1.

It is important to identify the budget that pays D_G. Suppose the
actual uncapped height drift is a_H=(material+L_original)H<=A_j,
with A_j>=0. At one live source the capped drift is exactly

    a_u=tau rho_M'(H)a_H
       +tau int [rho_M(H')-rho_M(H)-rho_M'(H)(H'-H)]K_original.

Consequently the FULL positive process D in VSB3 can be rewritten as

    dD=dB_G+p tau u^(-p-1)[A_j-rho_M'(H)a_H]dt,
    dB_G=int D_G(H',H)K_original dt,
    dD>=dB_G.                                    (S4)

This is the same process, not a second positive source. Its cap
concavity contribution was part of the capped-height drift deficit
in VSB's organization. Merely citing the smaller D_F birth would
not establish S4. Because A_j-rho_M'a_H>=0, VSB4c proves on the
literal stopped original law

    limsup_j E sum_i B_(G_i)([0,T])
       <=limsup_j E sum_i D_i([0,T])
       <=2p tau A T+C_(tau,c0)p alpha^(p+1).        (S5)

The actual crossing mark and its receiver are included before the
source stop. The same relation also has the favourable continuous
curvature term if a representation contains one; the original
physical stable law needs only its jump compensator.

## S2. One observation, one original tail, and its exact source pairing

At a physical time let mu be the actual incoming history measure,
with current phase Z(j). It can retain the original immutable label,
all source/clock data and the source-stop indicator. Let K_h be one
common positive probability observation. Define the actual native
populations and their quadratic tests by

    a_i(y)=int K_h(y-Z(j))g_i(j)mu(dj),
    T_0(y)=[a_1/(a_0+a_1)]^2,
    T_1(y)=[a_0/(a_0+a_1)]^2,
    A_i(z)=int K_h(y-z)T_i(y)dy,       0<=A_i<=1.    (S6)

Both tests in every expression below are the SAME actual PRE-tests.
They are not recomputed on a mark subpopulation. Let K_(R,j)(dw)
be the genuine nonnegative residual tail of SFG, or any subkernel
of the original physical row with

    int K_(R,j)(dw)<=C R^(-sigma).                 (S7)

At its actual receiver j' write Z'=Z+(0,w), H_i'=H_i(j') and
g_i'=G(H_i'). All integrals below use the literal joint measure

    dGamma_R=mu(dj)K_(R,j)(dw).

The true receiving-population tangent, source-frozen tangent and
full uncapped-height source pairing are respectively

    X_R^recv=sum_i int [g_i' A_i(Z')-g_i A_i(Z)]dGamma_R,
    X_R^fr=sum_i int g_i[A_i(Z')-A_i(Z)]dGamma_R,
    D_R=sum_i int G'(H_i)(H_i'-H_i) A_i(Z)dGamma_R,
    Y_R=X_R^recv-D_R.                              (S8)

Y_R is the full source-subtracted tail TANGENT. It is not a finite
post-population entropy difference and has not been identified with
one. The rate, sender, receiving height, test and observer are the
original ones.

The elementary identity delta g_i=G'(H_i)delta H_i+D_G gives

    Y_R-X_R^fr
      =sum_i int (g_i'-g_i)[A_i(Z')-A_i(Z)]dGamma_R
        +sum_i int D_G(H_i',H_i)A_i(Z)dGamma_R.      (S9)

Thus if

    V_R=sum_i int |g_i'-g_i|dGamma_R,
    B_R=sum_i int D_G(H_i',H_i)dGamma_R,

then the exact one-sided and two-sided conclusions are

    Y_R>=X_R^fr-V_R,
    |Y_R-X_R^fr|<=V_R+B_R,
    |X_R^recv-X_R^fr|<=V_R,
    |D_R|<=V_R+B_R.                               (S10)

The first line keeps the true nonnegative tested birth in S9. The
other lines are absolute estimates. No source-receiver symmetry or
derivative of a coefficient has been used.

If a rectangle instead keeps the capped height u as its basic height,
replace D_R in S8 by
sum_i int F'(u_i)(u_i'-u_i)A_i(Z)dGamma_R. The exact identity S9
then has D_F in its last term. Every estimate S10 still holds using
the larger original B_G budget from S2--5. These two source choices
must each be matched to their own full physical drift identity;
their cap-deficit terms must not be counted twice.

## S3. The original finite-rate/source Cauchy bound

Let M_in=mu(whole history space). From S3, Cauchy on the complete
original incoming/mark/colour measure and S7 gives

    V_R<=C sqrt(M_in R^(-sigma) B_R).              (S11)

The sum over two colours contributes only a fixed factor. Since
K_(R,j) is a positive subkernel of the original physical row,
B_R<=B_full(t), the full original capped-composition birth density
at the same physical time. It is the source in S4, not an age-
integrated bridge capacity. Therefore

    |Y_R-X_R^fr|
       <=C R^(-sigma/2)sqrt(M_in B_full(t))
                                      +B_full(t). (S12)

This remains valid for a state-dependent choice of the tail subkernel
with the declared rate bound. In particular it does not require the
Gaussian variance to be an independent mark after a change of law.
All comparisons are made before integrating its actual source row.

At finite classical parameters the identity follows by ordinary
cutoffs. For integrated limits, the finite tail rate and S11 control
the delta g term, while S5 controls its positive birth. This also
makes the signed source in S10 absolutely integrable at the stated
finite-rate/finite-age stage. The full original generator remains
in its declared even-compensated convention outside this tail.

## S4. Weighted age integration is uniformly paid by the once-born source

Put R(h)=kappa h^(1/sigma), w(h)=(H/h)^delta, 0<ell<H, and
0<=psi(t)<=1 on 0<=t<=T. Assume the incoming mass is at most M_0.
Let B_tot=int_0^T B_full(t)dt. For 0<delta<=1/4,

    int_0^T int_ell^H psi w |Y_R-X_R^fr|dhdt
      <=C sqrt(M_0 T H) kappa^(-sigma/2)sqrt(B_tot)
                                           +2H B_tot.       (S13)

Indeed int_ell^H w h^(-1/2)dh<=C sqrt(H), uniformly in ell,
and int_ell^H w dh<=2H. Cauchy in the ORIGINAL physical time then
proves S13. The same estimate holds on any measurable subset of
the rectangle, including a shrinking time/age wedge, by positivity
of this absolute bound. The lower comparison in S10 needs only the
first term on the right of S13.

On SFT's actual diagonal

    L=log(1/alpha), m=sqrt(log L),
    p=c_p log L/L, M_cap=alpha^(-K), K>1,
    ell=exp(-B m), delta=c_w log m/m,
    kappa=c_*delta^(1/(4-2sigma)),

S5 gives B_tot=O(p)+o_j(1). Every fixed inverse power of kappa
grows subpolynomially in L, whereas sqrt(p) decays like L^(-1/2)
up to a logarithm. Hence the right side of S13 tends to zero,
with j sent to infinity FIRST at each finite parameter tuple.
No artificial feature floor or infinite cap is inserted in that
first limit.

## S5. Conservative continuation and the final matching statement

One convenient exact implementation on TNF's conservative phase law
is to freeze the NATIVE HEIGHTS at their true source stop:

    Hhat_i(t)=H_i(t wedge tau,Z_(t wedge tau)),

while letting the original phase process continue under the fixed
common exterior row. At the crossing mark the true receiver is used;
at subsequent marks Hhat_i'=Hhat_i and the two source terms in S9
are zero. This does not change the physical law or set an exited
height to zero. The frozen heights are history variables, which is
allowed in S6--12. Their original stopped drift and birth are exactly
the ones in S4--5.

Their feature-to-immutable-label comparison differs from the live
comparison by at most a constant times the actual exit probability.
At every fixed alpha, cap and positive fine age this vanishes in
the original j limit. SFT's signed-kernel proof applies to these
bounded history features as well as state functions, on this SAME
carrier and row. Combining SFT13 with S13 consequently gives

    lim_(alpha->0) limsup_j int_0^T int_ell^H psi w
          |Y_R^native-Tail_R^passive|dhdt=0.        (S14)

Here Tail_R^passive is precisely the source-frozen passive tangent
in TQB/TNF, with its same actual row, same triangular observer and
same full positive soft tail. No favourable sign has been imported
from a different law. If the current native fields are retained
after exit instead, one must first keep their post-exit term; the
stopped-height formulation above avoids creating an unbudgeted
post-exit source.

Thus the remaining TQB/TNF negative-tail requirement can equivalently
be phrased as a requirement on the full native source-subtracted
residual-tail tangent. The exact equality S9 is the relevant new
source interface. Proving that its negative part is strictly smaller
than the certified coarse mass, under the unchanged drift-preserving
row constraint, remains open. S14 is a lawful transfer of that
obligation, not its resolution.
