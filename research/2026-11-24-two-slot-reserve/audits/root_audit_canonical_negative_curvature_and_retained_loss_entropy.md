# Root audit: canonical negative curvature and retained source information

Date: 24 November 2026 UTC. Reviewer: /root.
CANDIDATE_VERSION:
NCB38 `notes/reserve_canonical_influence_negative_curvature_and_noise_entropy.md`,
`5b490cc8c894ce5d35d7b989d4a28ae83e041cd2`;
LSE38 `notes/transfer_loss_entropy_retaining_source_information.md`,
`4bc6bc1803592b20c33d952bcb3103470cab035e`.
REVIEW_MODE: complete exact sources read; algebra and fragile integrations
independently reconstructed. This is not formal verification.
VERDICT: **NO_GAP_FOUND in the stated analytic and parameter scopes**.

## 1. NCB: canonical regularity and the exact debit

For every nonempty actual colored source, a positive portion of that
mass lies in some compact set. Its Gaussian lower bound for A_i, and
P<=||K||_infinity M, give a bound of the form
R_i^(p-1)<=C exp((1-p)|y|_Gamma^-1^2/2+C|y|).
Multiplying by the source Gaussian leaves a strictly negative
quadratic coefficient p. This supplies every locally needed
backprojection derivative, even for a prior without moments.
The implicit source derivative has positive denominator. Thus
the canonical source extension is smooth on all finite source
compacts, with no hidden density premise.

For F(z,t)=int K ell_i(t,y), I obtain
F_tt=2c[k+(m-1)B_o t^(m-2)] and
F_et=2c t^(m-1)partial_e B_o. The exact Hessian is
F_ee-F_et^2/F_tt, giving N1 with coefficient 2c.
Since ell_i is nonnegative, the frozen Gaussian term is at least
-kappa_e^2 h_i. This is only the frozen term; the negative
canonical-source response must remain.

The normalized conditional Gaussian tilt has
Gamma^(1/2)grad log B=E_rho xi. Its entropy variational formula
gives |E_rho xi|^2<=2D_z. Removing only k from the positive
Schur denominator therefore gives

    A_(i,e)<=4t0 a_i kappa_e^2 D_z/(m-1).

Here c s_i^m B_o=t0 a_i, so there is no missing source-normalization
factor. Integrating the actual tagged source measures proves N8.
GEM gives D_noise<=(1-p)E/p; the coefficient becomes
4t0(1-p)/(2-p)<=2. The frozen absolute Hessian is integrable
by W2+Z, and the response by D_noise. Both signs are therefore
honest finite integrals.

The bound with arbitrary old-source weights 0<=q_i<=Q follows
by discarding only the positive Hessian part. It supplies no
bound for weights on translated source measures. Applying it
along a finite jump without a new transfer lemma would be an
invalid change of population; NCB explicitly excludes that step.

## 2. LSE: complete tilted entropy and coefficient-one loss bound

Writing chi=b^m R^(p-1), direct integration gives

    int chi log chi = T_source-E,
    G=int(chi log chi-chi+1)=T_source-E-I+M.

The conditional entropy chain rule gives the second identity
G=D_noise+G_source. PKD bounds every signed source term, so
all subtractions are finite. Since I-M>=-Z/k,
G<=T_source-E+Z/k<=T_source+Z/k.

For the scalar inequality, when x>2a the desired difference
reduces to (u-1)log(u-1)-u log(u/2), u=x/a>2.
It vanishes at 2 and has nonnegative derivative
log[2(1-1/u)]. This verifies the coefficient one in front of
T log^+T. When d=p t0<=1/e and dr>1,

    phi(r)-r log(dr)=1-r(1+log d)>=0;

the other case is immediate. Consequently
int ell log ell<=Z log[2(k+2)]+p t0 G, exactly as claimed.
Normalizing the equal-mass loss comparison adds Z log(M/Z),
not an independent mass remainder.

The Gaussian exponential moment at any 0<theta<1/2 gives

    W2-nZ<=D_loss/theta
              +nZ{log(1/(1-2theta))/(2theta)-1}.

The reference noise is standard Gaussian independently of the
source, so this step has no position-moment assumption.

## 3. LSE: signed parameter arithmetic

At fixed k,nu,Sigma and Gamma=p^r Sigma, PKD and GCB give the
COMPLETE derivative

    partial_p Z=-t0 T_source+r(W2-nZ)/(2p).

The second term has the unfavorable sign when p decreases and
has been retained. With theta=(1+r)/4, the coefficient of G
in its upper bound is 2r t0/(1+r). Substituting
G<=T_source+Z/k leaves
-(1-r)t0 T_source/(1+r). Every other term is bounded by
C_(n,r)(Z/p)log[2(k+2)M/Z]. Multiplication by p'<0 reverses
the upper derivative inequality and yields precisely L10.

This calculation is scoped to the common positive-band
differentiability assumptions. It is not a constructed annealing
law, a payment of Sigma's independent contraction, or an
endpoint argument. At r=1 this proof loses its positive fraction
and its exponential-moment parameter reaches the forbidden
endpoint; the note does not hide that failure.

## 4. Consequences and exclusions

NCB is an exact old-source local-curvature estimate. LSE is an
exact joint-entropy bound and a conditional varying-parameter
inequality retaining its covariance debit. Together with FLI
they sharpen the analytic resources for the natural current
question, but do not prove a finite stable receiving-current
comparison. The true receivers, original source constraints,
stopped deaths if used, and native macroscopic/fine-age
interfaces remain separate. The original Holder target is OPEN.
