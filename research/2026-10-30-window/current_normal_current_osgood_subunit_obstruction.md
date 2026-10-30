# Diophantine grid cancellation extends the Osgood obstruction to every order below one

Date: 2026-10-30.
The Diophantine refinement was proposed by /root/scalar_defect and
independently reconstructed and written here by /root/sharp_current.
Status: auxiliary countermodel refinement; independent audit requested.

Frozen inputs:

- NHC, current_normal_currents_no_lusin_holder_countermodel.md,
  7427327a8e386a33328ecb2d633ce537feba06f2.
- NGO, current_normal_current_osgood_low_order_obstruction.md,
  912706c7072a3e5b24e4d39101c9392e8545f7dc.
- OGE, scalar_critical_graph_osgood_extension.md,
  6fa56e417fc3a90e7a047da6b17eb67fa15a3cd1.

## NDO1. The stronger range

For every target order 0<sigma<1, there is a choice of NHC's parameter
theta such that its free, bounded-velocity monokinetic law has no
positive-mass graph piece admitting a concave OGE modulus. All NHC
properties remain: singular spatial occupation, positive-power
concentration, and zero divergence of every bounded velocity-test
current. The obstruction holds for almost every t in [1,2].

Choose

    sigma/2<theta<1/2,

then choose epsilon>0 sufficiently small that

    a:=1+1/(1+epsilon) satisfies sigma/theta<a<2.   (NDO1.1)

Use NHC's unchanged R_n, M_n, Delta_n and product Cantor law.

This is a free-transport countermodel, with no positive stable noise.
It does not contradict OGE, whose actual-law hypothesis is absent.
No conclusion for sigma>=1 is asserted.

## NDO2. An elementary full-measure set of good slopes

For almost every t in [1,2], there is c_t>0 such that

    dist(qt,Z)>=c_t q^(-1-epsilon) for every q>=1.   (NDO2.1)

Indeed, for a fixed q, the bad set with distance less than
q^(-1-epsilon) is a union of at most Cq intervals, each of length
2q^(-2-epsilon). Its measure is at most C q^(-1-epsilon), summable
in q. Borel--Cantelli gives the bound with constant one for all large
q. Almost every t is irrational, so the finitely many smaller q can
be absorbed into one positive c_t.

Fix such a t. For any sufficiently large integer M, put
N=floor(M/32). The elementary Dirichlet pigeonhole argument gives
an integer 1<=q<=N with

    dist(qt,Z)<=1/N<=C/M.

Combining this with (NDO2.1) yields

    q>=c'_t M^(1/(1+epsilon)).                     (NDO2.2)

Let p_q be a nearest integer to qt, and set

    l=floor(M/(8q)),   k_v=lq,   k_a=-l p_q.

Since q<=M/32, l>=4 before rounding and

    M/16<=k_v<=M/8,
    |k_a|<=M/3,
    |k_a+t k_v|<=C/q<=C_t M^(-1/(1+epsilon))        (NDO2.3)

for all sufficiently large M. These constants may depend on t and
epsilon, but not on the Cantor level, the positive-mass piece, or its
modulus.

## NDO3. The improved occupied-pair constraint

Let E subset K have positive lambda-measure. NHC5's cylinder-density
argument gives a level-(n-1) parent square whose fraction of occupied
children tends to one as n increases. Apply (NDO2.3) with M=M_n.
The same counting as NHC5 finds two occupied children separated by
the index vector (k_a,k_v): the valid-pair set has at least M_n^2/2
elements, and only twice the small unoccupied fraction can be lost.

Choose one point of E in each child. Since
Delta_n is comparable to R_(n-1)/M_n and each tail has size R_n,

    |v-v'|>=c R_(n-1),
    |P_t z-P_t z'|
      <=C_t R_(n-1)M_n^(-a)+3R_n
      <=C'_t R_(n-1)M_n^(-a).                      (NDO3.1)

The last inequality holds at all sufficiently large n because
R_n=R_(n-1)M_n^(-1/theta) and 1/theta>2>a.

Put

    r_n=C'_t R_(n-1)M_n^(-a).

These scales tend to zero and are eventually strictly decreasing;
in fact r_(n+1)/r_n=M_n^(a-1/theta)M_(n+1)^(-a)<1.
Any increasing modulus of the inverse velocity on E must therefore
satisfy, for all sufficiently large n,

    omega(r_n)>=c R_(n-1).                         (NDO3.2)

## NDO4. The concave chord sum is now finite for sigma<1

On [r_n,r_(n-1)], a concave omega satisfying (NDO3.2) lies above the
chord joining (r_n,c R_(n-1)) and (r_(n-1),c R_(n-2)). Its slope is
at least c'_t M_(n-1)^a. Integrating the negative (1+sigma)-th power
of this positive affine chord gives

    integral_(r_n)^(r_(n-1)) dr/omega(r)^(1+sigma)
      <=C_t R_(n-1)^(-sigma) M_(n-1)^(-a)
      =C_t R_(n-2)^(-sigma)
                         M_(n-1)^(sigma/theta-a).  (NDO4.1)

The exponent sigma/theta-a is strictly negative by (NDO1.1). NHC's
choice M_(n-1)>=R_(n-2)^(-(n-1)^2), followed by the geometric upper
bound on R_(n-2), makes the series of right sides summable exactly as
in NGO3. Consequently every such modulus has

    integral_0 dr/omega(r)^(1+sigma)<infinity.      (NDO4.2)

At almost every t the NHC projection is injective on a full initial-law
set. Lifting any positive spatial graph piece to that set applies the
argument above. Thus no positive piece has an OGE-admissible concave
modulus, and neither does any countable positive-mass cover.

## NDO5. Limits of the refinement

The Diophantine estimate is used only on a deterministic full-measure
set of slopes. It is proved here by Borel--Cantelli and pigeonholes;
no number-theoretic source or unproved genericity is required.

The improvement from NGO's sigma<1/2 to sigma<1 uses near-cancellation
of the two grid coordinates, not a stronger Frostman estimate or a
change in the normal-current identities. The threshold in this
construction is explicit: a theta<1/2 and a<2 give a theta<1, so the
summability inequality sigma<a theta cannot reach sigma>=1.

Accordingly this note refutes a weighted-normal-current implication
of OGE-compatible covers for all subunit orders, while leaving such
a possible geometric implication at larger orders open. Full stable
production, conditional restart information, and the positive receiving
source remain absent from the countermodel at every order.
