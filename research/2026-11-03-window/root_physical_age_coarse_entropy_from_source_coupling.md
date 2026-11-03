# A quantitative coarse entropy bound for the same physical source age

Date: 3 November 2026. Author: /root.
Status: new auxiliary theorem; independent audit requested.
This pays a SAME-law physical spatial observation at the ballistic age
scale. It does not exchange the fixed-age fine-observation limit and does
not bound RBE's fine nonlinear current.

## ACE1. One actual law, one genuine source, and the observed ratio

Let P be an existing conservative adapted PURE-JUMP kinetic law in d
dimensions, X'=V, with zero symmetric-truncation drift, no continuous
velocity martingale part, and predictable increment-even velocity row

    K_t(w)<=Lambda |w|^(-d-sigma),   0<sigma<2.

Retain an actual finite source with deterministic marked compensator
lambda_0 dt Gamma(dw), where lambda_0>0 and Gamma is a probability supported
in |w|<=B. The source is a genuine part of the original row; it changes
neither the physical process nor its future after a source. Keep its true
PRE/POSTphase. A fixed ball channel below the stable lower floor is an
example. No Markov property, initial moment, or phase density is needed
for the full-row Student-observation conclusion below.

Start the age at zero, put c=1/h, and define

    T_h(t)=c sum_(source tau<=t) exp[-c(t-tau)],
    mu_t=Law(X_t),       n_(h,t)=E[T_h(t) delta_(X_t)],
    m_(h,t)=1-exp(-t/h).

Source compensation gives mass(n_(h,t))=lambda_0 m_(h,t). For a positive
spatial observation density g_ell set

    M_(t,ell)=mu_t*g_ell,
    N_(h,t,ell)=n_(h,t)*g_ell,
    r_(h,t,ell)=N_(h,t,ell)/M_(t,ell).

These are the ORIGINAL ordinary and recent populations with ONE common
independent observation. Under the whole ordinary graph this is RBE's
spatially observed ratio; that graph is not needed here. Define the
mass-corrected nonnegative entropy

 H_(h,t,ell)=integral M_(t,ell)
          [r log(r/lambda_0)-r+lambda_0]dx.             (ACE1)

Use 0 log0=0 and retain the initial missing-age mass explicitly.

## ACE2. A true source cohort and an ordinary future with the same past

Fix terminal t. Disintegrate the actual point measure of sources in
0<s<t by time, PREhistory and mark. Its PREhistory marginal is exactly
lambda_0 ds times the original deterministic-time past law, by compensation
of predictable past tests. Its mark law is Gamma. Its conditional future
is the ACTUAL source future, including the true postvelocity V_s+w.

For the same incoming history draw an independent ordinary original
future conditional on that history at deterministic s. Call the two
terminal positions X_t^src and X_t^ord. The ordinary endpoint marginal,
after averaging that incoming history, is mu_t for each s. With u=t-s,

    X_t^src=X_s+u(V_s+w)+R_src,
    X_t^ord=X_s+u V_s+R_ord,
    X_t^src-X_t^ord=u w+R_src-R_ord.                    (ACE2)

Each R integrates the subsequent velocity increments from its own actual
starting velocity. Thus the unbounded incoming velocity cancels EXACTLY.
No comparison of the entire future path laws or differentiation of a
stochastic flow in its initial velocity is used.

Conditional estimates for the source future follow by optional sampling
at each genuine source stopping time. To formalize the disintegration,
first sum over those stopping times, using their original future and
true posthistory, and then disintegrate this finite marked measure. It
introduces no future-count bias. The ordinary comparison future is drawn
from the original deterministic-time conditional law. Both conditional
moment bounds hold on their respective actual measures. No source-Palm
posterior or arbitrary off-support receiving value is substituted.

## ACE3. Full-row fractional displacement, without initial moments

For 0<q<sigma, the full stable upper row and evenness give uniformly after
any stopping-time past

 E[sup_(0<=r<=u)|V_(s+r)-V_s|^q | F_s]<=C_q u^(q/sigma). (ACE3)

Indeed split at jump size R/2. A larger jump has conditional probability
at most C u R^(-sigma). The smaller compensated martingale has conditional
quadratic variation at most C u R^(2-sigma), so Doob supplies the same
C u R^(-sigma) maximal-tail bound. Evenness makes the finite-annulus drift
zero. Integrating min(1,C u R^(-sigma)) against q R^(q-1)dR proves ACE3.
The argument uses the unchanged original row after every stop.

Since |R_src| and |R_ord| are at most u times the corresponding increment
suprema, ACE2--3 imply

    E|X_t^src-X_t^ord|^q
              <=C_q[B^q u^q+u^(q+q/sigma)].             (ACE4)

The source q-moment can replace B^q. Normalize the recent measure as
nu_(h,t)=n_(h,t)/(lambda_0 m_(h,t)). Its genuine cohort mixture has lag
density c exp(-cu)/m_(h,t), 0<u<t. Mixing the couplings above constructs
a coupling pi_(h,t) of nu_(h,t) and mu_t with

    integral |x-y|^q d pi_(h,t)
       <=C_q[B^q h^q+h^(q+q/sigma)]/m_(h,t).             (ACE5)

The exponential-lag moments are finite Gamma integrals. The denominator
m_(h,t) has not been dropped near the initial time.

## ACE4. Explicit heavy-tailed observation converts coupling to entropy

For the full row take the spatial Cauchy-type density

    g_ell(x)=c_d ell^(-d)
                    [1+|x|^2/ell^2]^(-(d+1)/2).         (ACE6)

For every 0<q<=2 it satisfies

    KL(g_ell(.−x)||g_ell(.−y))
                         <=C_(d,q)|x-y|^q/ell^q.       (ACE7)

Proof: scale ell to one and write delta=x-y. At |delta|<=1 the Hessian
of log g is bounded, and its score integrates to zero against g. Taylor
expansion bounds the KL by C_d|delta|^2. At |delta|>=1 use
1+|z+delta|^2<=2(1+|z|^2)(1+|delta|^2) to bound it by
C_d log[2(1+|delta|^2)]<=C_(d,q)|delta|^q. Combine the two regimes.
All logarithmic integrals are finite under g.

For ANY probability coupling pi of nu and mu, compare two joint experiments
with common latent pair (x,y)~pi and observed kernels g_ell(.−x),
g_ell(.−y). The log-sum/data-processing inequality gives

    KL(nu*g_ell||mu*g_ell)
      <=integral KL(g_ell(.−x)||g_ell(.−y))d pi(x,y).    (ACE8)

Only the displayed coupling cost is needed; the latent measures can be
singular and need have no separate moment. Apply this to ACE5.

## ACE5. The same physical full-row coarse entropy endpoint

Exact mass bookkeeping gives

 H_(h,t,ell)=lambda_0 m_(h,t)
                    KL(nu_(h,t)*g_ell||mu_t*g_ell)
       +lambda_0[m_(h,t)log m_(h,t)-m_(h,t)+1].          (ACE9)

For 0<=m<=1, its last bracket is between zero and 1-m. Therefore

 H_(h,t,ell)
   <=C_(q,d,sigma,Lambda) lambda_0
         [(Bh/ell)^q+h^(q+q/sigma)/ell^q]
                         +lambda_0 exp(-t/h).         (ACE10)

This is uniform over the actual adapted FULL-row law and arbitrary
initial phase probability. It retains the fixed bounded genuine source
and the same ordinary/recent physical populations.

On a positive time buffer t>=t0, at ell>=h and 0<h<=1 this gives a
uniform bound. If ell/h tends to infinity as h tends to zero, the
mass-corrected entropy tends to zero. For psi(r)=(1+r)log(1+r)-r,
the elementary inequalities -r<=psi(r)-r log r<=1 give the same coarse
upper bound up to a fixed constant depending on lambda_0. The uncentered
psi-entropy has its nonzero equilibrium value; it is ACE1 that vanishes.

The observation here is Student/Cauchy-type. It is NOT relabeled as EWR's
compatible reflected stable copy, and no copy-current identity follows
from this endpoint alone.

## ACE6. Gaussian observation with a finite second jump moment

Keep the pure-jump and zero symmetric-truncation drift conventions of
ACE1, and suppose the original law has

    integral |w|^2 K_t(w)dw<=M2.

This includes FPE's bounded-jump setting and CGL's normalized class.
Future velocity increments are conditional L2 martingales. In ACE2 use
conditionally independent futures given the incoming history and source
mark. Their integrated increments have zero means and second moments at
most M2 u^3/2 each. All cross terms, including the source-mark term,
vanish after conditional expectation. With b2=integral |w|^2 Gamma(dw),

    E|X_t^src-X_t^ord|^2<=b2 u^2+M2 u^3,
    W2^2(nu_(h,t),mu_t)
               <=[2b2 h^2+6M2 h^3]/m_(h,t).            (ACE11)

The W2 notation here means the displayed finite transport COST between
the two probabilities; neither marginal is asserted to have a finite
second moment. Equivalently use the explicit coupling throughout.
The exact cancellation of the incoming velocity is what allows this.

For Gaussian observation g_ell=N(0,ell^2 I), the shifted-kernel KL equals
|x-y|^2/(2ell^2). The same coupling/log-sum and mass identities prove

    H_(h,t,ell)
       <=lambda_0[b2 h^2+3M2 h^3]/ell^2
                            +lambda_0 exp(-t/h).      (ACE12)

Thus the SAME physical spatial Gaussian ratio has O(1) coarse entropy
at ballistic blur ell~h, and vanishing mass-corrected entropy when
ell>>h on a positive buffer. There is no Doob change of law, replacement
of the actual future by Gaussian noise, or comparison of different
ordinary priors in this assertion.

## ACE7. The fine and nonlinear-current obligations remain

RBE's fine entropy sends ell->0 at EACH FIXED h. ACE10/12 deteriorate
in exactly that limit. The diagonal ell(h)>=h is not that operation.
These estimates do not bound the full ordinary posterior entropy
H_h(t)=E psi(a_h(t,Z_t)) under the whole graph, or its fine current

    C_h^psi=dH_h+(1/h)E[(a_h-lambda_0)log(1+a_h)]dt.

They also do not identify a physical observation with an EWR chart,
control a chart-pullback derivative, or prove the additive-constant
receiving-log inequality. The cost between this explicit coarse endpoint
and the fixed-h fine endpoint remains a mathematical obligation.

SAC's signed physical C1-test estimate is compatible with ACE. Its
nonlinear entropy test contains the actual posterior gradient and need
not have a uniform physical C1 norm. Coarse entropy does not permit that
test to be inserted in SAC without a separate estimate.

## Sources and novelty scope

The original age definitions and exact fine-current convention are RBE,
../2026-11-02-window/current_reverse_entropy_source_bregman.md,
5007e48bfa7d942b4b23831442a2ebb1693fe592, and FPE,
../2026-11-02-window/current_full_phase_reverse_entropy_balance.md,
2e4c173f72fdad9b71a21afb867c032fc7fa156b; both read completely. LAC,
../2026-11-02-evening/entropy_logarithmic_age_source_and_chart_budget.md,
e66b02c47e844a23d47258155a76a595dac243a4, supplies a DISTINCT ordinary
logarithmic bound and retains its receiving-trace limitation.

The coupling through actual source PREhistories, exact cancellation of
the incoming velocity, Student shift entropy and quantitative same-
physical-cohort endpoint are derived above. These are not the existing
GLA amplitude comparison or MCL changed-observation comparison. No
uniform fine entropy or full-target result is claimed.
