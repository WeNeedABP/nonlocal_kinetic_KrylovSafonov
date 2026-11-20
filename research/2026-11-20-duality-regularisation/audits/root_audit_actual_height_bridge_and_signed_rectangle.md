# Independent reconstruction: actual height bridge and finite classical rectangle

Date: 20 November 2026. Reviewer: `/root`, separate from the candidate author.

## Exact candidates and verdict

I read the complete current sources and reconstructed their equations:

- `notes/duality_actual_semimartingale_height_bridge.md`,
  `9bfb5918afe47d56e99dd4c26581d91708f5ecf4`;
- `notes/duality_intrinsic_clock_floor_and_actual_graph.md`,
  `e2d053193f77e647fc9b2984de007af672453310`;
- `notes/duality_power_height_signed_rectangle.md`,
  `3aa482f97817125853f450fc2328b3b786653d7f`.

**NO_GAP_FOUND in the stated finite-classical, fixed-positive-lag scope.**
This is written mathematical review, not formal verification. It establishes
neither the subsequent classical-to-native compactness passage nor the strict
coarse communication comparison. Their precise remaining obligations are R8.

The older semimartingale version `9609018ea770666e2d330fd9f267b8d08c76126e`
implicitly identified the initial conditional height with its scalar prior
mean. I raised the possible nontrivial initial-filtration germ. The candidate
now preserves the old version and explicitly pays the zero-time disclosure.
It also avoids the incorrect state-function notation for a possibly
non-Markov conditional height. This verdict concerns the corrected bytes.

## 1. Actual martingale projection, including the initial germ

The inherited SDR source
`research/2026-10-30-second-window/bridge_actual_stein_dilation_realization.md`,
`ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4`, was read. It supplies an actual
continuous martingale W from zero, covariance Q A_s ds, uniformly elliptic
A_s, and the prescribed original endpoint marginal. It does not assert
Markov uniqueness for the limiting stationary process. The new proof uses
none.

For bounded endpoint U_1, let U_s=E[U_1|F_s]. Project U_1-U_0 onto the
closed Hilbert space of W stochastic integrals. This gives
U=U_0+integral eta.dW+N, with N orthogonal to W. Consequently

    d[U^c] = Q eta^T A eta ds + d[N^c],
    d[U,W] = Q A eta ds.

The second term in the first identity is nonnegative. Itô's formula for
F(U)=U^(-p), multiplied by a smooth test of the continuous W, yields exactly
the current Q F'(U)A eta and curvature measure
(1/2)F''(U)d[U^c] plus the nonnegative jump Bregman remainders. At a latent
revelation W has no jump, so the product contributes no extra signed spatial
term.

If m=E U_1 and U_0 is random, E(U_0-m)=0. At W_0=0 the Gaussian kernel is
the same on the initial fibre, hence the observed disclosure increment is
G_C E D_F(U_0,m)>=0. Including this atom restores

    E B_total = E F(U_1)-F(m),
    E D_F(U_1,u_pre)=E B_total+D_F(m,u_pre).

Thus the source is the original transformed-height birth, rather than a new
unpaid martingale quantity. One must retain the zero-time atom or prove
triviality of the germ; the corrected candidate does the former.

## 2. Gaussian product and exact entropy chain

Differentiating the common observation covariance
C_s=b[Gamma+Q(1-s)LL^T], with actual covariance 2C_s, contributes exactly
-bQ Delta_D n_i. Applying the preceding weak product to its kernel gives
M10 with the genuine latent matrix moment, current, and positive source.
The population is E[F(U_s);W_s in dw]; it is not generally p_s(w)F(U_s(w)).

At bounded height and fixed Gamma>0, the matrix term is integrable in L1,
the current is integrable by the source-weighted Cauchy inequality, and the
source has finite expected mass. Therefore n_i is BV in the auxiliary
fraction. The common original carrier gives a positive lower bound on the
ratio n_0/n_1 at each finite cap, which permits the ordinary smooth entropy
chain. Any singular continuous source is tested by the actual continuous
first variation; a source atom uses the exact secant integral. Concavity
does not permit replacing that secant by the old first variation. M11 and
R8 use the correct convention.

The local current completion from G17 remains exact because
F'^2/F''=pF/(p+1) and the KW-projected source has the same original A as the
conditional matrix moment. The unused orthogonal/revelation source is
favorable. No ellipticity ratio is inserted prematurely into that square.

## 3. Intrinsic lag regularisation and honest clock localization

For a fixed epsilon>0, every sliding future interval contains two separated
cells of a finite deterministic grid. A two-point linear-algebra inequality
bounds the full kinetic Gramian below by the smaller cell mass times
diag(epsilon^2 I,I). Each positive stable cell mass has all negative moments;
the minimum over the finite grid does too. This proves I4 uniformly in the
fixed physical and lag windows. Its epsilon-dependent constants do not
survive a fine-lag limit for free.

Stopping at S_t>N retains the entire crossing mark. Its predictable incoming
indicator is 1_{S_(t-)<=N}, unchanged by insertion of the distinguished Q.
Thus the original Palm source identity still integrates over every Q and
every receiving endpoint. Only after the full crossing bridge and endpoint
does the alive population disappear. Its risk loss is at most 2R times the
exit probability, by the bounded finite-k first variations. The complete
future observation clock is not stopped. This is a localization of the
given law, not a claim that truncated rough-coefficient laws converge to it.

Large current marks are controlled by the integrated Gaussian derivative
log(1+bQ ell)/(2b), not by E S_T. This logarithm is integrable against the
stable mark measure. Small marks use its O(Q ell) bound and the original
even-paired O(Q) classical height mean. These facts, with the fixed-lag
inverse-Gramian moments, give the stated integrability for the graph chain.

## 4. Finite entrance and original physical source

The pre-current observer contains the distinguished variance Q; the
base observer used for the signed height derivative excludes it. Joint
height convexity and Gaussian data processing therefore give the exact
R6 entrance bound, including the incoming heat debit. The latter is paid
by the frozen-INCOMING history in R7, distinct from the arithmetic-height
bridge history in R8. The proof never identifies those two risks.

On the inserted-atom Palm fibre, the original incoming law and the strictly
future clock do not depend on Q. Consequently the base first variation in
R6 is unchanged through the Q integral, and the signed mean height change
is the FULL original L u. Pairing it with P u gives (P+L)u before any
absolute bound or limit. This ordering is essential when signed height
increments have only an even compensated small-jump interpretation.

For b_i=a-v_i+e_i, multiplying by F'=-pF/u and applying Euler homogeneity
gives precisely -p a E+R_phys-E_phys. The displayed nonnegative remainder
R_phys includes a(1-1/u). Hence c0>=p sup a is a valid physical risk clock;
an actual positive source excess e_i remains a literal debit.

## 5. Boundary signs and cap removal

For psi=exp(-gamma t), integrating D=partial_eta-b0 partial_r gives

    psi(T)A(T)-A(0)+gamma integral psi A-Coarse+Fine.

Thus the initial age face is favorable and the terminal face is adverse,
as in R18. Inverse shear fixes the centres while future covariance increases
with lag. Since the heights are current-target heights, Gaussian data
processing implies A(t)<=R E(t,R) on the SAME complete clock. This absorbs
only (gamma+c0)R of the coarse face. For gamma=1/(4R), c0R<=1/4, half of
that face remains, with the true terminal and exit allowances still present.

The concave cap rho_M(H)=MH/(M+H) keeps the original law and changes the
height drift favorably. Its feature error is uniformly at most p/(tau M)
for p>=1. The arithmetic conditional-height feature converges monotonically,
without that uniform rate. At each fixed Q, polynomial endpoint growth and
the Gaussian-tilted original marginal give the needed L2 cap convergence.
Histories at fixed positive lag have the integrated logarithmic dominator;
positive terms pass by lower semicontinuity. The paired classical generator
uses its local derivative and full subcritical-tail bounds. This supports
the finite-classical cap passage, with the exact original source retained.

## 6. What this audit does not establish

The native j/alpha/lag limit requires its own compactness and law/profile
identities. The finite-cap colour floor cannot be sent through alpha first.
The coarse lower bound must use the same carrier, actual current heights,
observer amplitude, core masses and receiving geometry. Neither finiteness
of the histories nor the new positive source/Fisher margin proves that
their signed total is smaller than that coarse gain. That strict relative
comparison is the current unresolved mathematical step.
