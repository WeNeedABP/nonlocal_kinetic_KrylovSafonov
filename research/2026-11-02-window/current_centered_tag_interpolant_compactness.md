# Centered tagged affine interpolants are compact without an inverse-gap bound

Date: 2026-11-02. Author: /root/signed_current.
Status: exact posterior inequality and a compactness consequence in the
PPA/WCP observation scope; independent audit requested. The additional
posterior-mean mark is retained. No ordinary tagged endpoint trace or
source entropy closure is asserted.

## CTI1. The posterior and its pressure measure

At one positive physical observation and one inverse-chart point, let
nu be the joint conditional law of (V,T), where |T|<=L. Put

 c=E_nu V,  s2=Var_nu V,  a=E_nu T,
 sigma=rho s2/D,
 dlambda=(rho/(2D))(v-v')^2 dnu(v,T)dnu(v',T').       (CTI1)

Thus lambda(total)=sigma. In PPA's chart, 0<=sigma<=1. The argument
below is pointwise and needs only finite second velocity moments.
The two copies carry the SAME joint posterior; T need not be a
function of velocity or independent of it.

For W=v-v' different from zero define

 s_T=(T-T')/W,
 I_T(v,v',T,T';c)=T+(c-v)s_T
                =[T(v'-c)-T'(v-c)]/(v'-v).         (CTI2)

This is the affine interpolant of the two tag values evaluated at
the POSTERIOR VELOCITY MEAN c. Its value on W=0 is irrelevant to the
positive-observation pressure measure.

## CTI2. A uniform square bound, with no inverse speed moment

The elementary numerator estimate gives

 |I_T|^2 W^2 <=L^2 (|v-c|+|v'-c|)^2.

Since E(|V-c|+|V'-c|)^2<=4s2, integration proves

              integral |I_T|^2 dlambda <=2 L^2 sigma. (CTI3)

For every measurable pair set A, Cauchy--Schwarz therefore gives

 integral_A |I_T| dlambda
       <=sqrt(2) L sqrt(sigma lambda(A)).           (CTI4)

These estimates remain true for signed bounded tags. In particular
they do not require T to be Lipschitz in V. The uncentered secant
s_T need not be integrable. Centering at c is essential: an arbitrary
fixed center can introduce an unpaid inverse velocity gap.

The signed integral has a still simpler exact value:

                  integral I_T dlambda=sigma a.     (CTI5)

For verification, the numerator after multiplying CTI2 by W^2 and
integrating the two copies is 2 s2 E T. This is also the covariance
identity I_T(0)+c integral s_T dlambda=sigma a when its two separate
terms are finite. CTI5 itself is always finite by CTI3, even if one
does not separate those terms.

After integrating over a compact chart K, CTI4 yields

 integral_(K x A_y) |I_T| dlambda
   <=sqrt(2) L [integral_K sigma]^(1/2)
                         [lambda(K x A_y)]^(1/2).   (CTI6)

Consequently vanishing PRESSURE mass of a set is enough to remove its
centered tagged interpolation contribution. No unweighted crossing
count or negative crossing-speed moment is used.

## CTI3. The posterior mean can be retained as an extra mark

For the actual physical-observation sequence in PPA, retain the
posterior mean c_e=u_e as an additional coordinate of the pair measure:

 dLambda_e(y,v,v',T,T',c)
             =dlambda_e(y,v,v',T,T') delta_(u_e(y))(dc). (CTI7)

This additional mark is not declared equal to the ordinary graph
value u(z(y)). In particular ordinary L2 convergence of u_e in time
and mass does not silently imply convergence under pressure.

The mean mark is tight under PPA's existing velocity-moment payment.
Indeed, with independent posterior copies,

 E[(V-V')^2(V^2+V'^2)]
   =2 E[(V-c)^2 V^2]+2s2 E[V^2]
   >=2s2 c^2.

Hence

 sigma c^2 <=integral (v^2+v'^2) dlambda.            (CTI8)

The right side is paid by PWM in the actual H6 scope of PPA. The tags
are bounded. Thus on each retained compact common chart, a subsequence
of Lambda_e has a weak limit Lambda. Its base marginal is sigma(y)dy.
Its projection forgetting c agrees with the corresponding actual
tagged WCP crossing-pressure limit, because bounded history tags are
continuous at meetings and WCP's low-speed argument retains them.
For the count martingales of MDF, this continuity is explicit.

For arbitrary bounded history tags, the last identification requires
the same no-tag-jump-at-meeting premise as HLS; it is not asserted for
an unrelated pathological time-indexed label.

The mean mark c may retain a nontrivial conditional distribution. It
is a limit of the stated observations, not a new actual path velocity.

## CTI4. No diagonal concentration remains in the centered interpolant

WCP's Gaussian tube argument and its subquadratic low-speed estimate
give, locally in the retained chart,

 lim_(delta down 0) limsup_e
          lambda_e({|v-v'|<delta})=0.               (CTI9)

The chart restriction is harmless: its positive mass is bounded by the
unrestricted two-copy Gaussian tube on a common buffered time interval.
The WCP statement applies before any tag or c mark is attached.

CTI6 now removes the same diagonal neighborhood for I_T with an error
tending to zero. Large mark tails are removed using CTI6 and tightness
of Lambda_e. Away from the diagonal on compact mark sets, CTI2 is a
continuous function of (v,v',T,T',c). Weak convergence then identifies
the full signed interpolation limit:

 I_T(c_e) Lambda_e  -> I_T(c) Lambda,
 and
 sigma_e a_e dy    -> [integral I_T(c) dLambda_y]dy. (CTI10)

For complete measure-theoretic precision, the pointwise square bound
passes by truncation/lower semicontinuity to

 integral |I_T(c)|^2 dLambda_y <=2L^2 sigma(y)       (CTI11)

for almost every chart point. CTI10 is weak convergence against compact
continuous base tests; it does not assert convergence in total variation.

This is a new compactness statement for the CENTERED affine tag
interpolant. It does not establish compactness of s_T, of the tagged
rank current, or of the uncentered interpolant I_T(0). Those are the
quantities for which TSL used an inverse crossing-speed estimate.

## CTI5. The exact remaining regular-pressure tag defect

On PPA's regular chart part J>0, the actual pair projection has one
velocity endpoint equal to the ordinary value u=u(z(y)). WCP gives no
diagonal pair mass. Write T_* for the tag of that endpoint. Pointwise
on this limiting pair law,

          T_*=I_T(u)=I_T(c)+(u-c)s_T.               (CTI12)

Both terms on the right, taken in this COMBINED form, are integrable:
T_* is bounded and I_T(c) is square integrable by CTI11. Thus their
difference defines an integrable center-shift term even though s_T
alone need not be integrable. No zero-times-infinite convention is
being imposed at W=0, which has zero pair mass.

Let a_0(y)=E[T|ordinary time--mass base z(y)], and let

 b(y)=integral I_T(c) dLambda_y
     =weak limit of sigma_e a_e.

Then the desired ordinary tagged anchor has the exact defect formula

 integral T_* dLambda_y -sigma a_0
       = [b-sigma a_0]+integral (u-c)s_T dLambda_y.  (CTI13)

Both displayed debts are finite locally. Neither is zero by the
arguments above. The first is the pressure/ordinary posterior-mean
commutator; the second retains the possible limiting observation mean
c and both crossing tags. Their cancellation would suffice, but has
not been established for the actual count labels.

In particular replacing b by sigma a_0 would already assume part of
the missing trace. Replacing c by u would assume another part. PPA's
velocity endpoint anchor and MDF's positive likelihood family do not
make either replacement by themselves. TTC's averaged-tag pressure
countertest is a separate identity and is not contradicted by CTI13.

## Sources and next action

- PPA: `rank_pressure_pair_anchor.md`, its exact posterior pressure
  measure and common-chart coverage.
- WCP: `rank_universal_weighted_crossing_pressure.md`,
  `5bcb52cbbf46275b1e57798ebeffcb5b6f1038ca`.
- HLS and MDF: actual bounded count/history tags, with their true
  mark-independent source dynamics and no tag jumps at meetings.
- TSL and TTC: the separate uncentered inverse-gap and averaged-tag
  defects; this note does not remove them.

The next concrete question is whether the actual count-only Doob
martingale structure in MDF controls the TWO terms in CTI13 together.
Any such estimate must keep the observation mean as an explicit mark
until its pressure convergence has actually been proved.
