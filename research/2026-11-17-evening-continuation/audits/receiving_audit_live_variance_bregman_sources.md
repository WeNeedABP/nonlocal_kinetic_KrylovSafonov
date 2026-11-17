# Independent audit of the live-variance Bregman source payment

Date: 2026-11-17 UTC. Auditor: `/root/receiving_exit`.
Candidate: **MSC28 v1**, `notes/product_live_variance_bregman_source_absorption.md`,
Git blob `11039302ef68962f96bc3bb8fcdb0cf55f3c1155`.
Verdict: **NO_GAP_FOUND in the fixed-positive-regularization,
same-prior full-mark source estimate.** No native endpoint or
unregularized limiting conclusion is included in this verdict.

The normalized-moment formulas and sender-reserve convention were
checked directly against GMC28 v1, blob
`84384f4090d427bf3c7e03e29db0a94ea8959f01`. Its full frozen matrix
clock is an explicitly identified dependency of MSC9; this audit
reconstructs the new source absorption rather than replacing the
separate audit of that matrix theorem.

## 1. Exact one-sided moment geometry

With S=(u_S,v_S), T=(u_T,v_T), V=v-u^2, s=V_S+epsilon and
t=V_T+epsilon, the identity

    v_S-v_T-2u_T(u_S-u_T)=s-t+(u_S-u_T)^2

gives MSC1 exactly. The coefficient of the squared mean difference
is p t^(p-1), evaluated at the receiver T. This orientation agrees
with the concave tangent at the receiver applied to the sender.

Differentiating the original-label perspective loss gives
partial_f ell_S(f)=2p s^(p-1)(f-u_S). Subtracting its two values
yields MSC2 with d=u_S-u_T and the stated sign. The sender value
f is held fixed in this subtraction; replacing it by a receiving
label before taking the difference would be a different expression.

## 2. Scalar co-coercivity and constants

The proof of MSC3 works on the interval itself. For x>y, the
gradient difference has magnitude A=integral_y^x F'' and the
one-sided Bregman divergence is
integral_y^x(x-r)F''(r)dr. A density bounded by L with total A
minimizes that weighted integral by occupying the rightmost
interval of length A/L. Its value is A^2/(2L). Reflection gives
the x<y case. Thus no unproved gradient-descent step outside the
moment domain is involved.

For F(r)=-r^p on [epsilon,5/4], its second derivative is bounded
above by p(1-p)epsilon^(p-2). This proves MSC4 with the exact
one-sided orientation of B_power.

Squaring MSC2 with |f-u_S|<=1 gives the two bounds

    8p epsilon^(p-1) B_g(S,T),
    16p(1-p)epsilon^(p-2) B_power(s,t).

Because epsilon<=1 and B_power<=B_g, their sum is at most
24p epsilon^(p-2)B_g. The Young inequality then gives exactly
the coefficient 6p eta^(-1)epsilon^(p-2) in MSC6. The claimed
epsilon power is therefore supported; it is not the stronger
unproved epsilon^(p-1) source cost.

## 3. The reserve has the correct sender normalization

Averaging ell_T(f)-ell_S(f) against the actual sender label
measure with total density P_y replaces its first two moments
by S_y. The result is precisely P_y B_g(S_y,S_(y+h)). Thus the
constant-row current is the sender-weighted concave Bregman
integral in MSC7. The paired identity MSC8 follows from the two
actual shifts and agrees with GMC's definition of D_h.

There is no need to compare P(y+h) with P(y), no change to a
receiving-normalized law, and no receiving-posterior refit. This
is what allows the source estimate to avoid a Gaussian leverage
factor.

## 4. All-mark reserve and native absorption

The decomposition q=lambda/2+(q-lambda/2) is an exact decomposition
of the current on the unchanged prior. The residual remains in
[lambda/2,Lambda-lambda/2] and is even. The constant part gives
lambda D_h/4. Applying the frozen matrix lower clock to the
residual leaves that reserve for EVERY mark, including large
marks. MSC9 therefore has the advertised scope.

At each sender and mark, apply MSC6 to the actual D=Delta F.
The Bregman term depends on the observed moment states and not
on the original latent label f. Integration against q times
the sender measure is bounded above by Lambda times the ordinary
sender Bregman integral. The paired cost is thus
eta Lambda D_h/2. With eta=lambda/(4Lambda), it uses only
lambda D_h/8, leaving exactly the reserve in MSC11.

The remaining cost is a structural constant times
p epsilon^(p-2) times the ACTUAL paired q D^2 integral. The
receiving p D^2 weight in GMC21 is nonnegative and is preserved
in MSC10--12. No actual mark is removed from the generator, and
no first-difference cancellation is assumed.

Integrating all marks gives the full bracket cost in MSC12 with
NO covariance norm and NO logarithmic width factor. At fixed
epsilon and a positive Gaussian floor, the moment gradients,
their label derivatives and their Gaussian backprojections are
bounded. The physical second-difference current is absolutely
integrable. The mixed first difference is also integrable by
Cauchy--Schwarz against the native squared jump increment and
the Gaussian squared displacement at small marks, together with
the finite stable tail and bounded labels at large marks.
Accordingly the nonnegative reserve and receiving square are
not being extracted from an undefined infinity-minus-infinity
expression.

The drift coefficient satisfies
|partial_f ell_y(f)|<=2p epsilon^(p-1), since f and u are in
[0,1]. Thus MSC13 is valid for the actual finite-variation
source. In the CPB application that source is continuous;
an extension to an isolated genuine finite-variation label
update must use its actual same-phase interpolation, as the
candidate states. A half-power improvement is not supplied by
an ordinary conditional variance when the source can concentrate
on exceptional labels.

## 5. Gaussian copy and horizon scope

The surviving reserve is the same frozen regularized-matrix
reserve used by GMC18 and DFG28. Its coefficient is smaller
than in the unabsorbed theorem, so the covariance amplitude
must be chosen with that smaller structural coefficient. This
is correctly retained in Section 6 rather than omitted.

If the resulting complete clock has gamma<1, the underlying
native bracket and finite-variation measures are independent
of T. Tonelli against (T-s)^(-gamma) therefore pays the fixed-
epsilon source at a floor-independent cost. It remains a
source estimate for one unchanged physical law and its actual
bounded label process.

The identity fine face of the regularized variance entropy is
epsilon^p times the mass. That positive baseline is not removed
by this proof. If epsilon is varied in physical time, its real
derivative enters the equation and the displayed native source
constants change. If epsilon is sent to zero, the sources grow
as shown. Neither an arbitrary limit exchange nor a uniform
fine approach rate follows from MSC12.

The snapshot discussion in Section 7 is an obstruction only
to a pointwise fold-height replacement. It does not assert
that such a profile maintains the native equation and budgets
through a positive time interval. That distinction is essential
and is stated in the candidate.

## 6. Conclusion

No repair is requested. MSC28 provides a genuine same-prior
payment of the full live-label mixed source by the actual
discrete reserve and

    C p epsilon^(p-2) E sum(Delta F)^2
       +C p epsilon^(p-1) E TV(A),

without a covariance leverage clock. The exact unregularized
fine face, the regularization schedule and its derivative, and
the native limiting order remain separate mathematical tasks.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
