# What the new source trace changes in the earlier ballistic transfer

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: BTR.
Status: **scoped source comparison and parameter reconciliation; independent audit requested**.

This revisits QBT for a specific new reason: OPRT and ASR now pay
one spatial classifier at every actual product-source event, without
an event-count loss. For a rare large-velocity source this gives a
better normalized SPATIAL birth error. It does not yet replace the
postjump semiconcave own-field error used by QBT. The exact changed
prior and regularity premises are separated below.

## 1. Exact inherited statements recovered and checked

The QBT source is
`../../2026-11-05-native-overlap/notes/krylov_actual_ballistic_own_field_transfer.md`,
Git blob `1101a0e34f1aec3e404473161c344fb617a7ed24`.
Its path was verified against the repository tree, fetched through
the selected connector, and its exact local blob verified. QOC and
OEG were also read completely at the hashes listed below.

QBT proves a pointwise good-event comparison for a NONNEGATIVE
semiconcave own deficit `U_i`:

    U_i(s+u,X_s+uV_s,V_s)
       <=4 E_i[1_(s+u<zeta) U_i(s+u,Z_(s+u))|F_s]
                   +C alpha b u^(2/sigma).           (BTR1)

Its nonnegative left side is fixed by the incoming postbirth record,
so the stable good-event probability loses a fixed multiplicative
factor, not an additive bad-event probability. The square-root
semiconcavity estimate has constant `L=C alpha b` on a fully retained
phase buffer. This is QBT7--11.

For its large-mark source of radius `R` and rate
`kappa_R asymp R^(-sigma)`, QOC's postjump own-field source estimate
and QBT's actual-to-ballistic estimate yield, after normalization,

    C alpha [h^(-sigma)(1+b r^(2-sigma))
                         +b h^(2/sigma)],             (BTR2)

when `R asymp 1/h` is needed for a macroscopic flight. The comparison
gap between the two ordered envelopes is only `alpha log b`.
The ratio requiring smallness is therefore

    [h^(-sigma)+b h^(2/sigma)]/log b.                  (BTR3)

Its minimum has order `b^(sigma^2/(sigma^2+2))/log b`, so that
particular sufficient estimate cannot close the old matching.

Two scope facts are decisive. First, QOC14 already paid an UNCAPPED
sum of postbirth own deficits. The first term in BTR2 was not an
event-count loss: it came from dividing an absolute `O(alpha)`
postjump curvature payment by a rare source mass `kappa_R`.
Second, QBT uses OEG's TWO different actual rows and TWO different
ordered envelopes. OEG expressly asserts neither a common scalar
field on the mixture nor a common Markov continuation for its tags.

## 2. A new normalized spatial birth estimate for rare product sources

Now use the common CPB/FPR law and OPRT/ASR, with its own native
budget `D`. Keep a bounded incoming velocity set `|v|<=R0` and the
fixed decoder radius `R_*>=max(1,2R0)` from ASR. Let `r_R` be a
probability density supported in a velocity annulus of size `R`,
with `||r_R||_infinity<=C R^(-d)`, and let

    J^R_(t,x,v)(dv')
       =kappa_R 1_(|v|<=R0) r_R(v')dv',
    kappa_R=c R^(-sigma),       R>=2R0+1.              (BTR4)

For small structural `c>0` this is a genuine product subkernel of
the full lower row: `|v'-v|` is comparable to `R` on its support.
It need not be increment-even by itself, since it only marks the
unchanged full physical law.

Select a first source on a fixed buffered interval with permitted
prebirth restrictions. The usual bounded incoming-velocity and
per-tag mass assumptions give

    p_R=P(E_R) asymp kappa_R                           (BTR5)

with structural constants. Keep BTR5 explicit when those source
mass hypotheses have not been supplied.

At a source, position has not jumped. ASR's fixed-radius incoming
estimate and compensation therefore prove

    E[1_(E_R) 1_(I!=chi_(R_*)(S_R,X_(S_R)))]
       <=C kappa_R [T rho(T)+R_*^sigma E_phys]
       <=C kappa_R D.                                (BTR6)

Consequently the TRUE spatial birth posterior, and the once-assigned
birth bit `J=chi_(R_*)(S_R,X_(S_R))`, have normalized birth error

    P(I!=J|E_R)<=C D.                                 (BTR7)

This does not deteriorate with `R`. Its proof uses the bounded
INCOMING velocity and continuity of position at the source, not
flatness of a native phase field at the large receiving velocity.
It is a real gain over assigning a postjump own-field error to that
same birth record.

## 3. The postjump ordinary-field refit is a different quantity

Let `B_R` denote the complete true tagged birth record and let
`beta_R(t,x)` be its true posterior, independent of receiving velocity.
For the first-event selection one must also retain the incoming
label error: its history flag can change the posterior at a fixed
incoming phase. Projection and the triangle inequality give

    int B_R |beta_R-b^tr|^2
       <=E[1_(E_R)|I-b^tr_receive|^2]
       <=2E[1_(E_R)|I-b_in|^2]
          +2E[1_(E_R)|b_in-b^tr_receive|^2]
       <=2 kappa_R T rho(T)+2 E_phys.                (BTR8)

The first term is paid by predictable source compensation; the
first-event flag is at most one. The second is the actual selected
source-pair energy, bounded by OPRT's full nonnegative jump budget.
For an unselected ordinary source the exact birth-posterior
Pythagoras decomposition is available directly, but it is not
silently substituted for this history-selected birth.

The physical source energy in BTR8 is NOT multiplied by `kappa_R`
merely because the source is rare. Using BTR6 and projection gives,
for the original ordinary receiving posterior evaluated at this birth,

    E[1_(E_R)|I-b^tr(S_R,Z_(S_R))|^2]
       =Risk(B_R)+int B_R|beta_R-b^tr|^2
       <=C kappa_R D+2D.                             (BTR9)

After division by `p_R`, the proved bound still contains
`C D/kappa_R`. The new spatial birth estimate does not erase that
same-field receiving refit.

Similarly, EBT/RSE's own descendant posterior obeys

    Risk(selected true-T record)<=rho(T)<=D.          (BTR10)

This is an absolute finite-mass bound. It does not supply the stronger
conditional estimate `C p_R D`. For the immutable relabeling `J`,
the mismatch costs only `C p_R D`, but the selected true-terminal
risk in BTR10 is still added. Dividing its own native energy by the
selected mass again leaves `D/p_R` in the proved estimate.

There is a simple reason not to infer the missing factor from
abstract information bounds. If an event of probability `p` selects
the only branch on which a common future channel forgets a fair bit,
the full terminal risk and the selected terminal risk both equal
`p/4`, while the birth bit can be known exactly. A bound by `p` times
the full risk would be false. This is only a probability diagnostic;
it is not a kinetic or sharp-family counterexample. A factor `p_R`
would require additional conditional native structure.

## 4. The field needed for ballistic transfer has not been supplied

The spatial classifier in BTR6 is Borel. Neither ASR nor RSE gives
it a semiconcavity constant, a pointwise phase modulus, or a derivative
along a deterministic ballistic path. Small actual endpoint displacement
cannot by itself replace it by its value at a ballistic endpoint.

The original common classical field in CPB does have its separately
paid actual `|T W_j|` and full velocity curvature, but no uniform
phase semiconcavity constant `C alpha b` is asserted for it. Giving
its actual occupation a native budget does not establish QBT7 for
that field at off-prior ballistic test locations.

Conversely, retaining QBT's semiconcave ordered envelopes retains
their two different rows. OPRT's Markov posterior and ASR's one common
source kernel cannot be applied to their mixture without a separate
common-law/common-field construction. QOC already records this
distinction explicitly.

One cannot combine `D=O(alpha)` from the common CPB law, the constant
gap of a binary spatial birth bit, and `L=C alpha b` from an OEG own
envelope as though all three belonged to the same field and law.
The numerical power choice would only be relevant after that exact
interface was proved.

The velocity-aligned variant QBT12 still has its original limitation.
It compares to `(X_s+uV_s,V_(s+u))` only on the good event. This is a
random final-velocity prior, not the deterministic ballistic kernel.
The source-event trace estimates do not identify its full-age law
with an ordinary or product receiver. The stronger spatial exponent
`u^(2+2/sigma)` therefore remains conditional on the missing velocity
interface.

## 5. What is actually repaired, and the exact remaining terms

The new trace/renewal estimates repair the following specific birth
interface: a genuine large-velocity product source on bounded incoming
states has a common immutable SPATIAL birth label with normalized
error `O(D)`, uniformly in its rare source rate. Actual repetitions
of a fixed compact source also have the full `O(D)` native source
conductance from ASR, with every physical face retained.

They do not yet repair either of the following terms in QBT:

1. The large-receiver SAME-FIELD refit or conditional descendant
   purity. The proved physical square in BTR8 and terminal risk in
   BTR10 cost `D/kappa_R` after normalization. This is the old
   `h^(-sigma)` source-rate term when `R asymp1/h`.
2. The ballistic regularity/comparison on that same prior. QBT's
   `alpha b h^(2/sigma)` term belongs to its semiconcave envelopes;
   ASR's Borel bit has no such deterministic-flight comparison.

If one stays on QBT's original envelope package, both BTR3 and its
power-versus-logarithm obstruction are unchanged. Even replacing
the noise exponent by the hypothetical spatial exponent leaves
the positive power stated in QBT20. This is a limitation of those
sufficient bounds, not a lower bound on every possible fidelity
error or an impossibility result for signed transport cancellation.

The new executable interface is narrower and concrete: prove a
ballistic or directed-current comparison for the immutable spatial
birth bit from BTR7 on its OWN common law, or prove a source-rate
sensitive conditional bound for the same-field quantities BTR8--10.
Neither an event-count improvement nor a relabeling alone supplies
that interface.

## Frozen sources

- QBT, `../../2026-11-05-native-overlap/notes/krylov_actual_ballistic_own_field_transfer.md`,
  `1101a0e34f1aec3e404473161c344fb617a7ed24`.
- QOC, `../../2026-11-05-native-overlap/notes/krylov_actual_own_field_source_cohort_budget.md`,
  `617affca3c5a2a761eb3aa143c6b5f3201bb4f9b`.
- OEG, `../../2026-11-04-window/regularization_upper_core_ordered_envelopes.md`,
  `071c35ad2341df54ff0f8a12f5eabbf892149953`.
- OPRT v2, `ordinary_posterior_cadlag_receiving_trace.md`,
  `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`.
- ASR, `actual_product_source_renewal_and_native_conductance.md`,
  `1eeeb144c7952306654a2a108172302157545fc4`.
- RSE, `complete_resolvent_scale_markov_and_posterior_energy.md`,
  `efc2329ebdb49d3d6bd016154da3709ecf9ffa05`.
- CPB v2, `classical_prelimit_common_folded_transport_bridge.md`,
  `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
