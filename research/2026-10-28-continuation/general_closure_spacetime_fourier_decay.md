# Arbitrary actual coefficients: directional spacetime Fourier decay

Date: 2026-10-28. Author: /root/general_closure.
Status: proved auxiliary estimate; independent audit requested. It is
not a spatial density theorem or a resolution of the Holder target.

## GFD1. Statement

Let (X,V) be an actual conservative kinetic law on [0,T], in any
dimension d, with X'=V, no continuous velocity martingale part,
zero symmetric-truncation drift, and predictable increment-even jump
density between lambda |w|^(-d-sigma) and Lambda |w|^(-d-sigma),
0<sigma<2. The coefficient may depend on the entire original past.
No Markov property or base regularity is assumed.

Let g be C1, compactly supported in (a,T), with a>0. Let phi be a
bounded C2 function of velocity with bounded first and second derivatives.
For an initially measurable event A, define the finite complex measure

    mu_(g,phi,A)(dt,dx)
      =g(t) E[1_A phi(V_t) delta_(X_t)(dx)] dt.

Let beta>0 be the structural velocity-projection concentration exponent
in PTC, source_power_terminal_projection_concentration.md. Then, for
all tau in R and all xi in R^d with |xi|>=1,

    |hat mu_(g,phi,A)(tau,xi)|
       <= C |xi|^(-epsilon),
    epsilon=beta/(1+sigma+beta)>0.                 (GFD1.1)

The constant depends on the structural parameters, a,T, ||g||_infinity,
||g'||_1 and ||phi||_(C_b^2), and can include P(A) as a factor when
PTC is applied to the conditional initial law on A. It is uniform in
tau, in the actual coefficient, and in its spatial dependence. Neither
an initial velocity moment nor a phase density is needed.

The same proof applies after a known deterministic restart time, with
an event measurable at that restart and a positive subsequent buffer.
It does not apply unchanged to a weight selected from the future.

## GFD2. A bounded off-resonance test

Put R=|xi|, e=xi/R and c=tau/R. Choose a real smooth cutoff rho which
equals one on [-1,1] and zero outside [-2,2], with 0<=rho<=1. For
0<delta<=1 put

    h_delta(z)=(1-rho(z/delta))/(i R z),
    q_delta(v)=phi(v) h_delta(e.v+c).

The apparent singularity of h_delta at zero is removed by the cutoff.
Uniformly in the shift c,

    ||h_delta||_infinity <= C R^-1 delta^-1,
    ||h_delta'||_infinity <= C R^-1 delta^-2,
    ||h_delta''||_infinity <= C R^-1 delta^-3.

Consequently, with M=||phi||_(C_b^2),

    ||q_delta||_infinity <= C M R^-1 delta^-1,
    ||D_v^2 q_delta||_infinity <= C M R^-1 delta^-3.

Increment evenness gives, at every actual base,

    L_t q_delta(V_t)
       =(1/2) integral [q_delta(V_t+w)+q_delta(V_t-w)
                         -2q_delta(V_t)] k_t(w) nu(dw).

Split the integral at |w|=delta. The small part is bounded using its
second difference and the large part using its supremum. Since
integral_(|w|<=delta)|w|^2 nu(dw)=C delta^(2-sigma) and
integral_(|w|>delta)nu(dw)=C delta^-sigma, this gives

    |L_t q_delta(V_t)| <= C M R^-1 delta^(-1-sigma). (GFD2.1)

This is a bound on the original generator. No coefficient is frozen,
translated, differentiated, or replaced.

## GFD3. Exact weak identity and the resonant mass

Apply the actual semimartingale formula to

    F(t,x,v)=g(t) exp(i(tau t+xi.x)) q_delta(v).

Although v is not assumed integrable, the transport derivative is
bounded: the factor tau+xi.v cancels its denominator exactly. All
remaining drift terms are bounded by GFD2.1. Localization, followed by
bounded convergence for the drift and the usual bounded-test martingale
identity, therefore justifies the formula without a velocity moment.
The time endpoints vanish because g is compactly supported.

Since i(tau+xi.v)q_delta(v)
=phi(v)[1-rho((e.v+c)/delta)], the formula, multiplied by the initial
event 1_A, gives

    E integral 1_A g(t) exp(i(tau t+xi.X_t))
          phi(V_t)[1-rho((e.V_t+c)/delta)] dt
      =-E integral 1_A exp(i(tau t+xi.X_t))
          [g'(t) q_delta(V_t)+g(t)L_t q_delta(V_t)] dt.

PTC, applied to the deterministic unit projection e.V_t, gives

    P(|e.V_t+c|<=2delta | A) <= C_a delta^beta,
                      a<=t<=T,                  (GFD3.1)

with the usual trivial interpretation if P(A)=0. Projection of the
actual even stable jump kernel retains one-dimensional stable bounds;
the concentration estimate does not require a Markov velocity law.

Adding the missing resonant part and using GFD2.1 proves

    |hat mu_(g,phi,A)(tau,xi)|
       <= C [delta^beta+R^-1 delta^(-1-sigma)].    (GFD3.2)

The g' term R^-1 delta^-1 is dominated by the second displayed term
because delta<=1. Set delta=R^(-1/(1+sigma+beta)) to obtain GFD1.1.

## GFD4. A nonnegative averaged characteristic bound

Take two independent copies of the same actual law, and put
Y=X^0-X^1, W=V^0-V^1. In their product filtration, W has an
increment-even stable jump kernel with lower and upper bounds doubled:
the two independent jump measures add, and simultaneous jumps have
zero probability. Thus (Y,W) is itself an actual kinetic law to which
GFD1 applies. With phi=1, tau=0 and g>=0,

    E exp(i xi.Y_t)=|E exp(i xi.X_t)|^2 >=0.

Consequently, for another structural epsilon>0 (the PTC exponent for
the doubled bounds),

    integral g(t) |E exp(i xi.X_t)|^2 dt
                         <= C |xi|^(-epsilon).       (GFD4.1)

The same holds for a conditional initial tag law, using two independent
copies of that conditional law. Hence the integrated Fourier estimate
has a version without cancellation between physical times. It still
does not make the spatial characteristic square-integrable in xi.

## GFD5. Local position weights

Let zeta be C1 with compact spatial support, and let phi have compact
velocity support. Insert zeta(x) in the test in GFD3. The additional
transport term is

    g(t) exp(i(tau t+xi.x)) (v.grad zeta(x)) q_delta(v).

It is bounded by C R^-1 delta^-1 because v is bounded on the support
of phi. The original jump term is simply multiplied by zeta(x).
The same conclusion therefore holds for

    g(t) E[1_A zeta(X_t) phi(V_t) delta_(X_t)]dt,

with constants additionally depending on zeta and the compact velocity
support. No derivative of the actual coefficient appears. This local
statement concerns the complex Fourier coefficient; the independent-
copy nonnegative argument above was stated only for the unweighted
spatial law.

## GFD6. Exact scope and remaining obligation

This rules out a nonvanishing spatial Fourier bias persisting under a
fixed smooth time envelope, even if its temporal Fourier frequency is
allowed to vary with its spatial frequency. It is a genuine uniform
consequence of the actual jump equation and terminal anti-concentration.
It also applies to every fixed smooth bounded velocity weight.

It does not imply that the spatial occupation has an Lp density for any
p>1, or even absolute continuity in dimensions where that is not already
known by other arguments. A small positive pointwise Fourier-decay
exponent is compatible with singular measures. The independent-copy
argument supplies only the averaged power bound GFD4.1, not a useful
pointwise-in-time density norm. Arbitrary bounded time
weights cannot be substituted for g: their distributional derivative
would enter the weak identity.

The step needed for an averaging-based closure is a norm estimate strong
enough to control concentration of the spatial occupation, rather than
only each Fourier coefficient separately. The present argument bounds
the resonant mass globally; it does not establish velocity
anti-concentration conditional on (t,X), which would be a different and
much stronger premise. No binary-label rigidity is claimed.
