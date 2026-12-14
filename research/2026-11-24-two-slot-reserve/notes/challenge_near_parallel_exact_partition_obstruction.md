# Near-parallel exact partitions obstruct the unrestricted enhanced reserve

Date: 24 November 2026 UTC. Author: /root/challenge.
Identifier: **NPS38**, version 2, including strictly positive gray regularization.
Status: written static counterexample, pending independent audit.
The near-parallel configuration and its native/gray relabeling were proposed
by /root. The full positive-complement estimate was proved independently
by /root/two_slot_reserve. This note assembles those ingredients with the
exact inherited one-slot calculation.

This is **not** a counterexample to the original kinetic Hölder target,
and it does not build the original native history. It excludes an
unrestricted static proof of the proposed enhanced reserve using only
square partition, native-small-gray bookkeeping, and positive gap.

## 1. Sources and the exact inequality being tested

The inherited files lie in research/2026-11-23-selected-repair/notes/:

- QSE37: potential_quadratic_source_envelope_relative_gap_and_current.md,
  blob ffc8eb9089f566b50757e9585d72eb0c371b3139.
- QPW37: potential_quadratic_envelope_normalization_and_parameter_window.md,
  blob c337495c490be8db08d030dac395896bb9bb237f.
- MRS37: potential_moreau_rare_sheet_and_complementary_credit.md,
  blob 63f163affbac696f8a199e5fdafab0bc5359dc3a.

The new sources in this window are:

- NPC38: reserve_near_parallel_positive_complement_current.md,
  blob 94e77d41bdaacee6776376c8de942e4a1ed769cf.
- FAP38: reserve_fixed_angle_gaussian_partition_obstruction.md,
  blob c625f235ee6cc71874d95e6d5989af26561f06ac.
- PFR38: reserve_positive_floor_rare_feature_current.md,
  blob b59465581d0f790985bdf347b24e49c337811972, independently checked
  in audits/challenge_audit_positive_floor_rare_feature.md.
- SGP38: challenge_small_gray_patch_two_slot_obstruction.md,
  blob c17cb33cc55572bf46cd5b5d91807fcb00663e10.

For bounded nonnegative feature slots b_i on one finite prior mu, use

    Q_k=c sum_i inf_s {N_p(s)+k int(b_i-s)^2dmu},
    N_p(s)=int P^(1-p)[K_Gamma(s^m mu)]^p,
    c=(k+1)/k, m=2/p, P=K_Gamma mu.

The physical completion P_Q(q), original native energy E_b(q), and
copy Fisher V_Q are those of QSE on this same optimum. In particular
every receiving source solves its canonical equation

    s_i+(B_i/k)s_i^(m-1)=b_i

with the old Gaussian output test B_i. P_Q retains the original
material-price subtraction. The deterministic covariance derivative
is not included in P_Q; V_Q is the Fisher appearing once in that
derivative.

The unproved enhanced static inequality is

    P_Q(q)+C_0 k E_b(q)
       >=a_0 (pk)^beta kappa^(sigma-2)V_Q
                                     -C_1 p kappa^sigma M,       (1)

where beta=sigma/2, a_0>0 and C_0,C_1 are finite structural constants.
The counterexample below applies to every row in any fixed positive
finite even coefficient box, so choosing a static raw optimizer does
not remove it. Restrictions supplied by the actual native history
are not silently included in this larger static class.

## 2. The literal globally partitioned configuration

Fix 0<sigma<2, a unit physical direction L in phase dimension two,
and a fixed phase vector A with nonzero parallel and perpendicular
components relative to L. Set

    Gamma=p I, kappa^2=1/p,
    k=p^(-a), epsilon=1/k,
    mu=epsilon delta_0+(1-epsilon)delta_A.             (2)

Choose a smooth cutoff chi in [0,1], equal to one on the rare
physical sheet for |h|<=R, zero there for |h|>=2R, and identically
zero on the common physical sheet A+hL. Here R>=2. Put

    delta^2=p^r,
    b_g=delta chi,
    b_n=sqrt(1-b_g^2).                                (3)

Thus b_g^2+b_n^2=1 at every phase, including every true receiver.
The first coordinate has a true compact collar. The second is
positive everywhere and equals one outside that collar. Both
coordinates cannot have compact support under a global square
partition. Original compact native fields will be constructed
separately in Section 6 with their actual outer tails retained.

Choose the exponents

    max(0,2-2/sigma)<a<1,
    a(1-beta)<r<1-beta+a beta.                         (4)

For sigma<=1 the lower bound on a is simply zero. The interval
for r is nonempty for every a in (0,1), since its length is
1-beta+a(2beta-1)>0. Its upper endpoint is less than one.
Hence delta tends to zero, while delta^2 dominates p.

## 3. Exact primary homogeneity and the complete positive complement

The first slot in (3) is delta times the MRS37 one-slot rare-sheet
feature. QSE is exactly two-homogeneous in each feature slot.
Its optimum, raw Euler test, material price, completion, energy
and Fisher therefore scale respectively by delta, delta^2,
delta, delta^2, delta^2 and delta^2. This is an exact statement
about one variational optimum, rather than a new receiver choice.

MRS37, with its full-current proof reconstructed in SGP38 Section 3,
gives uniformly over bounded even rows

    |P_g(q)|+k E_g(q)
        <=C delta^2[I_sigma(p)+R^(-sigma)],            (5)
    p V_g/delta^2 ->c_A>0,                            (6)

where

    I_sigma(p)=1             for 0<sigma<1,
                log(e/p)     for sigma=1,
                p^(1-sigma)  for 1<sigma<2,

and

    c_A=(A.L)^2 exp(-|A|^2/2)/(1+exp(-|A|^2/2))^2.

The estimate keeps the genuine small source-side transition of
the negative-power test. In particular (5) is a paired full
stable current bound, rather than an integral of an unpaired
absolute first-order increment.

For the positive complement NPC38 proves that all original and
canonical receiving source values lie in

    sqrt(1-delta^2)/c <=s_n<=1/c.

Consequently its global completed-receiver amplitude is at most
C(delta^2+k delta^4). The base and colored Gaussian transition
interfaces remain a fixed distance from each original sender:
the color amplitude ratio shifts the interface by O(delta^2),
and the prior odds contribute only O(p log k).
NPC38 proves exponentially small C2 derivatives in a fixed
physical neighborhood of both senders. Integrating that paired
small-mark bound and all remaining receiving marks gives

    |P_n(q)|<=C(delta^2+k delta^4)+C exp(-c/p),
    k E_n(q)<=C delta^4 R^(-sigma),
    V_n<=C exp(-c/p).                                 (7)

The original native values, optimized receiving source, material
subtraction and positive far background are all part of (7).
This is the complementary slot that a one-slot objection would
otherwise omit.

Adding (5)--(7), for any fixed C_0, yields

    |P_Q(q)|+C_0 k E_b(q)
       <=C delta^2[I_sigma(p)+1]+C k delta^4
                                             +C exp(-c/p),       (8)
    V_Q>=c delta^2/p.                                 (9)

A fixed R>=2 suffices for these asymptotics. A larger true collar
may also be chosen; none of its tails is removed.

## 4. Full stable contradiction at every order below two

For Gamma=pI the advertised positive term in (1), using (9), is
at least a fixed multiple of delta^2 k^beta. But (4) gives

    [I_sigma(p)+1]/k^beta ->0,
    k delta^4/(delta^2 k^beta)
                         =p^(r-a(1-beta)) ->0,
    p kappa^sigma/(delta^2 k^beta)
                         =p^(1-beta-r+a beta) ->0.    (10)

For sigma>1 the first limit is exactly a beta>sigma-1.
For sigma<=1 it follows directly, including the logarithmic case.
The exponential error is negligible relative to every polynomial
in p. Thus (8)--(10) contradict (1), for every a_0>0 and finite
C_0,C_1.

This proves a static exact-square-partition obstruction for every
0<sigma<2. It does not refute a different current bound with an
explicit additional defect or a restriction supplied by the
original native history.

## 5. The narrower Gaussian reserve also fails, even at fixed angle

Let W be a centered physical Gaussian with variance B/k, B>0
fixed. Since kappa^2=1/p, this is precisely the proposed enhanced
variance B/(pk kappa^2). MRS's integrated paired coefficient is
bounded by C|h|. Its primary slot therefore gives

    |E_W int P_g(z,LW)dmu|
        <=C delta^2 k^(-1/2)+C delta^2 exp(-c k).

The second term retains the true material tail outside R.
NPC38 gives

    |E_W int P_n(z,LW)dmu|
        <=C exp(-c/p)
             +C(delta^2+k delta^4)exp(-c k).

The Gaussian native energy, after multiplication by k, is also
exponentially small, since the native feature vectors are constant
on their receiving plateaus. Thus

    [complete Gaussian current+C_0 k Gaussian native energy]
                                      /(kappa^(-2)V_Q) ->0.       (11)

The same bounds hold with uniformly bounded even row weights.
An additive CpM error cannot restore a positive uniform comparison,
because kappa^(-2)V_Q>=c delta^2 and r<1.

FAP38 proves that NPC38's geometric absorption is uniform for all
sufficiently small fixed delta>0 as well. Therefore the narrower
Gaussian comparison fails even at one fixed near-parallel angle,
with pV_Q tending to c_A delta^2>0. It cannot be repaired simply
by forbidding p-dependent feature amplitudes.

For fixed delta, this Gaussian argument does not refute the
whole stable comparison: its far complementary receiving current
can have size k delta^4. The moving-angle choice (4) is what
suppresses that full-tail resource in Section 4.

## 6. Correct native/gray labeling: the native defect is only delta^2/k

The smaller coordinate b_g in (3) may be the **added gray slot**,
while the positive complement b_n is the original native color v_0.
Take original v_1=0 on both sheets. At the source atoms,

    v_0(0)=sqrt(1-delta^2), v_0(A)=1,
    v_1(0)=v_1(A)=0.

Then the original quadratic gray mass and linear own-height defect
on this block are

    int(1-v_0^2-v_1^2)dmu=delta^2/k,
    int(1-v_0-v_1)dmu
            =[1-sqrt(1-delta^2)]/k ~delta^2/(2k).      (12)

Thus the large Fisher in (6) belongs to the added gray coordinate.
The original near-unit native color has only the exponentially
small Fisher in (7). A theorem paying only original-color Fisher
would evade this particular static obstruction; the added gray
covariance copy would then need its own valid history payment.

Two qualifications are needed to embed (12) faithfully.

First, original native fields are compact. Retain (3) on a large
physical region, and then use an additional much farther smooth
collar to turn v_0 into zero. The gray coordinate then becomes
one there, as required by its defining square root. This outer
change leaves every original atomic feature value and hence the
old variational optimum and Gaussian output test unchanged.
The complete raw test is bounded by C(1+k), the material prices
by Ck, and all feature values by one. Therefore the actual change
in full stable completion and in k times native energy is bounded
by Ck R_outer^(-sigma). Choose a finite outer radius after p so
this is o(delta^2 k^beta). This retains the true large receiving
marks; it does not truncate them. Smooth angular cutoffs, or a
strictly positive gray regularizer, give smooth completed fields.

Second, substantial original-color cohorts and a positive gap can
be supplied without creating physical Fisher. Give this block a
fixed mass m_*=1/4. Add a distant purely transverse two-atom block
with original-color values (1,0) and (0,1), and masses 1/4 and 1/2.
Its own physical coordinates coincide. Its isolated Gaussian
ratios are independent of the physical direction, so its local
physical current and Fisher vanish. Its envelope gap tends to a
fixed positive affinity, as proved in SGP38 Section 4. Broaden
its true collars to make its full tail energy negligible.

Give both bad atoms and the first good atom label 0; give the
second good atom label 1. Both cohorts now have mass exactly 1/2.
Their own original native means tend to one, with total defect
of order delta^2/k. The original native fields can be chosen
smooth, disjoint and compact; the added gray feature supplies
their exact global square partition.

SGP38 Section 5 supplies a rigorous same-prior separation passage.
It uses uniform Gaussian cross-affinity bounds for the variational
values, convergence of the unique atomic source optimum, canonical
C2 receiving convergence at each sender, and the full paired
stable tail bound. It applies to the three completed slots even
though those slots overlap. Choose the actual finite transverse
separation after p and the finite collars, so all errors are
o(delta^2 k^beta) and a fixed fraction of the positive gap is kept.
The final configuration has one prior and one variational optimum;
the block formulas are used only to select honest approximations.

For this relabeled construction set H=p^(-b), where

    a<b<min(1-beta+a beta, r+a).                       (13)

Such a b exists because both upper endpoints exceed a under (4).
Then k/H tends to zero and the original defect in (12) is at most
C/H. Unlike the earlier interpretation using a macroscopic missing
gray block, this is compatible at **every** sigma in (0,2);
there is no sigma<4/3 restriction after the correct relabeling.

The use of outer collars and separation depending on p has not
been justified within the original native geometry or stage
order. The full original source inequalities, chain birth, true
temporal creation and actual optimizer history remain unbuilt.
Therefore (12)--(13) exclude general static criteria based only
on those native bookkeeping bounds; they do not refute the
original history-restricted criterion.

## 7. Consequence for proposed gray defects

On (12), a correction written as

    e(p,k) kappa^sigma G_native,

with either quadratic or linear original gray mass, has size
comparable to e(p,k) p^(-beta) delta^2/k. The positive reserve
has size delta^2 k^beta. To cover this family when the advertised
Cp mass error is negligible, the coefficient must therefore
reach at least the scale

    e(p,k) ~ p^beta k^(1+beta)
            = k (pk)^beta.                           (14)

In particular the previously suggested coefficient
(pk)^beta k^(beta-1) is too small by a factor of order k^(2-beta).
The native/gray relabeling exposes why that earlier tentative
scaling was not valid: its original gray mass had been misidentified
as the whole bad block, instead of delta^2/k.

Under QPW's observer, eta=pk and
kappa^sigma=C/(eta^beta tau), the scale (14) has a clock
of order k G_native/tau. The bound G_native<=C/H alone then
permits an integrated estimate of size O(k log H) on the declared
O(H log H) logarithmic age band. It does not close the desired
small-error calculation. This is a statement about the bound
available from static gray mass; an actual history may carry
additional useful structure not captured by it.

An amended argument could try to exclude the added gray Fisher
from the reserve and pay its true combined evolution by an
endpoint or source-history ledger. Such a payment is not supplied
by this note. In particular the gray copy cannot simply be
discarded because its instantaneous native amplitude is small.

## 8. Positive regularization interface

The preceding construction uses the exact square-root complement.
The proposed native repair uses the strictly positive regularizer

    b_0=v_0/sqrt(1+e),
    b_1=v_1/sqrt(1+e),
    b_g=sqrt(1-v_0^2-v_1^2+e)/sqrt(1+e).

At the two bad atoms the gray coordinate then has values
sqrt(delta^2+e)/sqrt(1+e) and sqrt(e)/sqrt(1+e).
The complement is a fixed normalization of NPC38's positive slot.

PFR38 supplies the exact positive-floor source lemma, source blob
b59465581d0f790985bdf347b24e49c337811972. Its completed proof was
independently reconstructed in the audit linked in Section 1.
For e/delta^2 tending to zero, the actual simultaneous optimum
has rare gray source s_0/delta tending to 1/(1+D_A), and its
Fisher still satisfies pV_gray/delta^2 tending to c_A>0.
The full stable gray-current bound is

    |P_gray|<=C(delta^2+k e) I_sigma(p)
                                      +C delta^2 R^(-sigma),

with the same full material tail and native-energy estimates as
before. The positive floor is kept at every receiving point.
It is not inserted after choosing the original source optimum.

Choose e=p^q with q>r+a. Then k e=o(delta^2), while
log(1/e)=q log(1/p). Thus every comparison in Sections 3--7
survives with strictly positive e. The common normalization
1/sqrt(1+e) multiplies all squared quantities by 1/(1+e) and
does not alter any exponent or source identity. The native gray
mass in (12) concerns the original g, and is unchanged by the
positive observer regularizer.

In the positive-gap embedding, the gray coordinate has the same
constant positive floor at both good-block atoms, so its isolated
physical Fisher remains zero. The original colored gap is merely
rescaled by 1/(1+e). The same actual outer tails and separation
passage therefore apply. This completes the strict-positive-floor
static obstruction; an original native temporal realization is
still not asserted.

## 9. Reproducible numerical diagnostic

The program ../code/challenge_sphere_two_source_probe.py solves
the actual two-source convex source program with analytic gradients,
evaluates negative-power Gaussian convolutions logarithmically,
and computes the canonical receiving fields. It treats native
vectors constant on their physical sheets; broad finite-collar
errors are controlled by the analytic estimates, not numerically
included. These are floating-point diagnostics, not certificates
or original native histories.

For a=0.7, r=0.8, phase separation length 1, physical projection
cosine 0.7, and Gaussian mark variance 4/k:

| p | k | Complete Gaussian current / (p V_Q) |
|---|---:|---:|
| 0.04 | 9.52 | 0.73 |
| 0.01 | 25.12 | 0.49 |
| 0.0025 | 66.29 | 0.19 |
| 0.000625 | 174.94 | 0.098 |

The last two ratios use 240 observation nodes and 40 mark nodes.
Refinement from 120 observation nodes and 20 mark nodes changed
them by approximately one percent. No certified quadrature error
or numerical asymptotic rate is claimed. The best even row in a
box of upper/lower ratio 4 gave four times the displayed ratios
in these sampled cases and also decreased.

Inputs and actual outputs:

- ../data/challenge_near_parallel_config.json
- ../data/challenge_near_parallel.json
- ../data/challenge_near_parallel_refined_config.json
- ../data/challenge_near_parallel_refined.json

The exact proof in Sections 2--7 does not depend on these numbers.

## 10. Next mathematical action

Investigate an actual-history estimate that retains the original
native conditions beyond static own-height fidelity. A concrete
alternative is to separate original-color Fisher from added gray
Fisher and prove a genuinely integrated payment for the latter's
physical current, material derivative and one covariance copy.
Check that such a payment is not circular and does not re-use a
receiving reserve already assigned to the original colors.

The full kinetic Hölder target remains unresolved.

