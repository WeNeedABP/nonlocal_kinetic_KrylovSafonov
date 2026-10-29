# Independent audit of the small-increment-only Hilbert window extension

Date: 2026-10-28. Reviewer: /root/counterprobe.

CANDIDATE_VERSION: row_hilbert_small_increment_window_delta.md,
Git blob 21619e33406c5801c6a25e3ae020f9a68f6243cd.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent written reconstruction
of the complete HSI note, after independently auditing frozen HSH
7f8df955679eb86e06161880e0e2be58d8e72ea1. Read STF's full weighted
selection and compactness proof; additionally fetched NLB2--NLB3 at
main f0facf83758920f6cf2fb3cba366c25200ba59b2 to verify the original
bounded boundary-weight definition. No computation or external theorem
is needed for this delta.

VERDICT: NO_GAP_FOUND. Conditional on the audited HSH chain and its
specified inherited inputs, only windows contained in |w|<1 are needed.
No large-increment approximation assumption is required.

## Exact quantifier and radius calculation

The negation for HSI's enlarged class permits arbitrarily large weighted
same-time alpha seminorms separately for each prescribed L_j. Alpha is
fixed throughout this inner sequence. One may therefore choose the
seminorm threshold AFTER L_j and before selecting the near-maximizing
pair.

Let S_j be the actual normalized input seminorm and choose the pair with
relative accuracy 1-epsilon_j tending to one, with 1-epsilon_j>=1/2.
The first condition preserves STF's exact limiting sharp constant one;
using merely a fixed half-maximizer would not suffice for that purpose.
The second condition alone gives

    A_j >= (S_j/2)(r_j/b_j)^alpha.

Since the normalized classical input is bounded by one on the equation
region, A_j<=2. Hence

    r_j <= b_j (4/S_j)^(1/alpha)
         <= C0 (4/S_j)^(1/alpha).

The NLB weight used by STF is min(1,distance to the fixed lower-time/
spatial/velocity boundary), so in that normalization C0=1 works.
Allowing the stated structural C0 causes no loss. With HSI's threshold

    S_j >=4 max(C0,1)^alpha exp(alpha L_j) j,

one obtains the sharper explicit bound

    r_j <= [C0/max(C0,1)] exp(-L_j) j^(-1/alpha)
         <=exp(-L_j).

This bound is valid for EVERY subsequently selected pair meeting the
chosen near-maximization accuracy. No future choice of pair is presumed
to land at an uncontrolled scale.

## The selected original window lies wholly below one

The normalized central window corresponds exactly to

    r_j exp(-L_j/2)<|w_original|<r_j exp(L_j/2).

Its upper endpoint is at most exp(-L_j/2)<1. Its origin
q0=log(r_j)-L_j/2 satisfies q0+L_j<=-L_j/2<0, so it is one of the
windows admitted by HSI1.1.

Select that single shared factor pair. As in HSH, the selection is made
after the classical input and blowup pair are fixed, so the origin is
one deterministic real number. There is no uncountable measurable-choice
premise. The physical-time and increment pullbacks retain the factor's
strong measurability, deterministic time/increment dependence, evenness,
and uniform Hilbert norm.

If c was originally supplied only on that window, extending it by zero
elsewhere preserves all these properties. HGC only uses the approximation
on each fixed annulus eventually included in the expanding selected
window; it does not require an accurate approximation on the extension.

## No lost large-receiver or actual-law hypothesis

Large receiving increments in ROR's classical cutoff/tail comparison
are paid by the original stable upper bound, the intermediate alpha
growth, and STF's vanishing amplified exterior-tail quantity. They never
need a Hilbert representation. Thus deleting large-increment windows from
the extra hypothesis does not change that source estimate.

For each fixed normalized annulus A_Q, eventually 2 log Q<L_j.
The chosen factors then approximate the original coefficient there with
budget B; after delta_j<Q^(-1), the actual scalar-smalljump cutoff also
equals the original coefficient on A_Q. HGC consequently has the same
eventual annular constraints as in HSH. The original-law realization,
joint source-null-set payment, stopped overshoot bound, square uniform
integrability, inner exact martingale, outer LSP limit, and deterministic
finite-channel correction all proceed without a new premise.

The stronger S_j threshold is compatible with every other STF
requirement because the relevant seminorms are unbounded in each failed
class. Fixed-alpha compactness is still completed before alpha tends to
zero. There is no exchange of those two limits.

## EDH inclusion and exact scope

A uniform small-increment square-Dini remainder bound D^2 controls its
integral on every window contained in |w|<1, for every window length.
A bounded Hilbert factor can be normalized to separate sqrt(R) bounds
by reciprocal rescaling of its two factors (zero-factor cases are
trivial). Thus the saved EDH hypotheses imply HSI with B=D^2, retaining
EDH's arbitrary bounded large-increment remainder.

The extension also permits infinite total small-increment remainder
energy when the prescribed long-window budgets remain bounded. It does
not obtain those fixed R,B approximations from ellipticity alone, and
provides no numerical length threshold that would settle the
unrestricted target.

ISSUES: None requiring correction to the frozen source.

MOST_FRAGILE_STEP_RECONSTRUCTED: The order of quantifiers and the
r_j<=exp(-L_j) radius bound, including near-maximizer accuracy tending
to one and the exact location of the pulled-back factor window.

