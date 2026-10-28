# Independent audit of conditional parent renewal and its entropy limitation

Date: 28 October 2026. Reviewer:
`/root/entropy_approximation/square_dini_audit`, an actual separate worker.

CANDIDATE_VERSION: `label_rigidity_conditional_parent_renewal.md`
(PCR1--PCR4), source blob `b43f1972ec930a6068895cff77d6e17ad90df42f`.
This final version includes the deterministic-time scope, weighted-risk
normalization, and explicit suppressed-KES preterminal argument discussed
during this audit.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent reconstruction of NVC's
conditional input, simultaneous versions, mass limit, matrix and variance
inequalities, posterior Radon--Nikodym ratios, exact binary constants, and
the actual suppressed-KES entropy counterexample. The reviewer identified
and supplied the explicit preservation argument for the KPD sampling under
the Y-only likelihood; that added paragraph is author-assisted repair and
rechecking, not a fresh blind audit of a pre-existing paragraph. No formal
verifier or external peer review is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: the fixed deterministic-pair conditional
renewal statements in the one-dimensional bounded-jump NVC class, and the
scoped failure of generic entropy monotonicity for arbitrary initial tags.
No simultaneous pathwise assertion at every physical or stopping time, no
temporal dissipation inequality for the LSP label, and no target resolution
are established.

VERDICT: NO_GAP_FOUND in the final stated scope.

ISSUES: the initial version did not explain why KPD's preterminal positivity
persists after the large-jump suppression. Absolute continuity alone would
not imply it. The final source now proves that this particular likelihood
depends only on the focal Y path, preserves the independent initial-velocity
sampling, and permits the same density argument with bounded-jump support.
The weighted-risk and time-null-set qualifications are also now explicit.

MOST_FRAGILE_STEP_RECONSTRUCTED: a countable rational construction gives
one simultaneous conditional version in y and quadratic coefficients at
each fixed (s,t); the limit |b|->infinity then gives the same lower mass
constant, permitting both history comparison and an Fs-measurable posterior
mean in the quadratic inequality.

SOURCE_AND_HYPOTHESIS_CHECKS: read in full NVC source
`b64896b6faf6a2e5044ddf9d4c87f6c232829aae`, KES source
`e614956199e10b0b369a82ebf634dc58bb693217`, and KPD source
`bac3f28fb2bf60e03106447e04b040a702f38573`. NVC3.3 and NVC4.5 are directly
reconstructed below; NVC's separate posterior-logarithm estimate is not used.
The explicit KES lift and KPD density calculation are checked, conditional
on the actual nonkinetic laws supplied by KES's inherited manuscript input.
This audit does not independently re-audit that long antecedent's Riesz
construction or prove its existence anew.

## 1. NVC's needed conditional bounds retain the actual history

For the interval [s,t] of length delta=epsilon^sigma, the stable upper
characteristic estimate gives conditional `E Z^p<=C epsilon^p` for the
maximal velocity increment Z, where 1<p<sigma. Bounded jumps also give
`E Z^q<=C delta` for fixed q>=2 and delta<=1, by the compensated-jump
maximal estimate. In particular q=2m and q=p+2m are allowed without any
moment of V_s.

The two weight-ratio inequalities applied to the position error
`|X_t-X_s-delta V_s|<=delta Z` give

    E[(1+Z)^(2m)(1+Z/epsilon)^p |F_s]<=C.

Indeed its only possibly adverse high-moment term is
`epsilon^(-p)E Z^(p+2m)<=C epsilon^(sigma-p)`, bounded because p<sigma.
This proves `m_0(y)<=C a_s(y)` with the full actual remainder retained.

For the lower quadratic bound, the fixed even selected channel at increments
2epsilon<|w|<3epsilon has rate q with q delta a positive structural constant.
Suppressing only its residual jumps larger than zeta epsilon has likelihood
at most exp(C zeta^(-sigma)), with conditional mean one given F_s. The
selected channel keeps its deterministic compensator; OJS conditioning on
its whole skeleton leaves the small residual martingale valid. Its conditional
maximal deviation exceeds epsilon/4 with probability at most C zeta^(2-sigma).
Choose zeta once so that this is at most one half.

For each fixed b, choose one selected jump in the first half interval with
sign matching V_s-b and no other selected jump. This event has conditional
probability `(q delta/4)exp(-q delta)>0`; choosing its sign from F_s does not
alter the even channel. On its intersection with the conditional good-noise
event,

    |V_t-b|>=|V_s-b|+7epsilon/4,
    sup |V_u-V_s|<=13epsilon/4,
    |X_t-X_s-delta V_s|<=13r/4.

The two-sided weight-ratio bounds therefore preserve a fixed multiple of
a_s(y). Transferring through the bounded likelihood yields NVC4.5 with
one constant c for all b,y. The proving event may depend on b, which does
not invalidate the resulting uniform numerical inequality.

## 2. Conditional versions, the mass limit and the full matrix statement

Fix the deterministic times s,t and the deterministic scale r. For j=0,1,2,
the functions W(v)v^j are bounded when m>=1. Also phi_r and its derivative
are bounded. Consequently conditional moment versions on rational y obey
a deterministic Lipschitz bound in y. Extending from rational y gives
continuous versions m_j(y). Take the countable intersection on which the
upper comparison and the lower quadratic inequality hold for all rational
y and rational b. Their continuous dependence in y and polynomial dependence
in b then extends both inequalities to every real pair on this one event.

The conditional inequality is

    m_2-2b m_1+b^2m_0
       >=c a_s[(V_s-b)^2+epsilon^2].

All its coefficients are finite. Dividing by b^2 along an integer sequence
and letting |b| grow proves `m_0>=c a_s`. In particular m_0 is strictly
positive simultaneously for all y, since a_s>0 pathwise.

For a test vector (alpha,beta) with beta!=0, use the center -alpha/beta
and multiply by beta^2. For beta=0 use the mass inequality. This proves
the full matrix inequality with the SAME c. Since it holds for every real
vector on the same event, an Fs-measurable finite vector can be substituted.
In particular the posterior mean m_1/m_0 is Fs-measurable and finite, and
its substitution is valid even if it has no unconditional moment. Dividing
the resulting inequality by `m_0<=C a_s` gives PCR1.3 exactly.

The posterior variance is finite: its numerator uses bounded Wv^2, and its
normalizing conditional mass is positive. The construction proves simultaneous
versions in y and coefficients at each fixed deterministic (s,t). It does
not by itself supply one common exceptional event over uncountably many
physical times or arbitrary stopping-time pairs, and the final source does
not make that stronger claim.

## 3. History posteriors and binary-risk constants are exact

The two reweighted laws on the past sigma-algebra have densities
`m_0/E m_0` and `a_s/E a_s` relative to the original past law. Their ratio is

    (m_0/a_s) (E a_s/E m_0).

Both the pointwise and averaged mass ratios lie in [c,C], so the posterior
Radon--Nikodym ratio lies in [c/C,C/c]. No regular conditional path-space
existence assumption is needed for this reweighting identity; it defines
probability measures directly on the past sigma-algebra.

For any Fs-measurable binary tag, conditional expectation pulls its indicator
out and gives `c q_i<=p_i<=C q_i` separately. The function
H(a,b)=ab/(a+b) has nonnegative coordinate derivatives and is homogeneous
of degree one. Therefore

    c H(q_0,q_1)<=H(p_0,p_1)<=C H(q_0,q_1).

These constants are the sharp direct ones from the stated two coordinate
bounds: taking both coordinates at their common lower or upper bound
gives equality. The same reasoning applies to min(a,b). For homogeneous
binary Shannon entropy its coordinate derivatives are
`log((a+b)/a)` and `log((a+b)/b)`, nonnegative, with the boundary cases
defined continuously. Thus its comparison is also valid.

Integrating H compares the UNNORMALIZED W-weighted risks. Normalizing each
weighted law by its own total mass introduces a further mass ratio in
[c,C], giving c/C and C/c instead. The final source makes this distinction
explicit. It is not an assertion comparing these quantities directly to
an unweighted physical Bayes risk with identical sharp constants.

The smooth deterministic test substitution in PCR2.2 is just the same
quadratic inequality with alpha=partial_t u(t,y) and beta=partial_y u(t,y).
It retains the parent velocity V_s and a fresh epsilon^2 gradient term.
It does not differentiate a Borel label or already supply a time-integrated
chain rule for that label.

## 4. Large-jump suppression preserves the entropy endpoints

Take the actual KES pair in the required range 1<sigma<2 and strict ellipticity
contrast, and mix it with a fair initial tag. Because both initial phase laws
are the same smooth product, the tag is independent of (X_0,V_0).

The no-jump likelihood suppressing increments |w|>R is a bounded mean-one
stochastic exponential. Its conditional mean given the FULL initial sigma
algebra is one. Thus it preserves that joint initial law, including fairness
and independence of the tag. Under the new law the kernel is exactly
`K_t(w)1_(|w|<=R)`, with no drift correction because the removed finite-annulus
first moment is zero by evenness. It satisfies NVC's bounded-jump hypotheses
on the entire interval.

Absolute continuity preserves the almost-sure disjoint terminal carriers
of the two KES branches. Hence the initial and terminal posterior entropies
are respectively log 2 and zero. This alone disproves the claimed generic
nondecreasing entropy sign for arbitrary conserved initial tags. It needs
neither a density of the changed endpoint law nor any assertion of overlap
before that endpoint.

## 5. The stronger preterminal assertion survives for an explicit reason

Mere absolute continuity of the path-law change would NOT preserve positive
preterminal spatial densities on every point or prevent the two reweighted
densities from becoming mutually singular. The explicit KES factorization
supplies more.

In the lift, all velocity jumps satisfy
`Delta V_u=Delta Y_(tau(u))/(T-u)`, independently of the separately sampled
initial velocity v and the initial integer translation N. At the actual
predictable base,

    k(t,X_t,V_(t-),w)
       =khat_b(Y_(tau(t)-)+NP,(T-t)w)
       =khat_b(Y_(tau(t)-),(T-t)w).

Thus BOTH the no-large-jump event and the integral in its likelihood depend
only on the unshifted focal path Y. Multiplying the joint KPD sampling law
by this Y-only density leaves the independent g(v) sampling and the
conditional integer probabilities `P h(r+NP-Tv)` unchanged. Conditional
mean one also preserves the uniform initial representative r.

The KPD formula for the preterminal spatial density therefore remains valid,
with expectation taken under the reweighted Y law. Its finite-sum bound,
smoothness in x and preterminal time continuity remain unchanged. The
unshifted zero-initial-velocity kinetic lift under that law has the truncated
stable characteristics of NVC.

For completeness, the bounded-jump full-support input used here is valid:
replace either large steering mark by finitely many nonzero marks smaller
than R, clustered in arbitrarily short disjoint windows near its reference
time. Their total velocity increment is the reference mark and their
position error tends to zero with window width. A finite even channel
covering these mark balls, residual-large-jump suppression, and OJS
conditional small-noise control give this packet event positive probability
for each positive initial event. No endpoint density is inferred from that
support fact.

KPD4 then uses the already-established density formula and this tagged
support to make both preterminal densities strictly positive. Hence their
spatial laws overlap at EVERY 0<t<T even after suppression. The example
indeed lacks the almost-every-time spatial visibility required by LSP;
the terminal entropy drop cannot be substituted for that stronger property.

## 6. Exact all-time scope and the remaining obligation

LSP's visibility is dt-times-law almost everywhere and therefore holds at
almost every deterministic child time. Weighted observation risks tend to
zero there as noise tends to zero, and PCR2 transfers that small risk to
the stated ballistic-parent observation. PCR1 simultaneously retains fresh
conditional velocity variance. These are exact one-window consequences.

They do not yield a sign for entropy change over time. The KES example rules
out obtaining such a sign for arbitrary initial tags from NVC alone, while
its preterminal overlap keeps it outside the exact all-time label premise.
A closing estimate must actually combine the retained parent material
derivative across physical times with that premise. PCR records this
unproved step rather than assuming it.
