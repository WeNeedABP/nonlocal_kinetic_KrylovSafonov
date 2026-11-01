# Fixed observations put the actual pair in the heat-gain energy domain

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: written auxiliary proof; independently reconstructed in parallel
by `/root/stable_diagnostic`, full artifact audit requested. This pays
finiteness at fixed positive observation width, not its uniform removal.

## OFE1. Posterior shift information with arbitrary latent prior

Let mu be a finite nonzero positive measure on Euclidean phase space,
let `0<=b<=M` be a bounded measurable latent weight, and set nu=b mu.
Observe both through one positive probability noise density K:

    m=mu*K, n=nu*K, r=n/m.

No density or moment of mu is required. For a deterministic shift w,
write

    D_K(w)=KL(K(z)dz || K(z+w)dz).

If this quantity is finite, then

    integral m(y)[r(y+w)-r(y)]^2dy
                              <=(M^2/2)mass(mu)D_K(w),           (OFE1)

and also

    integral m(y)D_log(r(y)||r(y+w))dy
                              <=M mass(mu)D_K(w),               (OFE2)

where `D_log(u||v)=u log(u/v)-u+v` is its nonnegative extended
perspective divergence. The quadratic left side is independently
bounded by `M^2 mass(mu)`.

Normalize mu to a probability. Compare the joint laws

    P(dx,dy)=mu_bar(dx)K(y-x)dy,
    Q(dx,dy)=mu_bar(dx)K(y+w-x)dy.

Their joint relative entropy is D_K(w). The KL chain rule gives

    integral P_Y(dy) KL(P_(X|y)||Q_(X|y))<=D_K(w).

The posterior means of b under the two conditionals are exactly
r(y) and r(y+w). Randomize the bounded label b/M into a Bernoulli
label on a common auxiliary uniform seed. Data processing bounds
its posterior Bernoulli divergence by the latent posterior KL.
For success probabilities p,q, `kl(p||q)>=2(p-q)^2`: as a function
of p it vanishes with zero derivative at p=q and has second derivative
`1/[p(1-p)]>=4`. This proves OFE1 after multiplying by M^2/2 and
restoring mass(mu).

Moreover

    M kl(u/M||v/M)
      =u log(u/v)+(M-u)log[(M-u)/(M-v)]
      >=u log(u/v)-u+v=D_log(u||v),

using `a log(a/b)>=a-b` on the complement term. This proves OFE2,
including boundary cases by nonnegative limits. No observation
marginal lower bound is needed. In particular a shifted posterior
is not compared by dividing by a possibly tiny marginal density.

## OFE2. Gaussian space observation and rational velocity observation

Use the product noise on `(x,v) in R^d x R^d`

    K_(epsilon,R)(x,v)=gamma_(epsilon I_d)(x) p_R(v),
    p_R(v)=c_(d,R)(R^2+|v|^2)^(-(d+3)/2),
    epsilon>0, R>0.

Here epsilon is explicitly the spatial Gaussian COVARIANCE, rather
than an unspecified width parameter. The Gaussian shift cost is
`|w_x|^2/(2epsilon)`. For the rational factor,

    grad log p_R=-(d+3)v/(R^2+|v|^2),
    ||D^2 log p_R||_op<=(d+3)/R^2.

Its mean score is zero by integration of grad p_R. Taylor's formula
and the global Hessian bound therefore give

    KL(p_R(v)dv || p_R(v+w_v)dv)
                         <=(d+3)|w_v|^2/(2R^2).

The product relative entropies add, so

    D_K(w)<=A(w)/2,
    A(w)=|w_x|^2/epsilon+(d+3)|w_v|^2/R^2.              (OFE3)

These estimates are global in the shift. A Cauchy potential is not
used; p_R is the actual rational observation density.

## OFE3. Full quadratic rank-one energy is finite

Let e=(e_x,e_v) be a fixed rank-one heat direction, and let scalar
Z be standard Gaussian. Put

    a_e=|e_x|^2/epsilon+(d+3)|e_v|^2/R^2,
    J_q^e=integral m(y) E[r(y+sqrt(q)Z e)-r(y)]^2dy.

Combining OFE1, OFE3 and the bounded-ratio estimate gives

    J_q^e<=M^2 mass(mu) min(1,q a_e/4).

Hence, for every 0<alpha<1,

    integral_0^infinity J_q^e dq/q^(1+alpha)
      <=M^2 mass(mu) (a_e/4)^alpha/[alpha(1-alpha)]<infinity.
                                                               (OFE4)

The elementary integral is obtained by splitting at q=4/a_e.
For e=0 both sides are zero. This verifies the finite-J hypothesis
of ODG1 and ODG8 for every fixed positive spatial blur and fixed
rational velocity observation, uniformly over all latent priors.
The pair may be conditional on arbitrary retained labels; the proof
applies on each label fiber, and then averages if its masses and
ratio cap have the stated bounds.

For the actual old/recent pair, use the measure domination
`n_raw<=M mu_raw` to define b by Radon--Nikodym derivative before
observation. Thus the lemma requires no independent Gaussian
component in the physical process and no additive dynamics. The
Gaussian and rational noises here are observation noises only.

## OFE4. Finite-q logarithmic energy and the remaining tail

Let

    J_(q,log)^e=integral m(y)
       E D_log(r(y)||r(y+sqrt(q)Z e))dy.

OFE2--3 imply

    J_(q,log)^e<=M mass(mu) q a_e/2,

and therefore for every finite Q,

    integral_0^Q J_(q,log)^e dq/q^(1+alpha)
       <=M mass(mu) a_e Q^(1-alpha)/[2(1-alpha)].        (OFE5)

This is a fixed-blur finiteness statement with only one power of M.
It does not bound the full logarithmic tail: integrating this linear
q estimate to infinity diverges for 0<alpha<1. The full logarithmic
ODG comparison remains meaningful through its positive representation,
but finite upper-q absorption still needs its exact tail debt paid.

In the research application M may be 1/h and epsilon subsequently
vanishes. OFE4--5 can then grow. They license application of the
finite-energy theorem at a fixed positive observation, not an
h-uniform estimate, a zero-blur passage, or an identification of
q-dependent incoming terminal-weight pairs with one common pair.

## OFE5. A pure-velocity logarithmic tail can be paid

There is one useful directional exception to the general tail warning.
For a pure velocity shift, the triangle inequality gives

    sqrt(R^2+|v+w|^2)
       <=sqrt(R^2+|v|^2)(1+|w|/R),

and therefore

    KL(p_R(v)dv||p_R(v+w)dv)
                         <=(d+3)log(1+|w|/R).

For `e=(0,e_v)`, OFE2 and Jensen consequently give

    J_(q,log)^e
      <=M mass(mu)(d+3)log(1+b sqrt(q)),
    b=|e_v| E|Z|/R.

Since, for q>=Q,
`log(1+b sqrt(q))<=log(1+b sqrt(Q))+(1/2)log(q/Q)`,
direct integration proves

    integral_Q^infinity J_(q,log)^e dq/q^(1+alpha)
      <=M mass(mu)(d+3)Q^(-alpha)
                    [log(1+b sqrt(Q))/alpha+1/(2alpha^2)].       (OFE6)

This is independent of spatial observation width and has one power
of the ratio cap M. It applies only when the heat direction has
ZERO spatial component. It does not pay the logarithmic tail for
transported directions `(l theta,theta)` with l nonzero, nor any
actual q-dependent terminal-weight mismatch.

