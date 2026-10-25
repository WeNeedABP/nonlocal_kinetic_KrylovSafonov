# Separate review of the annular emission budget

CANDIDATE_VERSION:
`annular_emission_budget_20261025.md`, frozen whole-file Git blob
`94dc58c677f4bcdb9c5a8521723debe0fb82a8c2`. The reviewer verified this
blob from the local bytes before writing this report and again at the end.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Manual mathematical reconstruction by the separate worker
`/root/compactness_rigidity`, at the request of
`/root/fresh_projected_mechanism`. The reviewer already shared the parent
research context and had worked on different contact-envelope and fan
arguments; this was not a fresh-context or formally independent review.
The author supplied the scope and frozen source. The reviewer read the
whole source and reconstructed the complete AEB1–4 proof rather than
relying on its author-checked label. No formal proof assistant or numerical
certificate was used.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked AEB0 assumptions and the complete AEB1–4 statement: the conditional
post-jump persistence estimate, compensation with a future-dependent good
window, the all-shell count, its monotone-core corollary, and the killed-law
collar localization. The actual-process existence assumption is retained.
AEB5 was read but is not included in this scoped verdict. AEB6's prospective
projected-occupation bridge is expressly unproved and is not certified.
No conclusion about the target Holder estimate is included.

VERDICT: **NO_GAP_FOUND in AEB1–4 at the frozen version.**

ISSUES:
No material gap or required repair was found. Two conventions used in the
reconstruction deserve explicit retention when this lemma is applied:

* The zero-drift hypothesis is the stated symmetric-truncation convention.
  It is what removes the finite compensating annular drift when the jump
  decomposition is moved to the threshold eta r/4.
* The stopped argument uses the actual position and velocity through their
  first exit, or equivalently a stopped version retaining the exit jump.
  A cemetery value is not inserted into the velocity martingale estimate.
  The source's instruction to stop the martingale estimates at first exit
  has exactly this interpretation.

Neither item adds a restriction to the written semimartingale/collar proof.

## Most fragile step reconstructed: future windows at jump anchors

Let a=eta r/4 and h=epsilon r^sigma. At a stopping time s, write the future
velocity increment, up to the next jump of size at least a, as its
compensated smaller-jump martingale increment. This decomposition is valid
for every sigma in (0,2): the compensating integral on a finite symmetric
annulus is zero; large jumps need no first moment. The conditional expected
large-jump count is bounded by

    C Lambda h a^(-sigma),

and the conditional smaller-jump quadratic variation is at most

    C Lambda h a^(2-sigma).

Conditional Doob and the union bound therefore bound the failure of the
post-jump event by

    C(d,sigma)Lambda epsilon eta^(-sigma).

Choosing epsilon sufficiently small gives the claimed conditional success
probability at least 3/4. The argument is valid after an anchor jump because
s itself is excluded from the future no-large-jump event. It conditions on
the full post-jump sigma-field and uses only the compensator bounds after s;
no independence or coefficient continuity is inserted.

For one fixed annulus, its jump count before T is finite almost surely and
has finite expectation. Enumerate those jumps as stopping times s_k. On
s_k<=T-h_0, every proposed h_j window is contained in [0,T]. The core
indicator is measurable before the anchor and hence also after it. The
terminal good event implies every prefix good event, so conditional Tonelli
gives

    E[integral_(s_k)^(s_k+h_j) 1_G dt | F_(s_k)]
                         >=(3/4)h_j.

Multiplying by the anchor indicator and summing is justified by nonnegativity.
Only after this conditional estimate does one apply the compensation formula
to the predictable anchor count. The lower annular rate is exactly

    lambda |S^(d-1)| (1-2^(-sigma))/sigma * r_j^(-sigma).

Multiplication by h_j=epsilon r_j^sigma cancels the scale and gives the
constant c0 lambda epsilon in AEB2.3. Thus the future-dependent indicator has
not been treated as a predictable mark or replaced by an independent law.

## All-shell count reconstructed

At an observation time t, a stable-center contribution from scale r_j has
one anchor jump w with r_j<|w|<2r_j. The three errors relative to w are the
pre-jump core error, the post-jump velocity change, and the center change;
each has norm at most eta r_j. Therefore

    (1-3eta)r_j<|V_t-u(t,X_t)|<(2+3eta)r_j.

The annuli for neighboring scales are disjoint because
2+3eta<4(1-3eta) for eta<=1/32. Hence only one scale contributes at a fixed
observation time. Within that scale, a later anchor before t would itself
be a jump larger than r_j and therefore violate the earlier anchor's
no-jump-above-eta r_j/4 condition. Hence only one anchor contributes.

The pointwise total stable-center count is at most one. Integrating it
in t and then taking expectations gives

    sum_j(E_j-D_j)<=T.

Together with the preceding lower bound on E_j this proves AEB3.1. The
core occupations m_j decrease with j; dividing their sum by N proves
AEB3.3. All quantities are nonnegative and finite at each of the finitely
many shells, so these Tonelli exchanges are justified.

## Killed-law collars reconstructed

At an admissible anchor, |V_(s-)|<=R-4r_0 and the jump has size below
2r_j. On the proposed good segment, the further velocity displacement is
at most eta r_j. Thus

    |V_q|<=R-4r_0+2r_j+eta r_j<R

throughout that segment. Before a putative exit, the spatial displacement
is at most R h_0<delta_x/2, whereas the anchor was at distance at least
delta_x from the spatial complement.

Run the large-jump count and the smaller-jump martingale estimate up to
first exit or the end of the window. If neither failure event occurs,
neither velocity nor position can reach the exit boundary, including an
exit caused by a jump. Therefore the event already guarantees survival
through the full window. Its conditional probability has the same 3/4
lower bound, without coefficients outside the domain. Repeating the count
with the interior predictable anchor indicator gives the same estimate.
At observation times only surviving windows contribute, so the right side
can indeed be sharpened to E[T wedge tau]. No exit-error term is dropped.

## Source and hypothesis checks

The center u(t,X_t) is predictable: X is continuous and adapted, the
map (t,omega)->(t,X_t(omega)) is predictable, and u is deterministic Borel.
No regularity of u is needed for this measurability assertion. The
pre-jump and actual velocity core indicators agree for Lebesgue-almost
every time on each cadlag path, which justifies the use of V_t in m_j
and V_(s-) in the anchor count.

The constants depend on the stated structural parameters and eta, not
on the number of shells, derivatives of the center, or derivatives of the
kernel. The lower bound on the compensator must genuinely hold at every
counted shell; an approximation that removes those small shells cannot
invoke the same uniform constant. This limitation is correctly preserved
in the source. The lemma supplies an exact tracking-defect budget, not a
bound on that defect for a conditional mean or an arbitrary measurable
center. The missing projected-occupation implication remains missing.
