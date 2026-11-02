# The zero-age entrance mark is the actual current jump mark

Date: 2026-11-02. Author: /root/rank_source.
Status: new auxiliary consequence of EAM, PCA and EJC; independent audit
requested. It localizes the entrance atom but does not eliminate it.

## MEL1. One true source and coherent marked ages

Work on the same bounded-jump, whole-graph EOS law as EAM and PCA. Fix
one genuine independently thinned source A in a compact velocity annulus
away from zero, with constant-in-state subrow j_A(w)nu(dw)dt and finite
rate. Its actual marks are W_tau=Delta V_tau. The compact mark set may
contain both signs. The independent thinning coins are revealed only
at their own physical jumps.

The actual marked past-age measure is

       L_t^A= sum_(tau<=t, A-source) delta_(t-tau,W_tau).

Let kappa_(t,z)^A(da,dw) be its ordinary conditional kernel given phase
Z_t=z, defined with respect to ordinary time--phase occupation. For
bounded continuous f on the compact mark set and h>0, put

 T_h^f(t)=h^(-1) sum_(tau<=t,A) exp[-(t-tau)/h] f(W_tau),
 a_h^f(t,z)=E[T_h^f(t)|Z_t=z].                         (MEL1)

Thus h a_h^f is the integral of exp(-a/h)f(w) against this ONE kernel.
This simultaneous convention matters: kernels for separate labels are
not selected independently.

EAM's coherent entrance construction extends to age and mark jointly.
Indeed the weighted tag has the exact affine evolution

 dT_h^f=-(T_h^f/h)dt+(f(W_t)/h)dN_t^A.                (MEL2)

Its fixed-rate reverse formula, regulated version, and supremum moments
follow from RTP exactly as for the unit tag, since f is bounded and
future source marks are included in the actual marked future. EOS and
SRG then identify its right germ as a Borel function of postphase at
any fixed genuine finite source sampling rule.

Choose countably many positive rational Laplace rates and a countable
uniformly dense core in C(A), including the constant one. The fixed-rate
unit germ bounds the total mass of all ordinary conditional marked
measures near the source. Compactness of [0,T] times A and uniqueness
of their Laplace--continuous-mark transforms give ONE finite entrance
kernel kappa_src^A(da,dw). All its right-germ identities hold
simultaneously on the source sampling measure. Its total mass has every
fixed finite moment by JRS1's fixed-rate supremum argument.

In particular, for every bounded continuous f,

 h g_h^f(t,z) -> integral_A f(w) kappa_src^A({0},dw)
                                                   (MEL3)

in source L1, and pointwise for the coherent version. The right side
is linear in f. The construction is valid when the sampling source is
A itself or another fixed finite genuine source B. It does not assert
that this entrance kernel equals the actual past kernel at the jump.

## MEL2. A projected receiver clock can be tested by another age label

Let B be a fixed genuine finite annular source, with buffered sampling
interval I, and let C_ell^B, D_ell^B and C^B be PCA's clocks constructed
from B births. Thus

                   nu_(C^B)=beta_B^I.                (MEL4)

The source label in MEL1 remains A. Fix nonnegative f in C(A), a
nonnegative bounded continuous phase-time test phi, and FIX h.
RCT for the mark-weighted tag, followed by SCF future projection, gives

 lim_(ell->0) E integral h T_h^f(t)phi(t,Z_t)dC_ell^B(t)
                 =integral h g_h^f phi d beta_B^I.    (MEL5)

The proof is the same ordered argument as EJC2. The temporal posterior
trace is a future phase functional; C_ell^B and D_ell^B share their
phase characteristic. The true B pressure layers shrink to the actual
B postjump. Fixed-h weighted-tag supremum moments and the two finite
count moments pay truncation. Nothing identifies the A and B histories.

Take the same Mazur convex combinations used in EJC3. The nonnegative
cadlag function h T_h^f(t)phi(t,Z_t) has upper envelope equal to the
maximum of its left and right values. Portmanteau and terminal L2
uniform integrability therefore give

 integral h g_h^f phi d beta_B^I
        <=E integral (h T_h^f phi)^*(t)dC^B(t).       (MEL6)

Now let h tend to zero. There are finitely many A births. At such a
birth the normalized tag right value tends to f(W_tau), its left value
tends to zero, and at every other fixed time both values tend to zero.
Dominated convergence is paid by ||f|| ||phi|| N_T^A C_T^B in L1.
Consequently

 integral phi [integral f(w)kappa_src^A({0},dw)]d beta_B^I
       <= E sum_(tau A-source) f(W_tau)phi(tau,Z_tau)Delta C_tau^B.
                                                               (MEL7)

This cross-category inequality uses the actual histories throughout.
It is not a comparison of unrelated source continuation laws.

## MEL3. Own-source diagonal mark support

First take B=A. The limit C^A is a full phase-path functional and does
not read the independent A coins. At all physical A-annular jumps the
incoming velocity is u(t,x), outside an almost surely empty exceptional
event set, by bounded-intensity predictable compensation. Write

 w0(t,x,v)=v-u(t,x),
 p_A(t,x,v)=j_A(w0)/k(t,x,u(t,x),w0).

Let nu_(C^A)^ann be the characteristic of C^A jumps simultaneous with
physical jumps in A's annulus, and theta_A its density relative to
beta_A^I. It is a submeasure, so 0<=theta_A<=1. Conditional on the full
phase path, the true A coin has probability p_A and its mark equals w0.
MEL7 becomes

 integral f(w)kappa_src^A({0},dw)
                 <= p_A theta_A f(w0),
                     beta_A^I-almost everywhere.    (MEL8)

Use a countable uniformly dense nonnegative continuous test core to
choose a common exceptional set. The Riesz measure inequality gives

        kappa_src^A({0},dw) <= p_A theta_A delta_(w0)(dw).

Since its total mass is m0^A, this proves the sharper identification

        kappa_src^A({0},dw)=m0^A delta_(w0)(dw),
                    0<=m0^A<=p_A theta_A<=p_A.       (MEL9)

In particular the normalized posttrace of EVERY continuous mark label
satisfies

                 h g_h^f -> m0^A f(v-u(t,x))         (MEL10)

in source L1. Labels supported away from the actual receiving jump
mark have no zero-age contribution there. This is a statement about
the entire coherent kernel, not merely a family of unrelated limits.

No continuity of the measurable row k, and no replacement of a past
value of k by its current value, has been used. The factor p_A entered
only through actual coin conditioning at the actual physical jump.

## MEL4. Disjoint physical jump bands have no A-age entrance atom

Suppose A and B have disjoint mark supports. A physical A-mark jump
ends at a phase with w0 in A, whereas beta_B^I is supported on w0 in B.
Because nu_(C^B)=beta_B^I, the characteristic of C^B jumps simultaneous
with A-mark physical jumps is zero. The actual A-source sum on the
right side of MEL7 therefore vanishes. With f=1,

             kappa_src^A({0},A)=0
                         beta_B^I-almost everywhere. (MEL11)

For any fixed physical jump band B away from zero and disjoint from A,
choose its constant lower subrow as a genuine source. Its source
measure is equivalent, with bounded density ratios, to the full actual
B-jump measure. EOS/SRG mixed stopping rules identify the right germs
on this common phase support. Thus MEL11 also holds under the FULL
actual B-jump sampling law. A countable band cover gives the same
conclusion at every actual nonzero physical jump whose mark lies
outside the mark support of A, outside the corresponding expected-count
null sets. A rejected category coin INSIDE the same A mark support is
not covered by this assertion and can retain the own-mark atom. No
assertion is made at zero mark or at a limit of infinitely many jumps.

If a complement cover requires nonsymmetric B sets, these are merely
thinned source labels inside the SAME increment-even phase row. The
row and its martingale property are unchanged. The source geometry,
count moments and PCA construction used here require bounded
finite-category intensity and a nonzero mark, not evenness of the
chosen label. Alternatively, the usual symmetric annulus A admits
a symmetric disjoint band cover directly.

Combining with JRS8, for each FIXED such band,

 h E sum_(physical B jumps) D_psi(a_h(t-)||g_h(t+)) ->0. (MEL12)

This improves the possible nonzero linear-scale limit in JRS8 when
the sampling band is disjoint from the age-label annulus. It supplies
no bound uniform as B approaches zero. Infinite small-jump reverse
dissipation can still accumulate at the critical logarithmic scale.

## MEL5. Remaining obstruction

MEL9 permits an own-mark atom m0^A=p_A. It therefore still permits the
annular scalar optimizer identified in ARE. It does not imply that
the projected clock limit is continuous, that the whole source is
dominated by the original pressure measure, or that a receiving
spatial/rank entropy derivative is controlled. Its useful new content
is exact diagonal support of the coherent zero-age MARK measure and
the disjoint-band vanishing statement, both with actual source
chronology and the fixed-h then ell then h order retained.

Dependencies: EAMb1fbbd7021b55cc67ea98fdc114e6d362a8b6d3b;
PCA80508bd2bfe57a4a20364aa4d33358990e4c7e1e;
EJCa838903debd75c052ef82b83d3cb9f8025403666; RCT, RTP, SCF and SRG;
JRS669d0ae0eef7a3a29a5dceaee6cb05fdf376073b for the final finite-band
remainder consequence. All laws, partners and sources are the same
selected actual EOS law.
