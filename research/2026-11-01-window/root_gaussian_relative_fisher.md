# A mass-and-entropy bound for relative Gaussian Fisher information

Date: 2026-11-01. Author: `/root`.
Status: elementary auxiliary proof; independent reconstruction requested.
This improves a ratio-cap Fisher bound. It does not close the signed
two-time heat comparison or establish the target regularity estimate.

## GRF1. Exact statement

Let mu and nu be finite positive measures on R^k, with masses M,N>0,
and nu<=K mu for finite K. Let Sigma be positive definite and put

    m=mu*gamma_Sigma, n=nu*gamma_Sigma,
    D=KL((n/N)dy || (m/M)dy), A=e^T Sigma^(-1)e.

For any direction e,

    I_e(n||m)=integral n |e.grad log(n/m)|^2
                         <=8 N A(1+D),                 (GRF1)
    0<=D<=log(K M/N).

The last logarithm is nonnegative since N<=K M. There is no density,
moment, support or Gaussianity assumption on the latent measures.
Any other common independent observation noise can be absorbed into
those measures before applying the result. Singular Sigma is permitted
on a fixed fiber where it is positive definite, by disintegration.

## GRF2. Entropy controls the old posterior noise score

Normalize mu to a probability. Under P let X have law mu/M, let
Z independently have law gamma_Sigma, and set Y=X+Z. Define Q to
have Y marginal n/N and, conditionally on Y, the SAME conditional
law of (X,Z) as P. Since n/N is absolutely continuous with respect
to m/M, this construction is legitimate and

    D(Q||P)=D.

Let U=e^T Sigma^(-1) Z. Under P it is centered Gaussian with
variance A. If A=0 there is nothing to prove. Otherwise the entropy
variational bound gives

    E_Q U^2 <=4 A [D+(1/2)log 2].                     (GRF2)

For completeness, the bound E_Q F<=D(Q||P)+log E_P exp(F)
follows from Jensen applied under Q to exp(F)/(dQ/dP), first with
bounded F and then by nonnegative truncation. Apply it with
F=U^2/(4A), whose P exponential moment is sqrt(2).

The Gaussian score identity is

    e.grad log m(y)=-E_P[U|Y=y].

It holds for arbitrary finite mu: the Gaussian kernel and its
derivative are bounded continuous functions of the integration
variable for fixed y. Conditional Jensen and the definition of Q
therefore imply

    integral n |e.grad log m|^2
      <=N E_Q U^2 <=4 N A[D+(1/2)log2].              (GRF3)

## GRF3. The new score and the relative score

Under the analogous joint probability with latent law nu/N, the
Gaussian noise still has covariance Sigma. Conditional Jensen gives

    integral n |e.grad log n|^2<=N A.

Use |u-v|^2<=2|u|^2+2|v|^2 and GRF3. The resulting coefficient is
N A[2+8D+4log2], at most 8 N A(1+D), which proves GRF1.
The domination nu<=K mu passes through convolution, so n/N divided
by m/M is at most K M/N. Integrating its logarithm against n/N
proves the displayed bound on D.

## GRF4. A full stable heat-loss consequence

Let G_q^e add covariance q e e^T, and define

    L_q=H(n,m)-H(G_q^e n,G_q^e m), H(n,m)=integral n log(n/m).

The exact relative de Bruijn identity gives dL_q/dq=I_e(q)/2.
It can also be obtained by integration by parts after smooth compact
approximations, followed by the Gaussian score bounds above. Along
this heat flow the Gaussian covariance is Sigma+q e e^T, hence its
directional inverse variance is at most A; data processing gives
D_q<=D. Consequently

    0<=L_q<=N min(D,4 A(1+D)q).                       (GRF4)

The first bound uses conservation of both masses and D_q>=0. For
0<alpha<1, integration of this minimum yields

    integral_0^infinity L_q dq/q^(1+alpha)
      <= N [4 A(1+D)]^alpha D^(1-alpha)
                                  /[alpha(1-alpha)]. (GRF5)

When D=0 the pair is proportional and every loss is zero. Thus the
right side is interpreted as zero. The finite cutoff integral obeys
the same bound. No subtraction of infinite relative entropies occurs:
D is finite by domination, and the unnormalized mass terms cancel.

## GRF5. Actual-family scope

For the old/recent physical pair, the mass of the numerator is of
order one while its ratio cap is of order 1/h. GRF therefore improves
a crude Fisher coefficient of order 1/h to one of order 1+log(1/h),
subject to the exact mass normalization and label conditioning.

An actual future stable Gram has a terminal-direction inverse moment
of order 1/lag after the alpha power. GRF alone therefore still leaves
a possible (1+log(1/h))/lag heat budget. It does not make that budget
integrable at lag zero and does not compare it to the vertical loss.
Any improvement must use actual source/cohort chronology or a signed
two-time identity. This is a stronger quantitative bound, not a
substitute for that unresolved temporal information.
