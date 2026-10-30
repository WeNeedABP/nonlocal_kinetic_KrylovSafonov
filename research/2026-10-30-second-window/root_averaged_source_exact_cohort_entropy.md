# Exact raw recent-cohort entropy for the averaged counting source

Date: 2026-10-30. Author: `/root`.
Status: complete auxiliary proof; independent reconstruction requested.
The construction of the averaged discount was proposed by `/root/age_entropy`
and checked independently by `/root/label_geometry`. This note proves its
exact recent-cohort weight and the resulting entropy estimate. The fixed-
source trace problem and the original target remain unresolved.

## 1. One actual marked law and a positive bounded population

Let an actual kinetic law carry a selected even increment channel
`q Gamma(dw)`, where Gamma is a probability law and q is a finite constant.
The selection is by fresh independent seeds from the actual jump measure;
the chosen channel is dominated by that law's predictable jump intensity.
Let N count the selected jumps. Its compensator in the enlarged filtration
is exactly `q dt`, so it is a rate-q Poisson counting process relative to
that filtration. In particular its future count increments have their
usual conditional Poisson law. No independence of N from the original
kinetic trajectory or from its velocity is asserted.

Define

    A_t=integral_0^t 2^(-(N_t-N_u))du,
    B_t=t-A_t,
    D_t=1+B_t=1+t-A_t.                              (ACE1)

The convention at the jump times inside the Lebesgue integral is
irrelevant. A grows at rate one between selected jumps and is divided
by two at each selected jump. Consequently

    dA_t=dt-(A_(t-)/2)dN_t,
    dB_t=(A_(t-)/2)dN_t,
    0<=A_t<=t,       1<=D_t<=1+t.                   (ACE2)

Write `rho_t=E delta_(Z_t)` and `mu_t=E[D_t delta_(Z_t)]`. The exact product
formula, evaluated at the RECEIVING state at each selected jump, gives
the positive source

    Lambda_t(dx,dv')dt
      =(q/2) E[A_t delta_(X_t)(dx)Gamma(dv'-V_t)]dt. (ACE3)

The remaining forward term is the original actual generator averaged
with weight D; no common row for different history-weighted cohorts is
asserted. The population has nonzero initial data `mu_0=rho_0`, and on
every fixed horizon T,

    rho<=mu<=(1+T)rho,       Lambda([0,T])=E B_T<=T. (ACE4)

Every birth in (ACE3) is an actual selected jump, with weight A_-/2.
Future cohorts retain the original actual continuation and its history.
No independent artificial reset is substituted.

## 2. A uniform exponential moment for q A

For every fixed `0<theta<1`, there is a numerical finite constant C_theta
such that

    sup_(q>0,t>=0) E exp(theta q A_t)<=C_theta.       (ACE5)

One direct proof extends a rate-q Poisson process to the negative time
axis and dominates A_t by its stationary version
`integral_(-infinity)^t 2^(-(N_t-N_u))du`. Its backward interarrival
intervals, multiplied by q, are independent unit exponentials E_j.
The stationary integral multiplied by q has law

    S=sum_(j=0)^infinity 2^(-j)E_j,
    E exp(theta S)=product_(j=0)^infinity
                                      (1-theta 2^(-j))^(-1)<infinity.

The product converges since the sum of `theta 2^(-j)` is finite and
theta is below one. This argument uses only the marginal Poisson count
law and proves (ACE5) for the original marked process. It does not assert
an independent stationary extension of its entire kinetic control law.
All fixed polynomial moments of q A, including
`E[(1+qA)log(1+qA)]`, are therefore bounded uniformly in q and t.

Taking conditional expectations in (ACE2) also gives the exact formula

    E[A_t|F_s]=exp(-q(t-s)/2)A_s
                   +(2/q)[1-exp(-q(t-s)/2)],       0<=s<=t.      (ACE6)

It follows either by the conditional compensated-count equation and its
linear integral equation, or by conditioning on the future Poisson count.

## 3. The actual recent cohort has an exact path weight

Fix `0<h<=t` and include all source births in `(t-h,t]`. Its normalized
recent phase population at t is

    nu_(t,h)=E[W_(t,h) delta_(Z_t)],
    W_(t,h)=(1/h)sum_(t-h<s<=t) A_(s-)/2
            =1+(A_(t-h)-A_t)/h >=0.                (ACE7)

The sum is over the selected jump times. Formula (ACE7) is simply the
pathwise increment of B in (ACE2). It is thus about the SAME actual
source and future continuations, not a replacement marginal process.

Put `c=qh`, `s=t-h`, and `X=q A_s`. Then

    W_(t,h)<=1+X/c,
    E[W_(t,h)|F_s]=a_c+b_c X,                      (ACE8)
    a_c=1-(2/c)(1-exp(-c/2)),
    b_c=(1-exp(-c/2))/c.

The elementary inequality `1-exp(-c/2)<=c/2` gives
`0<=a_c<=1` and `0<=b_c<=1/2`. Moreover (ACE6) at s=0 yields

    L_(t,h):=E W_(t,h)
      =1-(2/(qh))exp(-q(t-h)/2)[1-exp(-qh/2)]<=1.  (ACE9)

The lower bound `L_(t,h)>=0` also follows from W>=0. Every restricted
nonnegative birth subcohort is dominated pathwise by this full weight;
the full-cohort estimate below is the primary statement.

## 4. A logarithmic bound before any observation

With the convention `0 log 0=0`, there is one numerical C such that

    E[W_(t,h)log W_(t,h)]
                  <=C+log(1+1/(qh)).               (ACE10)

Indeed (ACE8) implies

    log_+ W <=log(1+1/c)+log(1+X).

Multiply by W, take expectations, and condition the second term on F_s.
By (ACE8), (ACE9), and the moment consequence of (ACE5),

    E[W log_+ W]
      <=log(1+1/c) E W+E[(a_c+b_c X)log(1+X)]
      <=log(1+1/c)+E[(1+X/2)log(1+X)]
      <=log(1+1/c)+C.

This proves (ACE10), and also bounds its positive part. The coefficient
of the logarithm is at most one. A crude pathwise upper bound on W alone
would incorrectly introduce an additional factor `(qh)^(-1)`; retaining
the conditional expectation in (ACE8) removes that loss.

Pass the two path priors `P` and `W P` through ANY common observation
kernel. This may retain exact phase, exact physical time and position,
the whole path, noisy velocity, or additional common history. If their
output measures are m and n, conditional Jensen for the convex
perspective `Phi(r)=r log r-r+1` gives

    integral m Phi(dn/dm)
      <=E Phi(W)<=C+1+log(1+1/(qh)).                (ACE11)

For the population with path weight D_t, use its exact perspective:

    D_t Phi(W/D_t)=W log(W/D_t)-W+D_t
                       <=W log W-W+D_t,

because D_t>=1. Since D_t<=1+T, the SAME argument gives, uniformly on
`0<h<=t<=T`,

    H(nu_(t,h)|mu_t)
                   <=C+1+T+log(1+1/(qh)).          (ACE12)

Here H is the unnormalized convex perspective entropy, and the statement
continues to hold after every common observation. Integrating in t on a
fixed finite physical-time strip gives the corresponding occupation
bound with its strip length. No spatial flux derivative or velocity
moment is used in (ACE10)--(ACE12).

Consequently, for a family of actual channels and source populations
with `q h>=c0>0`, the RAW recent phase and base densities are uniformly
integrable relative to the unchanged original occupation rho, as well
as to their uniformly comparable populations mu. This is an exact
diagonal source-family statement. It needs no auxiliary observation.

## 5. The fixed-rate limit is different, already on path space

At fixed q and fixed t>0, W vanishes whenever there is no selected jump
in `(t-h,t]`. The probability of its possible support is
`p_h=1-exp(-qh)`. Conditional Jensen therefore gives

    E[W log W]>=L_(t,h)log(L_(t,h)/p_h).             (ACE13)

As h decreases to zero,
`L_(t,h)->1-exp(-qt/2)>0` and `p_h~qh`. Hence the path-space entropy
diverges at logarithmic order. Observation can decrease this entropy;
(ACE13) does NOT prove phase or base entropy divergence on its own.
It identifies the genuine rare-recent-birth concentration that the
kinetic dynamics would have to average out at fixed q.

## 6. Why this does not close the fixed-source singular trace

A stable-dominated increment channel of radius R has maximal natural
rate `q_R` of order `R^(-sigma)`. Taking `R` of order `h^(1/sigma)` puts
(ACE12) in its bounded regime. But this changes the source and population
with h. The receiving velocity perturbation then shrinks with R.

RSE/EPD's fixed-source implication first fixes one receiving law with
a strictly positive normal moment on a positive source restriction,
then removes common spatial smoothing at a FIXED positive age, and only
then sends that age to zero. In the matched family the normal receiving
second moment is typically of order R squared and tends to zero.
Neither (ACE12) nor its observation-independent form permits replacing
that fixed-source implication by a joint radius/age limit.

For a genuinely fixed source q, (ACE12) retains `log(1/h)` and is
consistent with RSE's entropy divergence. Thus this note supplies a
rigorous raw-cohort estimate and an exact scale distinction. It does
not prove uniform integrability for one fixed full-rank receiver, an
unblurred transport-production upper bound, spatial-label rigidity,
or the unrestricted Holder estimate.
