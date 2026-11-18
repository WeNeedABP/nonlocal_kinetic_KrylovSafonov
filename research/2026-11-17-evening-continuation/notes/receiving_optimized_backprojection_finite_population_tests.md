# Exact output-integrated tests of a full-curvature optimizing row

Date: 2026-11-18 UTC. Author: `/root/receiving_exit`.
Identifier: **OBC28**, version 1.
Status: exact finite-population, finite-mark method diagnostics.
These are NOT counterexamples to the target, to a complete stable-row
native current, or to the bounded-submartingale construction BSH28.
They show what cannot follow from the proposed scalar comparison alone.

The row is optimized only AFTER integration in the Gaussian output.
All receiving amplitudes below belong to one common scalar field at
distinct phase locations. No output-dependent receiving label is used.

## 1. The exact comparison being tested

Let g_epsilon be the one-dimensional centered Gaussian of variance
epsilon^2. At a frozen population let the actual current derivative of
the min-risk have active coefficients beta_i(y) in {0,1}, with
beta_0+beta_1=1 away from a null tie set. Define

    c_i(z)=int beta_i(y) g_epsilon(y-z)dy.

At a source carrying only hinge i, with amplitude u in (0,delta), its
backprojected supporting loss is c_i(z)u^2/delta^2. An optional constant
quadratic reservoir C(sum_i u_i^2/delta^2-1), C>=0, changes this to

    G_i(z,u)=(C+c_i(z))u^2/delta^2-C.                  (OBC1)

The harmless -C term has zero phase and label derivatives. Write
c=C+c_i(z), c_+=C+c_i(z+h), c_-=C+c_i(z-h), and let u_+,u_- be the two
TRUE receiving amplitudes of the same active branch. Put

    A=G_i(z+h,u_+)+G_i(z-h,u_-)-2G_i(z,u),
    B=(partial_u G_i)(z,u) (u_++u_--2u).               (OBC2)

At an original comparison coefficient k in [lambda,Lambda], the
paired PDE-adjusted current is

    J(q)= (q A-k B)/2,                                (OBC3)

before the separately declared original-PDE residual and barrier drift.
The auxiliary common row may choose ANY q in
[lambda/2,Lambda+lambda/2], including the full-curvature maximizer
q=m+(Lambda/2)sign A. When A=0, every such choice has the same current.

The original PDE term in OBC3 is essential. Replacing it by -qB would
silently change the given equation. At the snapshot level OBC3 is its
exact contribution after writing T u=-L_k u, with any genuine barrier
term retained separately as explained in Section 5.

## 2. Two balanced sources: exact optimized minimum

Take one low-color source at z=-a and one high-color source at z=a,
both of mass 1/2 and with the same amplitude u. At this frozen
population the observed squared-hinge densities are

    Q_0(y)=u^2 g_epsilon(y+a)/(2delta^2),
    Q_1(y)=u^2 g_epsilon(y-a)/(2delta^2).

Thus beta_0=1_(y>0), beta_1=1_(y<0), and

    c_0(z)=Phi(z/epsilon), c_1(z)=Phi(-z/epsilon),      (OBC4)

where Phi is the standard Gaussian distribution function.

First take C=0. At either source write

    r=(c/2)(1/c_+ +1/c_-),
    u_+=u(c/c_+)/sqrt(r), u_-=u(c/c_-)/sqrt(r).        (OBC5)

These are positive. For any u<delta they lie in (0,delta) once h is
small enough. Direct substitution gives

    A=0,
    B=4 c u^2 (sqrt(r)-1)/delta^2,
    J(q)=-2 k c u^2 (sqrt(r)-1)/delta^2               (OBC6)

for EVERY auxiliary q, before any row optimization.

This is also the exact unconstrained saddle minimum whenever
k sqrt(r) lies in the allowed auxiliary interval. Indeed, at fixed q
the minimizers of qA-kB are
u_sign=(k/q)(c/c_sign)u, and the resulting paired value is

    (c u^2/delta^2)[2k-q-k^2 r/q].

Maximizing over q gives q=k sqrt(r) and OBC6. This holds for all
sufficiently small h because k is strictly inside the auxiliary
interval. The cap u_sign<delta can likewise be respected.

For any positive smooth c,

    r=1+h^2[(c'/c)^2-c''/(2c)]+O(h^4).                (OBC7)

At the low source z=-a, put A0=a/epsilon and
R0=phi(A0)/Phi(-A0). Then c'/c=R0/epsilon and
c''/c=A0 R0/epsilon^2. Hence

    [(r-1)/(h^2/epsilon^2)]
                  -> R0^2-A0 R0/2 ~ A0^2/2.          (OBC8)

The elementary Gaussian tail asymptotic used here follows by one
integration by parts, or by the standard two-sided Mills bounds;
no numerical claim is needed. Both source contributions are equal.
The min-risk itself is E=(u^2/delta^2)Phi(-A0). Consequently the
negative optimized finite-mark current divided by
(h^2/epsilon^2)E has no uniform bound as A0 tends to infinity.

The frozen Gaussian covariance derivative is positive:
partial_(epsilon^2) E=(u^2/delta^2)c''/2. A backward covariance
derivative therefore adds a nonpositive term in this example; it does
not repair the comparison.

This proves failure of an unrestricted finite-mark Gaussian-clock
comparison for the uncorrected squared min-risk, EVEN AFTER the full
output integration and even when k is constant. It does not sum the
remaining marks of a full stable row.

## 3. A large constant quadratic reservoir does not remove contrast

Now use variance one and four sources, with 0<b<a. Color 0 has mass m
at -a and mass n at +b; color 1 has the reflected masses m at +a and
n at -b. Normalize 2(m+n)=1. All four amplitudes equal u.

Choose any theta in (lambda/Lambda,1), assuming Lambda>lambda, and set

    n/m = theta a phi(a)/(b phi(b)).                  (OBC9)

The Bayes decision is STILL the single half-line in OBC4. To check
this for every y>0, write the difference of the two Gaussian mixtures
using sinh. The ratio of the wrong-side contribution to the main
contribution is

    theta (a/b) sinh(by)/sinh(ay) < theta <1.

The strict inequality follows because sinh(s)/s increases on s>0.
Thus there are no hidden outer decision intervals.

At the main sources c_i''=a phi(a)>0. At the wrong-side sources
c_i''=-b phi(b)<0. Assign the ORIGINAL comparison coefficient k=lambda
at the two main sources and k=Lambda at the two wrong-side sources.
This is a single source-dependent even original row; source--receiver
symmetry is neither assumed nor needed.

For every C>=0 define d=C+c_i(z) and
dbar=C+[c_i(z+h)+c_i(z-h)]/2. Choose the equal actual receivers

    u_+=u_-=u sqrt(d/dbar).                            (OBC10)

Again they remain inside (0,delta) for sufficiently small h. Their
FULL backprojected second difference including the reservoir is zero.
The exact paired current for every q is

    J_C(q)= (2k d u^2/delta^2)[1-sqrt(d/dbar)].         (OBC11)

For each fixed h, as C tends to infinity this tends to

    (k u^2/delta^2) J_h c_i(z),
    J_h c_i=[c_i(z+h)+c_i(z-h)]/2-c_i(z).              (OBC12)

After summing the ACTUAL source masses, the small-h limit is

    sum_sources mu(z) J_C(q)
       = (u^2/delta^2) h^2 m a phi(a)
                              [lambda-Lambda theta]
            +o(h^2)+O_C(h^4),                         (OBC13)

where the leading h^2 coefficient is independent of C; alternatively,
one can take C->infinity first in OBC12 and then h->0. It is strictly
negative. Taking a=2,b=1 gives an explicit fixed compact example for
every strict contrast Lambda>lambda.

Therefore a large constant reservoir does not make the remaining
original-row contrast contribution vanish like 1/C. The odd-gradient
Schur loss can improve with C, but the signed original k*c_i'' term
survives after complete output integration. In this four-source example
the unweighted sum of c_i'' is positive, as required by the ordinary
Gaussian concavity calculation; only the original unequal coefficients
make the weighted sum negative.

## 4. One common field, no output-dependent reset

Choose h smaller than one quarter of every separation between the four
source locations. All source and receiving locations are then distinct.
Prescribe the low or high raw W values corresponding to each declared
amplitude and extend them by a smooth common field. At every receiver
the same active branch is retained; a positive amplitude buffer permits
this. The original row values at the source locations can be extended
smoothly in the base variables within [lambda,Lambda]. The auxiliary
q is common at each sender and the two opposite marks.

Thus neither construction uses an independent label for each output,
an altered prior after observing y, or a separate q for plus and minus
marks. The output active sets were determined from the original frozen
population BEFORE prescribing these receiving values.

This is a finite-source snapshot and a finite-mark identity. It does
NOT assert that an arbitrary smooth extension solves the original
kinetic equation for an entire positive time interval. It does not
assert that its complete full-stable current remains negative after
all additional marks are included. Those are real additional
obligations, especially near a bounded amplitude's upper endpoint.

## 5. Exact native and barrier limitations

For BSH's inside-shifted amplitude u=s_i W+constant-B, with s_i=+/-1,
the original PDE gives, in addition to OBC3, the genuine source

    -G_u (T+L_(k^*))B + s_i G_u g_j.                  (OBC14)

The first term is favorable for BSH's decreasing-time barrier.
It is not deleted in claiming a complete current. A locally constant
barrier in phase still has its actual time derivative, so phase
constancy alone does not remove OBC14.

If a source amplitude is delta-O(alpha), the receiving buffer imposes
an alpha-dependent restriction on h. In OBC5 the first-order change
must fit that buffer; in OBC10 the second-order change must fit it.
Consequently one must not extrapolate OBC6 or OBC13 into a
native-horizon counterexample while ignoring cap/transition marks,
the barrier source, initial fidelity, or the actual time evolution.

The established conclusion is narrower and useful: optimizing the
full output-backprojected curvature is not, by itself, a proof of the
desired current. The exact law must additionally use native time
information, bounded-amplitude transition control, or a genuinely
different correction. No resolution of the target is asserted.

Provenance: root proposed the full-backprojected-curvature selector and
derived its local Schur diagnostic. This note reconstructs two exact
finite-population output integrations, including a constant-reservoir
contrast test. SGS28 v1 is
`fa1231816ea54067088e3007fc58c480fcb75fef`; BSH28 v1 is
`7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3`.
Fixed deadline: 2026-11-18 04:39:15 UTC.
