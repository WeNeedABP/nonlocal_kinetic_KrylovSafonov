# Centered convex regularizers preserve the raw optimizer moments

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **RRM32**, version 1.
Status: exact regularized-optimizer extension of RMO32. This does not
remove the regularizer from any current or boundary face.

Read dependencies: RMO32,
`receiving_subquadratic_raw_optimizer_and_endpoint_log_bound.md`, blob
`7b2db2463e6aa4e2fad6881c1396a8e98f831071`; HTF32,
`native_hinge_safe_row_tube_posterior_feedback.md`, blob
`8c359688b21e016dd83c601d166f294e15687eb4`; and CMM32 at its version
cited in RMO. All three complete sources were read.

## 1. Exact variational statement

Let mu be a live subprobability, K a probability observation density,
P=K*mu, and W the original raw value. Write

    A_a(W)=delta^(-1)dist(W,[a,a+1-delta]),
    ell_a=2^(Q-1) A_a^Q,  Q>=3 integer,
    a in J=[-eta,delta+eta],  delta in (0,1), eta>=0.

For each output y choose the minimizer of

    F_y(a)=int K(y-z)ell_a(W(z))mu(dz)+r(y)phi(a),   (RRM1)

where r(y)>=0 and phi is differentiable and convex, with a minimum
at delta/2. In particular

             (a-delta/2)phi'(a)>=0.                 (RRM2)

Existence follows from continuity on J; strict convexity of the penalty
is sufficient for uniqueness but is not needed by the estimate. Use
any measurable minimizing selection where one is available. The
statement is pointwise for every minimizer and does not rely on a
selection uniqueness argument.

At P(y)>0 set u=a_y/delta, p=Q-1 and

    Y=2^p[1_(W<a_y) A_(a_y)^p
                   -1_(W>a_y+1-delta) A_(a_y)^p].

The derivative of the REAL part of RRM1 is `(Q/delta)P E[Y|y]`.
At an interior minimizer therefore

    Q P E[Y|y]+delta r(y)phi'(a_y)=0.               (RRM3)

Let lambda(u,p) be the compensator constructed in RMO3, positive for
u>1/2 and negative for u<1/2. Equation RRM2 shows

                       lambda E[Y|y]<=0.           (RRM4)

At u=1/2 the derivative of phi vanishes and RRM3 gives E Y=0. At
the lower endpoint u=-eta/delta<=0, the derivative of F_y is
nonnegative and phi'<=0; hence E Y>=0 and RRM4 follows. At the upper
endpoint u=1+eta/delta>=1 the derivative is nonpositive and phi'>=0,
so E Y<=0. Outputs with P=0 contribute no real moment. No bound on
r/P is needed.

For HTF's exact penalty
`r=epsilon_o R`, `phi=1+[(a-delta/2)/delta]^2`, RRM3 becomes

    Q P E[Y|y]+2 epsilon_o R(y)(u-1/2)=0.            (RRM5)

Thus its first-order residual is explicit and favorable for this
moment inequality, even if R/P is very large.

## 2. Uniform moments below two

Let O=dist(W,[0,1]), fix 1<r0<2, and assume the unconditional moments

    int O^k dmu<=(C_m alpha k)^k,
                       1<=k<=ceil(r0(Q-1)).         (RRM6)

RMO's pointwise compensated-power inequality holds for every a and
every raw W. Combining it with RRM4, integrating first the posterior
and then the output, gives exactly

    int P E|Y|^r0 <=2 int (1+C_(r0) O/delta)^(r0 p)dmu. (RRM7)

The normalized observation returns the SAME unconditional raw moment
law. Its constant term is at most one because mu is a subprobability.
If n=ceil(r0 p) and
`e C_(r0) C_m alpha n/delta<=1/2`, the finite binomial estimate gives

                         int P E|Y|^r0<=4.          (RRM8)

Consequently for every fixed 1<s<2, choose s<r0<2 and then Q large
enough that `sQ/(Q-1)<=r0`. Since
`ell_(a_y)=(1/2)|Y|^(Q/(Q-1))`,

    int dy int mu(dz)K(y-z)ell_(a_y)(W(z))^s<=C_s.  (RRM9)

The constants do not depend on the penalty amplitude r(y), the ratio
R/P, or eta/delta. The native schedule `Q~c log(1/alpha)` and
`delta=D alpha log(1/alpha)` works for c/D sufficiently small as in
RMO. No conditional raw moment assumption was introduced.

The real first-variation source has the same Holder bound as in CMM
once its real risk is bounded. Indeed optimality and
`phi(a_y)>=phi(delta/2)` imply pointwise

    int K ell_(a_y) dmu <=int K ell_(delta/2) dmu.

Hence the centered-decision moment bound gives real integrated risk
at most one under CMM's small c/D condition. Thus
`int 2^(Q-1) A_(a_y)^(Q-1) K dmu dy<=2`, and the raw source error
has the same `2Q/delta` factor. This is the real loss only.

## 3. What this does not change

The total minimized functional includes the penalty. Its time, age,
transport, and endpoint contributions must still be computed on the
external reference R and retained once. RRM proves no cancellation of
those terms and no endpoint absorption. An endpoint estimate for the
REAL loss can use RRM9 for absolute integrability or a tail bound, but
nonnegativity of a full decision-regret identity belongs to the TOTAL
candidate functional unless the explicit penalty endpoint is separated.

The raw L2 countercalibration of CMM is not contradicted: the estimates
hold at every fixed exponent below two and constants deteriorate at
two. A vanishing positive centered penalty can approach the CMM raw
optimizer, so one cannot infer a penalty-uniform endpoint L2 theorem.
