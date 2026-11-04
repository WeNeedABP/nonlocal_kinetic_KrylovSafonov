# A precise spatial tag must have both colors in every spatial ball

Date: 2026-11-04. Author: /root/counterexample.
Status: complete auxiliary candidate; revised after the root's independent
reconstruction. The unrestricted exact target remains open.
The theorem concerns the actual trace of a specified representative,
not a Lebesgue equivalence class.

## PBT1. Exact all-dimensional statement

Let (I,X,V) be a conservative actual kinetic law in dimension d>=1 on
[0,T]. Assume X'=V, cadlag V, no continuous velocity martingale part,
zero symmetric-truncation drift, and a predictable increment-even jump
density satisfying

    lambda |w|^(-d-sigma) <= K_t(w) <= Lambda |w|^(-d-sigma),
    0<sigma<2,       0<lambda<=Lambda.

The row may depend on the whole past. Let I be measurable at the initial
time, take values 0 and 1, and have both probabilities positive. Fix a
nonempty open rectangle O=J x B compactly contained in (0,T) x R^d.

Let u be a binary measurable function on O. Use the following specified
joint spacetime representative u^pr: it is i at every point where u has
joint approximate limit i, i=0,1; its values at the remaining points
may be assigned arbitrarily. Suppose the ACTUAL trace records the tag:

    I=u^pr(t,X_t) for dt x P-a.e. (t,omega) with (t,X_t) in O.  (PBT1.1)

Then, for almost every deterministic t in J and EVERY nonempty open
ball C compactly contained in B,

    0 < integral_C u(t,x) dx < |C|.                         (PBT1.2)

In particular, neither spatial color can be essentially absent from
any open ball at a good time. The exceptional null set of times is
common to all balls. No temporal or spatial BV hypothesis is needed
for this necessary condition.

Consequently, in dimension d=1, the trace (PBT1.1) is impossible if the
binary spatial slice u(t,.) is locally BV on a nonempty spatial interval
for a positive-measure set of times. In particular it is impossible
when u belongs to BV_loc(O), or merely when its spatial sections are
locally BV for a.e. time. No integrable bound for their variations, no
temporal variation, and no compatibility of temporal one-sided traces
are needed.

More generally the contradiction applies whenever there is a
positive-measure set of times at which u(t,.) is essentially constant
on at least one nonempty open spatial ball.

## PBT2. The exact inherited full-support input

The only stochastic input beyond the trace identity is **TFS1.2**, in

    ../2026-10-28-window/tagged_full_support_dense_covariance_degeneracy.md
    Git blob 4485189182ba4780faeb435e6d169f94bf32ab90.

For EACH deterministic t>0, EACH i=0,1, and EACH nonempty open spatial
set C, it gives

    P(I=i, X_t in C)>0.                                     (PBT2.1)

Apply the source's phase-support theorem to the initial event {I=i}
and to C times any nonempty open velocity set. The two tags in
(PBT2.1) concern the SAME chosen deterministic time. No common
quantitative lower bound is required.

TFS uses selected jumps of the actual law and a legitimate suppression
of residual large jumps. Its conditional small-noise estimate is made
after revealing the selected skeleton. It does not assume an endpoint
transition density or independence of the residual process.

The inherited CDO diffuseness theorem is NOT needed for the proof below.
In particular no conclusion about boundary-crossing clocks, source
occupation off an interface, or a BV chain rule is being substituted
for the actual trace (PBT1.1).

## PBT3. A simultaneous representative lemma for spatial balls

Let u be any measurable binary function on an open time-space
rectangle. For i=0,1 define O_i(t) as the union of the open spatial
balls on which u(t,.)=i Lebesgue-a.e. Each O_i(t) is open and the two
sets are disjoint.

There is ONE Lebesgue-null set N of times such that, for every t
outside N and EVERY x in O_i(t), the joint spacetime approximate
limit of u at (t,x) is i. The assertion is at every such x, not just
at spatial-Lebesgue-a.e. x.

Proof. Choose the countable family of balls with rational centers
and rational radii whose closures lie in the spatial patch. For each
such ball C put

    T_(i,C)={t: integral_C |u(t,y)-i| dy=0}.

These sets are measurable. Remove, for all countably many pairs
(i,C), the points of T_(i,C) which are not its Lebesgue density
points. Their union N has one-dimensional Lebesgue measure zero.

If t is retained, t lies in T_(i,C), and x is interior to C, then,
for every sufficiently small r, the product cylinder

    (t-r,t+r) x B_r(x)

lies inside the patch and its spatial ball lies inside C. Its
wrong-value volume is at most

    |B_r| Leb((t-r,t+r) minus T_(i,C)) = o(r^(d+1)).

A spacetime Euclidean ball is contained in this cylinder and has
volume comparable to r^(d+1). Thus its wrong-value fraction tends
to zero, so the joint approximate limit is i.

Every x in O_i(t) lies in a qualifying rational ball C: put a smaller
rational ball around x inside any witnessing ball. Countability
therefore gives the conclusion simultaneously for all x. No
continuity of u in time, BV structure, or path composition was used.

## PBT4. Contradiction at one common deterministic time

Use Fubini in (PBT1.1). Outside one time-null set, for both tags the
identity holds almost surely at the chosen deterministic time,
restricted to X_t in B. Intersect this good set with the one supplied
by PBT3. At every such t,

    P(I=1-i, X_t in O_i(t))=0,       i=0,1,                 (PBT4.1)

because u^pr(t,x)=i at EVERY x in O_i(t).

If O_i(t) contained a nonempty open ball C, (PBT4.1) would contradict

    P(I=1-i, X_t in C)>0

from TFS1.2 at this SAME deterministic t. Hence O_0(t) and O_1(t)
are both empty for every retained time. Emptiness is precisely
(PBT1.2), first for rational balls and then for all open balls.

No occupation estimate for the complement of O_0(t) union O_1(t)
is required. Actual mass may lie on a complicated exceptional set;
that cannot rescue an essentially constant spatial ball at a good
time, since PBT3 fixes the joint representative at every point of
that ball.

## PBT5. The one-dimensional BV corollary and the precise scope

A binary BV function on an interval has a canonical step representative
with finitely many jumps on each compact subinterval on which the
variation is finite. One elementary way to see this is to use the
regulated one-dimensional BV representative. Each nonzero jump has
size one; there can only be finitely many of them on a compact interval.
After removing those jumps the representative is continuous on each
remaining interval. A continuous portion with an intermediate value
would have intermediate values on an open neighborhood, contradicting
the binary a.e. property. Thus every such portion is constant.

In particular a nonempty interval with a locally BV binary function
contains a nonempty open interval on which the function is constant
Lebesgue-a.e. That is forbidden by PBT1.2 at every good time. The
contradiction therefore applies if these BV slices occur on any
positive-measure set of times; their variation norms need not be
uniform or time-integrable.

For the special spacetime assumption u in BV_loc(O), the standard
spatial slicing theorem supplies these BV sections for a.e. t.
The exact external input checked is Proposition 2.1(a) in Davide
Donati, *A new space of generalised vector-valued functions of bounded
variation*, NoDEA 32, article 59 (2025),
https://doi.org/10.1007/s00030-025-01063-5 .
It cites Ambrosio--Fusco--Pallara, Theorem 3.108. Only its BV-section
assertion is needed in this final proof; neither its compactness
claim nor any derivative restriction to an actual path is used.

The arbitrary-representative distinction remains essential. A Borel
classifier equal Lebesgue-a.e. to a BV function can be changed on a
spacetime-null set carrying actual occupation. The BV equivalence
class does not see that change. PBT applies only if the actual
classifier agrees with the specified JOINT precise representative
dt x P-a.e. An ordinary L1 compactness theorem does not automatically
supply that trace statement under a possibly singular occupation
measure.

In dimensions d>1 the all-dimensional necessary condition PBT1.2
still holds. The extra BV corollary is specifically one-dimensional:
a binary BV function on a higher-dimensional spatial ball need not
contain an open sub-ball on which it is essentially constant.

## PBT6. Provenance, the discarded detour, and the remaining obligation

This differs from the inherited MCL/LSL/MBC/UBF scalar-frame exclusions.
In particular UBF, frozen at

    61754b77f772ba319180722bacb733b94956dc9c,

allows an arbitrary Borel classifier of a nonlinear spatial-Lipschitz
phase with uniformly BV motion in time. PBT instead constrains the
binary classifier's own spatial sections and requires the actual
trace of its joint spacetime precise representative. It allows no
replacement of that representative by an arbitrary a.e. version.

The initial PBT candidate, blob

    a739af840817dcc95480aa94024d3203620a28b5,

used BV slicing of jump sets and the inherited CDO theorem to remove
ordinary-time occupation at slice interfaces. The root independently
observed that this detour is unnecessary: PBT4 only needs one constant
open interval, so the representative lemma and full support already
give the contradiction. This revision removes the unneeded temporal
BV assumption and yields PBT1.2 in every dimension.

For provenance, CDO is
../2026-10-28-continuation/source_curve_diffuse_occupation_entropy.md,
blob 439209e294ce370fee26fb223ebd950653583ec0. Its actual occupation
diffuseness on sigma-finite H^1 sets remains valid but is not a
dependency of the revised theorem. The finite-perimeter structure
statements in Maggi's author-supplied book extract, Part II synopsis,
printed pp.119--120,

    https://cvgmt.sns.it/media/doc/paper/1880/Maggi_extract.pdf,

were checked for that discarded route; no structure theorem for
reduced boundaries is needed now. The full book was not retrieved.

No representative-compatible spatial BV selection for the unrestricted
limiting label has been proved. Neither ordinary L1 compactness nor a
finite-perimeter estimate by itself pays convergence under actual
occupation. Providing such compatibility and enough one-dimensional
spatial regularity would be a genuine further step. PBT supplies no
unrestricted communication estimate or Hölder exponent.

The exact target remains open.
