# Audit of BTG26: bounded transport and the joint Holder modulus

Date: 2026-11-17 UTC. Reviewer: /root/challenge_geometry.

CANDIDATE_VERSION:
notes/root_bounded_transport_velocity_to_joint_holder_gate.md,
BTG26 v1, Git blob ad915aca23bacdeef33dedca2b120b6371495715.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Separate-agent direct reconstruction of the complete written note.
The reviewer authored FHT's weaker bound with an additional spatial
gradient premise and had already inspected the primary elliptic theorem.
The parent supplied the stronger rectangle argument. This is not a
fresh-context blind review or a formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked the elementary interpolation lemma, every path's domain and time
direction, the original full-tail elliptic reduction, the canonical
natural-ground identity, the laminate application, and the precise extra
bounded-transport premise. Read the complete inherited VM25 note to
check the stated provenance and rectangle comparison. This review does
not re-audit every earlier stochastic dependency of VM25; BTG's proof
does not use them. No unrestricted target result is asserted.

VERDICT: NO_GAP_FOUND.

ISSUES:
No mathematical repair is required. In the natural-field statement,
“bounded P” is read with the same full-velocity scope as FHT and the
surrounding native-field construction, not merely a bound on the local
velocity ball. The full-tail elliptic application requires that scope,
which the constructed fields satisfy.

## 1. Rectangle algebra and costs

For a spatial increment \(z\), set \(s=|z|^{a/(1+a)}\) and
\(w=z/s\). Then \(|w|=|z|^{1/(1+a)}\), and
\[
 x+z-s(v+w)=x-sv
\]
is exact. The displayed four-term telescope therefore compares
the two endpoints via two velocity changes and two true kinetic
characteristic segments. The former cost \(2V|w|^a\), and the
latter cost \(2Ks\). Both are exactly a constant times
\(|z|^{a/(1+a)}\).

The explicit margins are sufficient. For \(x,x+z,v\in B_{5/8}\),
\(s,|w|\le1/8\), the common earlier spatial endpoint satisfies
\[
 |x-sv|\le5/8+(1/8)(5/8)=45/64<3/4 .
\]
The two segments stay in the convex spatial ball. Both velocities
have norm less than \(3/4\). The earlier time is strictly greater
than \(3/8\), and neither segment goes later than the starting
time \(t<1\). Thus the proof is uniform up to the open upper
time endpoint. The use of \(2M\) for larger spatial increments
correctly supplies the full seminorm on the enlarged \(B_{5/8}\)
region.

## 2. Time and Euclidean comparison

For \(t>s\) in the inner interval, the earlier characteristic
endpoint \(x-(t-s)v\) has norm at most
\(1/2+(1/8)(1/2)=9/16<5/8\) when \(t-s\le1/8\).
Its characteristic cost is \(K(t-s)\); the already proved
spatial estimate at time \(s>1/2\) costs
\(C|(t-s)v|^{a/(1+a)}\). Larger time differences use \(2M\).
Velocity already has exponent \(a>a/(1+a)\).

Changing time, position and velocity separately keeps every
intermediate endpoint in the inner product cylinder. The sum
of the three coordinate increments is bounded by a fixed
constant times the ordinary Euclidean distance to exponent
\(a/(1+a)\). This proves BTG2 without a spatial gradient
premise.

## 3. Original-row elliptic reduction

For each fixed \(t,x\), the equation
\(L_q f=\mathcal T f-h\) has absolute right side at most \(K+H\).
The exact target supplies the global velocity bound, while
original increment evenness gives the paired second-difference
operator with its two stable bounds. Its value lies between
the standard opposite extremal operators. Positivity of the
kernel makes a classical equality satisfy their viscosity
inequalities as well.

The primary theorem actually inspected was Caffarelli--Silvestre,
published Theorem 12.1, printed page 631, in the author-hosted
full paper:
https://www.math.uchicago.edu/~luis/preprints/Regularity%20theory%20for%20nonlocal.pdf.
It requires those two inequalities and global boundedness,
and supplies some positive local Holder exponent from the
fixed ellipticity and order. No coefficient continuity or
kernel derivative premise from the later higher-regularity
section is being imported.

A fixed finite interior covering and scaling enlarge its
usual \(B_{1/2}\) conclusion to \(B_{3/4}\), with constants
depending only on the fixed margins. This yields BTG6 uniformly
in \(t,x\), and Section 1 then yields BTG7. The additional \(K\)
is retained on the right side.

## 4. Natural row and current applications

The exact identity
\[
 L_q(gP)=gL_q^gP+P L_qg
\]
is the canonical ground identity, including its small-mark
drift. For the fixed Student ground, its logarithmic derivative
bounds give a relative quadratic bound for paired small marks.
The complete large Student receiving convolution controls the
other marks. Thus \(|L_qg|\le Cg\) uniformly over the original
even class. The bounded \(P\), bounded source and bounded
\(\mathcal TP\) therefore give a bounded full original velocity
forcing for \(gP\). Division by positive smooth \(g\) is harmless
on a compact velocity ball. The rectangle applies to \(P\)
itself and needs no separate \(\nabla_xP\) bound.

For NSL/NSM the transport identity has only the fixed baseline
and \((\theta_t+v\cdot\nabla_x\theta)h_N\), uniformly bounded
because the velocity perturbation has bounded amplitude and
fixed compact support. The stated restriction follows.
Conversely, a normalized fixed-tuple family violating every
positive target exponent cannot have a uniform \(K\) on the
larger comparison region. This is a necessary property of a
counterexample family, not a claim that the target supplies
such a bound.

## 5. Provenance and fragile point

The complete VM25 source at
research/legacy-root/notes/2026-10-25/velocity_modulus_interpolation_20261025.md
was read. It contains the same algebraic rectangle and explicitly
states the stronger actual-PDE implication with velocity exponent
\(\beta\) and joint exponent \(\beta/(1+\sigma)\), without a
bounded-transport premise. BTG credits this accurately and
uses its own direct characteristic bound instead of treating
VM25's source-dependent stochastic comparison as elementary.

MOST_FRAGILE_STEP_RECONSTRUCTED:
The backward-time rectangle and its domain margins, particularly
the two characteristic endpoints near the upper time boundary.
The exact numerical margins and time orientation were checked
above. The full velocity tail bound in the elliptic theorem
was also retained explicitly.

The bounded-transport restriction is valid as stated. The exact
unrestricted target remains open.

