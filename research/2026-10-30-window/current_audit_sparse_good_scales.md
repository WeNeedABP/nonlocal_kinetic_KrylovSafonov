# Independent audit of sparse good scales in NHC

Date: 2026-10-30. Auditor: `/root/sharp_current`.
Status: **NO_GAP_FOUND** in the stated auxiliary geometric result.

Source inspected in full:
`scalar_normal_current_sparse_good_scales.md`, frozen blob
`85ff326c60e2cf278ab0d9bb72264982e4c979c4` (SGS).
Its NHC input is my independently constructed source
`current_normal_currents_no_lusin_holder_countermodel.md`, frozen blob
`7427327a8e386a33328ecb2d633ce537feba06f2`.
The sparse-scale argument itself was proposed jointly by `/root` and
`/root/scalar_defect`; I did not contribute to its derivation before
this audit.

## ASG1. Separation calculation

Choose epsilon>0 with 2+epsilon<1/theta. Outside a null set of t, the
all-integer Diophantine bound

    dist(qt,Z)>=c_t |q|^(-1-epsilon)

holds. It follows directly by summing the exceptional intervals for
each q and applying Borel--Cantelli, followed by decreasing c_t for
the finitely many remaining q. Irrationality excludes a zero minimum.

Inside one parent square, different child centers have projected
separation Delta_n |k_a+t k_v|. When k_v is nonzero, the integer
Diophantine bound and |k_v|<=M_n give at least
c_t Delta_n M_n^(-1-epsilon). When k_v=0, |k_a|>=1 gives the same
lower bound after decreasing the constant. Since
Delta_n>=R_(n-1)/M_n, both cases give
c_t R_(n-1)M_n^(-2-epsilon).

Each entire child has projected diameter at most 3R_n for t in
[1,2]. Thus subtracting the two possible endpoint offsets costs at
most a fixed multiple of R_n. The ratio of this error to the center
separation is M_n^(2+epsilon-1/theta), which tends to zero. One
fixed positive c''_t and one level N(t) therefore work uniformly
for all parents, children and later levels. This proves SGS2.1.
The stated ratio g_(n+1)/g_n is exact and is less than one.

## ASG2. First differing level and finite cover

Two distinct points in one level-(N(t)-1) cylinder have a finite
first differing child level j>=N(t). Their projected distance is
at least g_j. This proves injectivity on each cylinder, although
different cylinders can still have overlapping projections.

For r_n=g_n/2, a pair with projected distance at most r_n cannot
first differ at any j<=n, because g_j>=g_n. It must lie in one
level-n child, so its velocity difference is at most R_n. This
argument uses the full descendant compact sets in the separation
bound and leaves no unaccounted tail cancellation.

Finally,

    R_n/r_n^gamma
      =C_(t,gamma) R_(n-1)^(1-gamma)
         M_n^(-1/theta+(2+epsilon)gamma) ->0

for every fixed 0<gamma<=1. The first factor is at most one and the
M_n exponent is strictly negative, including at gamma=1. There are
finitely many initial cylinders, each compact and of positive mass.
Continuous injectivity on each compact set gives a continuous
inverse. All assertions of SGS1.1 follow.

## ASG3. Scope reconciliation

There is no conflict with NHC's failure of every positive Holder
piece or NDO's subunit-order failure of concave Osgood moduli: those
conditions constrain every sufficiently small radius. SGS selects
the gaps between the dense finite grids and their extremely short
descendants. Concave interpolation across all missing scales can
have a finite Osgood integral even when these sparse ratios vanish.

SGS establishes the sparse criterion for this particular free
Cantor model. It does not establish a sparse critical cover for an
arbitrary Borel singular velocity graph, and it does not supply
actual full stable noise, a receiving source, or the missing target
transport trace. Consequently NHC/NDO cannot be cited as an
obstruction to the new sparse-scale actual-noise graph criterion.
