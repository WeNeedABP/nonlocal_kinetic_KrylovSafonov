# Large copy amplitude transfers the broad-source current through the full copy interval

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete auxiliary candidate; independent audit requested.

This retains the EXACT reflected kinetic copy and genuine signed currents
of CST/EWR. It integrates the source-age error through arbitrarily small
copy horizons, instead of estimating only above a prescribed copy floor.
With a fixed broad source and fixed positive source age, taking the copy
amplitude large pays the integrated reaction. The lower-copy face still
requires the original spatial-label risk, which is stated explicitly.
No FCW/MC-chart identification or favorable absolute sign is inferred.

## ACT1. Exact parameters and original-law scope

Use all the original conservative, pure-jump, immutable-label, genuine
bounded centered source and signed-cutoff conventions of CST,
`alternative_centered_source_age_spatial_current_transfer.md`, blob
`884c5052649665bcac71244547ff76267aeabbb1`.
For definiteness the source is an even probability Gamma supported in
|w|<=B, with fixed intensity nu>0 and b2=int |w|^2 Gamma(dw).
The seed is nu exp(-t/eta); eta>0 is the physical source age.
Bounded initial velocity is retained for CST's genuine flux realization.

The independent REFLECTED kinetic copy has amplitude A>0 and horizon
tau>0. Its spatial marginal has Fourier transform

    exp[-c_(d,sigma) A tau^(1+sigma)|xi|^sigma/(1+sigma)],

so its spatial width is ell_tau=C_sigma A^(1/sigma)
tau^(1+1/sigma). A is the multiplicative Levy intensity, not its
sigma-th root. The physical law, source law, and source rate are NOT
changed when A changes.

Keep the physical interval [0,T], the upper copy horizon H>0, the lower
copy horizon tau0 in (0,H), and weight w=exp[-a(t+tau)], a>0. Let W_w
and W_(eta,w) be the original and unnormalized source-age signed
spatial information currents from CST, including actual copy velocity.
Every output cutoff is removed at fixed finite eta,A,tau0 first.

## ACT2. Integrate the minimum with the trivial probability bound

Write

    D_(eta,A)(tau)=sup_(0<=t<=T) sum_i
               ||n_(eta,t)^i*kappa_tau/nu-mu_t^i*kappa_tau||_1.

CST7--9 and the fact that both normalized populations are probabilities
give, uniformly at every physical time,

 D_(eta,A)(tau)
 <=min(2,C[b2 eta^2 A^(-2/sigma)tau^(-2-2/sigma)
                 +eta^(1+sigma)A^(-1)tau^(-1-sigma)]).       (ACT1)

For m>1 and c>=0, splitting at tau=(c/2)^(1/m) gives

    int_0^infinity min(2,c tau^(-m))dtau=C_m c^(1/m).

Also min(2,u+v)<=min(2,u)+min(2,v) for u,v>=0. Therefore

 int_0^H D_(eta,A)(tau)dtau
   <=C A^(-1/(1+sigma))
        [b2^(sigma/(2(1+sigma)))eta^(sigma/(1+sigma))+eta]
   =C eta R_(eta,A),                                        (ACT2)

where

 R_(eta,A)=A^(-1/(1+sigma))
             [1+(b2^(sigma/2)/eta)^(1/(1+sigma))].           (ACT3)

The bound is independent of tau0 and remains valid if H is replaced by
infinity. Its constants retain the original row bound and fixed
dimension/order/source moments. No density of the actual phase law,
law comparison under changed histories, or fine-copy expansion was used.

Since |d_eta|/nu<=D and R_eta<=2D in CST's exact notation, the TOTAL
reaction contribution of CST15, divided by nu, is bounded by

    (1/eta)int_[0,T]x[tau0,H] w
                          [|d_eta|/nu+R_eta]
                 <=C T R_(eta,A).                         (ACT4)

In particular this reaction is small when A is large with eta,B FIXED.
Alternatively B^sigma/eta->0 removes its ballistic factor, but shrinking
the physical source is not necessary for the large-A conclusion.

## ACT3. Three faces are paid directly; the fourth uses the original risk

The initial physical face is identically zero because the seed makes
the two initial populations equal. By ACT2, the terminal physical face,
divided by nu, is at most C eta R_(eta,A). The upper copy face is at
most T times

 U_(eta,A,H)=min(2,C[b2 eta^2 A^(-2/sigma)H^(-2-2/sigma)
                    +eta^(1+sigma)A^(-1)H^(-1-sigma)]).     (ACT5)

This tends to zero as A->infinity at fixed eta,H. It is the actual
upper-copy face, not a face silently removed by a limit convention.

For the lower-copy face define the ORIGINAL time-integrated copied
binary risk

    Rcal_A(tau0)=int_0^T E[(I-b(t,X_t+G_tau0^x))^2]dt,

where b is the original observed posterior and G is the same reflected
copy. Let W_eta(t)=T_eta(t)/nu. Martingale isometry for the actual
constant-rate source count gives EXACTLY

    E W_eta(t)=1,
    E W_eta(t)^2=1+(1-exp(-2t/eta))/(2nu eta)
                         <=K_eta^2:=1+1/(2nu eta).          (ACT6)

This computation does not require independence of the count and the
physical state. The actual normalized age Bayes risk at time t is at
most the error of the original posterior b:

    R_age(t,tau0)<=E[W_eta(t)(I-b)^2]
                              <=K_eta sqrt(R_original(t,tau0)).

Both color masses agree exactly. Information equals pi_1 minus risk,
so |d_eta|/nu<=R_age+R_original. Cauchy--Schwarz in time gives the
complete lower-copy face bound

    int_0^T e^(-at)|d_eta(t,tau0)|/nu dt
       <=Rcal_A(tau0)+K_eta sqrt(T Rcal_A(tau0)).            (ACT7)

Only the ORIGINAL copied risk is needed here. No asymmetric posterior
refit has been discarded: that square occurs in the reaction and was
already paid by ACT4.

Combining all FOUR faces and the reaction in CST15 proves

 |W_(eta,w)/nu-W_w|
   <=C(T+eta)R_(eta,A)+T U_(eta,A,H)
        +Rcal_A(tau0)+K_eta sqrt(T Rcal_A(tau0)).            (ACT8)

Exponential face factors, all at most one, have only been enlarged
in this displayed upper bound. The exact signs remain those of CST15.

## ACT4. Two rigorous ways to pay the lower-copy face

First, suppose an actual conservative law has exact spatial segregation:

    I=chi(t,X_t) for dt dP-almost every (t,omega),

with a jointly Borel chi. Then Rcal_A(tau0)->0 at each fixed finite A.
One proof approximates the bounded Borel classifier in L2 of the finite
measure dt Law(X_t) by continuous compactly supported functions. Adding
the independent copy tends to the identity in probability, and those
continuous approximants have a uniform spatial modulus on their compact
support. Boundedness pays the tails. This argument needs no spatial
density or Lebesgue differentiation assumption for the original law.

The same conclusion holds for the normalized age population, either
by ACT6--7 or directly since it is a finite positive weighting of the
same actual paths. Consequently at fixed eta,nu,B,T,H,

    lim_(A->infinity) limsup_(tau0->0)
                       |W_(eta,w)/nu-W_w|=0.                (ACT9)

The currents in ACT9 are their genuine signed-cutoff limits. Their
difference has the stated limit; no separate absolute-integrability
claim for an unsigned current density is needed.

Second, in an original sharp family one need not assert exact spatial
segregation of each approximating profile. It is enough to have the
actual original-risk statement

    for each fixed A, lim_(tau0->0) limsup_(alpha->0)
                                      Rcal_(A,alpha)(tau0)=0. (ACT10)

PST's original same-time classifier provides precisely this iterated
fine-copy statement in its stated sharp-family scope. Its logarithmic
scale is shifted by the fixed factor A^(1/sigma); taking tau0->0
AFTER fixing A retains the conclusion. ACT6--8 then give

    lim_(A->infinity) limsup_(tau0->0) limsup_(alpha->0)
                 |W_(eta,w,alpha)/nu-W_(w,alpha)|=0         (ACT11)

for every fixed positive eta and fixed broad source. The source-age
parameter does not have to lie below a power of tau0 in this order.
All fixed-profile output cutoff passages still precede these limits.

The statement ACT10 is an explicit input when this note is applied to
a family other than PST's original sharp family. Small terminal error
alone, without that original spatial classifier conclusion, does not
pay the lower-copy face.

## ACT5. Remaining mathematical gate

This removes the earlier fixed-copy-floor restriction from an OWN
linear-age to original-P signed information-current comparison, using
the exact EWR copy. It does not identify that own linear-age current
with FCW's first-event-selected short GSL slab current, its MC chart,
or its intrinsic original-U work. Those populations, clocks, coordinate
gauges and source boundaries are different.

Nor does ACT9 or ACT11 give either current a favorable upper sign.
Large copy amplitude can itself carry a nonzero information drop across
the copy interval. A small source-age DIFFERENCE does not pay that
common drop. The next possible use is an exact identification or signed
bound for the same linear-age current, retaining its broad birth source,
all source/death faces and the original profile; no such identification
is asserted here.

Sources checked:

- CST, blob `884c5052649665bcac71244547ff76267aeabbb1`, complete
  comparison, exact reflected copy, LVM realization and four-face ledger.
- PST, `../2026-11-02-evening/copy_original_profile_spatial_trace_poisson.md`,
  `3bbea01809952f61915f6758eaa86d7ff5164f93`, for the separately stated
  original sharp-family risk input, not a source-age POST trace claim.
- FCW, `pairing_full_tail_original_profile_chart_work.md`,
  `4056a32baa45ec70136b587e86261f649df4bb17`; its complete current
  scope was reread to preserve the difference described in ACT5.
