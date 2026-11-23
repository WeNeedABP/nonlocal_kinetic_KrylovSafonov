# Power normalization and the scale of a selected raw gain

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **PNC37**.
Status: exact normalization and parameter calculations; no complete
physical projection or copy estimate is asserted.

## 1. Exact sources and the question

This note reads IPF35,
`../../2026-11-22-rigorous-transfer/notes/contact_intermediate_power_base_complete_finite_current.md`,
exact `70e26e371c0f9e102cdb6995ff78046a0bc8a26f`, and its matching
audit `e6c6f608ad3b0cdbf485434f654274cbfa738f37`; EFS35,
`../../2026-11-22-rigorous-transfer/notes/contact_entropy_floor_sublinear_power_current.md`,
exact `f2666506fbfa5da5452349a1b9bd1f551245c013`, and its audit
`5d82b07fca7a939065f5ade320ab3c9e2649c60f`; and SNC35, exact
`fb5d5674a96b778e0dcd54c32e63c3d73dc2d692`. The complete texts
and the two matching audits were read for this calculation.

The new question comes from SCG37 version 2,
`challenge_selected_raw_gaussian_covariance_boundary.md`, exact
`5440ddc725174715f9e91f891ca74f6356a6e9a2`:
can a small power parameter supply a genuinely small coefficient
in front of its paid signed covariance boundary?

SCG controls a signed auxiliary-amplitude cross-gradient by
`(Q/kappa_h) int G dmu`. Here G is the gain of the ACTUAL raw
optimizer over its strict interior comparison row. A small
coefficient in a physical representation could make this useful.
Rescaling both the adverse term and G does not supply that coefficient.

## 2. Exact homogeneity of the raw optimization problem

At one legal fixed stage and source, let

    V(A)=sup {int r A dm: 0<=r<=Q, int r d dm<=c},
    G(A)=V(A)-int r_0 A dm,
    e=A-lambda d.                                      (P1)

The source set, d, c and strict comparison row r_0 are fixed.
For every scalar alpha>0, independent of the controlled mark,

    V(alpha A)=alpha V(A),
    G(alpha A)=alpha G(A),
    lambda_(alpha A)=alpha lambda_A,
    e_(alpha A)=alpha e_A.                             (P2)

An optimizer for A remains an optimizer for alpha A; the dual
formula and complementary slackness prove the multiplier choice
in P2, including a nonunique optimizer or dual. No uniqueness is
asserted or needed. Use the SAME scalar alpha at every source in
the following Gaussian posterior covariance identity from SCG:

    Cov_C(r,alpha e)=alpha Cov_C(r,e).                 (P3)

Consequently its estimate after normalization is still

    |signed boundary for alpha e|
                <=(Q/kappa_h) int alpha G dmu.        (P4)

There is no improved factor alpha relative to the available gain.

In particular, for a scalar increasing transformation Phi of a
positive complete objective J, its first variation at a fixed
state is Phi'(J) times the original first variation. If Phi is
applied OUTSIDE all declared observer/terminal/amplitude averages,
this factor is common to all sources and marks, and P2 applies.
For Phi(J)=J^theta it is theta J^(theta-1), not just theta.
The time chain rule has the same factor. Thus a small chain-rule
coefficient is not by itself a spare multiplier of SCG's cost.

Applying Phi separately INSIDE the observer average is different:
it reweights conditional raw tests and generally changes the raw
optimization problem. The actual law must then be reconstructed;
P2 does not identify it with the original law. Likewise an added
baseline has its own raw variation unless it is truly constant.

## 3. The intermediate base: a nonvanishing gap but a small reserve

IPF fixes r>1, c>r, 0<p<1/2 and

    a=c-r, k=r+a/p, kp=a+rp.

For saturated disjoint colors, at a completely mixed balanced
observation of total mass one, its N and baseline U_c are

    N=2^(1-p), U_c=1, Z=N-U_c=2^(1-p)-1 ->1.          (P5)

The same limiting nonvanishing gap occurs for any fixed positive
Gaussian observing two positive saturated color masses: both
posterior color probabilities are strictly positive, and dominated
convergence sends their p-powers to one. This is a fixed-prior
normalization check, not a native history construction.

The exact generic source condition is kp>=1. With r,c fixed and
p tending to zero, this requires a>=1. The two colored source
coefficients k T_i have kp of order one, despite T_i containing p.
Thus the scalar field derivative does not have a remaining small p.

The IPF formal local rare-posterior reserve is exactly

    Delta_rare=(kp-1)/(k-1)
      =p(a-1+rp)/(a+(r-1)p).                         (P6)

It is O(p) when a>1, and O(p^2) when a=1. Its balanced calibration
also shrinks at fixed r,c:

    Delta_bal=1-k^2(1-p)/
                       [k(k-1)+r(r-1)(1-p)/p],
    Delta_bal/p -> [a^2-a+r(r-1)]/a^2.              (P7)

These are only the formal local scalar calibrations declared in
IPF, not a finite-Gaussian current theorem. They show why its
balanced calculation cannot furnish an order-one uniform reserve
as p tends to zero. Taking r or c to depend on p changes the source
cost and must be analyzed separately. The favorable exact identity
`partial_p log R_i=-KL(Q_i||Q_r)` remains valid, but does not itself
identify the selected SCG cross-gradient with that KL derivative.

## 4. EFS has a real absolute sublinear cost, with a separate copy gate

At fixed p>0 and on the entropy floor E>=exp(-L_0 k), EFS proves
the full adverse PHYSICAL current is bounded below by

    -C_(p,L_0) kappa^sigma k^(1-sigma/2) E.           (P8)

Set F=E^(1/(kp)). Its contribution to the derivative of F is

    -[C_(p,L_0)/p] kappa^sigma k^(-sigma/2) F.       (P9)

This is a genuine small absolute coefficient at fixed p,L_0.
The exact scalar source becomes -2C/H. At a fixed positive coarse
entropy E(0)>=e_*, F(0) tends to one, while at the stopped floor
F=exp(-L_0/p). Thus this normalization does not erase the coarse
gap. SNC retains both endpoints and its legal H-then-k ordering.

However the available copy bound in EFS is C k E/tau. Under the
same normalization it remains C F/(p tau), of order one in k.
EFS contains no small copy factor, and its constants are explicitly
not uniform as p tends to zero. The stronger requirement in SNC
is a complete loss gamma(k) with gamma(k)log(1+k)/k tending to zero.

The successful physical estimate P9 and the invariant gain ratio
P4 concern different comparisons. P9 is proved by all-mark scalar
completion and tilted moments. It does not produce a small factor
in front of SCG's signed boundary relative to the SAME raw gain.

## 5. Surviving proof obligation

Neither IPF nor EFS presently supplies the missing physical
representation with a tunable small multiplier against selected
gain. A valid continuation could still discover such a factor in
the complete current before normalization, or pay EFS's actual
copy by a different positive reserve. It must keep the actual
averaged raw test fixed, retain changed-law qualifications, and
include the entropy-floor or cap/amplitude boundary. No negative
conclusion about such a future representation is proved here.
