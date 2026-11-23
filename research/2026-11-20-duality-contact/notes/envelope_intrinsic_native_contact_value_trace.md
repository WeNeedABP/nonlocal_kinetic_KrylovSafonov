# NIT35 — An intrinsic native value trace on changing canonical contact images

20 November 2026. Author: `/root/envelope`.
The limiting exposed-contact argument was discussed with `/root` and
`/root/original_law`. **Written auxiliary theorem; review requested.**
The target remains open. This is a value-transfer theorem for the actual
native contact mean, in every dimension and order. It is not a generic
Sobolev trace theorem, a trace of a weak derivative, or a renormalization
theorem for a singular cofactor current.

## 1. Exact native inputs

Use NLR35 v2, `b0d6ac553343ed0379f9c8d77413c3eae95a96dc`, with its
fixed positive labelled separating-feature amplitude and matching audit
`3d02a585c48f84cc861103ea543ebdf177ae1c92`. The plateau variant PSG35,
`envelope_native_plateau_contact_observation_and_flux.md`, blob
`d000eb391a68dcee61451c8b890d65a3ed7a6863`, makes all finite-stage contact
labels exactly binary. The original clipped-label version differs by
uniform `O(alpha)` at contacts and has the same limiting conclusion.

The value and kernel compactness inputs are PFK35,
`08adde14771b96c0d5b1f31801d25a60a533fb3a`, and its audit
`b2dfa8168dc6d3ead3e2972198a530b5c5d0965d`. Use the SAME simultaneous
native spacetime Gamma subsequence as EPI32,
`8c218a21e0987fd8a33ace309f21f89b049754a7`. Its nonnegative extended
potentials `H_0,H_1` are lower semicontinuous, obey the joint lower-trace
inequality for every moving original sequence, and have disjoint finite
domains. EHT35, `503304cdeba4d06b37e77bf1321ab7586672034a`, is a compatible
additional joint lower-trace route. Arbitrary unrelated raw sublevel
subsequences are not substituted for these native inputs.

SCT35, `6fe74a9008a32a78b06bb04545ac60fce8fb1f97`, proves a different,
generic bounded-Sobolev trace theorem in `d=1,sigma>1`. CPO35,
`a1ced1f4994f33c42bf5464e57945157e856a6e1`, disproves that generic
premise in its stated other dimensions/orders. NIT uses the additional
separated native colour supports and convex equality below, so it neither
contradicts nor extends the generic Sobolev inequality in SCT.

## 2. Retained compact family and representatives

Let the finite base variable `a=(t,omega)` include the physical time and
the bounded feature parameters, with their original product measure da.
Work on nested phase domains with positive margins. Let D contain the
canonical contacts of a fixed bounded normal rectangle J in its interior.
Let K be a larger compact containing every genuine atom of every optimal
center representation over D, and also all canonical contacts from J.
NLR supplies one own-height bound M on this entire family, independently
of the native stage n. All original source and cutoff legality is fixed
before this limit.

Write the common convex envelopes and duals as

    Gamma_(n,a),        Phi_(n,a)=Gamma_(n,a)^*.

After a single subsequence, PFK/NLR gives, for da-almost every a,

    Gamma_(n,a) -> Gamma_a locally uniformly in phase.   (T1)

To justify this form from the stated compactness, use the uniform local
phase Lipschitz bound to promote strong phase `L1` to uniform convergence,
then take a fast subsequence and a countable compact exhaustion. The
uniform quadratic-minus-subcritical lower floor confines all relevant
dual maximizers, so also

    Phi_(n,a) -> Phi_a=Gamma_a^* locally uniformly in normals,
    Z_(n,a)(p):=grad Phi_(n,a)(p) -> Z_a(p):=grad Phi_a(p)
                       for almost every p in J.         (T2)

The gradient claim follows from the elementary convex supporting-line
inequalities at differentiability points of Phi. All these points stay
in K, so convergence is also in every finite joint `Lq(da dp)`.

Let Pi_(n,a,y) be the canonical labelled optimal contact kernel at an
ordinary center y, and let

    b_n(a,y)=integral u dPi_(n,a,y)(z,u).

The plateau gives `u in {0,1}` at every retained original atom. PFK's
labelled moment compactness gives a limiting kernel Pi_(a,y) and

    b_n -> b strongly locally in Lq(da dy), q<infinity,
    b(a,y)=integral u dPi_(a,y)(z,u),                  (T3)

on a common full-measure set of base/center pairs. Kernel convergence
is weak pointwise there. Only that full-measure set is used to define b.

Extend b in a bounded measurable fashion outside D, and define its
intrinsic phase representative inside D by

    b^sharp(a,y)=limsup_(m->infinity)
                         average_(B_(1/m)(y)) b(a,y')dy'. (T4)

The sufficiently small balls are contained in D. This is measurable,
belongs to `[0,1]`, and equals b at almost every center by differentiation
of Lebesgue integrals. Define b_n^sharp in the same manner. The theorem
uses this explicit representative; it does not permit arbitrary changes
of values on a phase null set charged by a canonical image.

## 3. The limiting kernel retains exact convex equality and native colour

Fix a good base a=(t,omega). Define the two compact sets

    K_i(t)={z in K:H_i(t,z)<=M},       i=0,1.             (T5)

They are closed because H_i is lower semicontinuous. They are disjoint
because EPI's finite domains are disjoint. The height M can be increased
once to include the harmless finite-stage barrier bounds from NLR.

Every limit of a prelimit original atom of colour i belongs to K_i(t),
by the SAME spacetime Gamma lower-trace inequality. This statement applies
also to canonical contacts; it is not just an almost-everywhere center
conclusion. Hence

    supp Pi_(a,y) subset (K_0(t) x {0}) union (K_1(t) x {1})

for almost every y. The full mean constraint is retained. Moreover the
finite-stage original active representation satisfies
`integral Gamma_(n,a)(z)dPi_n=Gamma_(n,a)(y)`. Uniform convergence T1
on K and weak kernel convergence give

    integral z dPi_(a,y)=y,
    integral Gamma_a(z)dPi_(a,y)=Gamma_a(y).             (T6)

Thus the limiting kernel is a genuine equality case in convex Jensen,
with its own binary atoms constrained to the disjoint closed native
sublevels. No equality between Gamma and the original field at the mean
center is asserted.

## 4. Exposed points force an essential colour limit

Let p be a normal at which Phi_a is differentiable, and put z=Z_a(p).
Then z is the unique global minimizer of

    L_p(y)=Gamma_a(y)-p dot y.

For any sequence of regular centers y_j tending to z, compactness of
the retained kernels gives a subsequential weak limit Pi. Equations T6
pass to this limit, yielding mean z and `integral Gamma_a dPi=Gamma_a(z)`.
Subtract the supporting affine function with normal p. Its nonnegative
gap has integral zero, and its only zero is z. Consequently the phase
marginal of Pi is delta_z.

The support restriction T5 passes too. Thus z belongs to exactly one
K_i(t), and Pi is the labelled point mass `(z,i)`. Since this argument
applies to every subsequence,

    b(a,y) -> i as y->z through the full-measure regular set. (T7)

There is also an explicit pointwise bound. If the opposite set is
nonempty, define

    m_(p,z)=min_(z' in K_(1-i)(t))
        [Gamma_a(z')-Gamma_a(z)-p dot(z'-z)]>0.           (T8)

Positivity follows from compactness and unique exposure. Apply the same
nonnegative gap to T6 at any regular center y:

    |b(a,y)-i|
       <=[Gamma_a(y)-Gamma_a(z)-p dot(y-z)]/m_(p,z).       (T9)

If the opposite set is empty the left side is identically zero. Averaging
T9 over small phase balls and using continuity of Gamma proves it for
b^sharp at EVERY y in D. In particular

    b^sharp(a,z)=i,
    b^sharp(a,y)->i as y->z without excluding any centers. (T10)

The constant in T9 need not be uniform in p or in the limiting envelope.
No quantitative derivative estimate is extracted from it. Its role is
the intrinsic continuity of the specific native representative at the
canonical exposed points.

## 5. Changing canonical images: actual values pass

At a good pair (a,p), T2 gives z_n=Z_(n,a)(p) tending to z=Z_a(p).
Each z_n is a genuine original contact. Its plateau label I_n(z_n) is
binary and its own nonnegative native height is at most M. If one colour
occurs on an infinite subsequence, the joint native lower-trace property
puts z in the corresponding K_i(t). The two K_i are disjoint; therefore

    I_n(z_n) -> i=b^sharp(a,z).                          (T11)

At the finite stage, the exposed-singleton argument in SCT6 shows that
the original center mean has the actual label as its essential limit
at z_n. This needs only continuity of the finite-stage obstacle and the
original label near the compact contacts, not a Sobolev trace theorem.
With the explicit ball-average convention,

    b_n^sharp(a,z_n)=I_n(z_n).                          (T12)

Finally T10 applies to the sequence z_n, so

    b^sharp(a,z_n) -> b^sharp(a,z)=i.                    (T13)

All labels and representatives are bounded. Dominated convergence over
the fixed finite base and normal rectangle proves, for every finite q,

    integral_A integral_J
       |b_n^sharp(a,Z_(n,a)(p))-b^sharp(a,Z_(n,a)(p))|^q
                                                   dp da ->0. (T14)

Equivalently this is strong value transfer on the CHANGING canonical
image `mu_(n,a)=(Z_(n,a))#(1_J dp)`. The limit image is supported on

    b^sharp(a,z) in {0,1}.                              (T15)

It does not follow that b is binary at ordinary Lebesgue centers. Filled
convex faces can support a smoothly changing mixture of opposite atoms.

## 6. Why this survives the generic capacity obstruction, and what does not

T14 is dimension- and order-independent because it uses the exact native
closed colour supports and convex equality. An arbitrary H1 center test
has neither property. CPO's generic cutoff examples therefore remain
valid. The representative b^sharp is an intrinsic representative fixed
by the actual mean and T4, even at points which may be H1-polar.

This value argument is insufficient for a singular matrix current. It
does not identify the trace of grad b, the trace of a nonlinear material
derivative, or the product of a cofactor matrix with Hessian b. The
continuity modulus in T9 can degenerate near changing normal faces.
Finite-stage derivatives may vanish on the original contacts while
off-contact face gradients persist in the limit. A kinetic or positive
matrix renormalization needs its own source-preserving face identity.

The concrete gain is that no generic contact-image density or generic
Sobolev capacity theorem is needed to pass the ACTUAL native label values
along this compatible canonical family. The remaining physical current
and communication obligations are unchanged.
