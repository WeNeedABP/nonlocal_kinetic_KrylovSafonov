# Independent audit: parent-normalized reference kernel

Date: 2026-11-15 UTC. Auditor: /root/spatial_trace.

CANDIDATE_VERSION:
research/2026-11-15-continuation/notes/parent_normalized_reference_kernel_and_exact_critical_clock.md,
PNR version 1, exact Git blob 32456d354910ce754e029c2d051ea1a927b164a4.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
An actual separate worker read the complete frozen candidate, RKP, RKR,
IRA, RFM, the relevant complete JBP source/fine sections, and LFT's
likelihood and lag identities. The worker reconstructed the normalizer
derivative, moment bound, physical receiving change of variables, and
critical-clock cancellation. This is a written independent audit, not
formal verification or external expert review.

SCOPE_CHECKED_AND_NOT_CHECKED:
PNR1--19 as an auxiliary observation of the inherited original native
population, including its conditional fine/source interfaces. The
native decoder and original source assumptions remain inherited inputs.
The signed terminal reaction estimate is not proved or assumed here.
No complete resolution of the target or unconditional regularity result
is certified.

VERDICT: NO_GAP_FOUND within the stated auxiliary scope.

ISSUES:
No material correction requested. Constants in the moment lower bound,
source lower bound, and absolute boundedness of b_a may depend on the
fixed a_max=A H. The relative derivative and unit-translation bounds
that determine RKP's C_1 do not. This distinction, explicitly made in
PNR, is necessary for the subsequent choice of A.

## 1. Exact source versions checked

- RKP: d2e192bdf1acc218c770f314434f07260a7b53a8.
- RKR: bab46f6afa2c623590d1bcb012530cd2bbad71a4.
- IRA: 7efbe8391d8029c7603886bca2c22c2c7f0bf4b5.
- RFM: 1951095a5668be709884e1e06e2d21cfcbed7d55.
- JBP: 8435117a14ed78899841d99957ccb64c3d01d5e1.
- LFT version 1: 5b3979cf091ec0a29cfd6c6c19b10036bfb16e1d.

The local files were hash-checked against these bindings. RKP4 is
explicitly stated for a positive bounded ground with bounded first two
logarithmic derivatives and bounded local translation ratios; it does
not require the particular original Student exponent.

## 2. Normalized kernel and admissible parent ground

For k(w)=exp(-<w>^beta), 0<beta<1, direct differentiation gives
|D^j k|<=C_j k, j=1,2. Since K_a is positive and the convolution is
finite, differentiation against k gives

    |D^j Z_a|<=C_j Z_a.

This proves bounded first derivatives of log Z_a and bounded second
derivatives of log Z_a after subtracting its gradient square. The same
bounds hold for g, so both logarithmic derivatives of b_a=g/Z_a are
bounded independently of a and A. Integrating the log-gradient along a
unit segment gives the required upper and lower unit-translation ratios.

On |W|<=1, RKP1 implies

    K_a(W-v)>=c_(a_max)<v>^(-d),

and k has a fixed positive lower bound there. Consequently
Z_a(v)>=c_(a_max)<v>^(-d) and
b_a(v)<=C_(a_max)<v>^(-sigma). Thus b_a is positive and bounded for
every fixed finite a_max, including uniformly as a decreases to zero.
There is no assertion b_a<=C g, which would be false uniformly in v.

Probability normalization is exact:

    b_a(v) integral K_a(W-v)k(W)dW = g(v).

This equality concerns the entire original parent measure, not a
conditional compact or a changed parent law.

## 3. Receiver moments and the native fine/source interfaces

On |W|<=2<v>, the normalized p-moment is at most 2^p<v>^p. On the
complement, |W-v|>=|W|/2>=1, so the upper RKP kernel bound yields

    integral_(|W|>2<v>) |W|^p K_a(W-v)k(W)dW
       <=C_p exp(-c_p<v>^beta).

Dividing by the preceding Z_a lower bound costs only <v>^d. Hence
PNR6 follows for every fixed p>0, with a constant depending on the fixed
a_max. Multiplication by the exact parent weight g makes this bound
uniformly integrable against any finite original M_t whenever
p<=d+sigma. In particular a first receiver moment is available for every
d>=1 and sigma>0, even when the unweighted original V has no first
moment. The Gaussian displacement has all its usual moments and is
weighted by exactly integral g dM_t.

At a literal product birth, the W-to-F Jacobian is tau^(-d), giving
PNR12 exactly. On the buffered source-age strip, a ranges in a compact
positive interval. Restricting v and Z to fixed balls gives a strictly
positive uniform output density on the retained compact x/F sets.
The inherited simultaneous genuine two-color source masses in JBP15
therefore give a predictor-uniform source loss. No propagated density
or new source family is required.

For the fine classifier, integrate the bad-parent event over W first.
Its measure is exactly g(V)dM_t; no ratio of parent normalizers remains.
The displacement event is controlled by PNR7. These are exactly the two
inputs to JBP17's separated-level/layer-cake calculation. Thus the
constant fine-prefix bound transfers to this experiment's unrestricted
posterior, with the prescribed fixed-prefix native order. Its constant
can depend on A and k but not on the growing fine range M.

The qualitative same-field receiving claim is also correctly scoped.
At a fixed positive age floor, its density on compact V,W is bounded by
a finite multiple of the literal product receiving density. The old
native receiving error therefore vanishes there. The large-V remainder
is bounded by sup_(|v|>R)g(v) M_t(1); the large-W remainder is bounded by
R^(-p) times the just-proved full moment. Sending the native index first
and then R to infinity proves vanishing for bounded receiving-value
errors. It does not establish a linear global curvature transfer or a
spatial derivative substitution, and PNR does not claim either.

## 4. Exact normalizer rate and coefficient-one clock

Even pairing and bounded relative second derivatives pay the small
marks in L_0 k from below by -C k. For large marks the negative outgoing
part has finite rate and the incoming part is nonnegative. This proves
L_0 k>=-C_k k with C_k>0 chosen fixed.

The bounded C^2 test is in the usual full stable generator domain.
Semigroup differentiation therefore gives

    P_(b-a)k >= exp[-C_k(b-a)] k,
    P_b k >= exp[-C_k(b-a)] P_a k,   b>=a.

Integrating against db/b proves Z_a>=ell(a)P_a k. Differentiating the
lower age endpoint at fixed parent v gives

    partial_a Z_a=-P_a k/a,
    partial_tau b_(A tau)=b_(A tau)r_(A tau)/tau,
    0<r_a<=1/ell(a).

There is no extra A in the last derivative: A/a=1/tau.
For omega_0(tau)=integral_(A tau)^infinity exp(-C_k b)db/b,

    omega_0'=-exp(-C_k A tau)/tau,
    ell(A tau)=exp(C_k A tau)omega_0,

so omega_0'/omega_0=-1/[tau ell(A tau)] exactly. The small-tau
asymptotic is log(1/tau)+O(1), since the difference between exp(-C_k b)
and 1 divided by b is integrable at zero. The coefficient of this
logarithm is exactly one; neither the parent v nor ellipticity contrast
has been inserted into it.

## 5. Complete characteristic current and full tails

Hold y=W-V fixed in every original physical jump. The physical ground
is b_a(v)k(v+y), so the complete physical generator includes the change
of the parent normalizer at the receiving velocity. A shift of y in
the incoming term, with q frozen at its original sender V, gives
PNR15. This neither shifts q nor replaces the physical population.

At t=T-tau, explicit observation motion and reverse physical transport
leave y.grad_F. Integration by parts in y, using
div(yK_a)=sigma p_a, contributes
-sigma Lhat_a/tau-Dhat_k/tau. The moving lower reference age contributes
-Lhat_a/tau. The just-checked b derivative contributes +Nhat_a/tau,
and the literal forward birth contributes -Shat. Posterior derivatives
cancel by the Bayes normal equation, as in the inherited density chain
rule. These are all terms in PNR16, with the displayed signs.

At fixed positive floors, the likelihood's relative output derivatives
are bounded by C tau^(-1)(1+a^(-1/sigma)); positive Gaussian mixing
preserves this bound. The b/k logarithmic derivatives control small
physical marks. All ballistic first moments are finite by Section 3.
For the full large receiving current, the exact identity

    b_a(V+w) integral K_a(W-V-w)k(W)dW = g(V+w)

reduces its mass to the original Student receiving test. Thus neither
large physical marks nor large reference receivers have been deleted.
The integration-by-parts cutoffs are paid by the same full first moments
and fast k tail. The endpoint M_a=0 still gives zero initial risk.

As a consistency check, if the output loss is constant for each fixed
parent, Nhat_a=Lhat_a and Dhat_k=-sigma Lhat_a; all three reference
terms in PNR16 cancel. This only checks mass conservation and does not
give a sign for a variable posterior loss.

## 6. Physical payment and the noncircular age acceleration

RKP's pointwise proof is homogeneous in its ground. Its constants use
relative ground derivatives and local translation ratios, not an
absolute lower bound or the ratio b_a/g. Those relative bounds were
proved above independently of A. Absolute boundedness of b_a is needed
for legality, and is available for each fixed A. Consequently the
RKP face constant C_1 can be fixed before choosing A.

Applying RKP with ground b_a proves PNR17. Splitting the same original
row into lambda_0/2 and its still elliptic residual proves PNR18 by
the RKR algebra with the new ground and the new posterior throughout.
The core covariance vanishes because that core is constant. The full
physical row's covariance is not declared zero. The retained fractions
lambda_0/(4Lambda_0) and lambda_0/(2Lambda_0) are unchanged.

Choose A>=max(1,2C_1/(sigma+1)). Since a=A tau, the RKP lower-face
cost is at most (sigma+1)Lhat_a/(2tau). Also Nhat_a is bounded by
Rhat/ell(A tau). These give PNR19. Multiplying by
omega_0 exp[-(C_0+C_2)tau] cancels exactly this upper bound on the
normalizer clock; it does not assert the actual r_a is independent
of V or equals its upper bound.

The remaining -Dhat_k/tau has no supplied sign or paid bound. If the
specified signed-prefix estimate were proved, the positive source and
zero initial face would force the critical c/log(1/tau) lower risk and
contradict the constant native fine budget in the inherited parameter
order. PNR accurately states this as an open implication. The audit
does not certify that closing estimate.
