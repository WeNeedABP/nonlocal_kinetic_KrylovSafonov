# Independent observation clock: the exact fresh-clock entropy gain

Date: 2026-11-02. Author: `/root/lower_activity`.
Status: proved conditional interface using RSG and the audited FCE.
The strict coefficient applies to bounded future-source information;
it does not contract the old spatial entropy in the current gate.

## RCE1. Two clocks, one actual physical law

Fix s<t and h>0. Let H_s contain the complete actual physical/control
and A history through s. Let C be the future fresh B clock on (s,t],
with j<=c REST and theta=c/(1+c)<1, in the exact RSG/PRV/FCE setting.
It is independent of H_s. All original controls and sources are
invariant under reclassifying a B mark as REST.

Now sample an INDEPENDENT observation clock Ctilde and independent
Gaussian/rational observation marks. Include this auxiliary randomness
in the initial sigma-field. The observed current variable Y may depend
on the current state, all this independent randomness, and retained
past data. In particular Y can include the Ctilde label itself and
the Gaussian observation with its covariance. Thus Y is measurable
in the enlarged H_s, whereas C remains independent of that sigma-field.
This uses the same actual physical law; Ctilde does not drive it.

The independence is the exact distinction from using C to construct
the observation. An observation built from C cannot be treated by the
argument below as an incoming H_s variable.

Let alpha be the current old Doob weight, H_s-measurable and >=1.
In the counting construction alpha=2-exp(-lambda_A(t-s)/2)W_s.
Let A>=0 be the H_s-measurable surviving recent weight, for example
A=exp(-(t-s)/h)Z_h(s). Assume the actual fixed-h cap A/alpha<=K_h.

The future-source response has the representation

    R(H_s,C)=E[Q | H_s,C],
    Q=integral_s^t exp(-(t-u)/h) B_u du,
    0<=B_u<=C_0/h,
    0<=Q<=K_l=C_0(1-exp(-l/h)), l=t-s.             (RCE1)

B_u is the actual bounded A birth COMPENSATOR rate, including the
source acceptance and original/A flags. RSG preserves its compensator
after the full B clock is retained, so RCE1 gives the SAME terminal
recent Doob value as the original future A jump sum. The running payoff
Q is invariant under B/REST reclassification.

This replacement matters quantitatively: the raw future jump sum is
not pathwise bounded by K_l for small l. The bounded running payoff
is what permits the K_l^2 FCE estimate below.

## RCE2. Old tilt and the exact observed ratio decomposition

Work with the finite old measure dM=alpha dP and total mass M=E alpha.
Conditionally on H_s, this past tilt changes no future characteristic;
C remains Poisson and independent of H_s also under M/M. Here and
below conditional expectations under this normalized old measure are
written E_M. Its Y marginal is m(dy).

Because C is independent of the whole incoming history, the old
observed measure does not depend on C. The recent observed measure
at a fixed clock has ratio

    n_C/m=a(Y)+r_C(Y),
    a(Y)=E_M[A/alpha | Y],
    r_C(Y)=E_M[Q/alpha | Y,C],
    0<=r_C<=K_l.                                   (RCE2)

The equality follows by the tower property and RCE1; in the original
probability convention it is just the ratio of
E[A+R |Y,C] to E[alpha|Y]. Let rbar=E_C r_C and nbar=m(a+rbar).
Define psi(r)=(1+r)log(1+r)-r. The exact clock-label entropy gap is

    Delta=E_C H_psi(m,n_C)-H_psi(m,nbar)
         =integral m(dy)
             [E_C psi(a+r_C)-psi(a+rbar)]>=0.       (RCE3)

Taylor's formula and psi''(r)=1/(1+r) give, without any FCE theorem,

    Delta<=1/2 integral m(dy) Var_C(r_C|Y)/(1+a(Y))
          <=M K_l^2/8.                             (RCE4)

The final constant uses Var of a variable in [0,K_l] <=K_l^2/4.
This is uniform in the observation covariance, the spatial blur,
and the possibly large past ratio a.

## RCE3. FCE remains valid after this observation, but acts only on Q

Set

    T=1+A/alpha+Q/alpha,
    g(H_s,C)=E_M[T|H_s,C].

For each incoming history, FCE applies to this positive bounded payoff:
it is invariant under B/REST reclassification, and all independent
observation randomness is already in H_s. It gives

    Ent_C g(H_s,C)<=theta Ent_M(T|H_s).             (RCE5)

Since C is independent of H_s, conditional averaging from H_s to Y
uses the SAME mixing law for every clock. The convexity of the entropy
functional (equivalently, joint convexity of its Bregman integrand)
therefore gives

    Ent_C E_M[g(H_s,C)|Y]
        <=E_M[Ent_C g(H_s,C)|Y].                   (RCE6)

The left side is precisely the integrand of RCE3: adding 1 and the
linear terms in psi does not change the clock entropy. Multiplying
by the old Y marginal and integrating yields

    Delta<=theta E[alpha Ent_M(T|H_s)]
      <=(theta/2) E[
          alpha Var_M(Q/alpha|H_s)/(1+A/alpha)]
      <=theta M K_l^2/8.                           (RCE7)

The second inequality again uses the curvature of x log x above the
incoming lower bound 1+A/alpha. The full-mark proof coarsens to the
variance/direction B clock by conditional Jensen. All statements may
first be made at finite bands and positive observations, then passed
using RSG/FCE conditional expectation versions; no terminal endpoint
conditioning of the physical path has been introduced.

## RCE4. Why this strict coefficient does not absorb the current gate

The entire surviving-past contribution a(Y) is C-independent. In the
special case Q=0 the fresh-clock entropy gap is exactly zero, while
H_psi(m,ma) can be as large as the fixed-h cap permits and may diverge
along the research source sequence h->0. Hence no inequality of the
form Delta>=c H_psi(m,nbar)-bounded_mass, c>0, follows here.

For general Q, its effect on the UNLABELED entropy is separately bounded:

    0<=H_psi(m,m(a+rbar))-H_psi(m,ma)
       <=M K_l log(1+K_h+K_l).                     (RCE8)

At fixed h this tends to zero as l->0, uniformly in the common
observation. The label gap is even O(K_l^2). Thus FCE strictly contracts
a quantitatively small future-source response; it does not contract
the past spatial ratio driving the RDG entropy divergence.

This conclusion does not assert that an independently resampled clock
has no useful chronological identity. Its state and heat terms must
still be assembled. It identifies the precise scope of any theta<1
inserted solely through FCE: it acts on RCE3, not on the full observed
physical entropy or its spatial transport current.
