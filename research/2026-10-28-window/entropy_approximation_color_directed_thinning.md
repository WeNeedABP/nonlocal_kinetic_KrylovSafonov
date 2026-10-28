# Color-directed finite thinning without an exponential defect debit

Date: 28 October 2026. Author: `/root/entropy_approximation`.
Status: complete auxiliary actual-law lemma, author checked; independent
review requested. It does not pay the remaining macroscopic mixed current.

## CDT1. Actual setting

Let P carry an existing conservative kinetic semimartingale on [0,T],
with an immutable F_0-measurable binary tag I, transport X'=V, no continuous
velocity martingale, zero symmetric-truncation drift, and predictable even
jump density K_t(w). Suppose

    lambda nu(dw)<=K_t(w)dw<=Lambda nu(dw),
    nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2.

Let F(t,x,v) be a deterministic classical field in [0,1] whose actual
semimartingale identity is

    dF(t,Z_t)=dM_t+g_t dt,       |g_t|<=epsilon,             (CDT1.1)

with jump increments equal to the receiving-value differences of F.
The pointwise source bound may be imposed only dt x P-a.s.; all finite
changes below are equivalent. Set delta_0=E|F(0,Z_0)-I|.
The global source bound is an explicit premise of this lemma. An old
bound only on E_P integral |g| is not silently promoted to it.

Fix an even finite mark region E bounded away from zero, and an even
predictable density 0<=J_t(w)<=K_t(w)-lambda_0|w|^(-d-sigma) supported
on E, where 0<lambda_0<=lambda. Its total rate is bounded by a finite
deterministic number, which may be arbitrarily large. Assume its support
satisfies

    (1-2I) delta_w^2 F(t,X_(t-),V_(t-))>=0,               (CDT1.2)
    delta_w^2 F=F(v+w)+F(v-w)-2F(v).

Then there is an actual equivalent law Q with unchanged tagged initial
law and jump density K-J. Under Q the following bounds hold:

    sup_(t<=T) E_Q|F(t,Z_t)-I|<=delta_0+epsilon T,
    E_Q integral_0^T |g_t-L_JF(t,Z_t)|dt
                                     <=delta_0+2epsilon T,
    E_Q integral_0^T Gamma_(K-J) F(t,Z_t)dt
                                     <=2(delta_0+epsilon T). (CDT1.3)

All three constants are independent of the finite removal rate, the
annulus, and the likelihood supremum. The kernel keeps lower bound
lambda_0 and upper bound Lambda and remains increment-even.
The displayed energy includes every jump size of the actual kernel K-J.
If the pre-change full-kernel energy is needed under Q, pointwise stable
comparability gives Gamma_K F<=(Lambda/lambda_0)Gamma_(K-J)F, so it has
the same bound with this structural factor.

## CDT2. Genuine finite-channel construction

The annular exponential

    D_t=exp(integral_0^t integral J_s(w)dw ds)
             product_(s<=t, Delta V_s in E)
                            [1-J_s(Delta V_s)/K_s(Delta V_s)]

is strictly positive and bounded above by exp(q_*T), where q_* is an
upper removal-rate bound. Its compensated product rule makes it a local
martingale. Localization followed by its deterministic upper bound gives
E[D_T|F_0]=1. Thus dQ=D_T dP defines an equivalent law and preserves the
tagged initial distribution. The standard finite-jump product rule for
D times each test martingale identifies the new compensator as K-J.
Evenness of J makes its symmetric-truncation first-moment correction zero.
This is the same explicit finite-channel change used in FBH1, now with
an I-dependent but predictable channel. No Markov uniqueness is needed.

Under Q the SAME field satisfies

    dF=dM^Q+(g-L_JF)dt.

Because J is even and finite,
L_JF=(1/2)integral J(w)delta_w^2 F dw. By CDT1.2,
(1-2I)L_JF>=0. The nonnegative bounded defect

    U=|F-I|=I+(1-2I)F

therefore has decomposition

    dU=dN+epsilon dt-dA,
    dA=[epsilon-(1-2I)g+(1-2I)L_JF]dt>=0.              (CDT2.1)

At every fixed finite channel, all its drift terms are integrable and
the bounded field gives a square-integrable compensated martingale.
Taking expectations yields

    E_Q U_t+E_Q A_t=delta_0+epsilon t.                 (CDT2.2)

This proves the first bound. Since the actual signed drift is epsilon-
dA/dt and multiplication by 1-2I preserves absolute value,

    E_Q integral |g-L_JF|<=epsilon T+E_Q A_T
                           <=delta_0+2epsilon T.

Finally Ito's formula for U^2 gives

    E_Q [N]_T=E_Q U_T^2-E_Q U_0^2
              -2epsilon E_Q integral U_t dt+2E_Q integral U_t dA_t
       <=E_Q U_T+2E_Q A_T
       <=2(delta_0+epsilon T).

Its jump bracket is exactly the stated integral of Gamma_(K-J)F.
This proves CDT1.3. The exponential likelihood is used only to establish
the actual law and equivalence; it never multiplies the analytic bounds.

More generally replace epsilon dt by dR_t=|g_t|dt in CDT2.1, and use
dA_t=[|g_t|-(1-2I)g_t+(1-2I)L_JF]dt. Exactly the same expectation and
square identities give, with eta_Q=E_Q R_T,

    sup_t E_Q U_t<=delta_0+eta_Q,
    E_Q integral |g-L_JF|<=delta_0+2eta_Q,
    E_Q integral Gamma_(K-J)F<=2(delta_0+eta_Q).        (CDT2.3)

If only eta_Q<infinity is known, first stop when R_t+A_t reaches n.
The bounded defect justifies the stopped identities. Their expectation
bounds make A_T integrable and bound the stopped brackets uniformly;
monotone convergence/Fatou and bounded convergence for U then give the
displayed conclusions. Square integrability is thus obtained from the
estimate, rather than assumed from an L1-only source budget.

This is useful when a deterministic source envelope and the unchanged
stable moment bounds control eta_Q independently of the removed rate.
It is not an estimate of eta_Q from its P counterpart. The original
pointwise premise implies eta_Q<=epsilon T directly. For a continuous
finite-variation original source, the same argument uses its total
variation in place of |g|dt, provided that variation is independently
controlled under Q.

## CDT3. Consequence for a sharp near-binary family

Suppose delta_0<=D alpha, epsilon<=H_0 alpha, and F_alpha retains NBM's
sharp equal-time modulus with prefactor exp(C_0 alpha). Taking

    J=(K-lambda_0 nu)1_E
             1_{(1-2I)delta_w^2 F_alpha>=0}

homogenizes every outward paired-color increment in E. Its remaining
variable multiplier is supported only where the paired increment points
strictly toward the initial tag. The same actual family under Q has
near-binary, integrated-source, and full color-energy constants independent
of E. Consequently the already proved NBM microscopic current theorem
applies with uniform constants, even if the finite annulus E=E_alpha
changes with alpha. Tightness and stable moment estimates remain uniform
because the upper and lower characteristic bounds remain structural.

This improves FBH's exponential likelihood transfer for this selected
channel. It does not homogenize the retained inward-sign increments.
At an exact low plateau all paired increments are nonnegative; a small
microscopic perturbation can make selected ones strictly negative, so
the missing channel cannot be discarded just by passing F_alpha to I.

## CDT4. A tolerant version keeps the classifier unchanged

Let omega(w)>0 be even on E and integrable there against nu. Write the
full multiplier as A+k with additive copy amplitude A>0 and residual
lambda_*<=k<=Lambda_*, and put Delta=Lambda_*-lambda_*. For a>0 choose

    J=(k-lambda_*)nu 1_E
          1_{(1-2I)delta_w^2 F>=-a omega(w)}.            (CDT4.1)

This is a finite actual thinning and makes the residual multiplier
constant lambda_* except on E^c and the strict retained set. It gives

    (1-2I)L_JF>=-a kappa_omega,
    kappa_omega=(Delta/2)integral_E omega(w)nu(dw).

Thus CDT1.3 remains valid with epsilon replaced by

    b=epsilon+a kappa_omega.                           (CDT4.2)

The field F, its range and its sharp modulus are unchanged. No convex
velocity correction or artificial source term is hidden in its classifier.
This tolerant sign rule has the same favorable cost as a bounded convex
velocity strictification, expressed directly in the paired increments.

Because U is nonnegative at every receiver,

    (1-2I)delta_w^2 F=U(v+w)+U(v-w)-2U(v)>=-2U(v).

Consequently every retained variable increment obeys

    U(v)>a omega(w)/2.                                 (CDT4.3)

This exact inclusion is the starting point for the scale-local current
certificate in the companion note. It replaces an exponential likelihood
loss by a controlled drift cost, but the latter cannot simply be erased.

## CDT5. Scope

The lemma uses the original source's pointwise bound; it does not follow
from a source bound known only in the original occupation. It applies to
predictable controls retaining I and therefore does not assert one common
Markov transition semigroup. It preserves the exact field and all finite
receiving values. The only new unproved task is mathematical: use the
inward/tolerated channel structure to pay its macroscopic mixed reveal
current, rather than merely its live-color energy. Neither CDT nor its
application claims a solution of the unrestricted target.
