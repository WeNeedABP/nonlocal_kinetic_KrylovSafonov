# A native interval Bayes risk: exact faces and the live receiving term

Date: 2026-11-17 UTC. Author: `/root/receiving_exit`.
Identifier: **BIR28**, version 2.
Status: complete static Bayes-risk and source-calculus lemmas in the
stated smooth/positive-floor scope. The complete Gaussian current and
its shifted live gradient are open. This is not a resolution of the
authoritative Holder target.

## 1. One actual label measure and a convex interval loss

Let an actual finite phase/label measure mu have mass m<=1 and carry
one bounded live label 0<=F<=1. The observation uses the SAME independent
Gaussian as the inherited GEC/GMC family. Write mu_y for its unnormalized
posterior label measure and P(y)=mu_y(1). No conditional population is
renormalized during its evolution.

Fix 0<delta<1 and r=1-delta. For a in [0,delta] set

    l_a(f)=(a-f)_+ +(f-a-r)_+,
    L_a(f)=l_a(f)/delta.                                  (BIR1)

For f in [0,1], 0<=L_a(f)<=1. Each loss is convex in f and
1/delta-Lipschitz. Define

    B_delta(mu_y)=inf_(0<=a<=delta) mu_y(l_a),
    b_y=B_delta(mu_y)/(delta P(y)),
    R_(p,delta)(y)=P(y)b_y^p,       0<p<1.                 (BIR2)

Zero parent mass contributes zero. B_delta and its normalized version
B_delta/delta are nonnegative, monotone, concave and degree one in the
positive label measure. The powered perspective R_(p,delta) has the
same properties: the perspective of x^p is concave and increasing.
There is no positive part of a difference of two entropies here.

If the label is an immutable bit, direct minimization of
`a P_0+(delta-a)P_1` gives

    B_delta=delta min(P_0,P_1),
    R_(p,delta)=P^(1-p) min(P_0,P_1)^p.                  (BIR3)

If the essential label support lies in an interval of length at most
1-delta, B_delta is zero. An interval of that length containing a subset
of [0,1] can always be chosen with left endpoint in [0,delta].

## 2. Exact quantile representation

For a probability law nu on [0,1], let Q(t) be a generalized increasing
quantile. Then

    B_delta(nu)
       =int_0^(1/2) [Q(1-t)-Q(t)-(1-delta)]_+ dt.       (BIR4)

The choice of quantile values at their countably many discontinuities
does not affect the integral. To verify the formula, write the loss for
an arbitrary interval [a,a+r] as the sum of its lower and upper tail
areas. Its convex derivative in a is the lower-tail mass minus the
upper-tail mass; at an optimum these are balanced, with the necessary
fraction of a boundary atom included. If the common tail mass is q,
the loss equals

    int_0^q [Q(1-t)-Q(t)-r] dt.

The integrand is decreasing in t. A balanced minimizing interval
therefore chooses precisely its positive portion, with an arbitrary
fraction at a zero. This proves BIR4, including the cases of boundary
minimizers a=0 or a=delta. It also describes the possible nonuniqueness
of an active interval; no unique quantile is presumed.

For fixed label weights, the unpowered B_delta is convex as a function
of the vector of label values: the loss is jointly convex in that
vector and the common interval endpoint a, and partial minimization
preserves convexity. This fact does not make its p-th power convex
when p<1.

## 3. Native coarse face and a polynomial-log fine face

Let the same actual joint law carry the original immutable bit I and
suppose `e_F=int |F-I|dmu`. The Lipschitz property of every loss gives
pointwise in the output

    |B_delta(mu_y^F)-B_delta(mu_y^I)|
          <=int |F-I|dmu_y.

For 0<p<1, |x^p-y^p|<=|x-y|^p. Holder under the SAME parent density
then proves

    |E_(p,delta)(F)-E_(p,delta)(I)|
          <=m^(1-p)(e_F/delta)^p,                     (BIR5)
    E_(p,delta)=int R_(p,delta)(y)dy.

At the initial coarse Gaussian face, the inherited fixed positive
compact original color cores give E_(p,delta)(I)>=c_p>0. With native
e_F=O(alpha) and delta=c alpha log L, L=log(1/alpha), the error in
BIR5 is O_p((log L)^(-p)). Thus the actual live-label coarse face
stays positive for each fixed p. This uses fixed initial priors only.

For the fine face, retain the exact same-time sharp modulus on the
true classical box. Given an output y, call a latent point good if it
is in that box and its standard Gaussian noise coordinate has norm
at most M. Any two good latent points have kinetic distance at most
C R M, where R is the actual Gaussian velocity scale; all structural
covariance-amplitude constants are included in C. Consequently their
F values have diameter at most

    (1+C_0 alpha)(C R M)^alpha+2e_j.

Suppose this is at most 1-d with d>delta. Choose an interval of length
1-delta containing the good label values. Its loss vanishes on all
those values and is at most delta on every other bounded label.
The optimal risk is therefore at most delta times the BAD posterior
mass. Integration uses the true Gaussian marginal, not a conditional
tail estimate, and gives

    E_(p,delta)^fine
       <=m^(1-p)[C m exp(-c M^2)+e_box]^p.             (BIR6)

Here e_box is the actual exceptional/frozen-after-box mass. True exits
are not changed to boundary values. The actual classical and box limits
are taken at fixed alpha, delta, p, M and positive Gaussian floor.

For example choose R_f=L^(-K_f), M^2=B log L, and
`delta=c_1 alpha log L` with c_1 sufficiently below K_f. Then
log M=o(log L), the required diameter gap holds after the fixed-alpha
classical limit, and BIR6 is at most C_p L^(-c Bp), with B as large a
fixed structural number as needed. Increasing B changes only log M
at lower order. This fine face can beat an integrating factor
L^(sigma K_f gamma) if a COMPLETE current with gamma=C_*p<1 and a
paid source were independently proved. That current is not established
by the face argument.

## 4. Exact supporting loss and the actual live jump correction

At an output with b_y>0 choose any active interval a_y. The supporting
loss for the powered perspective is

    mathcal L_y(f)=(1-p)b_y^p+beta_y L_(a_y)(f),
    beta_y=p b_y^(p-1).                                (BIR7)

Its integral against the actual posterior is R_(p,delta)(y).
At differentiability points it is the actual first variation. At a
nonunique optimum it is a valid supergradient; choosing such a
supergradient does not by itself justify dropping nonsmooth chain
terms in an evolving current.

For the following exact identity, first work with finite mark annuli,
positive output/variance floors, a smooth convex approximation to the
hinge, and a unique smooth active interval (a small strictly convex
penalty in a is one way to obtain this). Alternatively apply it wherever
the envelope is differentiable and all displayed pairings are integrable.
When such a penalty is used, it is included in the regularized loss
itself, and hence in its risk and supporting loss. Computing a penalized
minimum while retaining the unpenalized BIR7 would be inconsistent.
Since the added penalty is independent of f, the label derivative and
the cancellation in BIR8 are unaffected; its supporting constant is
retained until the regularization is removed.
Let f be the actual sender label and g=f+D the actual receiver label
on one original physical mark. In free coordinates the mark shifts
the output by h. Write s=y and t=y+h. The native generator correction,
after retaining the signed semimartingale drift separately, is exactly

    mathcal L_t(f+D)-mathcal L_t(f)-D mathcal L'_s(f)
      = beta_t [L_(a_t)(f+D)-L_(a_t)(f)-D L'_(a_t)(f)]
         +D[beta_t L'_(a_t)(f)-beta_s L'_(a_s)(f)].      (BIR8)

This is integrated against the original sender phase/label measure,
its original Gaussian kernel and its actual q(z,w)nu(dw). The first
term is a NONNEGATIVE true receiving convex remainder. The second
term is the shifted active-loss gradient and remains signed. The
separate drift is

    int beta_y L'_(a_y)(f) b_F dmu_y dy.                (BIR9)

These are statements about the same original law. The receiving
posterior is not refitted, and f+D is not replaced by a threshold.
In the nonsmooth hinge limit, the corresponding convex/Tanaka
remainder must be retained literally. Establishing the full limit
requires controlling every signed term in BIR8; it is not supplied
by the static faces.

The normalized posterior Bregman divergence also has an exact split.
For two posterior states S,T with risks b_s,b_t and active losses
L_(a_s),L_(a_t),

    B_g(S,T)=B_power(b_s,b_t)
                +p b_t^(p-1)[E_S L_(a_t)-b_s],        (BIR10)
    B_power=b_t^p+p b_t^(p-1)(b_s-b_t)-b_s^p.

Both terms are nonnegative. The last bracket is the actual excess
risk of using T's optimal interval on S's posterior. It is a potential
reserve for the changing active interval. It is not a receiving
normalization or an independent posterior law.

## 5. The unresolved current is narrower than a generic mass estimate

BIR8 shows why convexity of the hinge alone is insufficient. Its
positive receiving remainder does not automatically pay the signed
difference of beta times active gradients. At p<1, beta diverges as
b tends to zero. BIR5, a bound on endpoint functional differences,
cannot be integrated as a bound on the total signed source. RAC28
already excludes a generic mass-power aggregation argument.

There are two new pieces of structure to test: the excess-decision
risk in BIR10, and the fact that the SAME common field determines all
active losses in BIR8. A complete estimate must use them with the
actual full even row, including all small marks, overshoots and true
sinks. It must also pay the envelope curvature associated with a
changing optimizer under the backward Gaussian covariance. No such
estimate is asserted here.

For comparison, replacing the hinge by its q-th power and taking a
p-th power of its Bayes risk produces a convex function of the vector
of labels only in the appropriate norm-power range qp>=1. This useful
convexity does not in itself preserve the frozen Gaussian Fisher
reserve. At the critical norm power qp=1, a common translation or
optimal label adjustment can consume that reserve. Any use of this
variant still needs a complete current and its own clock calculation.

## Provenance and scope

The interval-risk proposal was reached independently by root and
receiving_exit during this window. BIR1--10 are derived here from
convexity, quantiles and the same-sender generator identity. Native
coarse cores, sharp modulus and true-box limits are those of CPB v2
`9c264371414cff9e6206dfe9c9abb6c36147c00d` and GEC27 v1
`7adf0764a24d1fc4ee58d9aa92308c91dd8d2b50`. The live correction uses
exactly the GMC28 source orientation, `84384f4090d427bf3c7e03e29db0a94ea8959f01`.
RAC28 is `52f50677d54392159186a21ec925c4d30cadb197`.

Version 2 makes the independent product_current audit's regularization
convention explicit. Exact version 1 is preserved at
`../versions/receiving_interval_bayes_risk_faces_and_live_source_v1.md`,
blob `5f59459350ce0fd5b7e4113fff00d34dcf270f4d`.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
