# The finite common-channel action controls its joint tested source law

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **JGA34**.
Status: exact finite-channel relative-entropy identity. No operational
posterior comparison or all-clock weighted absorption is inferred.

## 1. Same original parent, receiver and common mark

Use FCH34's finite setting, exact source
`root_finite_common_channel_height_contraction.md`, blob
**1ca0462642aaafe0772c3341afc44a5672f9162f**. A finite positive parent
mu carries heights 1<=u_i<=U, F(u)=u^(-p), p>0. The independent
observation is translation covariant, K_C(y-z), and G(dw) is a
state-independent probability translation channel with increment Dw.
Neither Gaussianity nor symmetry of G is needed for this identity.

The pre and true post populations are

    a_i(y)=int F(u_i(z))K_C(y-z)mu(dz),
    a_i^+(y)=int mu(dz)int G(dw)
                       F(u_i(z+Dw))K_C(y-z-Dw).

Let E,E^+ be their Hellinger overlaps and T_i,T_i^+ their respective
actual optimal first variations. The cap gives bounded tests on each
common output carrier. Put m_i(z)=int u_i(z+Dw)G(dw), and

    D_G=sum_i int F'(u_i(z))(m_i(z)-u_i(z))
                                    K_C^*T_i(z)mu(dz),
    A_G=E^+-E-D_G.                                  (G1)

This is the genuine finite entropy action from FCH34, not the
infinitesimal population tangent from ULR34/AGR34.

## 2. Lift both tested measures to the same physical jump

On (i,z,y,w), with y the PRE-observation coordinate, define

    dL_pre=T_i(y)F(u_i(z))K_C(y-z)mu(dz)dy G(dw),
    dL_post=T_i^+(y+Dw)F(u_i(z+Dw))
                                  K_C(y-z)mu(dz)dy G(dw). (G2)

They have masses E and E^+. The second is the actual post tested
measure pulled back by the SAME physical mark w; it retains both
the incoming parent and its true receiver. Its likelihood ratio is

    log(dL_pre/dL_post)
       =p log r_i(z,w)+log[T_i(y)/T_i^+(y+Dw)],
    r_i(z,w)=u_i(z+Dw)/u_i(z).                      (G3)

The log-test contribution vanishes. After integrating z, each
colour of L_pre has mass e(y)G(dw)/2 at a fixed (y,w), and the
products of both pairs of tests are exactly 1/4. The fact that the
original G does not depend on z is essential at this step.

For the unnormalized relative entropy of JKT34, this proves

    KL(L_pre||L_post)
       =E^+-E+p sum_i int log(r_i)dL_pre.           (G4)

The complete signed native mean in G1 is

    D_G=-p sum_i int (r_i-1)dL_pre.

Consequently the exact finite action has the positive decomposition

    A_G=KL(L_pre||L_post)
            +p sum_i int [r_i-1-log r_i]dL_pre
       >=KL(L_pre||L_post)>=0.                     (G5)

This is compatible with FCH34's different exact decomposition
`A_G=B_G+C_G`. It is an alternative allocation of that SAME finite
action, not an additional reserve to be summed with B_G+C_G.

## 3. Bounded frozen-parent tags transfer in either direction

Let h(i,z,y,w) be a common measurable tag with 0<=h<=H. In particular
it may be an initial coefficient tag of the true incoming parent and
the original mark. The relative entropy controls the symmetric
square-root distance, so for every delta>0,

    int h dL_post <=(1+delta)int h dL_pre
                         +(1+1/delta)H A_G,         (G6)

and the same inequality with pre and post interchanged. For delta=1,
both transfers cost at most 2H A_G and twice the retained tagged mass.

Thus the full finite common-G action pays a change of its actual
tagged source carrier without reweighting the incoming action. It
does not assert `A_G(h mu)<=C A_G(mu)`, which is false even for
bounded positive h; the exact counterdiagnostic is
`challenge_bounded_parent_reweight_action_diagnostic.md`, blob
**e812b30d0f423d38f9ba2bbb9755af978857839f**.

## 4. Exact limitations in an operational application

RGT34 bounds actual residual operational populations by a constant
times a common-Gaussian post population. A componentwise upper
bound on two populations alone does not bound their tagged optimal
first-variation measures by the corresponding tagged post measure:
the first variation changes when the other colour changes. Such a
transfer needs its own argument; G6 supplies the post-to-pre part
only after the actual post measure in G2 has genuinely been reached.

Likewise, if RGT changes the Gaussian variance from Q to m(s)Q,
G6 spends A_(G,m(s)Q), and its complete original mark/fraction weight
must be integrated. A factor such as `Q/(Q(1-s)+c0)` can leave a
logarithmic action multiplicity. The positivity of A_G does not
bound that weighted multiplicity by the once-paid unweighted action.

All identities first hold at finite cap and positive observation
lag, with finite mark bands when embedded in the original clock.
No residual row is replaced by G. The full actual signed generator
and all original physical marks remain those of FCH34.
