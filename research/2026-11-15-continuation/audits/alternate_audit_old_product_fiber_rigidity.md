# Independent audit: old product fibers and measurable label rigidity

Date: 2026-11-15 UTC. Auditor: /root/independent_route.
Abbreviation: **OPA**, version 1.
Verdict: **CHECKED auxiliary result**, at the exact law and strip stated in
OPF. No proof gap was found in its moment ellipticity or direct measurable
label rigidity argument. This does not upgrade the unrestricted target.

## 1. Exact review boundary

Read in full and checked against the following file bytes:

- OPF, `../notes/spatial_old_product_fibers_force_moment_ellipticity_and_label_rigidity.md`,
  blob `c4d9f88a7c9c197923d7311e15b0b13fe8a15364`.
- RVP, `../../2026-11-14-continuation/notes/real_line_singular_carrier_persists_from_full_product_sources.md`,
  blob `84fecb4a1221fbe7e15d40527bbe12e2fd4581a1`.
- RFD, `../../2026-11-14-continuation/notes/the_existing_singular_carrier_can_have_exact_velocity_fiber_dispersion.md`,
  blob `01247222d44e74581368a4be0da26e4e6631f58d`.
- RLO, `../../2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md`,
  blob `26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`.

The inherited existence/singularity construction behind RLO1 is an input.
This audit checks its use, not the older lacunary invariant-measure proof.
The optional CAO implication is not needed for OPF Section 5; its external
elliptic-adjoint theorem was not independently reread in this audit.
Accordingly the CHECKED verdict here rests on OPF's elementary direct
argument for the rigidity assertion, not on the optional CAO paragraph.

## 2. Exact inherited experiment and conditional branch densities

RVP7 supplies a birth variable S independent of the entire Y path and of
V_*. Conditional on (S=s,Y), the law of V_* is still r(v)dv. The fixed
row, actual full jump law and initial integer translation are unchanged.
No Markov selection, conditioning on a future survival event, or new
post-birth source is introduced in OPF.

The branch identity was recomputed. With h_s=T-s, h=T-t and a=h_s-h,

    K(v)=k  iff  U+(k-1)P < h_s v <= U+kP.

Substituting v=(B_t+Pk-x)/h gives exactly

    -1 < [h_s(B_t-x)/h-U]/P + (a/h)k <= 0.

Thus the admissible indices occupy one half-open interval of length
h/a. The OPF2 strip has 0<delta<=a<=h/2. There are at least two
consecutive indices and at most h/a+1 indices, including integer-length
endpoint cases. On each branch the initial-velocity-to-position slope
is -h, which gives the factor 1/h in OPF7. The branch endpoints do not
alter any density assertion. In particular the upper bound

    p_{s,Y} <= ||r||_infinity (1/a+1/h)

is correct before path averaging and is uniform on the stated strip.

## 3. Bounded-path event and local matrix lower bound

The path event used for the lower bound is an event of the original Y
experiment. The stable upper maximal estimate RLO5 applies to the
inherited law with its original truncation convention. It requires no
first moment of the large marks. Taking one finite clock horizon L and
then R large gives probability at least one half simultaneously for the
allowed s,t.

The deterministic stochastic-integration-by-parts identity is correct:

    A_t = (Y_{q_s(t)}-U)/h(t)
          - integral_s^t (Y_{q_s(u)}-U)h(u)^(-2)du.

Indeed d(1/h)=h^(-2)dt. This identity is valid for a semimartingale Y
without bounded variation, and its deterministic integrand makes A_t
a measurable function of the complete path used in the disintegration.
On the event sup|Y-U|<=R it gives |A_t|<=2R/h_min.

The explicit K_0 in OPF is an upper bound: the branch inequality gives
|k|<=(h/a)(1+|C_x|), and the displayed B_t,U,h_s estimates control
C_x uniformly on each fixed spatial box. Hence the two adjacent
admissible velocity nodes are both bounded, while their separation is
P/h>=P/h_max.

For their Gram matrix, determinant=(z_1-z_0)^2 and
trace=2+z_0^2+z_1^2. For a positive 2x2 matrix,
lambda_min=det/lambda_max>=det/trace. This is precisely OPF13, with no
reversal of the determinant/trace inequality. The receiver lower bound
on a compact interval and the Gaussian's compact lower bound give
M_{s,Y}>=c_0 I on the path event. Averaging supplies

    M_s >= (c_0/2) I,
    c_0/2 <= p_s <= C_p.

Dividing by the ACTUAL spatial density therefore gives
A_s=M_s/p_s>=(c_0/(2C_p))I. The upper conditional matrix bound follows
from boundedness of exp(-v^2)(1+v^2). This argument supplies a local
uniform matrix lower bound on an open spacetime rectangle; it is
strictly stronger there than an unweighted covariance lower bound
with possibly unbounded conditional mean.

The constants legitimately depend on the old-source strip, receiver,
period, spatial box and inherited upper parameters. They are not stated
to be universal for the native research family. Positive finite cohort
mixtures preserve both inequalities before normalization. The bounded
positive endpoint/path weight extensions preserve the branch argument
with exactly the stated lower/upper weight factors; these extensions
by themselves do not supply new generator/current identities.

## 4. Sliding-overlap and null-set audit

The measurable interval lemma OPF17 is valid. For almost every v in A,
F is almost everywhere equal to F(v) on v+Q. For any two good v,w
whose difference is shorter than |Q|, these intervals overlap in
positive measure, so their constants agree. A finite chain through
good points of the connected interval A propagates the equality to
all good v. The convolution 1_A*1_Q is positive throughout A+Q;
integrating the original identity proves the almost-everywhere
constant assertion on A+Q as well. No continuity of F is used.

OPF18 implies that any extra randomness in I disappears when
conditioning on (S,Y,V_*). One precise way to see this is to integrate
E[(I-theta(t,X_t))^2 | S,Y,V_*] over t. The result is zero. Conditional
variance is bounded by each such squared distance to a measurable
function, so that variance vanishes. Conditional expectation supplies
F_{s,Y}(v), and Fubini gives OPF19 for almost every conditioned pair.

For such a fixed pair, the constants satisfy

    D=P/h_s, q(t)=P/h(t)=D+e(t),
    0<e_-<e_+<=D/2, e_-+e_+<D.

The strict final inequality follows from t_0<t_1 even if e_+=D/2.
For v in A_k=(b+(k-1)D,b+kD-e_+), all t in J satisfy

    v in I_k,   v+q(t) in I_{k+1},
    X_t(v+q(t))=X_t(v).

The transformation (t,v)->(t,v+q(t)) preserves product null sets by
Fubini and translation invariance in v. The change t->q(t) is a
C1 diffeomorphism with derivative bounded above and below on J.
It therefore preserves the relevant null sets in the subsequent
change of variables. OPF22 is justified for almost every (v,q), not
merely along a potentially exceptional curve.

The sliding lemma makes F constant on A_k and on

    B_k=(b+kD+e_-, b+(k+1)D).

B_k overlaps A_{k+1} in length D-e_--e_+>0, so every integer k has
the same constant. In each cell (b+kD,b+(k+1)D), A_{k+1} covers the
left portion and B_k covers the right portion, with positive overlap.
Thus these intervals cover the real line up to their countable
endpoints. The conclusion F=c(s,Y) almost everywhere is correct.

Finally, r>0 almost everywhere and the finite branch cover imply
p_{s,Y}(t,x)>0 for almost every x at each admissible t. The null sets
where branch densities sample a null version of r remain null in x,
by the affine branch maps and their countable union. Thus OPF19
forces theta(t,x)=c(s,Y) for almost every (t,x). Integrating against
one fixed probability density on one finite spacetime rectangle shows
that c(s,Y) is the same constant for almost every pair. This is a
valid comparison of conditioned paths because theta is ONE common
Borel decoder. The argument does not compare different decoders.

## 5. What is and is not established

OPF proves two statements for the SAME inherited RVP law: local
uniform Gaussian-weighted moment ellipticity on its old-source strip,
and absence of every nontrivial immutable bit decoded from physical
position in ordinary occupation on that strip. The direct bit proof
uses the continuum of exact same-output shifts in the independent
initial velocity coordinate. It neither asserts a velocity density nor
conflicts with RVP's outgoing singular carrier.

The proof supplies no quantitative stability rate for nearly immutable
bits, and no representation or trace transfer for the synchronized
native classical failure family. These are exact remaining obligations,
not errors in the stated auxiliary result. An attempted application
would need to exhibit the same independent product coordinate and
time-varying branch identities, or replace them with a quantitatively
controlled actual-law mechanism. This audit does not certify either.
