# Exact Holder regularity under finitely many affine spacetime cuts

Date: 2026-10-28. Author: /root/final_island_audit.
Status: complete proper-class candidate, independent audit requested.
This extends FTP from temporal cuts to arbitrary affine hyperplanes in
spacetime. The unrestricted target remains open.

## HPP1. The exact additional hypothesis

Retain the COMPLETE authoritative problem in ../../launch_message.txt,
including the original classical-solution convention, essential bounded
source, all-velocity bounded exterior data, and the requested Euclidean
interior estimate. Write sigma=2s. Fix an integer N>=0.

Suppose at most N affine hyperplanes in R^(1+d),

    H_l={ (t,x): A_l t+B_l.x=C_l },
    (A_l,B_l)!=0,

partition spacetime into open cells. On every such cell P, suppose the
original kernel, at almost every equation base and increment, has the form

    K(t,x,v,v+w)=kappa_P(a_P t+b_P.x,v,w),  (t,x) in P.  (HPP1.1)

Each kappa_P is a Borel function of the displayed variables with the
original evenness and stable bounds. It may be specified globally in
those argument variables; an extension outside the image of the original
equation region is permitted. Different cells have completely unrelated
parameters and kernels. Values on the cut hyperplanes may be arbitrary
admissible rows. There is no minimum cell diameter, angle condition,
minimum separation, or bound on the displayed coefficients.

Then the exact target estimate holds with alpha,C depending only on

    d,s,lambda,Lambda,N.                              (HPP1.2)

For N=0 this is ASC. For purely temporal cuts it is FTP. In dimension
one, one may use a_P=0,b_P=1 in every cell: arbitrary autonomous x,v,w
kernels may be pasted across at most N arbitrary straight lines in the
(t,x) plane. The resulting kernel need not be autonomous or globally
have one affine spacetime argument.

## HPP2. Localizing the paid ASC contradiction

We first record the exact local interface used below. Let Q_n be the
same actual residual finite-interlacing raw laws as in ASC2, converging
in tagged path space to the LSP law Q. Thus Q has the actual stable
characteristics, full tagged phase support at positive deterministic
times, and the nontrivial immutable binary spatial tag

    I=chi(t,X_t),   dt times Q almost everywhere.       (HPP2.1)

Suppose there is a fixed spacetime cylinder

    C=(t_a,t_b) x B_r(x_c),  0<t_a<t_b<T, r>0,

such that on C the raw kernel of Q_n is one ASC kernel, possibly with
parameters depending on n. It is enough that this identity hold for
every fixed bounded velocity ball for all sufficiently late n; this
is the situation when the original equation regions exhaust phase
space. The assertion concerns current velocity bases, not a restriction
on jump receivers. All increments retain the stable bounds.

Then this sequence is impossible. Here is the localization argument,
including why no new killed-law theorem is needed.

If the spatial covector is nonzero, normalize it as in ASC1. Take a
subsequence of its unit directions and use orthogonal transformations
converging to a limiting orthogonal transformation. Applied to both
space and velocity, they preserve stable bounds, balls, path convergence
and the tag. Since the island center transforms continuously, a smaller
fixed cylinder remains inside all rotated cylinders. The coefficient
there has the form k_n(x1+c_n t,v,w). Pass to either a finite limit
c_n->c or |c_n|->infinity. If infinitely many spatial covectors vanish,
use the position-independent alternative directly.

For finite c, choose v_*=(1-c)e1 and a small velocity ball D=B_R(v_*)
so that c_n+v1 is bounded above and below by positive constants on D.
Fix t0 strictly inside (t_a,t_b) and an initial spatial box strictly
inside B_(r/4)(x_c). Choose h>0 so small that

    [t0,t0+h] compactly contained in (t_a,t_b),
    h (|v_*|+R) < r/4.                                (HPP2.2)

After shrinking the initial box if necessary, EVERY path whose velocity
stays in D during this interval stays inside B_r(x_c). For the later generic-radius selection, first prescribe a small interval
of permitted radii and choose h using its upper endpoint, so the same
confinement holds for every radius under consideration. The size of h
may depend on the finite limiting c; it is strictly positive. No estimate
uniform in a particular finite subsequential c is required for the
contradiction.

Actual full tagged support puts positive mass of each tag in the same
small phase box near (x_c,v_*) at t0. Choose zero-mass boundaries and
restart there, exactly as ASC3. Extend the selected single ASC coefficient
to all spacetime and use its finite-interlacing construction with the
SAME additive baseline and finite marked proposal drivers. While inside
C and D, it agrees pathwise with the original raw construction: equality
of the coefficients at every retained base gives identical accepted
proposals, and the additive noise agrees. In particular their velocity-
killed prefixes through time t0+h agree. This is a concrete raw coupling,
not a Markov projection of Q or uniqueness for an arbitrary Borel
infinite-activity martingale problem.

Select the small interval of forward clock planes Y=x1+c t used in
ASC4 inside this physical buffer. Because the clock speed is bounded
above and below on D, planes a sufficiently short positive distance
ahead of the initial box are reached by ALL surviving prefixes before
t0+h. The initial box can be made sufficiently small to give a positive
minimum elapsed clock length. The global surrogate's VCF Fourier estimate
therefore applies to exactly the original raw killed arrival measures.
No additional spatial killing indicator is inserted into a Fourier
estimate: spatial confinement follows deterministically from (HPP2.2).

ASC3's generic-radius selection and compact arrival argument identify
their limits with the specific killed arrivals of Q. Its visibility
change of variables uses the limiting clock and (HPP2.1) on these same
prefixes. ASC5's actual tube paths are confined to D, hence also to C.
They give full support of both smooth tagged arrival measures on one
common open arrival ball. Their mutual singularity contradicts that
common support and continuity, exactly as in ASC5.

For |c_n|->infinity use a fixed velocity ball near zero and shorten h
so that h sup_D|v|<r/4. The normalized clock z=t+X1/c_n has arrival
time t=z+O(1/|c_n|) uniformly on the compact initial spatial box and
confined prefixes. Choose the observation times in a strictly smaller
subinterval of (t0,t0+h). For large n all relevant arrivals and their
physical-time buffers lie inside C. The SAME surrogate agreement,
VCF uniform Fourier estimate, ASC3 generic-radius argument, and ASC6
arrival-to-fixed-time passage give smooth specific confined spatial
marginals of Q. Actual velocity tubes stay in C and give their common
open support, contradicting (HPP2.1).

For zero spatial covectors use the NDF/XIH fixed-physical-time argument
on a fixed bounded velocity ball and the same short h. Again no extra
spatial killing is introduced. These exhaust the ASC parameter
subsequences and prove the local interface.

The island's position and dimensions must remain finite and positive
in the normalized coordinates. A baseline region outside a growing
original equation domain does NOT automatically meet this hypothesis:
its distance can diverge to infinity. This prevents an artificial
extension region from being used to claim the unrestricted target.

## HPP3. A finite hyperplane arrangement leaves a fixed island

Consider any sequence of arrangements of at most N hyperplanes in the
normalized (t,x) variables. Pad or pass to a subsequence so the number
is fixed. Write every cut as

    n_(l,n).(t,x)=c_(l,n),  |n_(l,n)|=1.

After finitely many subsequences,

    n_(l,n)->n_l,  |n_l|=1,
    c_(l,n)->c_l in [-infinity,infinity].

Fix any bounded open observation cylinder strictly inside (0,T) x R^d.
Hyperplanes with infinite limiting offsets eventually miss its closure.
The finitely many remaining limiting hyperplanes cannot cover this
open cylinder: their union has Lebesgue measure zero. Choose a point
off all of them and a closed smaller spacetime ball around it whose
distance to their union and to the observation boundary is positive.
Convergence of normals and finite offsets shows that this closed ball
misses every approximating cut for all sufficiently large n. It contains
a fixed cylinder C=(t_a,t_b) x B_r(x_c) with positive margins.

This cylinder lies in ONE cell for every large n. The sign pattern of
that cell may depend on n; this is harmless, and one can also take a
finite sign-pattern subsequence. Only its one arbitrary ASC coefficient
is used. Neither all cell indices nor the piecewise kernel need converge.

No geometric lower bound on individual cells is assumed. For a fixed N,
every alleged failure sequence has the compact subsequence just given,
and a strictly positive island suffices. This qualitative compactness
argument is enough for structural constants with dependence on N; it
does not supply a numerical exponent or explicit N-dependence.

## HPP4. Preservation of the original classical realization

Assume the structural estimate in HPP1 fails for a fixed parameter tuple
and fixed N. Use the authoritative STF/STE/DSC original-classical sharp
failure construction, followed by the ROR/TBI finite-interlacing
realization and the marked-channel diagonal in ASC2. Retain the original
normalized coefficients, not merely a viscosity or relaxed-control limit.

Every kinetic translation/dilation

    t=t0+r^sigma tau,
    x=x0+r^(1+sigma)y+r^sigma tau v0,
    v=v0+r u

is an invertible affine transformation in (t,x). A hyperplane therefore
remains a hyperplane, and their number never increases. The phase
argument on a cell transforms to a constant plus

    r^sigma(a_P+b_P.v0) tau + r^(1+sigma)b_P.y.

Thus its representation remains ASC. Constants are absorbed in kappa.
Time reflection and simultaneous rotations of space and velocity have
the same preservation property.

For the raw global extension, keep the transformed hyperplane arrangement
and extend each cell's represented kappa in its displayed phase/velocity
argument space. For example retain its already given global Borel stable
representative. This defines a global piecewise Borel kernel with the
same finite arrangement. It agrees with the original coefficient at
almost every equation base where the classical residual is used. The
hyperplane boundaries form a spacetime Lebesgue-null set; assign any
fixed admissible even baseline there.

TBI's finite-interlacing phase density pays both these boundary sets and
any original joint spacetime phase null exceptions. Do not repair an
exceptional set by modifying a positive-measure part of a cell in a way
that breaks its representation. Nothing changes the original classical
function, its source, or its exterior receiving values. The growing
classical cutoffs and tail estimates are exactly ROR2; the equation
regions exhaust every fixed phase box before the limit.

Replacing increments below the raw cutoff by the additive baseline and
subtracting the one fixed finite even testing channel J preserves every
cell's ASC formula. The actual raw marked-channel likelihood and the
same LSP diagonal therefore produce Q_n->Q with the properties used in
HPP2. The particular raw construction is retained throughout. No kernel
class or Markov property is asserted for the final Q.

Apply HPP3 to the raw arrangements. Its fixed island lies inside the
exhausted original equation domain for all sufficiently late raw members,
including every fixed velocity ball later selected in HPP2. Hence the
localization interface applies to the actual raw laws, yielding the
contradiction. The established sharp-failure and temporal bridges return
the exact target estimate under HPP1.1, with (HPP1.2).

## HPP5. What this does and does not add

The new assertion allows finite spatial and oblique spacetime interfaces,
with arbitrary jumps of the kernel across them. It requires no matching
of coefficient traces and does not propagate an existing Holder norm
across an interface. It finds one interior region of a hypothetical
failure family where the paid actual-law smoothing contradiction applies.

A sequence with unboundedly many cuts can have no fixed island, just as
in FTP. An arbitrary closed or null spacetime exceptional set also need
not leave an island of fixed size after normalization. A more general
island theorem would require exactly the local raw-interface hypotheses
of HPP2 and a compactness condition supplying such an island in every
failure sequence. Those hypotheses have not been proved for arbitrary
measurable coefficients. The unrestricted target is unresolved.

Load-bearing sources read: affine_scalar_exact_holder.md (ASC), its root
reconstruction, late_finite_temporal_pasting_exact_holder.md (FTP), the
complete LSP reduction, ROR's original-classical realization, and STF's
expanding-domain failure geometry. The new independent audit should
particularly check the surrogate raw-law agreement, deterministic spatial
confinement without extra killing, and the normalized hyperplane limit.
