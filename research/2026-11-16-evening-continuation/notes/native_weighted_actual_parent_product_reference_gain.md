# Terminal ground weights preserve the actual-parent product gain

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **WAC26**, version 1.
Status: complete conditional extension; independent audit requested.
Dimension one. The actual parent clock and full receiver are retained.
The post-source propagation remains the constant kinetic stable reference.

## 1. Exact weighted map and conclusion

Use ACP26 v1, blob f0afb7629eabfd7e0014ac1c54461452e41fb347:
the existing parent law satisfies its actual upper-activity decomposition,
the product receiver eta is a bounded probability density, and the
original-even source label obeys |a(s,omega,v,w)|<=M.
Keep every physical mark, all source gates and the original parent mass.

For a terminal velocity weight g suppose

    g(v)=int exp(-i xi v) ghat(xi)d xi,
    G_0=int |ghat(xi)|d xi<infinity,
    G_sigma=int |xi|^sigma |ghat(xi)|d xi<infinity.       (WAC1)

Let pi_g F(dx)=int g(v)F(dx,dv). Define

    F_g(t)=pi_g int_0^t S_(t-s)^* E_parent[
                L_(a_s)^*{delta_(X_s) tensor eta}]ds.   (WAC2)

Then, for N<=|k|<2N and N>=2,

    ||P_N F_g||_2
      <=C M sqrt(H)(||eta||_infinity+||eta||_2)
          {G_0 N^[(sigma-1)/(2(1+sigma))]sqrt(log(eN))
                     +G_sigma N^(-1/2)[log(eN)]^(3/2)}.
                                                           (WAC3)

Thus for 0<sigma<1 it has the same positive Sobolev range
alpha<(1-sigma)/(2(1+sigma)) as ACP. The second term permits
every alpha<1/2 and is of lower order in that range.

For a bounded scalar product potential |b(s,omega,v)|<=M,
the corresponding zeroth-order map

    Z_g(t)=pi_g int_0^t S_(t-s)^* E_parent[
           delta_(X_s)(dx)b(s,omega,v)eta(v)dv]ds

satisfies

    ||P_N Z_g||_2
       <=C M sqrt(H)(||eta||_infinity+||eta||_2)
                      G_0 N^(-1/2)[log(eN)]^(3/2).       (WAC4)

Both estimates have their elementary low-frequency terms on
the finite physical time strip. No claim is made that a
bounded potential applied to an arbitrary nonproduct measure
has this estimate.

## 2. A sharper form of ACP's single-band estimate

In ACP's near/far proof, choose the oscillation radius separately
on each age band:

    r_(N,b)=(1/4)min(1,1/(Nb)).

When Nb>=1, the actual stopping count satisfies

    E K_r<=C[1+b(Nb)^sigma]=C(1+D),
    D=N^sigma b^(1+sigma).

The near term sqrt(b r) equals C N^(-1/2). The far term is
at most C N^(-1/2)sqrt(1+D)sqrt(1+log(Nb)).
The polynomial count factor can be absorbed in the stable
reference exponential.

When Nb<1, simply use ACP11 and age Cauchy--Schwarz on the
ENTIRE receiver, with ||f(s,.)||_2<=M||eta||_2. No cone split
is necessary. Its bound is C M sqrt(Hb).

Consequently a reference age band whose scaled-age Fourier
coefficients are bounded by C_L E_b(1+|lambda|)^(-2)
has, after the actual parent averaging and output-cell sum,
the following bound whenever its damping pays the count
factor 1+D:

    C M sqrt(H)(||eta||_infinity+||eta||_2)
                      exp(-cD) L(N,b),

    L(N,b)=sqrt(b),                         Nb<=1,
    L(N,b)=N^(-1/2)sqrt(1+log(Nb)),          Nb>1.         (WAC5)

For the second line, apply the exact intercept identity with
the same source-time cell and stopping partition for every
scaled-age Fourier parameter. The coefficient-dependent input
does not depend on k. This is the actual-parent counterpart
of FTC6, not a return to a fixed spatial carrier.

The elementary first line remains valid after multiplying the
source by any fixed velocity phase exp(-i xi v). Both lines
are uniform in a constant receiving velocity shift.

## 3. The terminal-frequency kernel has uniform W2,1 control

The exact backward reference formula is

    S_h[exp(-ikx-i xi v)]
      =exp[-ikx-i(xi+hk)v]
           exp[-a0 int_0^h |xi+uk|^sigma du].           (WAC6)

On the age band set h=b r and

    E_(k,xi,b)(r)=a0 b int_0^r |xi+bk z|^sigma dz,
    D_0=b[|xi|^sigma+(Nb)^sigma].

For r in the fixed support of chi, contained in [1/2,2],
there are structural constants such that

    E_(k,xi,b)(r)>=c D_0,
    |E'_(k,xi,b)(r)|<=C D_0,
    int_(1/2)^2 |E''_(k,xi,b)(r)|dr<=C D_0.          (WAC7)

The lower bound is finite-dimensional norm equivalence for
int_0^r |A+Bz|^sigma dz. It can also be checked by splitting
|A|>=4|B| from its compact complementary ratio.
The first derivative bound is immediate.

For the second derivative, |A+B r|^sigma is absolutely
continuous on compact intervals for EVERY sigma>0. Its
total variation is bounded by C(|A|^sigma+|B|^sigma),
including a crossing of zero. Multiplying by b gives WAC7.
No nonexistent bounded higher derivative at that crossing
is assumed.

It follows that

    A_(k,xi,b)(r)=chi(r)exp[-E_(k,xi,b)(r)]

has W2,1 norm at most C(1+D_0)^2exp(-cD_0),
hence at most C exp(-c' D_0) after changing c'. Its
scaled-age Fourier coefficients therefore satisfy

    |beta_(k,xi,b)(lambda)|
         <=C exp(-cD_0)(1+|lambda|)^(-2).             (WAC8)

This integrable Fourier majorant is all that the intercept
argument needs. Smoothness of the kernel beyond W2,1 is not
required.

The factor exp(-i xi v) belongs to the SOURCE amplitude and
has modulus one. It does not change its near-cone L2 mass,
far-cone integral, or actual parent stopping count.

## 4. Physical marks with the exact terminal frequency

For each fixed xi, the paired physical multiplier is
cos((xi+hk)w)-1. Put K=|xi|+Nb.

For |w|<=1/K, include this multiplier in the scaled-age
kernel of Section 3. The function
cos((xi+bk r)w)-1 and its first two r derivatives have
absolute values at most C K^2 w^2 on the fixed r support.
Together with WAC7, the product's W2,1 norm is bounded by

    C K^2 w^2 exp(-cD_0).

Thus WAC8 and WAC5 acquire precisely that factor.
For |w|>1/K, split into the two full receiving velocity
shifts v+w and v-w and the outgoing velocity. Their
terminal phases still have modulus one; WAC5 is uniform
in the shifts. No incoming tail norm is substituted for
the fixed product receiver's norms.

Minkowski over ALL marks therefore costs

    int_(|w|<=1/K) K^2 w^2 nu_sigma(dw)
       +int_(|w|>1/K)nu_sigma(dw)
                          =C_sigma K^sigma
                          <=C[(Nb)^sigma+|xi|^sigma].     (WAC9)

When K=0 the multiplier is zero. On N>=2 and b>0 one
already has K>0.

The same proof works for the near-cone part: the small
mark multiplier is bounded pointwise by C K^2w^2 before
age Cauchy--Schwarz. Thus no smooth age expansion is used
where it is not needed.

After integrating the terminal Fourier frequency, the
weighted age-band norm is at most

    C M sqrt(H)(||eta||_infinity+||eta||_2)
       exp[-cN^sigma b^(1+sigma)] L(N,b)
                         [G_0(Nb)^sigma+G_sigma].       (WAC10)

The extra factor exp(-c b|xi|^sigma) can be discarded for
this upper bound. The full Fourier integrals are absolutely
dominated at fixed t,k by
C M[(hk)^sigma G_0+G_sigma], times the actual source mass.

## 5. Summation and the bounded product potential

The G_0 term in WAC10 has exactly the age sum from FTC
and ACP, proving the first term of WAC3.

For the G_sigma term, sum L(N,b) with the same damping.
Ages b<=1/N contribute at most C N^(-1/2).
Between 1/N and b_N=N^(-sigma/(1+sigma)) there are O(log(eN))
dyadic bands, each bounded by C N^(-1/2)sqrt(log(eN)).
Above b_N, the stable exponential pays the sum. Hence

    sum_b exp[-cN^sigma b^(1+sigma)]L(N,b)
                   <=C N^(-1/2)[log(eN)]^(3/2).         (WAC11)

This proves the second term of WAC3. A bounded product
potential has no physical mark multiplier. Applying WAC8,
WAC5 and WAC11 directly gives WAC4.

Finite annuli and finite terminal Fourier cutoffs justify
the preliminary Fubini steps. WAC1 and the displayed
absolute Fourier domination remove them. The estimates
are uniform before those passages; Fatou and the strict
dyadic square sum retain the full-mark Sobolev conclusions.

## 6. Exact natural-ground product component

Use NLA's SAME natural parent law and set

    r(v)=c<v>^(-1-sigma),    g(v)=epsilon_0 r(v),
    a_*=int r(v)g(v)dv,    eta_g(v)=r(v)g(v)/a_*,
    V_g=L_qg/g.

The natural row satisfies ACP1, as proved in ACP Section 2.
A literal natural product reset is
B_s^g=m_s tensor eta_g, with m_s the actual parent spatial
source measure, including its genuine gates and intensity.

The exact ground identity from WPG is

    g^(-1)L^(g,*)B_s^g
       =L_q^*((m_s/a_*) tensor r)
                         -V_g((m_s/a_*) tensor r).      (WAC12)

Here q is the ORIGINAL even row, r is a bounded probability,
and |V_g| is structural. The source parent law is still the
actual natural law; no change in its path distribution is
made in this representation. The fixed scalar a_* remains
in its source mass.

The Student terminal g satisfies WAC1: g and all its
positive-order derivatives are integrable, so its Fourier
transform is bounded at zero and decays faster than any
fixed inverse power at infinity. WAC3 therefore controls
the first literal product component propagated by S_h and
then projected with pi_g. WAC4 controls its bounded product
potential. This is the correct weighted spatial projection
after undoing the ground transform.

The full HVR commutator also contains
(r/a_*) div_x j-(v r/a_*) partial_x m after conjugation.
Its actual evolution additionally contains the nonproduct
forcing L_(q-a0)^*F-V_g F. None of these terms is estimated
by WAC12. Nor is a full HVR variance-loss test equal to the
fixed terminal ground weight g.

Thus WAC resolves a previously explicit terminal-weight
interface for the genuine product collision reference term.
It does not turn the actual propagated defect into a product,
and it does not prove HVR26, HEB7, LBE15 or the target estimate.

## Provenance

- ACP26 v1, f0afb7629eabfd7e0014ac1c54461452e41fb347:
  actual upper-activity count, deterministic source-time cells,
  near/far intercept transform and full-receiver reference map.
  WAC Section 2 makes its per-band radius choice explicit.
- WPG26 v1, 5c5a8185c805bdb999c3d2bec025b4dd2cc00d3e:
  exact terminal-frequency formula and ground conjugation,
  previously independently audited with DPF.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9,
  Sections 3--4: same natural parent, canonical drift and
  bounded potential.
- HVR v1, 39f5d7e13dbbb32466bbae912a7c1c5a05834c14,
  Sections 7--8: complete actual commutator and still-open
  source-minus-square trace.
- FTC26 v1, 55552e80bb7e33cc20fcac8e8f017e2ef4c95a37:
  the earlier fixed-carrier age sum; the moving-parent proof
  here uses ACP's actual stopping intervals instead.

Root suggested the age-dependent radius r=min(1,1/(Nb)),
which makes the count cost 1+D directly absorbable in the
reference damping. The terminal-frequency W2,1 proof and
full weighted estimate are reconstructed here. Independent
written review is requested.
