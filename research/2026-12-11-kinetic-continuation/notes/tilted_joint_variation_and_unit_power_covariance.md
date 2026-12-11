# Controlling the tilted joint measure and the full power-induced covariance

11 December 2026, entropy worker. Claims **TJV39** and **UPC39**.
Written auxiliary lemmas. These address the exponent-one covariance
scaling in the power derivative. They do not absorb any additional
calendar contraction or the actual stable current.

## Notation and conclusions

Use the Gaussian one-hot optimum and notation of FRT39
(finite_receiver_transfer.md). The relevant 24 November sources are
GEM38 (89dda5e0947580561628fca950defa862ca0d020), PKD38
(9f06ff6f2bf7212fd538c4f03fc50f2335a59066), FLI38
(3362ad4e91d028ac7be7b992b7ab5979be2dfb5a) and LSE38
(4bc6bc1803592b20c33d952bcb3103470cab035e). In particular

    dB = nu_i(dz) K(y-z) dy   (retain and sum the two tags),
    xi = Gamma^(-1/2)(y-z),    X(z,i) = -m log b_i(z),
    Y(y,i) = -(1-p)log R_i(y), chi=exp(Y-X),
    g_i=R_i^p,    g=sum g_i,   A=log(eU/Z),
    B_*=1+A/sqrt(pk),   delta=p B_*=p+sqrt(p/k) A.

Here U is total tagged mass and Z the nonnegative Moreau gap.
We consider positive mass in both tags, so 0<Z<=U. The tilted joint
measure is chi dB. Its source and output marginals are a_i nu_i
and gP dy, respectively, where a_i=b_i+k b_i(1-b_i). The source
entropy T is PKD38 P6. Write

    V=t0 p(1-p) sum_i int P g_i |Gamma^(1/2)grad log R_i|^2 dy.

For arbitrary finite priors, all 0<p<=1/4, k>=1,

    int |chi-1|dB <= C B_* Z,                                  (1)
    V/2 <= t0 p T + C_n [sqrt(delta)+delta] Z A.               (2)

The first is a joint variation estimate, not a bound on either
marginal alone. The coefficient of the leading entropy in (2) is
one. In PKD38's and GCB38's positive-band differentiation scope,
for fixed Sigma>0 and fixed prior and k, (2) gives

    d/d log p Z(p,p Sigma)
        =V/2-t0 p T <= C_n [sqrt(delta)+delta] Z A.             (3)

This includes the whole p-induced covariance, with no additive
mass cost. In particular the relative error at a fixed positive
gap fraction vanishes even for fixed k. Nothing in (3) estimates
a further Sigma variation or a change of prior.

## 1. A level test using the two actual marginal discrepancies

Let tau_i=K*nu_i/P. The input Euler identities give

    sum int |a_i-1| dnu_i<=2Z,                                 (4)
    sum int P |g_i-tau_i|<=5Z.                                  (5)

For (4), a_i-1=(1-b_i)(k b_i-1) and
sum int(1-b_i)dnu_i=Z/k by GEM G2. For (5), conditional Jensen
gives g_i>=K*(b_i^2 nu_i)/P. Thus the sum of integrated negative
parts of g_i-tau_i is <=2Z/k. Its signed integral is I-U<=Z
by GEM G2, proving (5).

For every bounded nondecreasing F on [0,infinity), the monotone
relation chi=exp(Y-X) and the exact two marginals imply

    0<=int (chi-1)(F(Y)-F(X))dB
      =sum int P(g_i-tau_i)F(Y_i)dy
                        - sum int (a_i-1)F(X_i)dnu_i
      <=7 Z ||F||_infinity.                                    (6)

No integrability of X or Y separately is required. For r>0 take
F(s)=min(s,2r). On r<=X<=2r and chi<1 one has Y<X,
F(X)-F(Y)=X-Y>=1-chi. Hence

    int_{r<=X<=2r} (1-chi)_+^2 dB <=14 r Z.                    (7)

On the other hand,

    B{X>=r} <= Z/[k(1-exp(-pr/2))]
             <= C Z/(k p r)              if 0<r<=1/p.          (8)

The first inequality uses b=exp(-pX/2) and the same GEM identity.
Cauchy--Schwarz on each of these dyadic bands costs at most
C Z/sqrt(kp) in the integral of (1-chi)_+.

Set r1=1/sqrt(kp)<=1/p and r0=r1 Z/U. For X<r0 use
(1-chi)_+<=X, giving at most Z/sqrt(kp). For X>r1 use
(8), at the same cost. From r0 through r1 there are at most
C log(eU/Z) dyadic bands. This proves the stated estimate on
the negative part. Since int(chi-1)dB<=Z, (1) follows.

## 2. Centered tilted noise moments

The generalized entropy of chi satisfies

    G=int (chi log chi-chi+1)dB
      = T-E-I+U <= T+Z/k,  pT<=E<=10 Z A,                      (9)

where I=int chi dB, E=sum int P g_i(-log g_i).
These are LSE L1--2, PKD P8 and GEM G7. Put W_1=|chi-1|
and M_1=int W_1 dB. By (1), M_1<=C B_* Z. Also

    int W_1 log W_1 dB <= G + M_1.                             (10)

At W_1<=1 the integrand is nonpositive. Otherwise chi>2,
and x log x - x +1 is increasing for x>=1, which proves (10)
by W_1<=chi. All zero logarithms use the continuous convention.
For any 0<=M<=C B_* Z one has
M log^+(U/M)<=C' B_* Z A. For M<Z this uses monotonicity of
M log(eU/M) up to U, and for M>=Z it is immediate.

For 0<epsilon<=1/2 apply the entropy inequality with density
W_1/M_1 against dB/U and test (1-epsilon)|xi|^2/2. The standard
Gaussian exponential moment is epsilon^(-n/2). Thus

    (1-epsilon)(p/2) int W_1 |xi|^2 dB
        <=p T+C_n delta Z [A+log(1/epsilon)].                  (11)

This also holds at M_1=0 by direct evaluation. Take
epsilon=min(1/2,sqrt(delta)) and use pT<=10ZA to get

    (p/2) int (chi-1)(|xi|^2-n)dB
      <= p T+C_n [sqrt(delta)+delta] Z A.                      (12)

Here centering costs at most n p M_1/2. The estimate
delta log(1/delta)<=C sqrt(delta) for delta<=1 was used.
Taking epsilon=1/2 separately gives

    p int W_1 |xi|^2 dB <= C_n (1+delta) Z A.                  (13)

## 3. The centered ordinary output term via a signed score

Put m_P(y)=E_B[-xi | y]=Gamma^(1/2)grad log P(y) and
W_2=|chi-g(y)|. This W_2 is a local notation for a density,
not GEM's integrated second moment. Its output marginal under dB
is <=2gP<=4P. Its total mass is <=C B_* Z by (1), (5).
As E_P exp(|m_P|^2/4)<=2^(n/2) for the normalized output law
P dy/U, Jensen or the entropy inequality yields

    p int W_2 |m_P|^2 dB <= C_n delta Z A.                      (14)

Indeed a density bounded by 4 relative to P and of mass M has
second moment at most 4M log(4 times 2^(n/2) U/M).
The same argument on dB with density |g-1|<=1 of mass <=5Z
gives int |g-1| |xi|^2 dB<=C_n Z A. By (13),

    p int W_2 |xi|^2 dB <= C_n (1+delta) Z A.                   (15)

Denote differentiation in whitened coordinates by D=Gamma^(1/2)grad.
Differentiating each positive Gaussian ratio at fixed source decisions
gives the exact total score identity

    Dg = p E_B[(chi-g(y))(-xi) | y].                            (16)

Indeed the i-th tilted output first moment is g_i times the posterior
mean of -xi using b_i^m nu_i, while the base mean is m_P. No tag is
erased in the conditional tilting of (16).

The Gaussian Hessian formula and one integration by parts give

    int (g-1)(|xi|^2-n)dB
        =int (g-1) D.D P dy =-int P m_P.Dg dy.                 (17)

These integrals are well defined. The left side uses bounded g-1;
the product on the right is integrable by (14)--(16). Use a smooth
cutoff at whitened radius R with gradient bounded by C/R. Its
boundary term vanishes since int P|m_P|<=sqrt(n) U. Local
differentiation is legitimate for arbitrary finite priors.
Equations (14)--(17) now show

    |int (g-1)(|xi|^2-n)dB|
        <= C_n sqrt(delta(1+delta)) Z A.                      (18)

## 4. Complete covariance bookkeeping

The actual FLI38 identity, traced in the whitened directions, reads

    V=t0 int [(1-p)(g-1)+p(chi-1)] (|xi|^2-n)dB.              (19)

In fact FLI's joint loss has output term t0(1-p)g and tilted
term t0 p chi. The other terms depend only on the sender and
vanish against centered Gaussian noise. Combining (12), (18)
and (19) proves (2). For compact priors on a fixed positive
covariance and parameter band, the GCB38 Gaussian derivative in
direction Gamma is V/2 and PKD38 gives the fixed-covariance
log-power derivative -t0 p T. This proves (3) under their stated
differentiation hypotheses.

The new comparison controls the power-induced part of a moving
covariance even at exponent one. For a schedule Gamma=p Sigma(t)
that also changes Sigma, the derivative in that additional matrix
direction remains separate. Neither a stopped-history inequality
nor a solution of the original equation is inferred.
