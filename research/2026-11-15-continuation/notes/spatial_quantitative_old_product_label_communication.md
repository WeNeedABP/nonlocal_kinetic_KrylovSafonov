# Quantitative communication for the exact old product-fiber law

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **QPF**, version 1.
Status: auxiliary positive theorem; independent audit requested.
The unrestricted classical Holder target remains unresolved.

For the SAME one-dimensional RVP product embedding, a balanced immutable
label has a uniformly positive error under EVERY common physical-space
decoder on the old-source strip. The statement survives the original
positive endpoint grounds. A finite-box branch Poincare estimate pays
variation within each inherited path; a common spatial rectangle then
compares different paths and source times. All discarded path and initial
velocity tails are charged explicitly. For Student receivers and polynomial
grounds, this gives a power modulus of observability.

This is a theorem about the displayed RVP representation, not a proof that
the native sharp-failure laws admit that representation. In particular it
does not solve the target or manufacture an FST/OBV spatial derivative
trace. Its comparison uses the original immutable label and ONE decoder
throughout.

## 1. Exact law, decoder, and risk

Use OPF's one-dimensional law and old-source strip. Fix P>0, T, a compact
birth range [s_-,s_+], and J=(t_0,t_1), with

    s_++delta<=t_0<t_1<T,       delta>0,
    t_1-s_- <= (T-t_1)/2.                                 (QPF1)

Write h(t)=T-t, h_s=T-s, h_min=T-t_1, h_max=T-t_0. A random birth
S takes values in the stated range. Conditional on the entire inherited
data xi=(S,Y), the initial velocity V_* has the SAME independent density
r(v)dv, where r is bounded and

    inf_{|v|<=R} r(v)>0 for every finite R.                 (QPF2)

The inherited initial coordinate U=Y_0 belongs to [0,P). Put

    q_s(t)=integral_s^t h(u)^sigma du,
    A_t=integral_s^t h(u)^(-1)dY_(q_s(u)),
    B_t=Y_(q_s(t))-h(t)A_t,
    K(v)=-floor((U-h_s v)/P),
    V_t=v+A_t,
    X_t=B_t+P K(v)-h(t)v,       v=V_*.                     (QPF3)

The law can be any mixture of the inherited RVP path laws for which
these identities, conditional independence, and the following uniform
maximal estimate hold. With the fixed sufficient time interval

    L_0=(T-s_-)^sigma(t_1-s_-),

assume

    P(sup_{0<=u<=L_0}|Y_u-U|>L)<=C_path L^(-sigma),
                       L>=1,       0<sigma<2.             (QPF4)

RLO5 gives QPF4 with C_path depending only on its stable upper bound,
sigma and L_0. The same estimate holds after a finite probability mixture
of the specified birth/path laws. No first velocity or path moment is
assumed. The physical law and all its jumps are unchanged.

Let I be ANY [0,1]-valued random variable on this probability space,
constant throughout the observation interval. It need not be measurable
at birth; extra conditional randomness is allowed and will be paid.
Let g be a bounded positive Borel velocity ground with

    inf_{|v|<=R}g(v)>0 for every finite R.                  (QPF5)

For one measurable spatial decoder Theta:J x R->[0,1], define the actual
endpoint-weighted risk

    R_g(Theta)=E integral_J
                   g(V_t)|I-Theta(t,X_t)|^2 dt.           (QPF6)

Clipping an arbitrary real decoder to [0,1] can only reduce this risk,
so there is no loss in the displayed range restriction.

## 2. Statements with all tails explicit

For every L,R>=1 there is a finite structural A(L,R) such that

    Var(I) <= A(L,R) R_g(Theta)
                  + C_path L^(-sigma)
                  + integral_{|v|>R}r(v)dv.              (QPF7)

An explicit admissible A(L,R) is given in QPF18 below. In particular,
for every eta>0 there is C_eta<infinity, depending only on the stated
law/strip/receiver/ground data and eta, such that

    Var(I) <= C_eta R_g(Theta)+eta.                       (QPF8)

The constant does not depend on I, the decoder, the particular mixture
of allowed birth/path laws, or a regularity modulus of the inherited row.
For a binary I with

    p_* <= P(I=1) <= 1-p_*,       0<p_*<=1/2,

choose eta=p_*(1-p_*)/2. Every decoder then satisfies

    R_g(Theta) >= p_*(1-p_*)/[2C_eta] >0.                (QPF9)

There is also a concrete power bound. Suppose, for some m>0, nu>=0,

    c_r(1+|v|)^(-1-m) <= r(v)
                         <= C_r(1+|v|)^(-1-m),
    g(v)>=c_g(1+|v|)^(-nu).                              (QPF10)

Put

    b=min(m,sigma),
    a=2m+5+nu,             kappa=b/(a+b)>0.

Then

    Var(I) <= C [R_g(Theta)]^kappa.                      (QPF11)

For the Student choices m=sigma and g(v)=<v>^(-1-sigma), one may take

    kappa=sigma/(6+4sigma).                              (QPF12)

These powers are deliberately nonoptimal. They are exponents for
observable label variance in THIS law, not Holder exponents for the
target differential equation.

## 3. Good-path spatial density on one common rectangle

Let

    E_L={sup_{0<=u<=L_0}|Y_u-U|<=L}.

This event is measurable with respect to xi and its complement has the
probability charged in QPF7. It is used only to estimate the actual law;
no conditional law is substituted as a new kinetic process.

OPF's deterministic integration-by-parts identity yields on E_L

    |A_t|<=2L/h_min,
    |B_t|<=P+L+2h_max L/h_min <=C_B(1+L).                (QPF13)

Fix the common spatial interval (-1,1), and let Kcal=J x (-1,1).
For each fixed xi and t, the inverse branches at position x are

    v_k=(B_t+Pk-x)/h(t),
    -1<C_x+[(t-s)/h(t)]k<=0,
    C_x=[h_s(B_t-x)/h(t)-U]/P.

The admissible integer interval has length h(t)/(t-s)>=2. It therefore
contains at least two consecutive integers with the original half-open
convention. On E_L and |x|<1, every admissible integer satisfies
|k|<=C(1+L), because t-s>=delta and QPF13 bounds B_t. Consequently
there is a fixed C_x such that every inverse initial velocity lies in

    |v_k|<=R_x(L):=C_x(1+L),                             (QPF14)

enlarging C_x to make R_x(L)>=1. The conditional spatial density is
exactly p_xi(t,x)=h(t)^(-1)sum_k r(v_k). Thus on the common rectangle

    p_xi(t,x)>=m_L,
    m_L=2 inf_{|v|<=R_x(L)}r(v)/h_max>0.                  (QPF15)

For any cutoff R_0>=R_x(L), the pushforward of
1_{|v|<=R_0}r(v)dv has the SAME density p_xi(t,x) on |x|<1: all inverse
branches there were retained. This exact statement is what is used below.
No conditional velocity density is inferred.

## 4. Conditional mean, finite-box rigidity, and its ground payment

Let

    f_xi(v)=E[I | xi,V_*=v],
    s_xi^2(v)=Var(I | xi,V_*=v).

Use regular conditional versions; r>0 ensures that their Lebesgue
representatives have the required almost-everywhere meaning. Since the
same label I is used at every time, conditional expansion gives exactly

    E[|I-Theta(t,X_t)|^2 | xi,V_*=v]
       =s_xi^2(v)+|f_xi(v)-Theta(t,X_t(v))|^2.            (QPF16)

In particular the hidden conditional randomness is a nonnegative,
time-independent part of the risk; it is not omitted.

For fixed L,R, set R_0=max(R,R_x(L)). Let R_1=R'(R_0) and C_0=C_(R_0)
be BFP3's finite-box radius and constant. Define

    e_xi=integral_J integral_{|v|<=R_1}
             r(v)|f_xi(v)-Theta(t,X_t(v))|^2 dv dt,
    c_xi=2 integral_0^(1/2)
                 f_xi(U/h_s+(P/h_s)z) dz.

BFP3, with its exact original branch maps, gives

    integral_{|v|<=R_0} r(v)|f_xi(v)-c_xi|^2 dv
                                      <= C_0 e_xi.       (QPF17)

The constant c_xi is measurable in xi and belongs to [0,1]. The BFP
constant is uniform in the entire measurable path B_t, so it may be
used after this disintegration. It does not depend on the decoder.

On E_L and |v|<=R_1, QPF13 gives |V_t|<=R_1+2L/h_min. Write

    gamma_(L,R)=inf_{|u|<=R_1+2L/h_min}g(u)>0,
    j=|J|,      k=|Kcal|=2j,
    H_(L,R)=(2/m_L)(1+j C_0),
    A(L,R)=gamma_(L,R)^(-1)
          [j^(-1)+2C_0+2H_(L,R)/k].                     (QPF18)

If r_g(xi)=E[integral_J g(V_t)|I-Theta(t,X_t)|^2dt | xi],
then QPF16 and the actual endpoint-ground lower bound imply

    e_xi<=gamma_(L,R)^(-1)r_g(xi),
    integral_{|v|<=R}r(v)s_xi^2(v)dv
                   <=[j gamma_(L,R)]^(-1)r_g(xi),
                                                xi in E_L. (QPF19)

Thus removing the ground on the required finite box is explicitly paid.
It does not rely on a first moment or on an unweighted global risk.

## 5. Comparing all path and source constants through ONE decoder

For xi in E_L, use QPF15 and the exact restricted pushforward on Kcal.
The squared triangle inequality and QPF17 give

    integral_Kcal |Theta(t,x)-c_xi|^2 dt dx
       <= m_L^(-1) integral_J integral_{|v|<=R_0}
              r(v)|Theta(t,X_t(v))-c_xi|^2 dv dt
       <= (2/m_L)(e_xi+j C_0 e_xi)
        = H_(L,R)e_xi.                                  (QPF20)

Define the SINGLE deterministic number

    c=(1/k)integral_Kcal Theta(t,x)dt dx in [0,1].

Jensen's inequality then gives, for every good conditional path,

    |c_xi-c|^2 <= H_(L,R)e_xi/k.                         (QPF21)

No decoder chosen separately for each path occurs in this comparison.
Different birth times and different inherited path laws meet the same
spacetime rectangle, which is why their constants must be close.

Combining QPF17 and QPF21, using integral r<=1, gives

    integral_{|v|<=R}r(v)|f_xi(v)-c|^2dv
       <= [2C_0+2H_(L,R)/k]e_xi.                        (QPF22)

Equations QPF16, QPF19 and QPF22, integrated over E_L, prove

    E[|I-c|^2 1_(E_L)1_(|V_*|<=R)]
                                      <=A(L,R)R_g(Theta).

On the complementary event, |I-c|^2<=1. Conditional independence of
V_* and xi gives the original receiver tail; a union bound is already
sufficient. Hence

    E|I-c|^2 <= A(L,R)R_g(Theta)
                    +P(E_L^c)+P(|V_*|>R).

Finally Var(I)<=E|I-c|^2 proves QPF7. Letting L and R be fixed large
enough to pay any chosen eta proves QPF8, and the Bernoulli variance
p(1-p) proves QPF9. No compactness or limiting decoder is needed.

## 6. Polynomial constants and the power modulus

Under QPF10, QPF14--15 give

    m_L^(-1)<=C(1+L)^(1+m).

BFP's explicit finite-box constants give

    R_1<=C(1+R_0)<=C(1+R+L),
    C_0<=C(1+R_0)^(m+4)<=C(1+R+L)^(m+4).

The polynomial ground lower bound then gives

    gamma_(L,R)^(-1)<=C(1+R+L)^nu.

Substituting these three bounds in QPF18 yields

    A(L,R)<=C(1+L)^(1+m)(1+R+L)^(m+4+nu).              (QPF23)

The actual receiver tail is at most C R^(-m). Choose L=R=B>=1.
With a,b as in Section 2, QPF7 becomes

    Var(I)<=C B^a R_g(Theta)+C B^(-b),       B>=1.        (QPF24)

For 0<R_g<=1 choose B=R_g^(-1/(a+b)). Both terms are then bounded by
C R_g^(b/(a+b)). When R_g=0, send B to infinity in QPF24; when
R_g>=1, enlarge C and use Var(I)<=1/4. This proves QPF11 in every case.
Taking m=sigma and nu=1+sigma gives QPF12 exactly.

For a finite mixture of total mass M rather than a probability law,
normalize the original mixture by M. The variance statement uses that
probability normalization; the unnormalized prediction loss is M times
R_g. In particular the balanced-bit lower bound is M times QPF9.
No conservation of the endpoint-weighted mass is needed.

## 7. What this establishes and what it leaves open

The outgoing-coordinate null carrier and the lack of conditional velocity
absolute continuity in RVP remain possible. They coexist with QPF's
uniformly positive physical-space prediction error for balanced immutable
labels on the stated old-source strip. Thus the SAME singular-carrier
example cannot realize an arbitrarily accurate common spatial decoder
under any fixed ground satisfying QPF5.

The complete positive mechanism consists of a continuum of exact branch
collisions at different physical times, independent product velocity at
birth, bounded-path probability, and a common spatial rectangle. A
single-time conditional covariance lower bound alone is not substituted
for those hypotheses.

For the native sharp-failure family, the missing step is to prove a
quantitatively paid counterpart of BFP9/BFP15 or another communication
inequality with its exact original law and field. The RVP representation
has not been derived there. QPF therefore does not pay FST5's receiving
collision plus parent/receiver spatial mismatch, prove a native FVC
premise, or close the original Holder target.

Next executable test: seek a finite-box common-output comparison for a
native source descendant using actual pair kernels or a permitted
same-law coupling, retaining its immutable label and physical-time
coordinates. Its error must vanish in the original fixed-prefix native
limit. Merely knowing that source velocities have a product density is
not that comparison.

## Exact dependencies and audit boundary

- BFP version 1:
  `alternate_finite_box_branch_poincare_for_product_fibers.md`,
  blob `88e053e4f98cef9033cc2f64a1740464663c9db9`.
- Independent BFP audit:
  `../audits/spatial_audit_finite_box_branch_poincare.md`,
  blob `9fb5614a97506f6d83f866dc54c7f34162484d5d`.
- OPF version 1:
  `spatial_old_product_fibers_force_moment_ellipticity_and_label_rigidity.md`,
  blob `c4d9f88a7c9c197923d7311e15b0b13fe8a15364`.
- Independent OPF audit:
  `../audits/alternate_audit_old_product_fiber_rigidity.md`,
  blob `2bf927b617720be90295e400b365045f43df3594`.
- RVP:
  `../../2026-11-14-continuation/notes/real_line_singular_carrier_persists_from_full_product_sources.md`,
  blob `84fecb4a1221fbe7e15d40527bbe12e2fd4581a1`.
- RLO:
  `../../2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md`,
  blob `26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`.

BFP was read and independently audited before use. The cross-path
comparison, conditional-randomness payment, full tail accounting and
power optimization are proved in this note. No external regularity
theorem is used in the argument.
