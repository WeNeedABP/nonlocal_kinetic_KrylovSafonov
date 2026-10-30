# The remaining outflow extension for the raw Cauchy classical estimate

Date: 2026-10-30. Author: `/root/receiver_trace`.
Status: exact bounded probabilistic extension proved; classical
approximation interface OPEN. This note does not upgrade CRH's
compact-time conclusion.

Sources:

* CRH, `trace_cauchy_raw_reciprocal_interior_holder.md`,
  `6625bcf793e63f5a8983f6f703e3dc962cf0ff08`;
* SCH, `trace_sparse_spectrum_holder_class.md`,
  `58f34d7791c9500987326f5bbebd7ad78efa8765`;
* the actual target construction CFU/BCS at the hashes listed there.

## CEO1. Why the boundary is an outflow boundary

CRH uses new time s=x, new position y=t and positive velocity r=1/v.
The original final-time edge t=1 becomes y=1. Fix a reciprocal cone
K=(r_-,r_+) compactly contained in (0,infinity). For the backward
target process, started at (s,y,r),

    dY_u=-R_u du,

while its clock is s-u and its velocity has the corresponding target
increment-even row. Up to first exit from K, Y is strictly decreasing.
It therefore cannot cross y=1 when started at y<1. This is the
specific geometric feature absent from an arbitrary spatial boundary.

Choose a fixed new-time slab `[s0,s0+T]` and an original-time range
`b<=y<1`, with `b-r_+ T>0`. All such stopped backward paths stay in
the original spatially swapped receiving domain until their velocity
exit or the new initial time s0. The lower y margin, unlike the upper
margin 1-y, can be kept fixed.

## CEO2. A bounded extension that agrees exactly with the classical field

Let u be CRH's transformed, velocity-cutoff original classical field.
On the live cone and original half-strip it satisfies

    (partial_s+r partial_y)u=L_a u+F,
    F=B u+g.

For each individual classical field, F is bounded on a fixed compact
new-time/lower-y slab and a slightly larger reciprocal cone, including
the original endpoint y=1 by the retained classical compact bounds.
CRH3 bounds its size by a logarithm of a larger velocity Holder norm;
that logarithm is the term one ultimately wants to absorb.

Retain u's bounded values as initial data at s0 and as receiving
data when the velocity leaves K. Extend those data and F boundedly
to y>=1 and to any unused lower y values, keeping their suprema.
The extensions can be arbitrary; no smoothness at y=1 is claimed.

For an initial point `(s,y,r)` with r in K, run the actual target
backward law and stop at

    tau=(s-s0) wedge inf{u:R_u notin K}.

Define E(s,y,r) as the expectation of the prescribed initial or
velocity-exit datum at tau, plus the integral of F along the stopped
path. Keep the ACTUAL velocity overshoot in the exit datum. Define
E outside K to be that prescribed receiving datum. Then

    |E|<=||data||infinity+T||F||infinity.               (CEO2.1)

For `s0<=s<=s0+T`, `b<=y<1` and r in K, the preceding monotonicity
ensures every sampled point before exit, and the position at the
exit jump, has y<1 and remains above the fixed lower margin. Thus
only the original, unextended data are sampled. Conditional Dynkin
for the original classical u stopped strictly inside K, followed
by localization and bounded convergence with the retained exit
overshoot, gives

    E(s,y,r)=u(s,y,r).                                 (CEO2.2)

This is an exact bounded probabilistic extension across the spatial
edge y=1. It does not require any reciprocal path-law equivalence.
The well-posed target law is sufficient; uniqueness of an original
raw reciprocal law is irrelevant here.

## CEO3. The precise unfilled interface

The audited SCH theorem is a theorem for ORIGINAL CLASSICAL fields.
The bounded Dirichlet expectation E above has not yet been shown to
lie in that class, or to be a limit to which SCH applies with the
same source norm. It would be enough to prove the following concrete
approximation statement.

On compact new-time intervals buffered after s0 and velocity cones
K1 compactly contained in K, approximate E by bounded classical
fields E_n satisfying target equations whose coefficients retain
the SCH Fourier total-variation and digit-support bounds, with

    sup_n ||E_n||infinity <=C(||data||infinity+T||F||infinity),
    sup_n ||source_n||infinity <=C||F||infinity,

on a full spatial neighborhood of y=1, and with E_n converging to
E at the required interior points. Receiving-data bounds must be
kept on the whole velocity line; no large penalty source may leak
into the cone on which SCH is applied.

There is a concrete construction to test: smooth finite Fourier
heads and smooth approximations of the bounded initial, source and
velocity-boundary data, followed by a killed-positive-velocity
semigroup or smooth exterior killing penalization. Each finite
coefficient remains in SCH. What is not yet paid is the classical
interior construction with its uniform source/receiving bounds and
its convergence to the stopped expectation, including exit overshoots
and possible boundary touches. Terminal nonatoms alone do not prove
continuity of a velocity-exit functional. A bare appeal to bounded
data semigroup regularity would also be circular unless independently
constructed or proved by these approximations.

If this approximation is established, SCH would give a Holder bound
for E on spatial neighborhoods crossing y=1 with constants independent
of the original distance 1-y. CEO2.2 would transfer it to u. The
same logarithmic comparison and explicit nested-box absorption as
CRH3--5 could then eliminate the individual larger Holder norm and
produce the missing uniform final-time version for the raw Cauchy
proper class. Until that gate is paid, only CRH's compact-original-
time theorem is established.

The next executable action is therefore to build and verify this
specific killed-semigroup classical approximation, rather than to
repeat the already paid pathwise reciprocal likelihood argument.
