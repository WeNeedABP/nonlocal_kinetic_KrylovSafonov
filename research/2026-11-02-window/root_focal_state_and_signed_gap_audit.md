# Independent reconstruction of the focal state clock and signed source cancellation

Date: 2026-11-02. Auditor: /root.
Status: NO_GAP_FOUND in the exact auxiliary scopes below. Neither
result proves the unrestricted Holder target.

Audited complete texts:

- FCS, `direct_focal_clock_state_closure.md`,
  `9dc315e88a3cfe07050297bd4f02e9b47810d531`.
- ESG/SCC, `current_even_source_signed_gap_cancellation.md`,
  `8582008c0631f91c9e40d94820d967a832307b56`.

The independent rank audits were also read in full:
`rank_audit_focal_clock_state_closure.md` and
`rank_audit_even_source_signed_gap_cancellation.md`. The checks below
were reconstructed from the formulas, not inferred from their verdicts.

## 1. Focal inverse clock

On an actual stopped upper cohort, the continuous level path satisfies
dy=(V+G)dt+dN with V+G>=b>0 and N increasing. Its inverse is continuous,
strictly increasing and 1/b-Lipschitz. A uniform level, revealed
independently at time zero, reaches an interior cohort point at a
genuine physical stopping rule. The exclusions at birth and exit are
measurable when the hit occurs; the two endpoint levels have zero
uniform-level probability.

Fubini for the inverse Lipschitz function gives a two-sided derivative
alpha at the sampled level. Left hitting-time quotients use only the
past. Right quotients use the actual future phase segment and the
deterministic chart. At an interior hit the actual path remains in its
open stopped band for a sufficiently short future interval, so this
future derivative does not depend on the old source index or remaining
age cap. The right version can be defined and clamped measurably on
the rest of path space.

EOS stopped-future independence therefore applies to two versions of
the same bounded variable. Conditional variance gives

 E[alpha^2 | t,X,V]=E[alpha | t,X,V]^2.

Thus alpha is a Borel state coefficient on this sampled occupation.
A countable independent mixture of source indices and integer level
windows gives one version dominating every such occupation. This
step is stronger than an ordinary-time conditional mean and uses
the actual marked stopping filtration supplied by EOS.

Substitution into the actual clock identity gives the crossing share
1-(V+G)alpha, between zero and one. Optional time change gives focal
drift W alpha and jump row alpha k. The source and exit signs in
the closed weak equation agree with integration of the actual stopped
paths. The whole graph constrains p=alpha rho, not all of rho.

No lower bound for alpha follows. Strict increase rules out alpha=0
almost everywhere on an entire traversed level interval, but permits
a zero set of positive level measure. Ambient derivatives of Q cannot
be substituted on singular occupation. Propagation of absolute
continuity from the bounded full-phase birth remains an additional
obligation.

## 2. Even source marks at a fixed receiving gap

Fix the positive-q density localization and predictable birth
selection in SCC1. The bounded odd pair test k_chi(W)=chi(W)/W
is continuous after its fixed zero-gap cutoff. USP's actual source
trace is

       |w|^2 k_chi(w)/q=w/q,

because chi equals one on the true even source annulus. Multiplication
by a fixed continuous receiving test is paid by pathwise rank
continuity and the localized Palm moment bound for the weighted
clock divided by age. The actual source continuation is retained.

The predictable selection leaves the even mark compensator unchanged.
Therefore the signed cumulative F_phi(a) is o(a), while its positive
variation bound V_phi(a) is at most C a. This is cancellation of the
leading signed coefficient, not a claim that the unweighted crossing
count is small.

Exchange of the two actual paths changes W and the tag difference
in sign. The two oriented contributions cancel exactly the factor
one half in symmetric pressure. This gives the signed tag secant
identity with no extra factor two. The fixed inverse-gap bound pays
absolute Fubini.

For exponential ages, Stieltjes integration retains both the age-zero
and terminal faces; the first is zero and the second decays
exponentially. The remaining integral is a rescaled average of
F_phi(a)/a and tends to zero. For logarithmic ages it is a logarithmic
Cesaro average of the same vanishing quantity; the older-age and
terminal contributions are O(1/log(1/h)). Applying these formulas
to V_phi gives a uniform variation bound.

The conclusion is weak convergence against each fixed continuous
receiving test, for each fixed source localization and gap cutoff.
It neither removes the cutoff nor permits an h-dependent rough
test such as the derivative of log(1+a_h). Critical q=0 births and
uniform exhaustion of the positive-q localizations remain separate.

## 3. Research consequence

FCS closes the state dependence of the focal speed on the extreme
replacement law. SCC pays an actual signed chronological cancellation
on every fixed regular source cohort and nonzero receiving gap.
These are valid additional interfaces for the next investigation;
neither supplies the missing base entropy-current bound.
