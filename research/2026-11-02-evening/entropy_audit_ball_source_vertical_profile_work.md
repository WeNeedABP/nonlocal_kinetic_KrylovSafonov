# Independent audit: original-profile vertical ball-source work

Date: 2026-11-03. Auditor: `/root/entropy_gate`.

Source read in full:
`copy_ball_source_original_profile_vertical_work.md`,
final blob `66125a0cf98f6a1cb2d527af75f5b072eef5fa71`.
The auditor previously read BVT1--6 and independently audited BSA.

**Outcome: NO_GAP_FOUND in BVW1--5 in the stated distributional scope.**
The normalization in BVW5 was suggested by this auditor and was
also independently reconstructed by the source author; that
co-derivation is disclosed.

## 1. Both receiving domination estimates

The explicit tent-squared kernel has derivative

    E_r=(B-|r-u|)_+^2/(4B),
    |partial_r E_r|=(B-|r-u|)_+/(2B).

The first derivative has a jump at r=u, but no atomic part: E is
continuous. Thus `E<=B^2 Gamma_B/2` and `|E_r'|<=B Gamma_B`
are exact a.e. threshold inequalities. Integrating the actual
premeasure proves both receiver bounds, including the variation
of the ACTUAL signed derivative measure after mixing in u.

The masses are `integral E=B^2/6` and `integral |E'|=B/2`.
The variation of the mixed derivative may be smaller; BVW correctly
uses an upper bound rather than equality for that variation.

## 2. Continuous U and the precise work norm

Both U-weighted measures are integrable because the original-U
receiver error, the constant label, and the two source masses are
finite. The identity

    W=partial_r(U V)-U partial_r V

therefore defines an order-at-most-one distribution. Subtracting the
constant label inside the test action is legal by the vertical
integration-by-parts identity. It gives exactly

    |W(phi)|<=epsilon[(B^2/2)||partial_r phi||+B||phi||].

No derivative of U or physical-base test is needed. The estimate
does not control total variation of this distribution. In particular
continuous U has not been silently upgraded to a BV or Lipschitz
threshold function. For classical U the distribution is its usual
vertical derivative against V, with the same retained norm bound.

## 3. Weights, cutoff faces and measurable base maps

Predictable departure weights independent of threshold preserve the
kernel differentiation, so a weight bounded by one is paid by the
original error. True post-death phase faces remain separate. A
threshold cutoff changes the derivative by its explicitly retained
`chi' V` term, as claimed.

For a merely measurable base map, the pullback of a continuous base
test need not itself be continuous in the physical base. The proof
nevertheless applies: vertical integration by parts holds separately
for each physical base/source mark and then by Fubini for bounded
Borel base dependence. Equivalently push the two weighted measures
first and define their vertical distribution there. This verifies
the stated same-base-map invariance without inventing a pushforward
of an arbitrary distribution. Physical base marks retain the value
of U; replacing that value by a different observed-base representative
remains a separate convergence obligation.

## 4. Scope retained

The bound is for the positive source component and its exact
threshold boundary, with the original actual postvalue. Its constants
depend on B as displayed. It proves neither a fixed-sign whole
entropy work nor control of any horizontal original-profile term.
It cannot be converted to such a conclusion by deleting source or
threshold faces. Those limits are stated accurately in the source.

## 5. Growing-ball normalization

For q_B(r)=r/B, the geometric push of a vertical vector current
contains a factor 1/B in its vector. The additional normalization
1/B therefore gives coefficient measure `B^-2 q_B# V` and
boundary `B^-1 q_B# D`. This yields mass 1/6 and boundary variation
at most 1/2 for a probability source law. Its variable-profile work
is `B^-1 q_B# W`. In the test action the pullback threshold
derivative contributes another 1/B, giving the exact uniform norm
`epsilon[(1/2)||phi_z||+||phi||]`. All factors in BVW8--10 check.

This is a normalized CURRENT, not merely a probability rescaling
of its coefficient measure. The distinction is essential for the
boundary and work factors. The original profile is evaluated at
physical velocity Bz, and no profile convergence or horizontal
estimate follows from the current normalization alone.
