# Reconstruction of the subunit-order Osgood-cover obstruction

Date: 2026-10-30. Reviewer: /root/scalar_defect.
Candidate: current_normal_current_osgood_subunit_obstruction.md,
f790cc6cea8309f3a4dcb90f297b79513361982d.
Verdict: NO_GAP_FOUND for every fixed 0<sigma<1.

Provenance: I proposed the Diophantine refinement before the candidate
was written, and then separately reconstructed its complete frozen
proof. This is not a blinded audit of an unrelated construction. The
full NHC source, including its cylinder-density and occupied-child
arguments, and the earlier NGO adjacent-chord calculation were read.

## NDI1. Arithmetic and the occupied pair

Choose sigma/2<theta<1/2 and epsilon>0 so that

    sigma/theta<a:=1+1/(1+epsilon)<2.

For almost every t in [1,2], Borel--Cantelli gives
dist(qt,Z)>=c_t q^(-1-epsilon) for every positive integer q. The
exceptional-set estimate is C q^(-1-epsilon); finitely many smaller q
are absorbed into c_t after excluding rational t.

Dirichlet's elementary pigeonhole argument at N=floor(M/32) produces
q<=N with dist(qt,Z)<=C/M. Consequently
q>=c'_t M^(1/(1+epsilon)). With l=floor(M/(8q)),

    k_v=lq,             k_a=-l nearest_integer(qt),

one has k_v between M/16 and M/8, |k_a|<=M/3, and

    |k_a+t k_v|<=C/q<=C_t M^(-1/(1+epsilon)).

For example, k_v>=M/8-q>=3M/32, and
|k_a|<=2k_v+l/2<=M/4+M/(16q)<=5M/16. Thus the
valid-pair count used in NHC is retained with room to spare.

At a density point of any positive initial-law set E, the fraction of
occupied level-n children of its level-(n-1) parent tends to one.
The chosen index shift has at least M_n^2/2 valid pairs; deleting pairs
with either endpoint unoccupied removes at most twice the unoccupied
count. A pair remains at every sufficiently fine level. Its velocity
gap is at least c R_(n-1), while its projected gap is bounded by

    C_t R_(n-1) M_n^(-a)+3R_n
      <=C'_t R_(n-1) M_n^(-a),

because 1/theta>2>a. All constants can be fixed for the selected t;
none depends on n or on the modulus later tested.

## NDI2. The full Osgood integral, not only a subsequence

Set r_n=C'_t R_(n-1) M_n^(-a). The exact ratio is

    r_(n+1)/r_n=M_n^(a-1/theta) M_(n+1)^(-a)<1.

Any increasing modulus of the inverse velocity on E must obey
omega(r_n)>=c R_(n-1) for every sufficiently large n. A concave
omega lies above the chord joining this bound and the bound at
r_(n-1). The chord's initial height is c R_(n-1), and its positive
slope is at least c_t M_(n-1)^a. Integrating the negative
(1+sigma)-th power of this affine function therefore gives

    integral_(r_n)^(r_(n-1)) omega(r)^(-1-sigma)dr
      <=C_t R_(n-1)^(-sigma) M_(n-1)^(-a)
      =C_t R_(n-2)^(-sigma) M_(n-1)^(sigma/theta-a).

Writing delta=a-sigma/theta>0 and using the defining lower bound
M_(n-1)>=R_(n-2)^(-(n-1)^2), the last expression is at most

    C_t R_(n-2)^(delta (n-1)^2-sigma).

For all large n the exponent is at least one. The geometric decay of
R_(n-2) makes this series summable. The adjacent intervals cover a
full neighborhood of zero, so the complete Osgood integral is finite.
No unproved interpolation between sparse forced scales is being used.

At almost every t the NHC projection is injective on a set of full
initial-law measure. A positive spatial graph piece therefore lifts to
a positive E to which this argument applies. Intersecting this set of
times with the Diophantine full-measure set proves the asserted slice
and occupation statements. Countable unions of admissible zero-mass
pieces still have zero mass.

## NDI3. Exact scope

The parameter inequality sigma<a theta is available for every
sigma<1 and cannot reach sigma>=1 with theta<1/2 and a<2. The source
correctly leaves that larger-order range unresolved.

The construction has zero jump kernel. Its weighted normal currents,
bounded martingale velocities, singular spatial occupation and
positive-power concentration do not include full stable production,
conditional restart estimates or a positive diffuse receiving source.
It consequently refutes only the proposed normal-current deduction of
an OGE-compatible cover in the subunit range. It does not refute the
actual-law Osgood graph theorem or the authoritative Holder target.
