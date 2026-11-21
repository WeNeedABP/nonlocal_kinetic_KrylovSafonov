# PMR36 — A pair-height source with a broad midpoint receiver and a paid baseline

21 November 2026 UTC. Author: `/root/height_particles`.
**New actual-pair source theorem; independent audit requested.**

On the independent product of the TWO actual native colour laws,
use the total height S=H_0+H_1 and the relative kinetic phase.
A common receiver centred at the velocity midpoint can have radius
h^(1/sigma)+|V_0-V_1|, h=T-t. Its legal rate is of order
1/[h+|V_0-V_1|^sigma], and the inherited terminal-ball power pays
its whole conditional count. The total-height receiving source
contains the exact baseline S, in addition to the full common-
velocity native receiving-height lower bound.

This yields a single scalar tangent weight and, for logarithmic
height thinning, a pointwise source floor on a fixed small spatial
gap region. No normalized pair-kernel or posterior current closure
is asserted here.

## 1. The independent actual pair and its relative row

Take two original conservative actual HSP laws on [a,T], with
independent raw histories, physical phases Z_i=(X_i,V_i), and
nonnegative finite cadlag original heights H_i. Assume each
physical row is increment-even and between lambda and Lambda,
and each complete height source is at most A. All native trace
and legal receiver hypotheses below are on THESE particular laws.

Work on their independent product filtration. Independence
preserves each original predictable physical row and optional
height statement. There are almost surely no simultaneous
physical jumps of the two parents: conditional on the path of
one, its countable jump times have zero intensity for the other's
dt-absolutely-continuous physical compensator. The same argument
excludes a physical jump of one parent coinciding with any height
jump of the other. Purely vertical simultaneous jumps, if any,
are retained in the total-height decomposition.

Put

    D=X_0-X_1,        W=V_0-V_1,        S=H_0+H_1.    (P1)

Then D'=W. The actual relative velocity row is

    k_rel(t,w)=k_0(t,w)+k_1(t,-w),
    k_rel(t,w)=k_rel(t,-w),
    2lambda<=k_rel<=2Lambda.                         (P2)

There is no continuous physical martingale part and no symmetric-
truncation drift. The complete total-height source is at most 2A;
the sums of original decreasing and vertical terms are retained.
No new Markov law or physical coupling is introduced. The relative
row is used only as an identity on this actual independent pair.

## 2. A broad common receiver with a better far-velocity rate

Fix a bounded probability bump rho_0 supported in B_R0(0). Define
predictably for t<T,

    h=T-t,      r=h^(1/sigma),
    R_t=r+|W_(t-)|,
    m_t=(V_0,t-+V_1,t-)/2,
    rho_t(u)=R_t^(-d)rho_0((u-m_t)/R_t),
    j_t=c R_t^(-sigma).                             (P3)

For either i and every receiver in this support,

    |u-V_i,t-|<=R0 R_t+|W_(t-)|/2<=C_R0 R_t.

Consequently a structural choice
c<=lambda C_R0^(-d-sigma)/||rho_0||_infinity ensures

    j_t rho_t(u)<=lambda|u-V_i,t-|^(-d-sigma)         (P4)

for BOTH parents. The same receiving density is used for both.
It depends on the actual predictable pair state, never on a
receiving height. The original rows and every other mark remain.

Unlike a receiver of fixed narrow radius r, this channel retains
the natural far-velocity rate

    j_t asymp c r^(-sigma)<W_(t-)/r>^(-sigma),        (P5)

not the smaller power -(d+sigma). Broad receiving legality is
essential: all u in this larger ball must belong to the declared
native receiving comparison carrier. A local native comparison
is not automatically extended by P4.

## 3. The entire common-channel count is uniformly paid

Apply inherited TPD26 to W under its actual row P2, with fixed
centre zero. It supplies a structural 0<beta<sigma and

    P(|W_(tau+s)|<=l |F_tau)
                  <=min(1,C(l/s^(1/sigma))^beta)     (P6)

after every honest stopping base tau. The fixed terminal T is
declared, not selected from the subsequent pair path.

The dyadic proof of DCP36 D3 needs only a soft exponent strictly
larger than beta. Use exponent sigma here, rather than d+sigma.
It gives

    E[<W_(tau+s)/r>^(-sigma)|F_tau]
                <=C min(1,(r/s^(1/sigma))^beta).

Substituting r=(T-t)^(1/sigma) and integrating exactly as in
DCP36 D5--D6 proves

    E[int_tau^T 2j_t dt|F_tau]<=K_pair,
    K_pair=C_pair c<infinity.                        (P7)

The factor two counts the two genuine marginal channels. The
change of variables u=(t-tau)/(T-tau) leaves the same finite
integral of (1-u)^(-1)min(1,((1-u)/u)^(beta/sigma)).
The centre m_t moves, but no moving-centre concentration theorem
was used: the rate P3 is a fixed-centre function of the actual
relative velocity W. This is the reason P7 is valid.

Independent auxiliary thinning on the fixed product path constructs
both actual marked channels. Their combined count is finite a.s.
by P7, even up to T. Every subsequent trajectory remains original.

## 4. The total receiving height has an exact companion baseline

Choose a predictable sender weight w(S_-), with 0<w<=1. At a
physical jump of parent 0 with receiving velocity u, let Y_0 be
its true ORIGINAL post-height. The other height is unchanged at
that physical time, so the actual post-total height is Y_0+H_1.
Similarly it is H_0+Y_1 at a selected jump of parent 1.

Thus the compensator of the sum of true post-total heights on
the two channels further thinned by w(S_-) is EXACTLY

    B_t=j_t w(S_-)
        int rho_t(u)[ E(Y_0|pair past,u)+H_1
                       +H_0+E(Y_1|pair past,u)]du
       =j_t w(S_-)[S_-+int rho_t(u)E(Y_0+Y_1|past,u)du]. (P8)

The two expectations in the last line can be coupled in any way
preserving their actual conditional receiving marginals. They are
not simultaneous physical jumps. The coupling is used only to
compare this positive sum of source terms.

Assume the compatible native pair trace on the declared receiving
carrier supplies, at the SAME common velocity u,

    Y_0+Y_1>=L_native(t,X_0,X_1)>=0.                 (P9)

The native logarithmic spatial barrier is the intended instance.
Original all-time own-height trace alone without this receiver
comparison is not a replacement for P9. Under P9, positivity and
the actual marginals give the pointwise predictable lower bound

    B_t>=j_t w(S_-)[S_-+L_native(t,X_0,X_1)].         (P10)

The sending baseline S_- is not an invented drift or a subtraction
of optimizing heights. It comes from the unchanged companion
parent in each of the two actual post-total receiving marks.
It is present even without P9, when only L_native=0 is available.

## 5. A single terminal potential, including the baseline cost

For a bounded increasing concave reservoir phi with phi(0)=0,
w=phi'<=1 and phi<=L, apply the complete actual GRC identity to
TOTAL S, whose source is at most 2A. Combining it with P7 gives

    E[int_tau^T B_t dt|F_tau]
          <=phi(S_tau)+2A(T-tau)+L K_pair.            (P11)

This pays both actual receiving channels with one global total-
height concavity ledger. It does not spend each parent's reservoir
again. For the logarithmic reservoir w=1/(1+S), the same actual
calculation gives

    E[int_tau^T B_log,t dt|F_tau]
       <=2log(1+S_tau)+4A(T-tau)+2K_pair.             (P12)

When the corresponding entrance moment is finite, define the
ordinary class-D terminal potential on this same product law:

    P_t=E[int_t^T B_s ds|F_t],
    dP_t=dM_t-B_t dt,        P_T=0,
    Sbar_t=S_t+eta P_t,       eta>=0.                 (P13)

For bounded phi no original first moment is needed; for P12
assume E log(1+S_a)<infinity. Then P13 is finite/cadlag and

    Sbar>=S,
    Sbar_T=S_T,
    dSbar <=(2A-eta B_t)dt+d(local martingale).        (P14)

Every true post-potential, continuous vertical variation and
decreasing compensator remains in this decomposition. The total
native lower trace is preserved because Sbar>=S. There is no
potential reset: the terminal T and the pair-adaptive channel P3
were fixed for the whole construction.

The power extension DSP36 also applies with original height S,
source 2A and clock constant K_pair. For 0<a0<1 and
w=a0(1+S)^(a0-1), it yields a potential P<=C(1+S)^a0+C, provided
the original a0 moment is finite. All of DSP's source and
conditional stopping qualifications remain in force.

## 6. A pointwise native source floor without two-colour imbalance

For the logarithmic sender, P10 reads

    B_log,t>=j_t [S_-+L_native]/(1+S_-).             (P15)

Therefore, wherever L_native>=1,

    B_log,t>=j_t.                                    (P16)

For the power sender, on the same region,

    B_a0,t>=a0 j_t(1+S_-)^a0.                       (P17)

These are pointwise bounds on the actual pair's predictable
source. There is no coupling of differently weighted posterior
history measures and no minimum of two unrelated b_g(H_i)
tangent factors. A transformed pair height has ONE scalar
tangent b_g(Sbar).

For any decreasing convex g and legal nonnegative smooth test
K(t,D,W), its complete actual product inequality contains

    2A g'(Sbar)K+eta[-g'(Sbar)]K B_t                 (P18)

and the full original relative-row receiving remainder at the
TRUE Sbar_post. On the region in P16 the positive contribution
is at least eta[-g'(Sbar)]K j_t. For the DHC weight its normalized
tangent is b_g(Sbar)=epsilon kappa(exp(1+epsilon Sbar)); no
separate two-colour tangent imbalance appears in P18.

The complete relative receiving law still retains WHICH parent
jumped and every actual post-height. Averaging into the even
relative row P2 is legitimate only after retaining this joint
receiving kernel. No artificial minimizer is substituted for it.

## 7. The current and trace obligations still remaining

A possible next test is the pointwise pair-kernel quantity

    F(t)=E[g(Sbar_t)K_(T-t)(D_t,W_t)],                (P19)

or another fully specified observable of the relative pair.
This is not the balanced Hellinger overlap of two convolutions.
Its normalization, kernel entropy/copy bounds, native fine face,
and actual entrance/exit terms must be established independently.
P18 alone gives none of those conclusions.

Even on the native small-spatial-gap region, j_t decays when
|W_t| is much larger than h^(1/sigma). The new decay is the
natural power sigma, but is not a uniform 1/h rate. Any claim
that the positive source pays a whole copy current must retain
this factor and all source/receiver histories. This note does
not assert that payment.

Broad receiver legality is also essential. On a locally legal
native construction one may first restrict to a fixed compact
pair-path/receiver region and keep true exits, but that does not
automatically prove a full conservative product law. The theorem
above is conditional on the stated conservative actual laws and
compatible receiving trace.

## Provenance and frozen inputs

The total-height companion baseline, the predictable midpoint
channel, and the broad-radius improvement P3--P10 are derived
here. Root independently checked the proposed baseline identity
and emphasized the independent product-filtration requirement.

* DCP36, `particle_fixed_centre_diagonal_receiving_clock_and_potential.md`,
  `0aaec6250a661941ad25659646083c50f81902da`.
* DSP36, `particle_diagonal_clock_sublinear_height_potential.md`,
  `297d6fd67064cc6734f4d5273e20cdb1598a88f1`.
* TPD26 and its audit, exact source
  `6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630` and audit
  `721f8252bd7cdc40aab6b7a7a0fb32ac1fce6b46`, as read in DCP.
* GRC36, `particle_general_bounded_reservoir_and_near_critical_rate.md`,
  `f71ee2b694cfcf54b79bd6b98f7f640161193829`.
* Audited TRP36 v2,
  `direct_terminal_receiver_potential_and_full_native_source.md`,
  `19d876c7db0a17efe92ba46e5e345efd0ce9a63a`.

The native all-receiver inequality P9 is an explicit additional
input on the exact product law. Neither an unverified receiver
trace nor a new arbitrary native-source improvement is supplied.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
