# A zero-gray binary screen obstructs the enhanced static reserve

Date: 24 November 2026 UTC. Author: /root/challenge.
Identifier: **ZBS38**, version 1.
Status: written static counterexample; independent review pending.
The original kinetic target remains unresolved.

## 1. Exact assertion and scope

For the actual two-slot QSE37 objective with common power p and
Moreau penalty k, write beta=sigma/2, c=(k+1)/k and
kappa^2=L^T Gamma^(-1)L. An enhanced static comparison would give

    P_Q+C_E k E_native
      >=c_* (pk)^beta kappa^(sigma-2)V_Q
                                  -C_M p kappa^sigma M,         (1)

with fixed c_*>0 and finite C_E,C_M. P_Q is the COMPLETE matched
physical current, including both actual canonical receiving slots
and both original material subtractions.

The configuration below has exactly binary source values, zero
source gray mass, two original cohorts of mass one half, original
own means exactly one, and a fixed positive original gap.
It contradicts (1) whenever

    max(0,2-2/sigma)<a<1, k=p^(-a), Gamma=pI.         (2)

Every 0<sigma<2 admits such an a. Errors depending only on the
source gray mass vanish in this example.

The same fixed source/current calculation also applies to WCM38's
weighted carrier: the carrier equals the original prior at every
source, and the exact receiving current agrees with binary QSE
on the true native collars. Its full exterior tail is included
below. This does not identify two evolving laws or construct an
actual temporal native history.

## 2. Exact four-atom bad block

Use the relative prior

    mu_b=w delta_(0,2)
          +(1-w)[(1/2)delta_(0,0)
                    +(1/4)delta_(-1,0)+(1/4)delta_(1,0)],
    w=1/k, L=e_1.                                    (3)

The rare atom has original native vector (1,0). All three common
atoms have vector (0,1). For the rare slot write
rho=wK_r/P, P=K_(pI)mu_b, and A_p=int P rho^p.
Only its rare source can be nonzero. Its exact scalar problem is

    inf_s[A_p s^2+(1-s)^2],

so that

    s_r=1/(1+A_p), Q_rare=c A_p/(1+A_p).              (4)

The common slot uses its actual three optimized source values.
They are not forced to coincide.

Its complete current calculation is BTS38,

    challenge_binary_tensor_screen_complement.md
    ca092a81452f55442423ef22fa781121cb8b96a4,          (5)

independently audited in

    ../audits/reserve_audit_binary_tensor_screen_complement.md
    262ed4c7fe1a8a047982bf102b8d7668da29dad6.

BTS38 proves, for every bounded even source row,

    |P_common-slot|
       <=C[k^(-2)+I_sigma(p)/k]+C exp(-c/p),          (6)

for ideal full physical plateaus, with honest tail correction
CkR^(-sigma) for true compact native collars.

The central common atom shares the rare atom's physical projection.
Its Gaussian bounds the entire complementary negative-power
backprojection uniformly on the common receiving line. The actual
common source and receiver values all lie in an interval of width
O(k^(-2)) about 1/c. BTS38 keeps the negative-power tail and proves
exponential C^2 constancy near each common sender; ordinary posterior
screening alone would not justify (6).

## 3. Nonzero rare-slot Fisher and complete current

Set

    D_*=(1/2)e^(-2)+(1/2)e^(-5/2),
    F_*=(1/2)e^(-5/2)>0.

Exact Gaussian power affinities give

    A_p ->D_*,
    p V_rare ->F_* /(1+D_*)^2>0.                     (7)

V includes the common factor c, whose limit is one. To check the
first limit, put u_i=(1-w)theta_i,
theta=(1/2,1/4,1/4), and use

    3^(-p) sum_i w^p u_i^(1-p)
         exp[-(1-p)|z_i-z_r|^2/2]
       <=A_p
       <=w+sum_i w^p u_i^(1-p)
         exp[-(1-p)|z_i-z_r|^2/2].                   (8)

The lower bound discards the rare term in P and uses concavity on
the three common terms. The upper bound is subadditivity. Since
w^p tends to one, both sides converge to D_*.

For the Fisher, the physical score is
partial_x log rho=-(pi_+-pi_-)/p, with pi_j the base posterior
weights. Restricting P rho^p to disjoint fixed neighborhoods of
the common atoms gives their individual affinity limits. The
central atom has zero physical displacement, whereas the outer
two have displacements +/-1. Their limiting weighted squared
displacement is F_*. The score is bounded by 1/p, so (8) gives
the required domination. Thus V_Q>=c_0/p for small p.

The full current proof is the corrected SRO38 argument,

    challenge_screened_rare_feature_current_and_fisher.md
    16b56fd237350910eb517c41cb2c9ac252e128de,

with three common atoms rather than two. The physical source
coordinates remain in [-1,1], so its derivative estimates remain
unchanged. The actual negative-power test is

    B=s_r^(2-m) K_(pI)[rho^(p-1)], m=2/p.

Its relative first and second physical derivatives are O(1/p)
and O(1/p^2). The actual rare canonical root has derivatives
O(1), O(1/p). The prior weight 1/k cancels the k in its Moreau
current. Common senders have native rare-slot value zero and
contribute only its positive-power J term. Hence the entire
paired rare-slot integrand is bounded by

    C min(h^2/p,|h|,1).

Its full stable current satisfies

    |P_rare-slot|<=C I_sigma(p)+C R^(-sigma),         (9)

where I_sigma=1 for sigma<1, log(e/p) for sigma=1, and
p^(1-sigma) for sigma>1. Every exterior material term is retained.
Combining (6) and (9) gives

    |P_Q|<=C I_sigma(p)+CkR^(-sigma).                (10)

## 4. A fixed positive gap with zero gray

For every source decision s, the elementary conditional power-mean
inequality gives N_p(s)>=int s^2 dmu. Minimizing its quadratic
Moreau lower bound then gives Q_k(v)>=int v^2 dmu.
Consequently Q_common>=1-w in the relative bad block.

Using (4), the original two-slot gap satisfies

    Z=Q_rare+Q_common-int(v_0^2+v_1^2)dmu_b
       >=c A_p/(1+A_p)-w
       ->D_* /(1+D_*)>0.                            (11)

This retains the actual common optimizer and requires no separate
complementary gap estimate. Both quadratic and linear source gray
defects are exactly zero.

## 5. Balanced cohorts, compact features, and one prior

Scale the bad block by B_p=1/[2(1-w)] and add a far purely transverse
single color0 atom of mass 1-B_p. For k>2 the masses are positive.
The common color1 sources have mass B_p(1-w)=1/2, while the rare
and added color0 sources have mass B_pw+1-B_p=1/2.

Both original own means are exactly one. The source gray mass is
exactly zero. The isolated far single-color block has zero gap,
Fisher and physical current. The bad block retains a fixed fraction
of (7) and (11).

Choose smooth disjoint compact original fields taking exactly these
binary values on the finite source set, with broad true physical
collars. Color0 contains the rare and spectator plateaus; color1
contains the common plateau. The transverse transition regions
carry no source mass. All exterior receiving values are retained.

For each fixed p, first broaden the physical collars, then separate
the spectator transversely. Uniform finite-prior power-affinity
convergence and strict convexity give convergence of the source
optimizers; canonical C^2 convergence on bounded marks followed
by a bounded tail estimate gives convergence of the paired stable
current. This is the same fixed-prior separation mechanism proved
in SGP38,

    challenge_small_gray_patch_two_slot_obstruction.md
    c17cb33cc55572bf46cd5b5d91807fcb00663e10.

The final configuration has ONE prior and ONE actual simultaneous
source optimum. No source data from independent priors are spliced.

The full energy and every exterior matched-current error are at
most CkR^(-sigma). For WCM's bounded weighted-carrier coefficients
the exterior current has that same bound. Choose finite collars
and finite separation so all errors are o(1), or any prescribed
positive power of p. Exact binary source values, zero source gray,
and exact cohort masses survive these choices.

## 6. Contradiction and parameter limits

For the resulting finite configuration,

    V_Q>=c/p,
    P_Q+C_Ek E_native<=C I_sigma(p)+o(1),
    M=1, Gamma=pI, kappa^2=1/p.                     (12)

The positive term in (1) is at least c k^beta, while its mass
error is C p^(1-beta), tending to zero. Condition (2) gives

    I_sigma(p)/k^beta ->0,                           (13)

and hence contradicts every fixed positive c_*.

For sigma<=1 every a>0 suffices. For 1<sigma<2 this construction
requires a>2-2/sigma. That is a limitation of the present estimate,
not an assertion that the comparison holds below that threshold.

The intersection with a<1/2 is nonempty when sigma<4/3.
For the paid weighted-carrier cross window a>beta/(1+beta),
choose a above BOTH that threshold and the one in (2).
Such a choice exists below one for every sigma<2, and below one
half for sigma<4/3. This is a failure for a permitted parameter
choice, not a claim that all conceivable narrower choices have
been ruled out.

## 7. Exact mixed-gray and weighted-carrier interpretations

In the GEL three-coordinate completion, every source value of the
added gray coordinate is the SAME constant
sqrt(epsilon/(1+epsilon)). Its exact optimized source is that
constant divided by c. Its output R_g is constant, its Fisher is
zero, and its reassignment floor S_g is identically zero.

The added gray current vanishes on every true binary native collar.
Its full exterior contribution is O(kR^(-sigma)), already retained.
Original squared quantities are simply scaled by 1/(1+epsilon).
Thus subtracting the MGC gray floor changes nothing here. Native-gray
error terms vanish exactly; errors depending on the regularizer
alone can be made arbitrarily small before choosing the finite collars.

For WCM38, the carrier a=v_0^2+v_1^2 equals one at every source,
so a mu=mu. Its two one-hot source problems are exactly the
binary QSE source problems in this note. Within every true receiving
collar the native vector stays at its sending one-hot value, so all
amplitude increments vanish. WCM's exact current there is precisely
the binary matched current. Its full exterior tail is O(kR^(-sigma))
and remains included.

Thus the weighted carrier removes the earlier same-color
low-amplitude example, but does not remove this binary static
configuration. There is no source amplitude defect to charge.

## 8. Surviving obligation

No temporal native law has been constructed. Source feasibility,
kinetic stage geometry, cohort birth, and the integrated action
and covariance budget remain outside this counterexample.

A theorem for actual native histories may rule out the geometry or
pay it by an additional resource absent from (1). The next research
action is to identify and prove such a same-history property. The
square partition, balanced own means, full native physical energy,
and initial gray mass alone do not exclude this static family.

