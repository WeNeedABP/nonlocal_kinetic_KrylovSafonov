# Screened gray sources obstruct the remaining mixed static reserve

Date: 24 November 2026 UTC. Author: /root/challenge.
Identifier: **SGM38**, version 2.
Status: written static counterexample; independent review pending.
This refutes the stated auxiliary static inequality, not the kinetic
Hölder target and not the proved mixed gray-copy allocation MGC38.
Version 2 cites the corrected SRO38 source-power prefactor; the
original assembly is preserved at
../versions/challenge_screened_gray_mixed_reserve_obstruction_f458cbeb.md.

## 1. Exact assertion challenged

Let p be the original-color power, k the common Moreau penalty,
eta=p k the gray power, beta=sigma/2, and
kappa^2=L^T Gamma^(-1)L in one physical dimension.
Use the actual GEL features

    b_0=v_0/sqrt(1+epsilon), b_1=v_1/sqrt(1+epsilon),
    b_g=sqrt(1-v_0^2-v_1^2+epsilon)/sqrt(1+epsilon),

where the original native features satisfy v_0 v_1=0 and
v_0^2+v_1^2<=1. Define

    G_native=int(1-v_0^2-v_1^2)dmu,
    G_*=G_native+epsilon M.

MGC38 allocates a spatially constant gray relaxed floor to the
literal gray covariance copy. After exactly that allocation, put

    P_rem=P_mix-c a_g int S_g(z,h)dmu(z)nu_sigma(dh),  (1)

where c=(k+1)/k and a_g>0 is its declared constant floor coefficient.
All gray receiving Bregman terms and all gray Moreau receiving
squares remain in P_rem. Only ORIGINAL-color Fisher V_original
appears in the proposed strengthening

    P_rem+C_E k E_b
      >= c_* (pk)^beta kappa^(sigma-2)V_original
          -C_M p kappa^sigma M
          -C_G p^beta k^(2beta-1)kappa^sigma G_*.     (2)

Here c_*>0 and C_E,C_M,C_G are finite fixed constants. E_b is the
full native physical energy of all three completed coordinates.
The last error is the favorable gray correction suggested by the
two-source quartic trade: under the eta-observer clock it has
order k^(beta-1)G_*/tau.

The counterexample below disproves (2) on the unrestricted static
class, even with:

- two original labeled cohorts of mass exactly one half;
- original own means tending to one;
- original native gray mass O(1/H);
- an original-color envelope gap bounded below by a positive constant;
- smooth disjoint compact original features;
- the exact positive GEL gray feature and actual mixed-power optima;
- every actual canonical receiver and every full receiving tail.

A stronger actual-history statement may impose additional information.
No evolving native history is constructed here.

## 2. Parameter scopes

For every fixed 0<sigma<2, choose exponents

    max(0,2-2/sigma)<a<1,
    a<b<1-beta+a beta,                               (3)

and set

    k=p^(-a), H=p^(-b), G=p^b, eta=p k,
    Gamma=p I, L=e_1, kappa^2=1/p.                   (4)

The intervals are nonempty because sigma<2 and a<1.
Choose any fixed small delta in (0,1), for example delta=1/4,
and a positive regularizer epsilon=p^q with q>b.

For these parameters, every choice of fixed constants in (2)
fails for all sufficiently small p.

MGC38's presently proved integrated gray-copy payment additionally
uses a<1/2. The obstruction therefore falls inside that closing
parameter regime whenever 0<sigma<4/3: choose

    max(0,2-2/sigma)<a<1/2

and ANY b in the full QPW interval in (3). In contrast to MPP38,
raising b within that interval does not avoid this family.

For sigma>=4/3, this construction refutes the unrestricted uniform
static statement (2), but its present small-mark bound does not
establish failure within the restricted a<1/2 regime. No claim
about that remaining sector is made.

## 3. Three-source screening geometry

The bad block, of total mass G, has relative prior

    mu_bad/G=(1/k)delta_(0,2)
            +(1-1/k)[delta_(-1,0)+delta_(1,0)]/2.     (5)

The physical jump direction is horizontal. On the rare physical
sheet y=2 let original v_0=delta on a true broad collar; on the
entire common physical sheet y=0 let v_0=0. Put v_1=0 on this
block. Smooth transverse extensions and true outer native collars
are included below.

The original color uses power p. The added gray feature has native
value close to sqrt(1-delta^2) on the rare sheet and exactly one
on the common physical sheet; it uses power eta=p k.

The two common atoms screen the rare atom from their entire physical
receiving sheet. Indeed, with alpha the ratio of rare to combined
common Gaussian densities,

    alpha(x,y)
       =[1/(k-1)] exp[-3/(2p)+2y/p]/cosh(x/p).       (6)

The ordinary rare posterior cell never intersects y=0. This is
different from a two-source configuration, where a physical line
with nonzero projection toward the rare source eventually enters
its posterior cell and collects a k delta^4 receiving credit.

The gray negative-power amplitude factor is at most
exp(C delta^2/(pk)). Uniform Gaussian screening along y=0 gives
exp(-c/p), which dominates that amplitude factor because k tends
to infinity. Thus the common sources cannot collect the missing
quartic credit at any physical receiving mark, however large.

## 4. Exact original source, Fisher, and current

SRO38 supplies the original-color calculation at the exact source
version

    challenge_screened_rare_feature_current_and_fisher.md
    16b56fd237350910eb517c41cb2c9ac252e128de.           (7)

For the relative prior in (5), let rho=(K_0/k)/P,
A_p=int P rho^p, and D=exp(-5/2). The exact optimum of the
original rare feature is

    s_0=delta/(1+A_p), s_-=s_+=0,

because its complete scalar objective is
A_p s_0^2+(delta-s_0)^2. Gaussian power affinities prove A_p->D.
The actual physical Fisher, including the harmless factor c, satisfies

    p V_original,relative
                  ->delta^2 D/(1+D)^2>0.             (8)

The complete actual matched current, for every even bounded source
row, obeys

    |P_original,relative|
               <=C delta^2[I_sigma(p)+R^(-sigma)],
    k E_original,relative<=C delta^2 R^(-sigma),       (9)

where I_sigma=1 for sigma<1, log(e/p) for sigma=1, and
p^(1-sigma) for sigma>1.

Equation (9) retains the full singular small-mark layer. Its
proof differentiates the actual receiver, obtaining
|f'|<=C delta and |f''|<=C delta/p, then pairs the two physical
marks. The resulting integrand is bounded by

    C delta^2 min(h^2/p,|h|,1).

The positive GEL normalization rescales these original squared
quantities by 1/(1+epsilon), which tends to one.

## 5. The entire complementary gray current is too small

The companion proof is TGS38,

    reserve_three_source_gray_screening.md
    5e38099592e61776813c04018f5bf7b1010478be,

and its separate larger-penalty extension TGL38,

    reserve_three_source_gray_screening_larger_penalty.md
    87669eee07f876bb636f735f71fdab5fa15af61a.           (10)

Both use the actual simultaneous gray source optimum. Symmetry
forces the two common gray source values to coincide. Minimum and
maximum principles confine every old and canonical receiving gray
value to the interval between sqrt(1-delta^2)/c and 1/c.

Along the entire common physical sheet, Gaussian half-moments
make the normalized J and B tests uniformly exponentially close
in C^2 to their common constant values. The actual canonical
gray receiver and the complete matched test inherit that estimate.
Therefore the sum of BOTH common-source full stable currents is
O(exp(-c/p)), including all far receiving marks.

At the rare source, a fixed source neighborhood is also exponentially
flat. Away from that neighborhood, the exact raw expansion and
material subtraction give

    |P_gray(z_0,h)|<=C[delta^2+eta k delta^2+k delta^4].

Its prior weight is 1/k. Thus, for every 0<a<1,

    |P_gray,relative|
          <=C[delta^2/k+eta delta^2+delta^4]
                                      +C exp(-c/p),
    k E_gray,relative<=C delta^4 R^(-sigma).          (11)

When a<1/2 the middle term is absorbed into delta^2/k, yielding
TGS38's shorter bound. The unshortened form (11), proved separately
in TGL38, is what permits the unrestricted static result for every
sigma<2.

The GEL positive floor is already allowed in these estimates.
On the common physical sheet its value remains exactly one.
The gray Fisher itself is exponentially small at the mixed power;
that additional observation is not needed in the contradiction.

## 6. One prior with native small gray and a fixed original gap

Add a distant purely transverse two-color block with original
native values (1,0) and (0,1), masses 1/2-G and 1/2, equal physical
coordinates, and a fixed transverse separation. Label the whole
bad block and the first good atom as cohort 0, and label the
second good atom as cohort 1. The cohorts have mass exactly one half.

The original own means are

    m_0=1-2G+2G delta/k, m_1=1,

before the harmless GEL normalization. The original native gray
mass is exactly

    G_native=G(1-delta^2/k),                           (12)

up to arbitrarily small smoothing/separation approximation errors.
In particular G_native is comparable to G=1/H, and
G_*=G_native+epsilon is comparable to G.

The transverse two-color block has a fixed positive original
envelope gap, while its physical Fisher and local physical current
vanish. The original gap calculation and the same-prior separation
argument are recorded in SGP38,

    challenge_small_gray_patch_two_slot_obstruction.md
    c17cb33cc55572bf46cd5b5d91807fcb00663e10.

Use smooth, disjoint, compact native fields with true broad
physical collars about all source atoms. The original v_0 field
contains the rare plateau and the first good plateau, while v_1
contains the second good plateau. Both vanish on the common bad
physical sheet. The completed gray field is the actual GEL field
globally, including all outer receivers.

For each fixed p first take every physical collar sufficiently
broad, then take the transverse separation between the two blocks
sufficiently large. The source objective converges uniformly on
its compact decision box by power affinity; strict convexity
gives convergence of the source optimum. Canonical C^2 convergence
on bounded receiving neighborhoods, followed by a bounded full
tail estimate, gives convergence of the paired stable current.

This argument applies separately to the powers p and eta of the
same mixed objective. One does not combine source optima from
different priors. Choose the finite collars and finite separation
so every induced error, including the total k E_b, is
o(G delta^2) or smaller.

In particular one obtains one finite actual prior with the desired
original cohorts, native gray budget, original gap, true receivers,
and the source/current estimates above.

## 7. Removing the already allocated floor cannot help

For a constant physical row, the exact power reassignment identity
gives

    int S_g(z,h)dmu(z)=Bcal_eta(Lh)>=0

at every mark. The complete stable integral is finite in the
present finite smooth positive-feature configuration. Hence
the definition (1) implies

    P_rem<=P_mix.                                    (13)

This upper bound retains all unspent gray receiver terms. It
does not use a favorable sign for the remaining source-dependent
gray floor, and it does not demand any gray Fisher reserve.

Combining (8)--(13) with homogeneity in the bad block mass gives

    P_rem+C_E k E_b
       <=C G delta^2 I_sigma(p)
          +C G[delta^2/k+eta delta^2+delta^4]
          +o(G delta^2),
    V_original>=c G delta^2/p.                       (14)

These bounds cover every uniformly bounded even row on the
actual finite configuration.

## 8. Parameter comparison and contradiction

In Gamma=pI coordinates the proposed positive term in (2) is
at least a fixed positive multiple of

    G delta^2 k^beta.                                (15)

Each term on the upper side of (14), divided by (15), tends to
zero:

    I_sigma(p)/k^beta ->0,
    k^(-1-beta) ->0,
    eta/k^beta=p k^(1-beta) ->0,
    delta^2/k^beta ->0.                              (16)

The first limit is precisely the lower bound on a in (3).
The others use a<1 and fixed delta.

The advertised total-mass error also vanishes relative to (15):

    [p kappa^sigma]/[G delta^2 k^beta]
       =delta^(-2)p^(1-beta-b+a beta) ->0,            (17)

because b<1-beta+a beta.

Finally the favorable native-gray correction has ratio

    [p^beta k^(2beta-1)kappa^sigma G_*]
          /[G delta^2 k^beta]
       <=C delta^(-2) k^(beta-1) ->0.                (18)

Thus the full left side plus both declared errors is
o(G delta^2 k^beta), contradicting every fixed positive coefficient
c_* in (2). The exact complementary gray coordinate and its
unspent receiving resources have all been included.

## 9. Consequences and limits

The earlier two-source quartic trade is not a uniform mechanism
for arbitrary source priors. A third source can screen the
high original-feature atom from every physical receiving line
carrying the common mass. The original p-Fisher still detects
that off-line source through its Gaussian power affinity.

This establishes a method obstruction for the universal static
comparison (2), including the proposed favorable gray correction.
For sigma<4/3 it occurs throughout the full QPW b range while
also satisfying MGC's presently proved a<1/2 payment condition.
For larger sigma the stated restricted parameter sector remains
unsettled by this example.

The original temporal native law, stage geometry, source feasibility,
cohort construction, and integrated physical/covariance accounting
have not been realized by these finite priors. Consequently this
is not a counterexample to the kinetic Hölder theorem and does not
disprove MGC's separate gray-copy payment lemma.

The next concrete research obligation is to identify and prove a
same-history property that rules out this screened configuration
or pays it by an additional already available resource. A revised
purely static inequality must expose that extra information
explicitly; the square partition and small initial gray mass alone
do not provide it.

