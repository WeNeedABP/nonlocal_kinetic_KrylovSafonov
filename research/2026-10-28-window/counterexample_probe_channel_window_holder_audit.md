# Fresh composition audit of the radial-channel window theorem

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND in the stated proper-class theorem**.

Frozen sources read completely:

- `entropy_approximation_channel_window_holder.md` (CWH1--7),
  `18fe82f66df4f23ec3d89ec16fe0f724f7fa3a04`.
- `uniform_conditional_entropy_closure.md` (UCE1--7),
  `c62c68e07c0ff1aea103ba2bf5902daa6be474ae`.
- `radial_channel_entropy_extension.md` (RCH),
  `2a76edc3f9e01af8677fdbdc7f11df06e2387a6f`.

The analytic RCH input also has the independent audit
`radial_channel_entropy_extension_audit.md`,
`58c9fa169ca3842e5411bbe12e82153be666093c`.
This audit freshly reconstructs the new window/actual-law/conditioning
composition. It uses the already audited original-classical OCM,
sharp-profile STF, information-retaining LSP, and RCE communication
arguments with their original precise hypotheses; it does not claim to
reprove those entire inherited arguments here.

## 1. Exact class, normalization and failure quantifiers

CWH supplies a deterministic channel geometry for each log window,
shared by all base rows of that coefficient. The labels are jointly
measurable supplied data. This is stronger than an unselected pointwise
infimum over arbitrary representations; no measurable selection of such
representations has slipped into the proof. The reference is defined
on all radii, is bounded by M, and may depend on the base through its
labels. Its geometry may vary arbitrarily between different windows
and coefficients. The actual multiplier remains in [lambda,Lambda].

Restriction of a longer window preserves its supplied reference and
cost. The pushed channel

    kappa'_s(F)=r_0^sigma kappa_s(r_0 F)

has the same annular constant C_s; its integral is again the radial
stable measure. The critical remainder integral is log-translation
invariant. Thus every kinetic normalization used by STF preserves
the stated class with the same constants. An all-row extension by
lambda has the constant-label representation, after the harmless
structural enlargement M to max(M,Lambda).

The contradiction assumes there is no window length with any positive
uniform classical Holder estimate. For each fixed alpha in the stated
small interval, failure of the fixed-alpha weighted same-time estimate
is therefore available at every length; otherwise STF's time recovery
would already give a positive Holder estimate. One can choose lengths
tending to infinity and seminorms tending to infinity while holding
alpha fixed. The outer alpha limit is postponed until after the actual
law and its conditional entropy have been constructed. The eventual
conclusion is exactly the authoritative classical estimate, including
its full receiving strip and essential source norm, for this class.

## 2. Fixed auxiliary smoothing is the correct prelimit estimate

For epsilon>0 put

    W_epsilon(w)=int_epsilon^1 min(1,|w|^2 h^(-2/sigma)) dh.

Direct splitting at h=|w|^sigma gives
W_epsilon<=C min(1,|w|^sigma); the trivial integrand estimate gives
W_epsilon<=|w|^2 epsilon^(-2/sigma). The window contribution to the
entropy remainder is therefore bounded by C B. The two outside
contributions are, respectively,

    C epsilon^(-2/sigma) exp(-(2-sigma)L/2),
    C exp(-sigma L/2).

Changing the actual multiplier to lambda below delta adds at most
C epsilon^(-2/sigma) delta^(2-sigma), with the factor from splitting
the squared remainder absorbed into C. All three estimates are
deterministic row estimates, so conditioning on a past event does not
introduce its probability into these constants.

RCH's reference-error estimate uses the same triangular smoother and
the same actual prior as the remainder estimate. Its integrated cost
is C M^2 C_0, uniformly in the geometry. Truncating the nonnegative
auxiliary smoothing integral to [epsilon,1] consequently yields CWH2.3
without assuming a global square remainder for a finite prelimit law.

For every fixed epsilon, L tends to infinity and delta tends to zero
independently. Neither a relation between their rates nor a lower bound
on delta relative to the window edge is needed. At a fixed normalized
restart the shifted window still exhausts both radial ends, and the
cutoff becomes delta/r_0. Its error vanishes at that fixed r_0. The
limiting entropy constant is uniform in r_0 because the channel cost,
stable bounds, normalized horizon and compact initial support are
uniform. The finite-index error need not be uniform in r_0.

## 3. Actual original-classical laws and the inner limit

OCM's receiver truncation, individual classical-Hessian choice of
microscopic cutoff, finite proposals, bad-base repair, and overshoot
estimates use the stable bounds and the original classical equation.
They do not use its earlier scalar row-budget constraint. Keeping only
the actual bounded kernel controls is therefore legitimate here.
No unavailable reference-geometry compactness or unrestricted Bellman
realization is invoked.

Fix a deterministic restart, center, scale and bounded continuous past
cylinder weight, with a compact current-phase cutoff. Its normalized
positive-mass weighted laws still have the same future characteristics
and uniformly bounded normalized initial moments. For each fixed
epsilon the preceding estimate has one limiting constant H independent
of that mass. Weak tagged path/control convergence passes these weights
and occupation measures. Fixed-time evaluations are almost surely
continuous because the stable characteristics exclude deterministic
jump times. Retained control-prefix restrictions are continuous because
their time marginal is dt.

Phase convolution by fixed S_epsilon preserves weak occupation
convergence. Convex lower semicontinuity first gives the limiting
smoothed entropy bound at this epsilon. Only then does the probability
approximate identity tend to the identity; a second lower
semicontinuity passage proves actual occupation absolute continuity
and entropy. This order avoids any claim of uniform unsmoothed entropy
for a finite-index cutoff law.

For completeness, UCE uses Phi(a)=a log_+a. This is convex,
superlinear, Phi(0)=Phi*(0)=0; its compactly supported convex dual
formula gives weak lower semicontinuity even on the noncompact phase
space and assigns infinite value to singular measures. CWH's stronger
(1+a)log(1+a) bound supplies this UCE hypothesis.

## 4. Rare histories and exact filtration scope

Continuous past cylinders are L1 dense in the completed raw canonical
phase/tag history, including retained control prefixes if used.
Multiply their approximations by a fixed cutoff equal to one on the
desired compact initial box and supported in a slightly larger box.
For a fixed positive-probability event E, normalized weighted occupation
then converges in total variation to occupation conditional on E.
Its convergence estimate can contain 1/P(E); its limiting entropy
constant does not. This distinction is essential and is respected.

No subsequence common to uncountably many restart parameters is needed:
the law is already fixed, and the argument applies separately to any
fixed parameter choice using the same convergent original sequence.
No statement is made for unretained hidden information. Projection of
the compensator to the natural tagged-phase filtration preserves the
stable bounds and evenness and preserves the sharp-profile martingale.

The optional usual-right-continuous extension is separately paid by
deterministic delays s_m decreasing to s, enlarged continuous starting
cutoffs, path right continuity, time translation of occupation, and
lower semicontinuity. The final source restricts this optional argument
to intervals strictly inside the available horizon; endpoint extension
would need the shorter-horizon hypotheses. RCE uses raw deterministic
entrance events, so this optional endpoint issue is not load bearing.

## 5. Independent marking and no-J conditional likelihood

Marking coins are independent of the entire original path and controls.
Integrating a marked-past event over these coins gives a bounded original
past weight. Hence the conditional entropy bound extends to marked
history without assuming independence of future residual dynamics.

For the selected deterministic finite even channel J of rate q,

    L_t=exp(qt) 1_{N_J(t)=0}

is a bounded mean-one martingale on a finite horizon. For Q=L_T P,
E in F_s of positive Q mass, and nonnegative Y measurable at s+h,

    Q(E)=exp(qs) P(E intersect {N_J(s)=0}),
    E_Q[Y|E]
       <=exp(qh) E_P[Y|E intersect {N_J(s)=0}].

Both identities follow by conditioning the terminal likelihood at the
indicated time. The event normalization is exact. In particular the
density factor is exp(qh), not a reciprocal event probability or an
extra exp(qT) factor depending on the entrance's rarity.

For normalized time mass tau and rho_Q<=D rho_P, D=exp(qh),

    int (1+rho_Q)log(1+rho_Q)
       <=D H+D tau log D.

The pointwise bound follows by differentiating
D Phi(u)+D u log D-Phi(Du), whose derivative is nonnegative and whose
value at zero is zero. The final source correctly distinguishes
physical h=tau r_0^sigma from normalized tau. UCE's Phi=a log_+a
gives the slightly sharper K H+tau log K, also correct. On the small
scales used by communication D<=exp(q tau). The actual residual law
has stable lower bound lambda/2 and zero symmetric drift.

## 6. Outer limit, communication and scope

At each fixed alpha the inner law now has actual uniform conditional
entropy; no-J suppression preserves it uniformly in alpha. The outer
LSP path/control limit satisfies UCE again, now directly from the
unsmoothed bound. It therefore retains conditional entropy after the
rare deterministic compact entrance events needed by RCE. Stable
confinement and tagged full support remain properties of this actual
limiting residual law. RCE's density-cylinder contradiction applies to
the nontrivial spatially visible immutable tag. This completes the
proper-class classical Holder implication.

The unrestricted ellipticity class is not covered. The supplied
geometry must have one uniform total channel cost and one uniform
label bound on arbitrarily long tested windows. RCH's independent
radial-block estimate forces

    (epsilon sqrt(N)-sqrt(B))_+^2 <= C M^2 C_0,

which fails for enough full-amplitude independent blocks at fixed
M,C_0,B. Varying geometry between windows or laws does not remove that
quantitative restriction. The law-level entropy closure eliminates a
reference-geometry compactness obligation; it does not supply entropy
for every bounded measurable radial coefficient.
