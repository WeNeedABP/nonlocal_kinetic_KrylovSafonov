# Independent audit: common maximum contact cascades

Date: 22 November 2026. Auditor: `/root/proof_challenge`.

**Exact source:**
`notes/contact_common_maximum_cascade_full_resource_law.md`,
Git blob `dd299e385100aabfd026599e347801365bc8f595`.

**Verdict: NO_GAP_FOUND in the stated finite common-law theorem.**
The proof retains the complete VCR finite-stage/source/receiver premises
and the explicit native source and product inputs. It does not establish
same-time spatial communication, a strict information-production rate,
or the full target Hölder estimate.

The complete source was read and the calculations below were reconstructed.
VCR/RSC are used at their identified versions. The literal ZBU32 input
`research/2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`,
blob `13364903477669cc33c67f721b252a011b191c57`, was separately fetched
from the immutable base `0a04d2e31ea495a6d9a360483f42154d694d959e` and
read. Its ZBU4 and ZBU13 give the claimed global lower bound on the sum
of the native heights. CMF34, exact
`68cdcecfb61b7f7b55162119993a01a4d071a6c3`, was also reread for the
fixed-compact product and common-feature application.

## 1. Product separation and the exact maximum source

ZBU4 gives each barrier at least exp(-c_0 alpha)-1. Its ZBU6 and ZBU13,
together with the nonnegative common correction P, imply

    alpha(F_0+F_1)>=2 exp(-c_0 alpha)-1

globally at the declared classical stage. Thus the product upper bound
M3 with one fixed c_+>exp(-1/2), c_+<1, is valid for all sufficiently
small alpha. It is not an inferred lower bound on the product, nor a
claim that its global derivatives are small.

At a live i-source, G_i>g_*>sqrt(c_+) and the other field is at most
c_+/G_i<c_+/g_*. The majority gap is therefore at least d_*>0.
Consequently M=max(G_0,G_1) equals G_i in an open neighborhood of each
live source. The nonnegative receiving correction
R_i=M(receiver)-G_i(receiver) vanishes for sufficiently small marks at
each fixed smooth stage, and is bounded for the full far tail. Its
integral D_i is legal. Subtracting the strict lower reference row from
the original row gives exactly

    (Y+L_c)M >= B_i+(lambda-c)N_i+D_i
                         -A alpha-(Lambda-c)P_i.

No derivative of a discontinuous index has been taken. At a stable
receiver in the opposite live majority, the receiving correction is at
least d_*. The compensator D_i hence counts the actual stable majority
flips, including jumps that skip the gray region.

## 2. Cascade construction and the full martingale sampling law

For one own-field contact reset, M_before=G_i(before), so adding the
receiving correction to the exact contact identity yields M9 with no
remainder. Its three terms W_i, q times the reset variance divided by
two, and the receiving correction are nonnegative in conditional
expectation. Telescoping a cascade with a deterministic step cap proves
M10. Every step that requires continuation is an opposite-majority
receiver and costs at least d_* in the same receiving correction.
The expected number of such steps is at most delta_initial/d_*.
This proves almost-sure termination, rather than assuming it.

The square-cost sum is uniformly bounded by 2 delta_initial/q. The
successive sampled increments are centred with respect to the expanded
reset filtration. Orthogonality therefore bounds the stopped cascade
martingale in L2. Uniform integrability and almost-sure termination give
the conditional mean-zero total displacement and the exact equality
between its second moment and the sum of the individual second moments.
Thus the completed cascade is a genuine barycentric Markov kernel.

The source/gray exit receiver is retained even at an intermediate step.
The exit step is sampled in full and included in every applicable sum;
there is no conditioning on survival. The final live receiver is a
contact for the current majority because a same-majority step is the
termination criterion. Countable kernel composition and Borel stopping
tests establish measurability. No initial colour is a parameter of the
kernel.

## 3. A switch between mesh times does not inherit the wrong contact bound

The proof of M14 explicitly addresses this potentially delicate point.
At the last completed live reset the current G_i has a true contact.
If the stable increment stays small and the segment remains live, its
full phase displacement is bounded by a deterministic O(Delta) term
plus that increment. At a fixed classical stage, uniform continuity
then makes the change of G_i less than d_*/2. An opposite live majority
would require a decrease of at least d_*, so no such switch can occur
on this event. A continuous switch would first enter gray and stop.

On the complement, the bounded finite-receiver function max_i P_i^R
is charged to the stable maximal probability O(Delta eta_0^(-sigma)).
This is precisely the inherited fixed-stage modulus/mesh order. The
full tail is restored with O(R^(-sigma)); it has not been dropped from
B_i, N_i, D_i, or the true receiving values. Cascade length does not
alter the positive-age constant stable evolution between deterministic
mesh times. Its live source occupation remains absolutely continuous,
so the a.e. original source is legally used.

## 4. Normalization and every displayed resource

For a=delta/q and q'/q=v_q, the selected positive-curvature price is
C0 a^gamma. The exact scalar maximum is

    max_(a>=0)(C0 a^gamma-v_q a)
      = beta C0^(1/beta) gamma^(gamma/beta) v_q^(-gamma/beta).

Integrating over T gives the M15 term K T^(1/beta) l^(-gamma/beta).
The source, tail, mesh, and entrance terms carry the same powers of q
as the inherited RSC ledger. Each inner cascade step contributes its
entire M9 gain divided by the contemporaneous q. This proves M16 at
bounded honest stops. Finite caps can be removed at the fixed finite
mesh by the proved cascade termination bound and Fatou for nonnegative
costs. Terminal M is bounded; its true stopped values remain present.

At deterministic live horizons E(delta/q)<=E_*; Jensen and beta+gamma=1
therefore give M17. M16 pays N_i and Gamma_k(G_i) through the literal
reserve lambda-c and Gamma_k(G_i)<=4B_i. For the common maximum,

    delta_w^2 M = delta_w^2 G_i+R_i(w)+R_i(-w).

The correction is nonnegative and its half-paired integral is D_i/c.
Consequently N_M<=N_i and P_M<=P_i+D_i/c, with exactly the constants in
M19. The signed normalized Dynkin identity for M has only favorable
reset gains. Its source negative part is at most
A alpha+(Lambda-c)P_i. These two facts give the absolute source and
material bounds in M20; at each live source YM=YG_i.

The chain for M^2 is also valid. At a reset,

    E(M_after^2-M_before^2)
      =2 M_before E(M_after-M_before)
                              +E|M_after-M_before|^2.

The first term is nonnegative. Along the continuous-time jump law the
chain adds Gamma_c(M), and its negative source has the doubled bound.
Since 1-M^2>=1-M, the same Young absorption applies. This reconstructs
M21 without assuming that M is globally smooth in the gray region;
all live sources have the strict smooth-majority neighborhood, and
bounded full receiving/exit values are used.

Only reset increments enter the L2 martingale resource. At the same
common stopping horizon, every stable mark is shared with the reference
and cancels, including a heavy-tailed exit mark. The Doob constant in
M22 is therefore exactly 4 times the bound 2 E_* from M16. No second
moment of the stable process itself is required.

## 5. Maximal retention and information scope

The first deficit-loss stop in M23 is an honest stop in the physical
and reset sampling filtration. If it occurs at an inner cascade
receiver, that sampled step is included and the cascade stops there;
the preceding finite-cap argument applies. The native maximal convention
includes the pre-reset and left-limit boundary values. A gray exit is
charged at deficit at least 1-g_*.

The stable compensator and reset receiving-gap terms occur together
in M16. As q<=q_f, their unweighted sum is at most q_f E_*. Dividing
by d_* yields M24 with no extra factor two. Continuous majority changes
require gray entry. This pays all live loss of the initial majority,
apart from physical exit and explicitly removed initial failures.
The common CMF ratio near its two fixed constants additionally uses
the exact compact product convergence from CMF34, as stated.

The full conservative cascade is common, fixes position, and preserves
the velocity mean; its second-moment increment is positive. The CSK
information and flux identities apply to that full channel. Restricting
to the live part still requires the displayed gray and physical exit
defects. These facts establish monotonic information loss and the full
expected resource package. They do not establish a strictly positive
amount of same-clock spatial mixing. That remains the exact mathematical
gate after this audit.
