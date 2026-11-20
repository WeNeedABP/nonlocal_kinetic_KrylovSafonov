# Residual arithmetic bridges transfer to an actual common Gaussian endpoint

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **RGT34**.
Status: exact pointwise same-base-observer transfer and exact residual
Palm weight. Independent audit requested. A logarithmically weighted
finite Gaussian action remains; strict history absorption is not claimed.

## R1. Exact input experiments

Use PMG34's actual posterior-mean bridge,
`duality_posterior_mean_bridge_global_receiving_kernel.md`, blob
**28ecbbb53a0fecdf012b5ba90d9ef59907bf3587**. LBC34,
`mollification_latent_brownian_source_receiving_interface.md`, blob
**9efd75d1130263e5d432329b31af52d4c7936966**, records its latent Brownian
coordinate and exact conditional height/source. Its independent audit
is `challenge_audit_latent_brownian_source_receiving.md`, blob
**e6d3990de0e2663927f1a6db33c7ca5ff683acd8**.

The physical common Gaussian finite action is FCH34,
`root_finite_common_channel_height_contraction.md`, blob
**09286ea592ddafa6741d80ada124495dfb4cdc78**, read completely. Its physical
experiment reveals both branch clocks, keeps their endpoints hidden,
and builds the observer from ONLY the residual clock. All claims below
use that experiment when inserted into its rectangle. They do not use
AGR's differently averaged infinitesimal action.

Fix the physical time and the incoming conditional physical parent mu,
of finite mass, before inserting either current mark. Fix its base
Gaussian covariance Sigma_0=2C>0 from the future residual observer and
the velocity embedding D. The actual capped height fields satisfy
1<=u_i(z)<=U and F(u)=u^(-p), p>0. They are fixed original fields, not
functions selected after a current Gaussian endpoint is seen.

At a residual original Q mark the transported variance theta_j may
depend arbitrarily on its incoming history j, but

    B Q<=theta_j<=A Q,        0<B<=A<infinity.       (R1)

The residual normalized tilt f_j obeys common bounds m<=f_j<=M. The
half-floor branch extraction in AGR retains exactly these bounds.

Write q=Q(1-s). The residual population in this note is observed at
its ACTUAL PMG current velocity V_s, with covariance

    Sigma_s=Sigma_0+2b q D D^T.                       (R2)

Its heights are the exact arithmetic conditional endpoint means
U_i(s)=E[u_i(Z_post)|actual full current bridge past]. Let E_res(Q,s)
be the Hellinger overlap of those observed F(U_i) populations. The
current residual endpoint remains unchanged throughout.

## R2. Remove the nonlinear current coordinate with a finite Gaussian comparison

Use the latent coordinate C_s=v_pre+sqrt(theta_j)B_s of LBC. PMG's
posterior-mean bound gives

    |V_s-C_s|<=L sqrt(q)                              (R3)

with structural L, uniformly in the row, incoming state and fraction.
Choose b'>b. Gaussian completion of the square gives, for every
delta with |delta|<=L sqrt(q),

    K_(Sigma_s)(y-D delta)
       <=C_shift K_(Sigma_0+2b' q D D^T)(y),
    C_shift=(b'/b)^(d/2) exp[L^2/(4(b'-b))].          (R4)

This is valid for any positive Sigma_0, not only scalar-block ones.
Indeed the determinant ratio is at most (b'/b)^d and the supremum of
the Gaussian exponent ratio is one half the square norm of D delta
in the added covariance 2(b'-b)q D D^T, hence at most the exponent
in R4. A positive regularization in that rank-d subspace, followed
by its limit, proves the formula without assigning an inverse to a
singular full matrix. At s=1 both currents coincide and the limit is
the original base kernel.

R4 multiplies the actual nonnegative feature and actual parent before
integration. Thus it bounds each residual colour density by C_shift
times the SAME latent population with enlarged remaining mirror b'q.
No observation test has yet been changed or charged to a source.

## R3. One common Gaussian arithmetic bridge dominates the latent population

Conditioned on j,Q, the latent current density obeys

    p_j,s(c)<=C_m gamma_(A Qs)(c-v_pre),
    C_m=(M/m)(A/B)^(d/2).                            (R5)

The exact conditional endpoint law from C_s=c is bounded below by

    c_r gamma_(Bq)(v-c)dv,
    c_r=(m/M)(B/A)^(d/2).                            (R6)

For R5, compare the bounded-tilt gamma_(theta_j s) marginal to the
larger variance AQs. For R6, the conditional tilted Gaussian variance
theta_j(1-s) dominates the smaller variance Bq with the displayed
factor. These inequalities hold over every receiving velocity.

Since u_i>=1 is positive, R6 yields

    U_i(s,c)>=c_r P_(Bq)u_i(x,c),
    F(U_i(s,c))<=c_r^(-p) F(P_(Bq)u_i(x,c)).          (R7)

Multiplying R5 and R7 and then using R4 proves a pointwise output
density domination by

    C_* = C_shift C_m c_r^(-p)                        (R8)

times the reference population

    n_i^ref(y)=int mu(dz) int gamma_(AQs)(dc-v)
          F(P_(Bq)u_i(x,c))
          K_(Sigma_0+2b'q DD^T)(y-(x,c))dc.           (R9)

The notation (x,c) means its corresponding forecast coordinates if D
is the forecast velocity embedding. All parents and position arguments
are unchanged. In particular theta_j has been removed using TWO exact
Gaussian comparisons; it was not replaced inside its original law.

Set

    Theta_s=Q[A s+B(1-s)],       t_s=AQs,
    Theta_s-t_s=Bq,             beta=b'/B.           (R10)

The symbol Theta_s is a scalar variance, not a current velocity. The reference R9 is
exactly the arithmetic-height population at Brownian time t_s inside
ONE state-independent Gaussian endpoint channel of total variance Theta_s,
with remaining mirror covariance 2 beta(Theta_s-t_s)DD^T. Its endpoint
population is the ACTUAL common Gaussian physical receiver with
variance Theta_s, observed by the ORIGINAL Sigma_0.

## R4. Gaussian arithmetic entropy is monotone when its mirror is small

Here is the required direct theorem, including its constants. Fix a
common total Gaussian variance V>0 and define, for 0<t<V,

    U_i(t,x,c)=P_(V-t)u_i(x,c),
    n_i(t)=the gamma_t current population F(U_i),
            observed with Sigma_0+2 beta(V-t)DD^T,
    E(t)=int sqrt(n_0(t)n_1(t))dy.

If

    0<=beta<=1/[2(p+1)],                              (R11)

then E(t) is nondecreasing, and

    E(t)<=E_G^+(V;Sigma_0)                            (R12)

for every t. E_G^+ is the true finite Gaussian post-jump overlap,
including F evaluated at each original receiver.

For a proof, use the common Gaussian Brownian interpolation; its
height is the bounded Doob martingale U_i. Its exact observed density
equation is

    partial_t n_i=(1/2-beta) D^2 n_i-div_D j_i+B_i,
    j_i=observation of gamma_t F'(U_i) grad_c U_i,
    B_i=(1/2)observation of gamma_t F''(U_i)|grad_c U_i|^2.

Put e=sqrt(n0n1), d=D log(n1/n0),
I=int e|d|^2 and S=sum_i int T_i B_i. Hellinger differentiation and
Cauchy--Schwarz on the ACTUAL coloured conditional populations give

    E'(t)>=(1-2beta)I/8+S
                                  -sqrt[p S I/(2(p+1))]. (R13)

To check the only constant, write j_i/n_i=-p E_i[grad log U_i] and
`S=(p(p+1)/4) int e(E_0|grad log U_0|^2+
E_1|grad log U_1|^2)`. The current pairing is
`(1/4) int e d.(j_0/n_0-j_1/n_1)`, giving exactly the last term in
R13. Minimizing that last expression over S>=0 leaves

    E'(t)>=[1/(p+1)-2beta] I/8>=0.                  (R14)

No independently available source is spent in R12: R13 is merely a
proof of a functional comparison inside this one common Gaussian
channel. One must not add its intermediate S to the physical ledger.
The bounded cap, positive Sigma_0, interior heat smoothness and
Gaussian tails justify the calculation; bounded martingale and kernel
convergence give the endpoint t=V. This includes arbitrary finite
incoming phase measures, which may be singular in position.

## R5. The same-base-observer physical transfer

Take, for example, b'=2b and require

    b<=B/[4(p+1)].                                   (R15)

This can be imposed together with the actual residual matrix-action
restriction by taking b smaller once. Hellinger is increasing in both
densities and homogeneous of degree one, so R8--14 prove

    E_res(Q,s;Sigma_0+2bq DD^T)
       <=C_* E_G^+(Q[A s+B(1-s)];Sigma_0).            (R16)

This is the promised physical-to-operational comparison with NO extra
Q heat at the physical endpoint. It does not identify the two laws:
it bounds the actual residual population by a declared common Gaussian
channel on the SAME original incoming parent, same native height
fields and same base observer. The total Gaussian variance stays
between BQ and AQ, independently of all incoming histories.

In the FCH experiment the original common Gaussian row is
G_(Q')=N(0,c_- Q' I). Thus R16 uses the original common mark scale

    Q'=m(s)Q,    m(s)=[A s+B(1-s)]/c_- .             (R17)

All original scales Q'>0 are present in that branch. This rescaling is
performed only on its positive action comparison, never in the signed
original receiving-height generator.

Let A_G(Q')=B_G(Q')+C_G(Q') be FCH's FULL finite Gaussian source action
on this same incoming parent and Sigma_0. FCH7, or directly its exact
source algebra, says

    A_G=E_G^+-(p+1)E_0+p W_G,    W_G>=0.

Consequently R16 implies

    E_res(Q,s)<=C_*[(p+1)E_0+A_G(m(s)Q)].            (R18)

This uses the full finite action, not only the old infinitesimal
Renyi functional. The mean-height term was bounded above by pE_0
using u_i>=1 and P_G u_i>=0; it was not discarded with an unspecified
sign. No separate Gaussian Bregman or bridge source is added to A_G.

The Palm carrier matching is as follows. Conditional on the existing
past branch skeletons and the future residual observer, a residual
insertion and a common Gaussian insertion have the same PRE physical
parent. Their future endpoint marks are not disclosed. The original
physical dynamics do not anticipate either inserted Q. FCH12 gives
the corresponding original compensators. Thus R18 applies before
their time/clock averaging, with the common branch rate still counted
once. Its structural rate coefficient c is retained in any absorption.

## R6. The exact logarithmic weight still left by mirror integration

Suppose the scalar projected inverse covariance is

    kappa_q=1/[2b(q+c0)],    c0>0,
    nu_a(dQ)=c_a Q^(-1-a)dQ,    a=sigma/2.

Changing Q to Q'=m(s)Q in the A_G term of R18 yields exactly

    int nu_a(dQ) int_0^1 Q kappa_(Q(1-s))
                                     A_G(m(s)Q)ds
       =int nu_a(dQ') w_b(Q',c0) A_G(Q'),             (R19)

    w_b(Q',c0)=int_0^1
          [m(s)^a Q'/[2b(Q'(1-s)+m(s)c0)]]ds.        (R20)

Because m(s) stays in the fixed interval [B/c_-,A/c_-],

    w_b(Q',c0) <= C/b log(1+Q'/c0),                 (R21)

and a matching lower bound holds with a different structural constant.
For example bound m(s)^a above and m(s) below in R20 and integrate
`Q'/(Q'(1-s)+m_min c0)` explicitly. Thus R18 has NOT supplied an
unweighted action absorption: one physical Q'-scale action is repeated
with a true logarithmic multiplicity.

The E_0 term has the finite exact scalar scale

    int nu_a(dQ) int_0^1 Q/[2b(Q(1-s)+c0)]ds
                   =C_a,b c0^(-a).                 (R22)

Indeed fraction integration is `(1/(2b))log(1+Q/c0)` and scaling Q by
c0 leaves a finite integral for 0<a<1. Combining gives the concrete
bound

    H_res,act(fixed future clock)
      <=C_*[(p+1)C_a,b c0^(-a)E_0
               +int nu_a(dQ') w_b(Q',c0)A_G(Q')].    (R23)

If kappa means a matrix trace, multiply by the dimensional factor d.
The action A_G and E_0 still depend on the SAME clock-built Sigma_0;
R23 does not factor them from c0 or replace them by unconditional
means. At the finite positive-lag capped stage all the indicated
pairings have their original localization. The all-scale limit
retains R19--23 as positive extended-value statements.

## R7. The remaining obligation is now explicit

R16 resolves an observation/receiver mismatch: actual PMG residual
interior overlap is controlled by a physical common Gaussian post
overlap on the original base frame. R18 then transfers it to the
finite common-source action retained in FCH's two-clock rectangle.

A complete history bound must still pay the logarithmic weight R20
and the critical base term c0^(-a)E_0 by a strict fraction of the SAME
retained action/coarse/source, or keep the finer Gaussian entropy
profile in R13 and use its exact increments in a Hardy/telescoping
argument. The pointwise bound does not authorize multiplying the
unweighted physical action by an unbounded clock logarithm. No final
native fine-window passage is claimed.
