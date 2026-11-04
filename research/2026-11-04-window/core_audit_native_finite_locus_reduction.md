# Independent audit of the native finite-locus reduction

Date: 2026-11-04. Auditor: /root/core_response.
Source: challenge_native_finite_locus_reduction.md, frozen Git blob
9b1d427185a693d19b7930ff652bf8a839cddb37.
Result: **NO_GAP_FOUND in FLR1--4 and the stated conditional gate.**
The finite-height spatial overlap theorem in FLR5 remains unproved.

Inputs reconstructed: the current NCI native source/modulus interface,
the NPL fixed-strip positive barrier, and NET's selected polygonal
contact construction. This audit does not transfer an old-law estimate
to a new occupation.

## 1. Short-time synchronization

For \(f_j=1-\alpha_jh_j\), the deterministic upper bound \(f_j\le1\)
can replace NET's moving exact maximum. At an active velocity of
\[
 G_j(t,x,c)=\sup_v[f_j(t,x,v)-\alpha_jb_j|v-c|^2]
\]
and \(D_j=(1-G_j)/\alpha_j\), one has
\[
 h_j(t,x,v)\le D_j,\qquad b_j|v-c|^2\le D_j.
\]
The upper positive curvature is therefore
\(C\alpha_jb_j^{\sigma/2}D_j^{1-\sigma/2}\).

The source direction is correct. FLR2 gives
\[
 Tf_j+L_{k_j}f_j
 =-\alpha_j(Th_j+L_{k_j}h_j)
 \ge-C_H\alpha_jh_j-o(\alpha_j).
\]
Only this lower source bound is needed in NET's envelope continuation.
It contributes at most \(C_H\alpha_jD_j+o(\alpha_j)\) adversely.
After division by \(\alpha_j\), the selected polygonal construction
yields the displayed Bihari inequality.

If \(\delta_jb_j^{\sigma/2}\to0\) and \(b_j\to\infty\), that inequality
keeps \(D_j\le M+o(1)\) on the entire short interval. The active
velocities differ from the bounded center by \(O(b_j^{-1/2})\), and
the spatial displacement is \(O(\delta_j)\). Endpoint maximizers
exist because the positive polynomial barrier confines the field.
Moreover \(h_j\ge\Phi\) and \(D_j\le M+o(1)\) keep all active sources
in one fixed compact, independently of \(b_j\). Thus the original
source diagonal is sufficient; no new uniform derivative estimate
in \(b_j\) is needed. The finite classical mesh is taken to zero
before the native limit.

This proves the synchronization statement for both complementary
labels. It is an existence statement for NET's selected limit path,
not for arbitrary solutions of the convexified active-set inclusion.

## 2. The common epigraph extraction

Closed epigraph distances are equi-Lipschitz. The bounded anchor
values bound these distances on each compact. Local uniform limits
are distances to nonempty closed sets: for each point, approximate
nearest epigraph points stay in a bounded ball of the proper metric
space, and a convergent subsequence identifies a nearest limit point.
Upward closure passes to the limit. Hence the resulting sets are
epigraphs of extended lower-semicontinuous functions.

Extracting both labels on one subsequence supplies recovery sequences
on the same indices. It does not initially synchronize their times;
FLR3 does that separately. The extra future strip buffer makes the
synchronization valid even at the upper time face of the displayed
limit strip. On a fixed compact, the epigraph closures agree with
the eventually classical native fields, so no Borel exterior values
are altered.

At finite limiting levels \(m_0,m_1\), the synchronized native values
satisfy
\[
 W_j(z_{1,j})-W_j(z_{0,j})
 \ge1-\alpha_j(m_0+m_1+o(1)).
\]
The omitted positive barrier terms only strengthen this inequality.
The same-time seminorm bound \(1+o(\alpha_j)\), rather than merely
\(1+o(1)\), is precisely what is needed before division by
\(\alpha_j\). Taking logarithms gives
\[
 \rho_0(z_0,z_1)\ge e^{-(m_0+m_1)}.
\]
Thus the finite-level separation and the disjointness claim are
supported by the native sequence, not by unrelated recovery indices.

## 3. Extended lower-contact passage

At a finite strict lower test, epigraph convergence produces nearby
classical lower contacts with convergent source values. The original
row is bounded below by the Pucci minimum in the correct direction:
\(M^-h_j\le L_{k_j}h_j\).

A fully explicit order for the nonlocal passage is useful. Fix a small
test ball and a finite outer receiving radius first. On that annulus
the native fields are classical for all sufficiently large indices.
The original exterior is bounded below by minus twice the finite
source value, since \(h_j\ge1\). Its adverse omitted contribution is
therefore at most \(C h_j R^{-\sigma}\). This gives the finite-radius
contact inequality even when the original exterior is merely Borel
and the source bound is essential. Pass the native index using Fatou
on the positive part and domination on the negative part, then let
\(R\to\infty\). The smooth test pays the innermost ball.

The limiting patched operator consequently satisfies
\[
 T h_i+M^-h_i\le C_Hh_i.
\]
The negative exterior part is integrable. A positive infinite
receiving integral would violate the finite right side, so at every
genuine finite lower contact,
\[
 \int_{|q|>r}h_i(t,x,v+q)|q|^{-d-\sigma}\,dq<\infty
\]
for each \(r>0\). Choosing the test radius below \(r\), then taking a
countable sequence \(r\downarrow0\), proves finiteness at almost every
velocity in that receiving fiber.

If both labels had finite lower contacts above the same \((t,x)\),
their two almost-everywhere finite velocity sets would intersect.
FLR's finite-level separation at the resulting common phase point
would then be impossible. This validates the disjointness of the
finite lower-contact projections.

## 4. Exact remaining obligation

FLR correctly does not infer that every finite point has a lower jet,
nor that a sequence of increasingly accurate steering paths reaches
a point at a uniformly finite height. Neither NET's location tube
nor a discontinuous maximizer selection proves the required spatial
coverage. The missing theorem is a finite-height propagation or
contact-projection overlap statement for this native extended
supersolution class. The reduction isolates that obligation; it does
not solve it.
