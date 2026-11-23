# Periodic spatial stripes: what the contact envelope does not retain

Date: 22 November 2026. Author: `/root/proof_challenge`.

**Status:** written exact auxiliary counterdiagnostic; independent audit
requested. This does not refute the target. It identifies a precise limitation
of trying to close the target from the new contact inequality alone.

**Input:** the finite-stage contact theorem
`contact_global_envelope_regularisation_and_deficit_price.md`, exact
`6f43b8bd441121bb327946470e9a6a07cb2aa831`. The constructions below are explicit
and their envelope geometry is proved directly.

## 1. Exact statement

There exist smooth, globally bounded, complementary exponential fields on
one-dimensional phase space, with fixed nonzero spatial oscillation at an
arbitrarily small period L, such that all of the following hold for a fixed
transported positive quadratic on a fixed compact time interval:

1. Each upper phase envelope is within `C q L^2` of its maximum 1 everywhere.
2. Every genuine contact in `|v|<=R` has original height source bounded by
   `C R q L/alpha`.
3. The full velocity exponential-chain remainder and the full receiving
   envelope gap vanish at every genuine contact.
4. On the genuine contact lift of any finite source measure, the own height
   is at most `C q L^2/alpha` times the source mass.

In particular, L=alpha with fixed q gives bounded original height sources at
all contacts and `O(alpha)` lifted own height, while both envelopes tend
uniformly to 1 and the original fields retain fixed oscillation at scale alpha.
The actual original height sources AWAY from those contacts are unbounded as
alpha tends to zero. Therefore any step that replaces the full original-source
law by contact-only source/height information loses essential data.

## 2. Schur-complement reduction of the full phase envelope

Let

    q_t(x,v) = (1/2)[a_t x^2+2 b_t x v+c_t v^2],
    c_t>0,    e_t=a_t-b_t^2/c_t>0.

For a bounded continuous function f(x), define

    Gamma_t=conv_(x,v)(q_t-f),     U_t=q_t-Gamma_t.

Then exactly

    Gamma_t(x,v)
      =(c_t/2)[v+(b_t/c_t)x]^2
        +conv_x[(e_t/2)x^2-f(x)],                  (S1)

and therefore U_t is independent of v:

    U_t(x,v)=(e_t/2)x^2-conv_x[(e_t/2)x^2-f(x)].    (S2)

To prove S1, use the invertible linear coordinate
`zeta=v+(b_t/c_t)x`. The function is the sum of the convex quadratic
`c_t zeta^2/2` and a function of x. The displayed candidate is a convex
minorant. Conversely, in the barycentric formula for the convex envelope,
Jensen bounds the quadratic zeta part below by its value at the barycenter.
An attained scalar contact representation can take zeta identical at every
contact and therefore reaches this lower bound. This proves equality.

In particular, if `(x,v)` is a genuine full-phase contact, then every
`(x,v+w)` is also a contact, for every real w. Thus the complete receiving
gap `W=U-f` vanishes along the whole velocity fiber of that contact.

## 3. Periodicity bounds every contact derivative

Suppose f is C1 and periodic with period L. At a scalar genuine contact x,
a supporting line to `(e_t/2)x^2-f(x)` touches it from below. Test this
line against the points x+L and x-L. Since f has the same value at all
three points, the two inequalities give

    |f'(x)| <= e_t L/2.                            (S3)

This estimate is independent of all high derivatives and of the amplitude
of the original spatial oscillation. It applies to EVERY genuine contact,
not only a preferred pair used for a barycentric representation.

If `M=max f` is attained once in each period, take two neighboring maxima
straddling an arbitrary x and use them as a scalar barycentric competitor.
Their quadratic variance is at most `L^2/4`. Consequently

    0<=M-U_t(x)<=e_t L^2/8.                        (S4)

At a genuine contact f=U, so the same estimate applies to its height below M.

For the transported quadratic arising from `q_0=q(x^2+v^2)/2` and
`Y=partial_t+epsilon v partial_x`, epsilon=+1 or -1,

    Q_t=q [[1,-epsilon t],[-epsilon t,1+t^2]],
    e_t=q/(1+t^2).                                (S5)

It is positive definite and satisfies the required transport equation.
Thus the constants in S3--4 are uniform on any fixed compact time interval.

## 4. Complementary native-shaped fields

Let

    H_L(x)=[1-cos(2 pi x/L)]/2,
    F_0(x,v)=H_L(x)/alpha,
    F_1(x,v)=[1-H_L(x)]/alpha,
    G_i=exp(-alpha F_i/2).

Then `F_i>=0`, `F_0+F_1=1/alpha`,

    exp(-1/2)<=G_i<=1,     G_0 G_1=exp(-1/2).      (S6)

Each G_i attains 1 once per period, at alternating phases of the cosine.
Its oscillation is the fixed number `1-exp(-1/2)`.

For every stable-comparable, increment-even row k of any order
`0<sigma<2`, all velocity increments of F_i and G_i vanish. Hence

    L_k F_i=L_k G_i=0,
    B_(G_i)=0,                                    (S7)

where B is the complete exponential chain remainder. At each genuine contact
of its own envelope, S1--2 give, with ALL receiving tails retained,

    D_i=int [U_i-G_i](x,v+w) k(t,x,v,w) nu(dw)=0.  (S8)

Moreover S3 and the lower bound on G_i imply

    |(Y+L_k)F_i|
       = |v F_i'(x)|
       <= exp(1/2) R e_t L/alpha                  (S9)

at every own contact with `|v|<=R`. For the bounded exponential itself,
`|Y G_i|<=R e_t L/2`. These are actual pointwise contact-source estimates.

At every own contact S4 and `-log r<=exp(1/2)(1-r)` give

    F_i <= [exp(1/2)/4] e_t L^2/alpha.            (S10)

Thus S10 integrates on the genuine contact lift of ANY finite sender
measure; no selected law or density premise is needed for this geometric
diagnostic. The variance identity of the envelope theorem also bounds its
Q-displacement by `C q L^2` per unit sender mass.

## 5. Exact failure boundary

Choose L=alpha, with q fixed. Equations S4 and S6--10 show:

    1-U_i=O(q alpha^2) everywhere;
    contact original height source = O_R(q);
    contact own height = O(q alpha);
    B_(G_i)=D_i=0 at every own contact.

Nevertheless G_i have fixed spatial oscillation at scale alpha. The
complementary product is exactly fixed, so neither a product error nor a
far-receiver error explains this example.

What fails is the FULL original-source hypothesis. On noncontact points
with `|sin(2 pi x/L)|=1`,

    |(Y+L_k)F_i|=pi |v|/(alpha L),                (S11)

and the bounded exponential source has size comparable to `|v|/L`.
For L=alpha these diverge like alpha^(-2) and alpha^(-1), respectively,
on fixed nonzero velocities. The fields therefore do not satisfy the
target PDE with a uniformly bounded source, nor the native full-source
height premise. No target counterexample is asserted.

The diagnostic invalidates only this proposed inference: global boundedness,
complementary product, contact own-height, contact source, and the favorable
contact chain/receiving terms by themselves force original oscillation decay.
All those data can hold here while the conclusion fails. A successful use of
the envelope theorem must additionally retain how actual original trajectories
or globally valid PDE information cross the noncontact spatial regions. A
genuine quantitative contact/normal-image theorem with such input is not
excluded by this construction.

**Next action:** formulate the original-law-to-envelope interaction with its
noncontact source payment explicit; test the statement against S1--S11 before
using it as the remaining bridge.
