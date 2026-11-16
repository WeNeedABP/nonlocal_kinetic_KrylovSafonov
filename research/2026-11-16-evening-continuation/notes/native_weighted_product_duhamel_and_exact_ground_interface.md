# Weighted product Duhamel gain and the exact natural-ground interface

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **WPG26**, version 1.
Status: complete conditional linear-map estimate and exact interface;
independent audit requested. Neither an actual-propagator estimate nor
a bound for HVR26 is claimed.

## 1. A terminal velocity weight preserves the product gain

Use DPF26 v1, blob 1edf8332b697796585f76f4aadda2016e786e186, with
dimension one, 0<sigma<2, the constant kinetic stable semigroup S_h,
and the literal product source B_s=mu_s tensor eta. Retain exactly
DPF2's quantities

    M_1=int mu_s(1)ds,
    E_beta=int C_F(s)mu_s(1)ds,

including C_F(s)>=max{1,mu_s(1)}, its actual source-age dependence,
and 0<beta<=1. The velocity receiver eta is bounded and integrates
to one. Let the even physical label a(s,x,v,w) satisfy |a|<=M.

For a terminal velocity weight g, assume the Fourier convention
under which g(v)=int exp(-i xi v) ghat(xi)d xi, and put

    G_0=int |ghat(xi)|d xi,
    G_sigma=int |xi|^sigma |ghat(xi)|d xi < infinity.       (WPG1)

Define the WEIGHTED spatial projection by

    pi_g F(dx)=int g(v)F(dx,dv),

and the exact reference map

    D_(a,g)B(t)=pi_g int_0^t S_(t-s)^* L_(a_s)^* B_s ds.   (WPG2)

Then, for the DPF spatial block N<=|k|<2N, N>=1,

    ||P_N D_(a,g)B||_(L2_(t,x))
      <=C M ||eta||_infinity^(1/2) E_beta^(1/2)
         [G_0 N^[sigma/(2(1+sigma))-beta/2]
          +G_sigma N^[-sigma/(2(1+sigma))-beta/2]].       (WPG3)

Thus its positive Sobolev range is the same as DPF:

    beta>sigma/(1+sigma),
    0<=alpha<(beta-sigma/(1+sigma))/2.                   (WPG4)

The corresponding full norm is bounded by the right side's
structural coefficient plus C_H M(G_0+G_sigma)M_1.
All physical marks and all terminal velocity frequencies remain.

## 2. Proof with the exact terminal frequency

The backward kinetic semigroup applied to one Fourier mode is

    S_h[exp(-ikx-i xi v)]
      =exp[-ikx-i(xi+hk)v]
         exp[-a0 int_0^h |xi+uk|^sigma du].             (WPG5)

This follows by integrating a stable velocity path and retaining
the final velocity mode. Therefore the Fourier transform of WPG2 is

    int_0^t ds int d xi ghat(xi)
      exp[-a0 int_0^h |xi+uk|^sigma du]
      int nu_sigma(dw) [cos((xi+hk)w)-1]
      int exp[-ikx-i(xi+hk)v]a(s,x,v,w)B_s(dx,dv),
    h=t-s.                                             (WPG6)

For fixed t,k the whole expression is absolutely integrable after
the physical mark integration: its upper bound is
C M mu_s(1)[G_0 |hk|^sigma+G_sigma]. This also justifies removal
of a finite physical mark annulus by dominated convergence.

For every real xi, every h>0 and every k,

    int_0^h |xi+uk|^sigma du
      >= [2^(-sigma)/(1+sigma)] |k|^sigma h^(1+sigma).   (WPG7)

For k nonzero, rescale and minimize
int_0^1 |b+u|^sigma du in b. On [-1,0] this is
[(-b)^(1+sigma)+(1+b)^(1+sigma)]/(1+sigma), minimized
at -1/2 by convexity of the power 1+sigma; outside this interval
the integral is no smaller. The case k=0 is immediate.

Fix xi,w,s and an age band b<=h<=2b. Changing
zeta=xi+hk has Jacobian dh=d zeta/|k|. Exactly as in DPF8,
the finite-frequency spatial Frostman--Schur estimate followed
by velocity Plancherel gives

    int_b^(2b)dh int_(N<=|k|<2N)
      |int exp[-ikx-i(xi+hk)v]a(s,x,v,w)B_s|^2 dk
      <=C C_F(s)N^(-beta)M^2||eta||_infinity mu_s(1).   (WPG8)

The enlarged zeta integral is the full real line, so the constant
does not depend on xi. Arbitrary bounded dependence of a on the
physical mark w remains permitted. Its independence of the
externally integrated terminal age is the literal source
property used here.

On this band,

    |cos((xi+hk)w)-1|
      <=C min(((|xi|+Nb)|w|)^2,1).

Cauchy--Schwarz in h contributes b^(1/2). Minkowski in w,
and then in xi, contributes

    int |ghat(xi)| (|xi|+Nb)^sigma d xi
       <=C_sigma[G_sigma+G_0(Nb)^sigma].              (WPG9)

WPG7 supplies exp(-c N^sigma b^(1+sigma)). Hence the band norm
is at most

    C M||eta||_infinity^(1/2)E_beta^(1/2)
      N^(-beta/2)b^(1/2)
      [G_sigma+G_0(Nb)^sigma]
        exp(-cN^sigma b^(1+sigma)).                   (WPG10)

Summing dyadic b around b_N=N^(-sigma/(1+sigma)) proves WPG3.
The G_0 summand has DPF's age power sigma+1/2. The G_sigma
summand has the positive age power 1/2; both sums converge at
zero age, and the same damping sums their large ages.
The low-frequency estimate follows directly from WPG6.
The strict dyadic square sum proves WPG4. These estimates are
uniform in the physical mark annulus; the exact Fourier
domination and Fatou retain the full row.

## 3. A bounded product potential has a stronger reference gain

For |b(s,x,v)|<=M define

    Z_(b,g)B(t)=pi_g int_0^t S_(t-s)^*[b_s B_s]ds.

There is no physical jump multiplier. WPG8, Cauchy--Schwarz
in age, and WPG7 give instead

    ||P_N Z_(b,g)B||_2
      <=C M G_0 ||eta||_infinity^(1/2)E_beta^(1/2)
             N^[-beta/2-sigma/(2(1+sigma))].           (WPG11)

Its positive Sobolev range is every
alpha<(beta+sigma/(1+sigma))/2. The low-frequency term is
at most C_H M G_0 M_1. This is still an estimate of literal
product data, not of an arbitrary finite evolved measure.

## 4. Ground conjugation gives a legal, limited native interface

Now take the ACTUAL smooth classical native setup of NLA v2
and HVR v1. Let q(t,x,v,w) be its common even original row,
let

    r(v)=c< v >^(-1-sigma),  g(v)=epsilon_0 r(v),
    a_*=int r(v)g(v)dv,  eta_g(v)=r(v)g(v)/a_*,
    V_g=L_q g/g.

NLA/RPT give |V_g|<=C with the full original physical tails.
The natural backward generator, including its canonical odd
drift, is exactly

    L^g F=g^(-1)L_q(gF)-V_g F.                       (WPG12)

Consequently the forward distributional identity is

    L^(g,*)mu=g L_q^*(mu/g)-V_g mu.                  (WPG13)

For a literal natural reset source B^g=m tensor eta_g,

    B^g/g=(m/a_*) tensor r,

    g^(-1)L^(g,*)B^g
       =L_q^*((m/a_*) tensor r)
          -V_g ((m/a_*) tensor r).                  (WPG14)

This is the product collision term to which WPG3 and WPG11
can be applied when it is propagated by the constant reference.
Its source constants are those of m/a_*; the scalar a_* is
retained. The new receiver r is bounded and normalized. Its
possibly infinite first moment is irrelevant to Sections 1--3.

The Student g satisfies WPG1. Indeed g and every positive-order
derivative are integrable. Its Fourier transform is bounded
near zero; integrating by parts k times, with k>sigma+1, gives
|ghat(xi)|<=C_k|xi|^(-k) for |xi|>=1. Thus both Fourier
integrals in WPG1 are finite, with structural constants.

The weight g in pi_g is essential. It gives the spatial
projection of the NATURAL phase measure after undoing the
ground transformation. A bound for the unweighted projection
of mu/g alone would not provide that projection.

## 5. The actual remainder is not erased

HVR22--24 already identify the complete product-reset commutator.
For its ordinary natural phase law mu^g, write
m=pi_x mu^g and j=pi_x(v mu^g). Then

    C^g=L^(g,*)(m tensor eta_g)
          +eta_g div_x j-v eta_g partial_x m.         (WPG15)

The natural first moment makes j a finite spatial current.
Dividing by g and using WPG14 gives exactly

    C^g/g=L_q^*((m/a_*) tensor r)
            -V_g ((m/a_*) tensor r)
            +(r/a_*)div_x j-(v r/a_*)partial_x m.      (WPG16)

The last two terms remain distributions. This note estimates
neither of them.

For HVR's seeded recent defect D_h^g and fixed recent width h,
put F_h=D_h^g/g. Its exact equation is

    (partial_c-A_q^*+V_g+1/h)F_h=C^g/g,   F_h(0)=0,  (WPG17)

where A_q=v partial_x+L_q. Expanding around A_0=v partial_x+a0L_0
therefore adds the actual nonproduct forcing

    L_(q-a0)^* F_h - V_g F_h                          (WPG18)

alongside WPG16, and uses the true killing factor exp[-(c-r)/h].
The factor is harmless for a reference norm estimate because
it lies in [0,1]; it does not remove WPG18. No norm for F_h of
the product form in DPF2 has been proved.

Moreover HVR's source is tested against its full current
variance-loss function, depending on velocity, the copied
observation and U. WPG3 is a spatial-projection estimate with
the FIXED terminal ground weight g. It does not automatically
bound that variance-loss test.

Thus ground conjugation by itself is not an occupation transfer.
It exposes a literal product collision term with a controlled
reference gain while retaining the actual propagator defect,
the transport current, and the true source normalization.
The signed native source-minus-square obligation HVR26 remains
open.

## Exact sources and provenance

- DPF26 v1, notes/native_product_forcing_kinetic_duhamel_projection_gain.md,
  1edf8332b697796585f76f4aadda2016e786e186. Its conditional
  product-source hypotheses are reused without weakening.
- HVR v1, research/2026-11-13-continuation/notes/
  harmonic_variance_reduction_and_product_reset_commutator.md,
  39f5d7e13dbbb32466bbae912a7c1c5a05834c14, read completely;
  independent audit c849c748749cd94515880536a04aa82ef3fa6858
  also read completely. WPG15 and the recent defect equation
  are inherited exact identities, not new commutator results.
- NLA v2, research/2026-11-13-continuation/notes/
  natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md,
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, Sections 1--4:
  actual natural product channel, full ground transformation,
  endpoint density, and canonical odd drift.

The new linear-map extension WPG3 and WPG11 and its exact limited
interface await independent written review.
