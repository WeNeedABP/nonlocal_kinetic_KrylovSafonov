# All-power transport/self-reset absorption for a revealed variance average

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **VAP26**, version 1. Status: auxiliary extension of VSA;
independent audit requested. No residual collision estimate is claimed.

## 1. Same ordinary law, same product source, same observation

Use VSA26's ordinary actual law with immutable bit I, true self-reset
rate a_*>0 and literal source B=mu_(I,X) tensor eta. The independent
raw-position noise is Student of width epsilon with exponent p>d/2;
the raw-velocity noise is Gaussian of covariance b Id. Reveal b,
uniformly distributed in (0,B_0), where B_0>0 is fixed during the
physical-current calculation. The symbol B_0 denotes a variance bound,
not the incoming source B.

Let m_b and u_b be the observed base density and bit posterior, and
m_X,u_X their position-only counterparts. For 1<gamma<=2 define

    G_(gamma,b)=E I-int m_b u_b^gamma,
    G_(gamma,X)=E I-int m_X u_X^gamma,
    Q_(gamma,b)=G_(gamma,X)-G_(gamma,b)>=0,
    J_(gamma,b)=int m_(B,b) D_gamma(u_X,u_b),

    D_gamma(a,c)=a^gamma-c^gamma
                          -gamma c^(gamma-1)(a-c).

An overbar is the revealed average B_0^-1 int_0^(B_0) db. The first
moment needed for the raw transport flux is retained exactly as in
VSA; no density of the latent spatial or velocity law is assumed.

The reverse transport and true self-reset contributions are

    T_(gamma,b)=gamma(gamma-1)b
          int m_b u_b^(gamma-2) grad_y u_b dot grad_z u_b,
    S_(gamma,b)=-a_*[Q_(gamma,b)+J_(gamma,b)].            (VAP1)

The reset refit is under the ACTUAL incoming output at the current
posterior. These formulas are not asserted for the old-parent source
of a distinct recent population.

## 2. Uniform all-power estimate

The following bound has the SAME constant as VSA's binary square:

    overline(T_gamma+S_gamma)
       <= [2p^2 B_0/(a_* epsilon^2)] overline(G_gamma)
           -(a_*/2)[overline(Q_gamma)+Q_(gamma,B_0)]
           -a_* overline(J_gamma).                    (VAP2)

Thus B_0=kappa a_*^2 epsilon^2 makes the positive coefficient
2p^2 kappa a_*, uniformly for all 1<gamma<=2. This is only transport
plus the marked self-reset. The remaining physical velocity generator
and every moving observation term still have to be retained.

### Proof by positive reweighting of the SAME law

For s>0 put h_s(x)=x^2/(x+s), and use the finite base measure

    dmu_s=(I+s)dmu,       F_s=I/(I+s).

The label F_s is a constant multiple of a bit, with values 0 and
1/(1+s). Since I is immutable and measurable at birth, this finite
reweighting preserves the same common generator. Moreover

    dB_s=(I+s)dB=Pi dmu_s.

The literal SELF-source therefore remains a self-source in every
reweighted experiment. No future conditioning or row change occurs.
The observed quantities are

    m_(s,b)=m_b(u_b+s),       u_(s,b)=u_b/(u_b+s).

Its quadratic posterior variance is precisely the h_s information
gap. VSA's proof is homogeneous in base mass and in the amplitude
of a binary label. In particular its Student gradient estimate is

    int m_(s,b)|grad_y u_(s,b)|^2
       <=(p^2/epsilon^2) G_(h_s,b).

To see the amplitude homogeneity directly, write F_s=c_s I and its
posterior as c_s v. The squared gradient and the conditional variance
both gain c_s^2, while the Student log-odds proof for v is unchanged.

Apply VSA13--15 to this reweighted experiment. For 1<gamma<2 use the
positive identity

    x^gamma=c_gamma int_0^infinity h_s(x)s^(gamma-2)ds,
    c_gamma=sin(pi(gamma-1))/pi>0.

The incoming quadratic refit becomes the DIRECTED h_s Bregman term,
because

    (a+s)|a/(a+s)-c/(c+s)|^2
          =s^2(a-c)^2/[(a+s)(c+s)^2]=D_(h_s)(a,c).

Thus integrating with c_gamma s^(gamma-2) gives precisely J_gamma
with orientation (incoming u_X,current u_b). The two Q terms and
the risk give their stated power versions by the same positive
representation. No coefficient changes with s or gamma. This proves
VAP2; gamma=2 is VSA itself.

The transport integral is also justified by this argument: the
absolute Young bound is controlled by the positive G and Q integrals,
which are finite. It is not necessary to interchange an uncontrolled
signed transport integral directly. Fixed positive observation floors
can be used first and then removed in the same order as VSA.

## 3. Heat-variance boundary and exact entropy normalization

For completeness, the direct heat identity is

    partial_b G_(gamma,b)
       =[gamma(gamma-1)/2]
          int m_b u_b^(gamma-2)|grad_z u_b|^2>=0.       (VAP3)

The covariance-b Gaussian has heat coefficient 1/2. Integrating its
positive variance derivative against b gives

    B_0^-1 int_0^(B_0) b partial_b G_(gamma,b) db
           =overline(Q_gamma)-Q_(gamma,B_0).          (VAP4)

The zero boundary vanishes because Q_gamma is bounded. This is the
same endpoint relation as VSA, now with the correct power Fisher
normalization. It agrees with the reweighted quadratic proof.

As gamma decreases to one,

    G_gamma/(gamma-1) -> -int m u log u.

Applying the same formula to the complementary bit and adding gives
the usual binary conditional Shannon entropy. The positive coefficient
in VAP2 is unchanged after this normalization; there is no surviving
small factor gamma-1 in the transport clock.

A finite Shannon SOURCE ledger requires additional integrability.
The normalized incoming refit tends to

    int m_(B,b)[u_X log(u_X/u_b)-u_X+u_b],

and may be infinite under an unrelated incoming prior, especially
near b=0. VAP does not claim that bounded quadratic losses imply its
finite revealed average. Without that extra input, only the positive-
power statements and their appropriate extended one-sided limits are
asserted. One must not cancel an infinite source term against an
uncontrolled collision term. This qualification does not affect any
fixed 1<gamma<=2 statement in VAP2.

## 4. Faces, moving scales and remaining obligation

At an actual product birth, u_b=u_X and Q_gamma=J_gamma=0 at every b.
At every later time, conditioning on the additional velocity output
gives `0<=G_(gamma,b)<=G_(gamma,X)`. As in VSA, these preserve an
established raw-position coarse face and fine classifier, but do not
create a positive coarse face at arbitrarily small epsilon.

When B_0 varies, its exact added derivative is
`[Qbar_gamma-Q_(gamma,B_0)]/B_0`. Variation of the Student spatial
scale has its separate C/epsilon gap cost, obtainable by the same
positive representation. The residual full velocity collision current
has not acquired a sign. For this reason neither the power extension
nor its entropy normalization closes the native communication problem.

Dependencies read and used:

- VSA26 v1, `challenge_velocity_noise_average_and_actual_self_reset_transport_bound.md`,
  blob `00dcd96b05902b1d29efdff39286fe677b237974`.
- RSO26 v1, `challenge_self_reset_information_sign_and_kinetic_copy_geometry.md`,
  blob `30a26c3672c65b569434d2a4b8c6d0b2179c816a`.
- ISC26 v2, `fourier_increment_weighted_common_information_sector_and_reverse_age_source.md`,
  blob `ab9184e622f2b62cfdedd174beec4cf1219866db`, for the positive
  Stieltjes and directed-refit identities. Their use with the exact
  self-reset and the revealed-variance absorption is made explicit here.
