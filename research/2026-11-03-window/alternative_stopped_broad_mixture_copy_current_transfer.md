# Stopped broad cohorts transfer the original copied current with every death retained

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete new auxiliary candidate; independent audit requested.

This proves the copied-information counterpart of RFC's stopped
own-chart transfer. A source causing immediate death contributes no
surviving birth, and its missing spatial birth is an explicit extra
negative source. The true PREweighted POSTdeath is retained. Despite
these corrections, the stopped mixture's copied current differs from
the original conservative current by O(P(death))+o_eta, uniformly in
the lower copy face, at fixed broad source and copy amplitude.

This is a copied-information statement. It does not identify this
current with an RHF current or its original-threshold work.

## KCT1. Original law, genuine stop, and the common actual populations

Use BCM's original conservative kinetic law with bounded initial
phase, immutable initial binary I, all original full even stable
rows, and a fixed genuine bounded-mark source of rate nu>0. Source
marks may be predictable and non-even; they have one fixed bound B.
The physical row remains even. Let

 Z_eta(t)=e^(-t/eta)+(nu eta)^(-1)
                  sum_(source s<=t)e^(-(t-s)/eta),
 W_eta(t)=1-eta+eta Z_eta(t),      0<eta<=1/2.

Let tau be a genuine stopping time, independent of eta, after any
independent initial threshold randomization. Keep the actual original
future after tau when defining the conservative comparison laws.
Write H_t=1_(t<tau) and p_d=P(tau<=T). Assume the positive-time death
measure is atomless, as proved in RFC. An immediate death at zero
is retained in the initial population.

The intended stop is RFC's randomized fidelity threshold
R~Uniform[K alpha,2K alpha], tau=inf{|U_alpha-I|>R}. Then

    p_d<=C_T/K,       alpha<=1/(8K).                 (KCT1)

The argument also applies to the minimum with any eta-independent
genuine randomized velocity stop, replacing p_d by its actual bound.
For a structural initial velocity bound and a large velocity level L,
the original upper maximal estimate gives the usual additional
C_T L^(-sigma) death probability. No velocity PREvalue replaces a
true overshooting POSTdeath.

Let p_i, m_i and q_i denote the spatial immutable-color measures of

    ordinary alive: E[H_t delta_(X_t,I)],
    mixture alive:  E[H_t W_eta(t)delta_(X_t,I)],
    age alive:      E[H_t Z_eta(t)delta_(X_t,I)].

Thus m=(1-eta)p+eta q. A bar denotes the corresponding CONSERVATIVE
population before multiplication by H. At each deterministic time,

    sum_i ||m_i-p_i||_TV<=2eta.                      (KCT2)

The initial p and m are exactly equal, including the immediate-kill
face, because W_eta(0)=1. For the formulas below it is convenient to
assume p_d<=1/2, which holds for sufficiently large K and velocity
level in the application. Then all positively observed ordinary alive
densities are strictly positive. The useful limiting statement is
in this regime; constants absorb any fixed larger-death regime.

## KCT2. Exact spatial sources, including a source at its own death

Retain RFC's phase source grouping. Let B_0 be the actual ordinary
positive-time death measure, at the TRUE POSTphase, and let B_eta be
the same death measure with PREweight W_eta(tau-). Let A^H be the
normalized genuine source sum with source times strictly less than
tau, and D_eta^H=dt q_eta^H. Then

    Q_phase,m=A^H-D_eta^H-B_eta,
    Q_phase,p=-B_0.                                 (KCT3)

A source at tau has its newly born amount canceled by simultaneous
killing. This is why A^H uses s<tau and B_eta uses W_eta(tau-), even
though its phase is the actual POSTphase.

Since physical X and I do not jump at any velocity source, the
SPATIAL projection of the surviving arrival is

 A_X^H=dt p-C_kill,
 C_kill=nu^(-1) E[1_(tau is a source,0<tau<T)
                                  delta_(tau,X_tau,I)]. (KCT4)

To derive it, compensate all source events while the particle is
alive just before the event. Their spatial PRE and POSTvalues agree.
Then subtract the single possible source at the death itself. This
uses no future survival event inside a predictable compensator.
In particular

                 mass(C_kill)<=p_d/nu.              (KCT5)

The exact alive spatial equations therefore have sources

    S_p=-B_0^X,
    S_m=(p-m)/eta-B_eta^X-C_kill.                    (KCT6)

The missing-birth term C_kill is essential. Conservative BCM's
uncorrected affine reaction is not the stopped equation.

## KCT3. Time-integrated post-death age mass is small without 1/eta

Define the nonnegative number

 a_eta=E[eta Z_eta(tau-);tau<=T],                    (KCT7)

using Z_eta(0-)=1 on an immediate initial death. For each fixed
original law, stop and source rate,

                              a_eta->0 as eta->0.   (KCT8)

Indeed the source count is finite pathwise. On 0<tau<=T,

 eta Z_eta(tau-)=eta e^(-tau/eta)
      +nu^(-1)sum_(source s<tau)e^(-(tau-s)/eta).

Every retained lag is strictly positive. A source at tau is excluded.
The expression tends to zero and is dominated by eta+N_T/nu, which
is integrable. The initial-death seed also tends to zero. No uniform
rate along a varying sharp-profile family is claimed.

Let q_dead(t)=E[1_(t>=tau)Z_eta(t)delta_(X_t,I)] and let p_dead be
its ordinary unweighted counterpart. Exact age chronology gives

 int_0^T mass(q_dead(t))dt
       <=a_eta+nu^(-1)P(tau is a source,tau<=T)+T p_d
       <=a_eta+(nu^(-1)+T)p_d,                       (KCT9)

and

                  int_0^T mass(p_dead(t))dt<=T p_d. (KCT10)

For KCT9, births strictly before tau contribute at most a_eta after
time integration. A birth exactly at tau contributes at most 1/nu.
Births strictly after tau contribute at most their count divided by
nu, whose expectation is E[(T-tau)_+] by genuine stopped-count
compensation. These are ACTUAL post-death events of the unchanged
conservative law, used only for comparison. The seed is already
included in a_eta. No future count is declared independent of tau.

The PREweighted death has

 mass(B_eta)<=(1-eta)p_d+a_eta<=p_d+a_eta,
 ||B_eta-B_0||_TV<=eta p_d+a_eta.                    (KCT11)

These bounds retain true POSTphase marks. The stronger o_eta property
of its difference is exactly the PREchronology feature; using the
POSTweight at a source-caused death would leave a nonvanishing birth.

## KCT4. Exact copied perspective ledger and all four faces

Use the SAME independent reflected kinetic stable copy as CST/EWR,
of fixed amplitude A>0 and copy horizon tau_c. Its spatial marginal
has width ell_(tau_c)=C A^(1/sigma)tau_c^(1+1/sigma). Apply it to all
populations and every source. To avoid confusing it with the physical
stop, write z for this copy horizon below, and integrate z in [z0,H_c].
The operators and copied currents are the exact CST/EWR ones:

                     D=partial_t-partial_z.

For an observed colored density v=(v_0,v_1), write

 E(v)=int v_1^2/(v_0+v_1),   b_v=v_1/(v_0+v_1).

For a colored signed source S define its bounded perspective source
functional

 Phi_b(S)=int [2b S_1-b^2(S_0+S_1)].                (KCT12)

For a positive source, |Phi_b(S)|<=mass(S), since the color-0 and
color-1 coefficients lie in [-1,0] and [0,1], respectively.
Every measure source is observed with the same copy before testing.

The usual affine perspective identity applied to KCT6 gives

 D E(m)=W_m-[E(m)-E(p)+R]/eta
                         -Phi_(b_m)(B_eta^X+C_kill),
 D E(p)=W_p-Phi_(b_p)(B_0^X),
 R=int p_total (b_m-b_p)^2>=0.                     (KCT13)

Here W_m and W_p are the genuine copied-velocity work densities,
including the copy regression velocity. The full-row local flux
passage is legal: the killed populations are dominated by BCM's
unkilled populations and inherit their uniform local q>1 estimate.
The extra source terms have finite variation and bounded perspective
coefficients. Atomless death times make the positively observed
populations continuous in physical time; the source chain rule uses
their genuine continuous traces. No atomic nonlinear jump refit is
dropped.

Put d=E(m)-E(p). Choose the EWR rectangle weight
w_a(t,z)=exp[-a(t+z)], so Dw_a=0. Then exactly

 W_(m,w_a)-W_(p,w_a)
   =B_(w_a)(d)+eta^(-1)int_rectangle w_a(d+R)
     +int_(death time x copy) w_a
          [Phi_(b_m)(B_eta^X+C_kill)-Phi_(b_p)(B_0^X)]. (KCT14)

The complete four-face functional is

 B_w(d)=int_(z0)^H_c w(T,z)d(T,z)dz
       -int_(z0)^H_c w(0,z)d(0,z)dz
       -int_0^T w(t,H_c)d(t,H_c)dt
       +int_0^T w(t,z0)d(t,z0)dt.                  (KCT15)

The lower physical face is zero for the alive-mixture comparison,
because m(0)=p(0), but it is displayed. The lower copy face is kept
at every positive z0; no zero-copy representative is assumed.

## KCT5. Reaction estimate uniform down to zero copy horizon

The quadratic perspective is Lipschitz with constant one in the
color total-variation norm. Its old-density refit obeys

 |d|+R<=3 sum_i ||m_i-p_i||_1
           =3eta sum_i ||q_i-p_i||_1.             (KCT16)

For example p_total|b_m-b_p|<=|m_1-p_1|+|m_total-p_total|,
and |b_m-b_p|<=1, which proves the refit estimate without a lower
density bound.

After the common copy,

 sum_i ||q_i-p_i||_1
 <=sum_i ||bar q_i-bar p_i||_1
                       +mass(q_dead(t))+mass(p_dead(t)). (KCT17)

The conservative first term has BCM11's all-copy estimate for bounded,
possibly non-even marks:

 int_0^H_c sup_t sum_i ||bar q_i*kappa_z-bar p_i*kappa_z||_1 dz
 <=C A^(-1/(1+sigma))
       [B^(sigma/(1+sigma))eta^(sigma/(1+sigma))+eta]
 =:J_eta.                                           (KCT18)

The last two terms in KCT17 are controlled AFTER time integration
by KCT9--10. Consequently the actual stopped reaction satisfies,
uniformly for every 0<z0<H_c,

 eta^(-1)int_rectangle w_a(|d|+R)
          <=3T J_eta+C H_c[a_eta+(2T+nu^(-1))p_d].  (KCT19)

This is where the apparent inverse-age loss disappears. One uses
the small mixture factor eta before dividing by eta, and the true
time-integrated post-death age ledger. Bounding q_dead at a single
time by a likelihood supremum would lose this mechanism.

## KCT6. Full stopped transfer and comparison to the original law

KCT2 bounds the four-face term by 2eta(H_c+2T). KCT5 and KCT11 bound
the extra death source in KCT14 by

                    H_c[(2+nu^(-1))p_d+a_eta].      (KCT20)

Therefore

 sup_(0<z0<H_c)|W_(m,w_a)-W_(p,w_a)|
 <=2eta(H_c+2T)+3T J_eta+C_(H_c,T,nu)(p_d+a_eta).    (KCT21)

All constants retain the fixed broad source, fixed copy amplitude
and finite physical/copy horizons. They do not depend on the lower
copy face. At each fixed original profile and stopping rule,
J_eta and a_eta tend to zero.

For completeness the ordinary alive current itself differs from the
original conservative current by O(p_d), uniformly in z0. Its spatial
source is simply -B_0. The difference of its perspectives at each
face is bounded by the deleted ordinary mass, at most p_d; its source
coefficient is bounded by one. Thus its exact two-population identity
with all four faces gives

            sup_(z0)|W_(p,w_a)-W_(bar p,w_a)|
                              <=C_(T,H_c) p_d.       (KCT22)

If there is an immediate initial death, its actual lower physical
face in this comparison is INCLUDED and bounded by P(tau=0).
It need not vanish as it did in KCT15.

Combining KCT21--22 proves the desired original copied-current
transfer:

 sup_(0<z0<H_c)|W_(mixture alive,w_a)-W_(original,w_a)|
 <=2eta(H_c+2T)+3T J_eta+C_(H_c,T,nu)(p_d+a_eta).    (KCT23)

For RFC fidelity deaths this is O(1/K)+o_eta at fixed alpha,K.
For an additional genuine velocity stop it is
O(1/K+L^(-sigma))+o_eta, with its actual constants and margins.

## KCT7. Limit order and the remaining gauge obligation

The useful order is: fix the original profile alpha, K, source and
copy amplitude; take eta sufficiently small so that a_eta and J_eta
are small, uniformly over the later lower-copy choice. Then choose
any lower-copy sequence needed by EWR. A diagonal eta(alpha,K) is
legitimate. There is no uniform alpha-rate for a_eta, and no exchange
with an unproved sharp-family stopping-clock limit is inferred.
The fidelity restriction alpha<=1/(8K) remains exactly RFC's one.

KCT23 gives a concrete copied-information transfer compatible with
RFC's same-law killed populations, colors, and PRE/POST source
chronology. It does not identify RFC's RHF original-threshold work
with W_(mixture alive,w_a). The latter still includes the exact
copy regression velocity and the nonvanishing copy-heat component
identified in LCA/BHR. A favorable upper sign or an actual gauge
identity remains necessary for the target argument.

Exact sources read and used:

- RFC, `pairing_randomized_fidelity_continuous_clock_transfer.md`,
  5f5d0ffd7dba356623fee72f2c4e773e7ca0dc2d: genuine randomized stop,
  same-P populations, true PREweighted POSTdeath, and atomless times.
- BCM, `alternative_finite_clock_broad_cohort_mixture.md`,
  207d3b3f9874271190e66aa64703f9c5b06465f9: full-copy age comparison,
  perspective conventions and full-tail local flux bounds.
- CST, `alternative_centered_source_age_spatial_current_transfer.md`,
  884c5052649665bcac71244547ff76267aeabbb1: exact copy and current,
  source chronology and all four faces.
- LCA, `root_large_copy_current_asymptotic.md`,
  a65d9e5a73d3e7e3f0c0fa7614578907adf795ec, and BHR,
  `alternative_binary_entropy_copy_heat_rigidity.md`,
  101e220ba6af5c6bef3ce634d722d071b86af4ac: the retained copied-current
  limitation, not an input to KCT21.
