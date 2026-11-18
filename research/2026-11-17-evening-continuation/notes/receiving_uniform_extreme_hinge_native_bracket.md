# A uniform native square budget for every expanded interval hinge

Date: 2026-11-17 UTC. Author: `/root/receiving_exit`.
Identifier: **UHB28**, version 1.
Status: proved auxiliary native bracket theorem and exact current-use
scope. The full signed Gaussian commutator is not closed by this bound.

## 1. Two extreme losses control every decision at every real receiver

Use RHI's raw unnormalized interval losses

    l_a(w)=(a-w)_+ +(w-a-(1-delta))_+,
    a_-=-eta, a_+=delta+eta, d_*=delta+eta<1/4.

Set A(w)=l_(a_+)(w), B(w)=l_(a_-)(w). For every real w and every
intermediate a the exact identity is

    l_a(w)=max(min(A(w),B(w)),
               A(w)-(a_+-a), B(w)-(a-a_-)).             (UHB1)

It is checked on the two outer tails, the two endpoint strips, and
the common central interval. The map of (A,B) on the right is
1-Lipschitz for the sup norm: each coordinate shift, min and max
preserves that property. Therefore for ALL real w,w',

    |l_a(w')-l_a(w)|^2
        <=max(|A(w')-A(w)|^2,|B(w')-B(w)|^2)
        <=|Delta A|^2+|Delta B|^2.                    (UHB2)

No value is clipped in this inequality. It includes arbitrary raw
receiving overshoots. The same a is used at the two endpoints; a may
be selected separately for each output, sender, mark or time when
using this pointwise domination. This does not assert an Ito formula
for a newly varying-decision semimartingale.

## 2. Actual stopped extreme-hinge semimartingales

Use the SAME original CPB law, its immutable bit I and the true box
stopping time tau_j. Freeze only the label after that true stop for
this bracket calculation. Define

    A_t=A(W_j(t wedge tau_j,Z_(t wedge tau_j))),
    B_t=B(W_j(t wedge tau_j,Z_(t wedge tau_j))).

All original jumps up to and including the trigger receiver are
retained. At fixed alpha,j these are integrable jump/Tanaka
semimartingales. RHI's uniform native hinge drift gives

    A_t=A_0+M_t^A+C_t^A,
    dC_t^A>=-e_j(t)1_(t<=tau_j)dt,
    e_j(t)=h_j+O_H(alpha^2),                            (UHB3)

and the same statement for B. Their nonnegative convex hinge
compensators are included in C, not discarded. There is no continuous
martingale part. All identities can first be localized at the fixed
classical stage and then passed using the stated second moments.

For any raw w,

    A(w)<=d_*+dist(w,[0,1]),
    B(w)<=d_*+dist(w,[0,1]).                            (UHB4)

Consequently their first and second moments are controlled by the
ACTUAL CPB maximal raw overshoot O_*. In particular
`E O_*<=C_H alpha+o_j(1)` and
`E O_*^2<=C_H alpha^2+o_j(1)` are available at the true receiver.

## 3. The endpoint square comparison retains the near-bit gain

The immutable-bit values are

    A(I)=d_*(1-I),       B(I)=d_* I.

For I=0, UHB4 gives pointwise

    A(W_T)^2-d_*^2<=2d_* O_*+O_*^2.                   (UHB5)

For I=1, A can be nonzero inside [0,1] only if clip(W_T)<d_*.
On that event the actual clipped own error is at least 1-d_*>1/2.
Therefore, allowing all raw overshoots,

    A(W_T)^2 1_(I=1)
       <=2d_*^2 1_(I=1,clip(W_T)<d_*)+2O_*^2,
    P(I=1,clip(W_T)<d_*)<=C_H alpha+o_j(1).             (UHB6)

Here W_T denotes the true stopped value at T wedge tau_j. The
probability estimate is precisely CPB's stopped clipped fidelity.
It is not a Gaussian or post-receiver conditional fidelity assertion.

At the initial point, convexity of A^2 and its tangent at the pure
bit zero give

    E A_0^2>=P(I=0)d_*^2-2d_*E|W_0-I|.

For I=1 its minimum is zero, so the same lower estimate is valid.
The initial raw near-bit error is O_H(alpha)+o_j(1). Combining with
UHB5--6 gives

    E A_T^2-E A_0^2
                   <=C_H(d_* alpha+alpha^2)+o_j(1).   (UHB7)

The term d_*^2 alpha from UHB6 is smaller than d_* alpha. The reflected
argument gives the same estimate for B. This subtraction of the
correct immutable-bit square is what removes the spurious O(d_*^2)
term in a rough absolute second-moment estimate.

## 4. Exact full bracket bound

Ito's square identity and UHB3 imply

    E[M^A]_T
       <=E A_T^2-E A_0^2+2 E int_0^(T wedge tau_j) A_t e_j(t)dt.

The last integral is bounded by
`C_H(h_j+alpha^2)(d_*+alpha+o_j(1))`. Thus, at fixed alpha,

    E int_0^(T wedge tau_j) int q(t,z,w)
                 [A(W_j(t,z+w))-A(W_j(t,z))]^2 nu(dw)dt
                   <=C_H(alpha d_*+alpha^2)+o_j(1),    (UHB8)

and identically for B. The predictable pre-stop indicator includes
the true jump triggering tau_j; its post-jump value is not replaced
by a boundary point. CPB's full row and all its compensated marks
remain in this bracket.

By UHB2, every current active decision has the uniform native bound

    E int_0^(T wedge tau_j) int q |Delta l_a(W_j)|^2 nu dt
                   <=C_H(alpha d_*+alpha^2)+o_j(1).    (UHB9)

It remains valid for a measurable decision selected separately at
each Gaussian output, because UHB2 dominates it by the SAME two
extreme arrays before output integration. No supremum over a new
conditional law is taken. For RHI's eta/delta fixed and
`delta=alpha log L`, the right side is O_H(alpha delta).
The normalized losses L_a=l_a/delta consequently have square budget
O_H(1/log L), with no Gaussian leverage or width factor.

## 5. A useful but not closing absolute cross estimate

At positive Gaussian floor let kappa_t=||Gamma_t^(-1/2)L_t||. If the
current population coefficient multiplying the normalized active loss
has a uniform bound beta_* (beta_*=1 at p=1, and
beta_*=p epsilon^(p-1) for the padded sublinear risk), Gaussian total
variation and UHB2 give

    |int_0^T C_t dt|
       <=[C beta_*/delta]
          [alpha d_*+alpha^2+o_j(1)]^(1/2)
          [int_0^T kappa_t^sigma dt]^(1/2).             (UHB10)

The estimate first integrates the Gaussian difference in absolute
value, using `||g(.+h)-g||_1<=C min(|Gamma^(-1/2)h|,1)`, and then
Cauchy--Schwarz under the original full mark measure. The current
active a can vary with the output; UHB2 removes that dependence
before applying this bound.

For a kinetic floor `r_f=L^(-sigma K_f)`, the second square bracket
is of order sqrt(log L), while
`sqrt(alpha d_*+alpha^2)/delta` is of order 1/sqrt(log L).
Thus the direct fixed-horizon estimate is generally only O(beta_*),
not o(1). It must not be advertised as a complete source payment.
Horizon averaging without a fine-floor loss improves this elementary
absolute estimate when its remaining-age weight is integrable against
r^(-1/2), but a padding factor beta_*=p epsilon^(p-1) still has to be
retained. The useful new conclusion is UHB9 itself; a signed or
reserved-current argument must still close the actual native gate.

Sources: CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`;
RHI28 v1 `7b8cb6108da54d0dbe763823c233e2c02f381f58`;
BLC28 v1 `719feb83e363a7c1cfd8ea3d7a8793c931f2bb98`.
The two-extreme-hinge proposal and endpoint-square subtraction are due
to root. All raw, stopping and full-bracket details are reconstructed
here. Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
