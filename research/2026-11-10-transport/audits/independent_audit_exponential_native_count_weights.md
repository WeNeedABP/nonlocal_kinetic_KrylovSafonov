# Independent audit of exponential native count weights and capped transfer

Date: 2026-11-10 UTC. Auditor: /root/old_prior_current.
Abbreviation: **ECW-A**.
Result: **NO_GAP_FOUND** in the precise auxiliary scope stated below.

## 1. Frozen object and audit boundary

The complete audited source is

- notes/exponential_native_count_weights_and_dilated_channel_radius.md,
  blob b900943077ffbdf3dfae6c94c3ec95bddbd760a2, abbreviated ECW.

I read ECW completely and reconstructed its generating-function
products, receiving absorption, factorial estimates, optional-square
and entropy extensions, the broad-channel scaling diagnostic, and the
current-time/jump-time capped-law transfer. I also read completely:

- CWF, native_count_weighted_fold_and_uniform_mixture_fidelity.md,
  41e902b8db9f8a77f6255e2abbb16c97e4156c9e;
- CWL, count_linear_capped_source_descendant_native_work.md,
  5b79ba1d4966e28126ace25668a0059067ff50d9;
- NMS, native_mark_split_and_order_dependent_doob_drift.md,
  dd50b8948b8b2512961c1e24f83f2c74c042882b.

The original CPB sharp overshoot, CBRF clipping decomposition,
FCD/CAC ground-state law, and the NCE/NCJ baseline are the previously
audited inputs identified in those exact sources. This audit does not
re-prove the original classical approximation or the existence of its
strict future buffer. The original fixed-alpha, then classical/true-exit,
then parameter-diagonal order is retained.

The result is an exponential native count estimate for a fixed small
tilt, and its exact lower-order improvement of capped transfer. It is
not a large-tilt estimate, spatial occupation theorem, copied covariance
estimate, or resolution of the target.

## 2. The two channel scales are correctly distinguished

For the dilated product channel, its old total rate is bounded by
lambda_R=R^(-sigma)||g||_infinity. Under w=R z, the density of the full
even receiving channel divided by |w|^(-d-sigma) loses every power of R.
Thus its domination coefficient kappa_R=kappa is independent of R.

Both coefficients scale linearly with the fixed reserved amplitude.
Only lambda_R decays with dilation. In particular, the receiving
curvature term cannot be treated as another bounded-rate term.

The count is the actual marked count stopped at the original exit,
including a selected jump causing that exit. Its old predictable
intensity is at most lambda_R. For every a>0, applying the counting
identity to z^(aN), and then Gronwall, gives

    E z^(aN_t) <= exp(lambda_R t (z^a-1)).

This does not require a Poisson count or independence from the field.
Consequently the terminal overshoot product is bounded by

    E[z^(N_T) O_j]
      <= ||O_j||_2 exp(lambda_R T (z^2-1)/2).

The deterministic native source is bounded with the first exponential
moment. These are exactly the three terms in ECW5. The sharp L2
overshoot size O(alpha), rather than O(sqrt(alpha)), is essential.

## 3. Exact products and the receiving absorption

Put A=z^N and theta=z-1. At a selected event the product terms are

    H_pre Delta A + Delta A Delta H
       = theta A_pre H_post.

The weighted folded identity therefore contains the actual receiving
height, with no omitted exiting receiver. Since H_post<=G_post and
-H_T<=O_j, it gives precisely

    K_z <= D_z + theta R_z.

For each convex clipping function p_k, the corresponding extra term
is theta A_pre p_k(W_post)>=0. It is subtracted when solving for its
weighted convex compensator. The terminal contribution is bounded by
A_T O_j, and its signed raw drift by the weighted raw variation.
Thus the CWF clipping argument extends with the same dependence
D_z+theta R_z. In particular, no additional weighted receiving
overshoot has been assumed.

For G=|F-I|, binary affinity gives the exact product source
theta A_pre G_post. The weighted variation estimate therefore pays
the uniform weighted live deficit with the same right-hand side.

At the SAME incoming phase, the even-channel identity is

    K_R^ev G_receiver
       = 2 g_R G_incoming + (1-2I) L_(K_R^ev) f.

The second term has absolute value at most kappa A_f/2.
Multiplying by A and integrating gives

    R_z <= C_0(kappa+T lambda_R)(D_z+theta R_z).

This proves the displayed absorption when theta B_R<1, with
B_R=C_0(kappa+T lambda_R). All constants preceding that factor come
from the fixed structural native estimates and do not grow with R.
A common theta>0 can therefore be selected with theta B_R<=1/2
for every R>=1.

The localization order is legitimate: first bound the count and native
clocks; all quantities to be absorbed are nonnegative; the negative
folded terminal contribution is dominated by z^(N_T)O_j using the
exponential moment. The same bounds are uniform in the localization.
Fatou, together with the integrable signed terminal bound, removes it.
The argument does not assume an unlocalized product martingale is
square integrable.

## 4. Factorial constants and the optional square

The nonnegative expansion

    (1+theta)^N = sum_(k>=0) theta^k (N)_k/k!

implies the exact falling-factorial constant
k! theta^(-k) times the exponential bound. For ordinary powers,
N^k<=k!(log z)^(-k)z^N. These estimates do not produce lambda_R^k
in front of the native error.

For the square product, write G^2 using the actual stopped field.
Its optional quadratic term is Delta F squared, and its selected
product correction is theta A_pre G_post^2>=0. Consequently

    E sum A_pre |Delta F|^2
      <= E[A_T G_T^2] + 2 E int A_pre d|B^F|,

after dropping the nonnegative initial and selected-source terms.
The weighted live and variation estimates pay this by the ECW13
right-hand side. This verifies ECW15 with the incoming count.

For the selected absolute jump sum, the elementary inequality

    |f_receiver-f_incoming| <= G_receiver+G_incoming

uses the SAME immutable bit at both endpoints. Compensation under the
old marked law gives the two terms lambda_R T sup E[A G] and R_z.
The selected exiting event is included. No absolute first moment of
the full infinite small-jump count is used.

## 5. Entropy and the all-mark response

The convex nonnegative representative

    Phi_epsilon(s)=int_0^s log(1+u/epsilon)du

satisfies 0<=Phi_epsilon(s)<=L_epsilon s for 0<=s<=1 and has
Phi_epsilon''(s)=1/(epsilon+s). Its jump remainder is at least

    |Delta F|^2/[2(G_pre+G_post+epsilon)].

Its selected extra product source is nonnegative and again favorable
when solving for entropy production. The terminal term is paid by the
weighted live deficit, and the drift term by L_epsilon times the
weighted variation. This proves ECW17 without an additional receiving
entropy term.

The NMS small-mark second factor uses the even envelope
|w|^2 1_(|w|<=rho). Its receiving identity is still an identity at the
original incoming state. The new weight merely replaces the old count
weight throughout. The only added constant contribution is

    epsilon E int z^N dt
      <= epsilon T exp(lambda_R T theta).

The large-mark argument uses the same weighted G and A_f bounds.
Thus the complete NMS response carries over. For b_R(v)=g(v/R),
the boundedness and global Lipschitz constants are uniform in R>=1.
The factor R^(-sigma) in g_R is retained exactly. The fixed-alpha
choice epsilon=alpha and the NMS logarithmic mark split precede
the classical limit, as required.

## 6. The pointwise small-rate diagnostic is valid and limited

For f_R(v)=F_*(v/R), with the specified nonzero smooth even annular
profile and incoming v=0, the departure deficit is zero while

    J_R G_receiver = c_1 R^(-sigma),
    A_(f_R)(0)      = c_2 R^(-sigma).

The proposed extra factor lambda_R on the curvature term would make
the right-hand side O(R^(-2sigma)), contradicting this example.
This diagnoses the particular pointwise receiving replacement.
It does not prove that every larger-tilt native theorem is impossible,
and ECW explicitly does not make that stronger claim.

Likewise, reducing the reserved amplitude enlarges the admissible
fixed tilt inversely but reduces the transformed reset rate
proportionally. Their product remains of order R^(-sigma).
This particular maneuver does not create a rate of order R^2.

## 7. Capped-law transfer at current time and at an actual jump

Let ell_R=R^(2+sigma), K=K_cap, and

    B_eff=(ell_R/z_1)^K,

with fixed 1<z_1<z_2 in the verified tilt range. For ell_R>=z_1,

    ell_R^(N cap K) <= B_eff z_1^N,
    (1+N)z_1^N <= C_(z_1,z_2) z_2^N.

The capped likelihood's exponential compensator is at most one.
Its base marked compensator is a_R, the constant ground-state rate;
it is not the old state-dependent rate g_R(V).

The exact current-time full density relative to the old law is

    Z_t^cap =
      g_R(V_t)/(R^(-sigma)a_0(R))
      * exp(-int_0^t V_R) * C_t^cap.

The lower potential bound and a_0(R)>=a_0(1)>0 imply

    Z_t^cap <= C_T B_eff z_1^(N_t).

For predictable old work before the original exit, the shot-weight
bound is

    L_h(t-) <= P_(R,h)(1+N_(t-)),
    P_(R,h) <= C R^sigma/h.

The preceding two inequalities reduce the work to ECW13 with tilt
z_2. Before exit the continued count is exactly the stopped native
count.

The optional jump transfer must use the postjump density. For a
nonnegative summand U_S at an actual stopping time S,

    E_cap U_S = E_old[Z_S^cap U_S].

This follows from the density martingale and conditional expectation
at S, first with finite mark/count localizations. Enumerating the
localized jumps, summing, and applying monotone convergence yields the
same identity for a nonnegative optional jump sum.

At each actual jump S<=tau,

    N_S-N_(S-)=0 or 1.

Therefore

    Z_S^cap L_h(S-)
       <= C_T B_eff P_(R,h)
                     z_1^(N_S)(1+N_(S-))
       <= C B_eff P_(R,h) z_2^(N_(S-)).

The possible selected increment costs only the fixed factor z_1.
This is precisely the incoming count weight in ECW15 and ECW16.
The true exit jump is retained; a terminal count after exit is not
incorrectly inserted into a pre-exit native bound.

Compensating these same optional sums under the actual capped law
pays the complete actual jump bracket and the additional accelerated
reset drift. The acceleration drift is bounded by the actual selected
rate times the absolute receiving field increment. Consequently
there is no extra lambda_hi factor after this compensation.

For the full ground-state drift, keep the current endpoint g_R(V_t)
until it cancels its drift denominator. The remaining initial
normalizer is R^(-sigma)a_0(R). ECW18 applied to g_R supplies precisely
R^(-sigma), cancelling that scale. This verifies the prefactor
B_eff R^sigma/h in ECW23, including the NMS logarithm for the full
changed drift.

After the original exit only bounded continuation errors are claimed.
The full continued old count has bounded intensity, hence every
fixed exponential moment. Cauchy--Schwarz with its exponential
polynomial weight yields

    C B_eff (R^sigma/h) P_old(exit)^(1/2).

It vanishes with R,h,alpha fixed in the original classical limit.
No unproved linear exit-probability bound is being used.

## 8. Quantitative conclusion and unresolved interface

The exact improvement is

    log B_eff
      = K_cap[(2+sigma)log R-log z_1].

Thus the gain is exp(-K_cap log z_1)=exp(-Theta(R^2)), whereas the
leading scale remains exp(Theta(R^2 log R)). The proved tilt range
does not reach ell_R=R^(2+sigma). This conclusion matches the
pointwise limitation of the receiving closure and does not overstate
it as a universal impossibility result.

ECW23 concerns the work of the actual stopped classical field under
the capped descendant weight. The descendant source, any varying-age
derivative, literal birth trace, and spatial or copied transport
current remain separate. The audit does not identify the old native
field with a singular occupation normal or claim a new fine-risk
certificate.

No correction to the frozen ECW source was required by this audit.
The mathematical target remains unresolved.

This audit was written and preserved through the functioning GitHub
connector during the local executor outage. No local numerical
execution is claimed.
