# AFV35 — Source-paid coloured variance across all small-mark scales

20 November 2026. Author: /root/duality_alternative.
Written auxiliary theorem; independent audit requested.
The unrestricted target remains open.

Input: SFM35 cf32df9ddcd9239de485f8940848088c959eabf6.
The positive annular-source observation was suggested independently by /root.
This note derives its exact two-solution variance identity and distinguishes
the coloured source-paid estimate from the uncoloured logarithmic coefficient
cost. The latter is not silently cancelled.

Prior checks: SMR 7ff14ed2226a827b81cd874b761d5b66d2e3f97a;
RMP34 e87a99c2569cdb24fdbdcde63d50b63c2b33df8a;
SLC 6f839e31065f19a7f1d23f904088410ed41dde6e.
RMP already constructs overlap-weighted finite-matrix common-heat potentials
and retains the operational common-score issue. SLC pays a genuine finite
positive logarithmic birth clock on a fixed-radius physical source.
The present parameter is instead the actual increasing small-mark cutoff,
matched to Gaussian observation width, on ONE fixed original source law.

## AFV1. Three exact positive segment observations

Retain SFM's finite original measure mu, its full source/history row k,
and an original common field 0<=g(t,x,v)<=1. Let

    E_g=integral mu(dz) integral
                  |g(t,x,v+w)-g(t,x,v)|² k_z(w)nu(dw)<infinity,
    beta=2-sigma.

Time and position are retained as base parameters. There is NO spatial
observation in the source-paid conclusion below.

For a fixed unit vector xi, use the scalar projection of the positive
segment measure J_e from SFM1. For j=0,1,2 define

    Q_(j,e)(y)
       =integral mu(dz) g(z)^j integral_(|w|<=e)
          k_z(w)(xi dot w)²
          integral_0^1(1-theta)rho_e(y-v-theta w)dtheta nu(dw), (1)

where rho_e is Gaussian of covariance e²I and g^0=1.
Write Q_e=Q_(0,e), q_e=Q_(1,e), r_e=Q_(2,e). These are positive
observations of the SAME source labels 1,g,g².

The true receiving coordinates in (1) are v+theta w followed by the
displayed Gaussian noise. The attached label remains the original
source value g(z). This is an auxiliary observation, not a claim that
the live physical field g remains unchanged at an actual jump.
Its physical carré current, material drift and endpoint terms remain
separate obligations, as in SVM/VPR/SCT.

The conditional mean and variance numerator are

    b_e=q_e/Q_e,
    V_e=r_e-q_e²/Q_e>=0.                                 (2)

If a base fiber has no mass, assign all quantities zero there.
Otherwise Gaussian positivity gives Q_e>0.

## AFV2. Exact heat equation plus positive annular injection

The original unobserved segment measures J_e(g^j mu) increase with e
for j=0,1,2. At almost every e their derivatives are their original
annular sources. For example the scalar source after observation is

    S_(j,e)(y)
      =e^(1-sigma) integral mu(dz)g(z)^j
        integral_(S^(d-1)) k_z(e omega)(xi dot omega)²
         integral_0^1(1-theta)
               rho_e(y-v-theta e omega)dtheta d omega.  (3)

No derivative of k in the mark or the source occurs. Polar-coordinate
absolute continuity justifies (3) for almost every e even for a merely
measurable row. Since partial_e rho_e=e Delta rho_e,

    partial_e Q_(j,e)=e Delta Q_(j,e)+S_(j,e).            (4)

At each (e,y) the three S_j are moments of one positive annular
measure. Hence

    A_e=S_(2,e)-2b_e S_(1,e)+b_e²S_(0,e)>=0.             (5)

The exact quotient identity gives

    (partial_e-e Delta)V_e
                          =2e Q_e|grad b_e|²+A_e.        (6)

A_e is the variance of the NEW annular source about the OLD full
posterior b_e. It is not replaced by a variance centered at its own
posterior, and neither its incoming mass nor its source location is
changed.

Normalize the segment mass at its natural order:

    Qbar_e=e^(-beta)Q_e,       Vbar_e=e^(-beta)V_e,
    Abar_e=e^(-beta)A_e.

The normalization creates a genuine negative term:

    (partial_e-e Delta)Vbar_e
       =2e Qbar_e|grad b_e|²+Abar_e-(beta/e)Vbar_e.        (7)

All signs and all sources in (7) are retained.

## AFV3. Native velocity energy pays the normalized variance

The mean b_e minimizes squared prediction error for the observation (1).
The measurable receiver value g(t,x,y) is a legal competitor because
the ORIGINAL spatial coordinate x has been retained. Thus

    integral Vbar_e
       <=e^(-beta) integral mu(dz) integral dy
          integral_(|w|<=e)k_z(w)(xi dot w)²
           integral_0^1(1-theta)rho_e(y-v-theta w)
                         |g(t,x,v)-g(t,x,y)|²dtheta nu(dw). (8)

For |a|<=e,

    rho_e(u-a)<=C rho_(sqrt(2)e)(u).

Integrating |w|² over |w|<=e in (8) gives C e^beta. The Gaussian
kernel also satisfies
rho_(sqrt(2)e)(u)<=C e^sigma |u|^(-d-sigma).
Using the ORIGINAL row lower bound lambda therefore proves

    integral Vbar_e<=C e^sigma E_g.                      (9)

The integral includes all original base parameters and observed
velocity. All original receiving velocities are used in E_g; no
compact tail truncation or different source row is substituted.
The estimate applies to every e>0 for which the displayed source
energy is available.

## AFV4. The complete all-scale coloured Fisher and annular budget

Integrating (7) in observed velocity and the original base gives, for
0<e0<e1,

    2 integral_e0^e1 e integral Qbar_e|grad b_e|² de
       +integral_e0^e1 integral Abar_e de
      =integral Vbar_e1-integral Vbar_e0
                        +beta integral_e0^e1 (integral Vbar_e)/e de. (10)

The formula is first justified on positive finite smooth
approximations. Gaussian regularity, bounded source labels, finite
segment mass and nonnegative dissipation give the same statement by
cutoff and approximation on every compact e interval. Formula (9)
then justifies passage to e0=0 and every nonnegative term.

Specifically,

    2 integral_0^e1 e integral Qbar_e|grad b_e|² de
       +integral_0^e1 integral Abar_e de
                     <=C(1+beta/sigma)e1^sigma E_g.     (11)

The normalisation debit is paid by

    beta integral_0^e1 (integral Vbar_e)/e de
                               <=C(beta/sigma)e1^sigma E_g. (12)

There is NO logarithmic loss in (11)--(12).
The estimate is source-paid because the small variance in (9) is the
same original field's velocity energy, not an independent coarse/fine
purity hypothesis.

By the paired Gaussian lower bound from SFM,

    Qbar_e>=c P_e,       P_e=rho_e*mu.

Consequently (11) also controls

    integral_0^e1 e integral P_e|grad b_e|² de
                                     <=C e1^sigma E_g.  (13)

These are means of the scalar positive matrix-flux projections,
not the mean P_(g,e)/P_e of the original observed mass. A fixed finite
collection of directions can be used simultaneously, with the sum
of their displayed constants. No single common posterior is silently
assigned to every matrix entry.

For comparison, the source/receiver competitor and the lower bound
also give

    integral P_e|b_e-g(t,x,y)|²<=C e^sigma E_g.           (14)

The corresponding original-mass mean satisfies the same estimate,
so their difference is small in L2(P_e). This does not bound an
arbitrary derivative of that difference and does not replace
Qbar_e by P_e in the exact entropy identity.

In the auxiliary age h=e^sigma, the normalization rate is
beta/(sigma h), while (9) is O(h E_g). Its integral is finite.
This is the precise clock cancellation supplied here.

## AFV5. The uncoloured coefficient logarithm retains a real log clock

The preceding cancellation is about a common original FIELD label.
It is not a finite coefficient-gradient entropy theorem.

To see the distinction exactly, set

    B_e=Qbar_e/P_e,
    F(e)=integral P_e log B_e.

Both P_e and the unnormalised Q_e solve (4), but P_e has no annular
source. The scalar quotient chain gives

    F'(e)
       =e integral P_e|grad log B_e|²
                       +integral Sbar_(0,e)/B_e
                       -(beta/e)M0,                    (15)

where Sbar_(0,e)=e^(-beta)S_(0,e).
The annular contribution is NONNEGATIVE. It is not identically the
normalization term.

The lower bound B_e>=c and the mass identity
integral Qbar_e<=C M0 give a uniform upper and lower bound for F(e).
Dropping only the nonnegative source in (15) yields

    integral_e0^e1 e integral P_e|grad log B_e|² de
                       <=C M0+beta M0 log(e1/e0).        (16)

The log scale cost is real even for a constant original row. In
dimension one take mu=delta_0 and k constant. After w=e zeta,
B_e(y)=B_1(y/e). Its representation is a positive mixture of
exp(u theta zeta-theta²zeta²/2), so B_1 is nonconstant and smooth.
Moreover |(log B_1)'|<=1. Thus

    e integral P_e |partial_y log B_e|²
       =c_sigma/e,
    c_sigma=integral rho_1(u)|(log B_1)'(u)|²du>0.         (17)

The coefficient Fisher integral diverges logarithmically at e=0.
This diagnostic concerns the newly manufactured segment coefficient;
it occurs even though the original row is constant. It does not
refute any local or nonlocal regularity theorem.

Equations (11) and (17) are compatible: a field g with finite original
energy has source-paid conditional variance at the vanishing scales;
the uncoloured segment coefficient is a different latent object.
A proof using local Aleksandrov coefficient entropy must preserve
that distinction.

## AFV6. Full kinetic Gaussian observations and the remaining interface

For SFM's full-phase increasing Gaussian covariance Sigma(h), (4)--(7)
have the same abstract form with e Delta replaced by H_h:D²,
the annular source differentiated in h, and normalization rate
beta/(sigma h). Positive annular variance is unchanged.

However, the proof of (9) no longer applies automatically: the
observation then blurs x at scale e^(1+sigma), while original E_g
only compares velocities at the SAME source x. The correct endpoint
in (10) is the variance on that joint observation. It must be paid
before (11) is claimed in spatial directions.

There are therefore two precise remaining obligations:

1. Connect the coloured projection posteriors and their paid
   auxiliary Fisher/annular production to the complete physical
   two-solution current, including the common coefficient score,
   actual live-field carré current and true time/birth/exit faces.

2. Pay the joint spatial observation variance on the same native
   law, or construct another regularization that supplies the
   kinetic positive matrix without inserting that unpaid variance.

The theorem proved in (11) is a new all-scale, original-source
coloured estimate. It neither identifies an uncoloured density nor
closes these physical/spatial obligations, and no target exponent
is asserted.
