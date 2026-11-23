# Root audit of the original gray price and forced dual allocation

Date: 23 November 2026 UTC. Auditor: `/root`.
Verdict: **PASS**, with the signed-gray-clock gate still open.

## Frozen sources

Read the complete OPI37,
`notes/repair_original_gray_price_square_bound_and_interpolation_gate.md`,
blob `214764c78a3e3b6523717a795ac00d60386b1eaf`, and OFR37,
`notes/repair_original_exponential_forced_dual_complete_selected_current.md`,
blob `a4af3c731401d64d26cc39e859b4c4bca3e0351b`.

For this check I reread the full original JCL
`c3aaaaf860bce0fd447a14af6e8a5dca8e0a2e58`, NCA
`616db0c2580d130098cb78f1ee33dc29e02be3eb`, NLR
`b763218d048e08765da04b1814018b6a2f7c5642`, QSR
`126221d7b37b9f8ff7032c9d3781e06b94688892`, NFR
`458d6c63c06528355ea2416674d9b95c0b6781ea`, RGC
`a2f0a7e6c755c3016a639dc9f61ec1aa20dafbeb`, and GRC
`5482042dcea4c52d92d187dd908da3e384df8b86`.
The exact SLO/RTO/PGC construction and previous matching audits
remain the declared antecedents; this is not a new law-limit proof.

## OPI checks

The unpenalized exponential loss is exactly
(sqrt(X)-sqrt(Y))^2. Its two height derivatives factor as
beta sqrt(X)(sqrt(X)-sqrt(Y)) and the opposite expression with Y.
Weighted Cauchy--Schwarz, with the true old observer inside the
weights, therefore gives the stated H^(-1)sqrt(C_0) bound.
The regularizer price beta R ghat_i does not obey that bound and
can be nonzero at zero Jensen gap. The note keeps it separate.

The paid source measure uses the actual nonpositive generators of
the shifted caps. Their sum is the generator of H+D+2u, so the
constant H cancels in the integrated Dynkin identity. Its total
mass is at most the actual initial D+2u. This justifies an H^(-1)
debit for the separated residual-gradient source. It does not
turn the different decision-curvature term into a height action.

The distinction between NCA's already canceled full material price
and RGC's later positive-risk-to-signed-gauge conversion is correct.
No sqrt(R)/H estimate is claimed or proved by OPI.

## OFR checks

At an active source, exponential convexity and the inactive feature's
global minimum give the ALL-MARK identity
delta^2(g_0+g_1)=-beta t d+S with S>=0. Thus the raw coefficient
is A_R=A_0-alpha d+R s S, alpha=R beta s t. Substituting this
exact identity in the actual raw dual gives rho=lambda+alpha and
the unchanged signed material coefficient p_0+rho. The latter is
p_R+lambda>=0, so the reference capacity lower bound can be
multiplied by it with the indicated sign.

Restricting the dual integral to negative curvature gives precisely
K_R=[rho(Q-Q_0)-p_0 Q_0]N_-+(p_0+rho)s_0. Since
p_0/alpha=(phibar_i-rho_h)/R<=exp(B/2)/R, the declared structural
threshold makes K_R nonnegative. The common-H case uses feasible
zero excess and nonnegative material capacity; it needs no division
by an active height.

Subtracting alpha|d| from NCA's full p_R|d| credit leaves p_0|d|,
the positive exponential remainder and the exact decision residual.
The negative part is correctly split into the three terms F9.
For the leading term, its source-only baseline has zero Gaussian
paired increment; multiplying the Gaussian even-pair lower bound
by the nonnegative frozen loss yields F10. The actual global Jensen
gap is covariance-monotone, so the inherited Poisson association
gives F11 with the POSITIVE gap F_0. There is no inserted beta.

The backprojection-square estimate first uses Jensen in the actual
observer and then its source Gaussian. The bounded exponential
decision derivative and sqrt(a_0 a_1)>=s ell p give F12 from
the same-prior decision current. Its factor C_B Q/(R-1) is explicitly
spent before the copy. The remaining gradient term uses N_-<=J_i
and is genuinely H^(-1) at fixed physical box; the common s factor
is retained in its optional absorption by the active source.

I checked the complete material formula F14 directly. At an inactive
cap, Yf_j=0 and L_1 f_j=-J_j; the missing floor height tangent is
therefore exactly restored by p_R,j(C+2eta+aJ_j). The active
constraint gives p_R(eta+delta J_i)+M_R. No outside physical tail
or second future buffer has been dropped.

NFR's floor coefficient at least 3a/4, the literal copy at most
a/2, and the allocated square cost at most a/8 leave a/8 as F15
states. The favorable source and K_R have not also been used to
pay a second copy or a second repair.

## Conclusion and limit

OFR gives a new exact sourcewise selected-value resource for the
original objective. It does not strengthen RGC's final signed clock:
F_0=F+R Ehat still leaves the linear R Ehat/tau term. Its payment
requires the actual native history or a sharper complete inequality.
No logical or allocation gap was found in the stated auxiliary claims.
