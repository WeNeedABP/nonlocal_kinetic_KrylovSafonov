# Independent audit of strict gaps and minimum-variance contacts

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Candidate: `notes/challenge_strict_noncontact_caps_and_minimum_variance.md`.
Exact reviewed blob: `a41c7a0512074cbad2e149b703d8aaf1fd68ce36`.
Preserved predecessor: `versions/challenge_strict_noncontact_c91fb874.md`,
exact `c91fb8740978ca58f31a7fc0f9a671c8c1135c91`.
Verdict: **NO_GAP_FOUND in the stated extension of the SCE countertest**.

This audit imports the exact SCE candidate `97f0597103c6fe766f2757bd6a01f643a15a941e`
and my scoped audit `contact_audit_smooth_contact_embedding.md`, exact
`b5a226e421af3de2ad3d4ba44bca1a3d11839097`. It checks the additional strict
noncontact and minimum-variance claims, rather than duplicating the
decoder/true-exit review.

## 1. Convex-envelope identity

The added periodic bump is nonnegative, smooth and flat at the shrunken
gap endpoints. Its amplitude is `O(r^2)`, first derivative `O(r)`, and
second derivative `O(1)`, uniformly in `eta<r/4`. The modified obstacle
therefore lies globally above the old convex height `H^B`, with strict
inequality whenever at least one coordinate is in an open rounding gap.

For every sender, keep its contact-band coordinates fixed and round each
gap coordinate to the two endpoints. The resulting product law has the
sender barycentre, lies on one affine face of `H^B`, and has zero bump
at each receiver. It attains expected modified obstacle height `H^B(v)`.
The global lower bound by `H^B` gives the reverse inequality, proving N3
everywhere. The same lower support is valid for the original complementary
field because `G_i<=B_tilde_i` globally and equality holds at all guarded
senders and receivers. Thus its actual envelope gap is exactly N4.

This proves strict noncontact, not merely nontrivial decomposition of a
sender already on a flat contact face. In one dimension an interior gap
sender must use nontrivial endpoint mass in every attaining representation.

## 2. Equality faces and variance

The revision explicitly chooses the mollifier strictly positive on the
entire open support interval. Consequently `H^B` is strictly convex on
the interior of every contact band and affine precisely on the closed
shrunken gaps. This is the only clarification I requested from the
predecessor; it is now a concrete permissible construction choice.

Any attaining original contact representation has finite second moment,
since the obstacle is `q|u|^2/2` minus a bounded function and its expected
height is finite. The chain

    E h_i(U) >= E H^B(U) >= H^B(E U)

must be equality throughout. Equivalently, subtract a supporting affine
function at the sender: both remaining nonnegative functions have zero
expectation. This forces the law onto the equality set of the original
obstacle and the same support face of `H^B`. Strict positivity of the
bump removes the interior of every gap from the former equality set.
Strict convexity inside the bands fixes all band coordinates. Hence only
the stated Cartesian face vertices are available. A sender at a gap
endpoint is also fixed in that coordinate: barycentre at the endpoint
of an interval cannot put positive mass at its other endpoint.

For each gap coordinate, the mean determines the two marginal endpoint
probabilities and therefore determines its variance
`(v_m-a_m)(b_m-v_m)`. Summing over coordinates proves that every attaining
law has the same total Euclidean variance. Independence is one permissible
coupling of these marginals, so the displayed law is indeed a minimum-
variance contact selection. The claim concerns quadratic variance for
these special faces; no general multidimensional convex-order minimum
has been inferred.

## 3. Resource and decoder preservation

The receiving locations and probabilities do not change, so neither the
exact index coupling nor the prospective-corner guard changes. The cap
still has amplitude `O(qr^2)`, velocity Lipschitz norm `O(qr)`, and total
normalized material variation `O(r^2(l+N))`. Its full receiving collision
and energy estimates therefore remain valid by the same all-mark split
at `r`, without a hidden inverse power of the mollifier width.

At each reset, the conditional normalized deficit decreases by
`W_i/q+E|Delta V|^2/2`. Solving the stopped identity for the receiving
loss adds `E sum W_i/q` on the right side of SCE S18. This sign is correct.
The gap bound `W_i/q<=C r^2` gives a total at most `C N r^2`, already
included in `R_N`. The reset feature difference remains `O(qr^2)`, so
the squared-feature estimate is unchanged. All height, full curvature,
material, birth, energy, and common-law stopping conclusions retain the
same vanishing rates up to constants.

## 4. Interpretation

The extension shows that strict noncontact senders and minimum total
variance among attaining contact representations do not by themselves
restore a generic same-time spatial communication theorem. It still
does not satisfy the global original PDE/source hypothesis or the exact
normalized sharp-modulus/barrier input. It is an auxiliary structural
countertest, and it cannot be used as a counterexample to the target.
