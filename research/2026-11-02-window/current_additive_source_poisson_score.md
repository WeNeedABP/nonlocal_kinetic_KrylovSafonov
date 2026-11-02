# Unit births keep the original law and expose an exact Poisson score

Date: 2026-11-02. Author: /root/signed_current, following /root's
confirmation that the base criterion needs entropy integrability rather
than a deterministic ratio cap. Status: exact alternative source
construction and base reduction; independent audit requested.

This changes the auxiliary weights used in MCG/BCR. It does not change
the original physical law, select a new continuation, or claim a bound
for the remaining fine spatial entropy current.

## ASP1. Retain every actual A birth with weight one

Use the same genuine finite selected category A as WSA/MCG. Its count
N_A has deterministic intensity lambda>0 and its compact even mark
law is Gamma. The remaining physical jumps and all actual dependencies
are retained. Work on the inherited buffered bounded-jump horizon
[0,T], with the actual velocity moments needed for the displayed fluxes.

Set the old weight G=1 and give every A birth weight b=1. Define

 B_h(t)=sum_(tau<=t) k_h(t-tau),
 k_h(a)=h^(-1)exp(-a/h),
 m_t=Law(Z_t),       n_h,t=E[B_h(t)delta_(Z_t)].       (ASP1)

The true receiving source is

 S(dt,dx,dv')=lambda dt E[delta_(X_t)(dx)
                           integral Gamma(dw)delta_(V_t+w)(dv')]. (ASP2)

Its finite mass is lambda T. The old phase population has its original
physical equation, without an extra flag-source term. The recent phase
population has the same physical state evolution and the additional
source S/h and death -n_h/h. For a deterministic original state row,
the two populations use that SAME row; no equivalent-law modification
of its A intensity is needed. For a general history-dependent row one
must retain the actual weighted row measures, rather than infer common
state coefficients after projection.

There is no deterministic cap h n_h<=m. What replaces it is

     0<=B_h(t)<=N_A(T)/h,       E N_A(T)^p<infinity   (ASP3)

for every finite p. The selected count is Poisson of rate lambda;
these moment assertions concern that count, even when the future
physical path depends on all its jumps. Holder with the actual velocity
moments pays every fixed-h flux moment used below.

In particular n_h,t is absolutely continuous with respect to m_t,
and, for psi(r)=(1+r)log(1+r)-r,

 F_psi(m_t,n_h,t)<=E psi(B_h(t))<infinity.           (ASP4)

This is conditional Jensen. It also holds after ANY common probability
observation. Thus finite-h entropy convergence and ordinary integral
differences can be justified by integrability, without inserting a cap
that ASP1 does not possess.

## ASP2. Whole-source escape still uses the one actual continuation

Keep WSA's positive compact hyperplane carrier E and its continuous
normal/offset on E. An ordinary phase-null event is null on almost every
actual path at almost every time. Since N_A(t) is finite almost surely,

 E[N_A(t)1_bad(t,Z_t)]=0

at almost every t. Tonelli therefore gives

 E sum_(tau<=T) integral_tau^T 1_bad(t,Z_t)dt=0.     (ASP5)

This is the needed source/age transfer. It does not use sum b<=G.
At an on-E birth the incoming velocity satisfies the old hyperplane,
and its absolutely continuous A mark is transverse almost surely.
Right continuity of V and continuity of the hyperplane on E then
give zero occupation of E for almost every age in a random positive
interval after that birth, exactly as in WSA2. An off-E birth starts
a positive distance from the closed carrier.

Dominated convergence against the finite source mass lambda T proves

      n_h(E) ->0,
      n_h -> S narrowly on buffered phase strips.   (ASP6)

The second limit is the true POSTbirth source. Projecting ASP6 to the
base preserves it, and S_base=lambda m_base has positive E mass.
Hence the base relative entropies cannot stay bounded: uniform entropy
would give weak-L1 compactness relative to the one old base measure,
contradicting n_h(E)->0 and its positive limiting source mass there.

At the full phase level, S has a transverse part singular relative to
m on E. Lower semicontinuity already implies divergence of the full
phase entropies as h tends to zero. Every fixed-h entropy remains
finite by ASP4; no contradiction is asserted without a uniform bound.

## ASP3. The exact base balance is simpler than BCR

Write M=m_base, N=n_h,base and use their actual velocity fluxes J,JN.
The constant mark rate and the fact that X does not jump give

 partial_t M+div_x J=0,
 partial_t N+div_x JN=(lambda M-N)/h,
 mass(M_t)=1,
 mass(N_t)=lambda(1-exp(-t/h)).                      (ASP7)

There is no multiplicative normalization and no path-law tilt.
Under the whole graph, J=uM and JN=uN, but a renormalized equation
for r=N/M is still an additional theorem, not a consequence of those
two distributional identities.

Convolve all four measures with the same spatial Gaussian. With
r_S=N_S/M_S and

 Psi_lambda(r)=psi(r)-psi(lambda)-log(1+lambda)(r-lambda),
 H_(h,S)=integral M_S Psi_lambda(r_S),
 C_(h,S)=integral (JN_S-r_S J_S).grad log(1+r_S),
 D_(h,S)=integral M_S(r_S-lambda)
                                  log[(1+r_S)/(1+lambda)],

the exact entropy balance is

             H'_(h,S)=C_(h,S)-D_(h,S)/h,
             D_(h,S)>=H_(h,S).                     (ASP8)

The initial recent measure is zero, so
H_(h,S)(0)=lambda-log(1+lambda). With BOTH faces retained,

 integral_0^T C_(h,S)
   =H_(h,S)(T)-H_(h,S)(0)+(1/h)integral_0^T D_(h,S).

Thus a signed upper bound C/h for the integrated current after fixed-h
removal of spatial observation would bound integral H_h uniformly in
h and contradict ASP6. Conversely the carrier premise forces

 lim_(h->0) liminf_(S->0) h integral_0^T C_(h,S)=+infinity. (ASP9)

Finite-h common-convolution entropy convergence follows from ASP4,
data processing and lower semicontinuity. For a concrete adapted
truncation, retain only the first M A births while letting the actual
physical path continue unchanged. The recent weight is then at most
M/h, its base source is bounded by lambda M_t, and these recent/source
measures increase to the displayed ones. Prove the corresponding
source identity first, then pass using ASP3--4, monotone source tests,
the fixed observation scores and the actual count/velocity moments.
The conclusion ASP9 has exactly the same unproved upper-current gate
as BCR, with a cleaner original-law source.

## ASP4. Exact terminal value and scalar-affine entropy

The full retained B time/q clock does not change the deterministic
A intensity. Therefore, with l=t-s and eta=exp(-l/h),

 E[B_h(t)|H_s^C]=eta B_h(s)+lambda(1-eta).           (ASP10)

The old terminal weight is one. Hence after every common observation,

       mD=m,       nD=eta n+lambda(1-eta)m,
       rD=eta r+lambda(1-eta).                     (ASP11)

These priors depend only on the current actual history and l, not on
the future B clock. The whole-source bare Palm response and the
REST/scheduled-B future-value increments are exactly zero. Current
A events retain their genuine additive birth. No future physical
continuation has been replaced.

With kappa=lambda and rho=eta, use MCG's exact convex function

 Phi_eta(r)=psi(r)-eta^(-1)psi(lambda+eta(r-lambda))
                                      +(eta^(-1)-1)psi(lambda).

Then

 F_D=eta(F_0-H_Phi)+(1-eta)psi(lambda)mass(m),
 P_D=eta(P_0-P_Phi),
 L_D=eta(L_0-L_Phi)                              (ASP12)

for either relative-current convention and for every common-channel
entropy loss. The identities require only finite integrals, supplied
by ASP4. The small-lag derivative bounds in MCG15 remain valid with
z=l/h; the physical weight term is now just

 B_Phi=(1/h)integral S Phi'_eta(r)
                         -(1/h)integral n Phi'_eta(r).        (ASP13)

There is no old-flag source term. For a fixed rational velocity
observation, compact-mark moderation gives S_R<=C_R m_R. The small-
lag bound |Phi'_eta|<=C l/h and bounded recent mass therefore pay
the source/death term by C_R l/h^2. The rational state derivative
estimates use r-weighted derivatives integrated against m, hence
mass(n), and fixed actual count/velocity moments; they do not require
a pointwise ratio cap at this step.

Thus the bounded-mass affine entropy/current transfers survive. The
same attenuation eta still multiplies their leading entropy and
current, so no strict contraction of the fine current follows.
Statements using the specific cap h n<=m, or a pathwise birth sum
bounded by an old flag, must NOT be inherited from TLH/SMH/ASI merely
by citing their names. Their kernel comparisons would need a separate
check with the Poisson moment domination appropriate to ASP1.

## ASP5. Exact Poisson score for a localized actual rate perturbation

Fix a deterministic terminal t and put g_h(s)=k_h(t-s)1_(0<=s<=t).
The centered history label is the genuine compensated-count integral

 B_h(t)-b_h(t)=integral_0^t g_h(s)[dN_A(s)-lambda ds],
 b_h(t)=lambda(1-exp(-t/h)).                          (ASP14)

It has

 E[B_h-b_h]=0,
 E|B_h-b_h|^2=lambda(1-exp(-2t/h))/(2h).             (ASP15)

For |epsilon|<h/2 define the positive likelihood

 L_epsilon=exp[-lambda epsilon integral_0^t g_h(s)ds]
                           product_(tau<=t)[1+epsilon g_h(tau)].

This changes only the actual A intensity to
lambda[1+epsilon g_h(s)]; the even marks are unchanged. Orthogonal
remaining jump categories keep their actual predictable compensators.
It is a genuine finite-channel change of law on the original path
space. The row remains admissible with fixed enlarged bounds for
|epsilon|<h/2. Its derivative at zero in L1 is exactly ASP14;
Poisson exponential count moments justify differentiating the finite
product. Therefore for every bounded measurable observable F(Z_t),

 d_(epsilon=0) E_epsilon F(Z_t)
          =E[F(Z_t)(B_h(t)-b_h(t))].                (ASP16)

The derivative of the physical terminal law is thus the signed measure
n_h,t-b_h(t)m_t. The corresponding base derivative is N-b_h M.
After an independent common observation the same formula holds with
that observable included. In particular the conditional score at the
spatial observation is r_S-b_h.

This makes the remaining current problem a precise local response
problem for a constant annular rate in the ORIGINAL state row. It
does not give a uniform entropy bound: ASP15 only supplies the
history Fisher scale 1/h. Nor does it justify a negative perturbation
epsilon independent of h, which could make the A intensity negative.

The A mark has mean zero. The predictable jump covariance of B_h and
V is consequently zero, and the aligned momentum equation is

 partial_t JN+div_x E[B_h V tensor V delta_X]
                                  =(lambda J-JN)/h.           (ASP17)

This is PHS's additional conservation law without the tilted row or
the extra lambda in the reaction. Its proportional-Hessian reformulation
and the limitations of the common-Minty shortcut remain the same.

## ASP6. The genuine history entropy has the critical logarithm

The logarithm in a cap-only entropy argument is not solely a static
calibration. It already occurs in the actual Poisson source label.
Uniformly for t in a fixed interval [t0,T] with t0>0,

          E psi(B_h(t))=lambda log(1/h)+O_(lambda,T,t0)(1).
                                                               (ASP18)

Here is a direct proof that preserves the real source chronology.
Write the actual birth ages as a_i and B=sum_i h^(-1)e^(-a_i/h).
If there is a birth, let A=min_i a_i. Then hB>=e^(-A/h), so

 B log(hB)>=-B A/h
              >=-sum_i h^(-1)e^(-a_i/h)(a_i/h).

Compensation bounds the expectation of the last sum by lambda.
Conversely hB<=N_A(T), and Poisson's insertion identity applied only
to its OWN count gives

 E[B log(hB)]<=E[B log(1+N_A(T))]
                <=lambda E log(2+N_A(T)).          (ASP19)

One may also prove this bound by conditioning on the number of A
points and integrating their exchangeable times. It makes no statement
that the actual future physical continuation is independent of them.
Thus E[B log B]=b_h(t)log(1/h)+O(1). The elementary bound
|psi(B)-B log B|<=1+2B, with 0 log0=0, proves ASP18, since
exp(-t0/h)log(1/h) is bounded and tends to zero.

For 1<p<=2 there is a similarly sharp history power bound:

 lambda[1-exp(-pt/h)]/(p h^(p-1))
      <=E B_h(t)^p
      <=lambda[1-exp(-pt/h)]/(p h^(p-1))+lambda^p.  (ASP20)

The lower bound is (sum x_i)^p>=sum x_i^p. For the upper bound,
write B^p=sum_i k_i B^(p-1), use the count insertion identity, and
then (x+y)^(p-1)<=x^(p-1)+y^(p-1) and Jensen. These are bounds for
the genuine label, with the correct time-dependent first term.

Conditional Jensen therefore gives an actual but nonclosing
O(log(1/h)) entropy bound for every observation. ASP18 does NOT show
that the PHYSICAL base entropy attains that order; for a regular
constant-coefficient process it can lose much of the history
information. Establishing the required loss under arbitrary original
rows is precisely the unpaid receiving/current estimate, not a
consequence of the Poisson count moments.
