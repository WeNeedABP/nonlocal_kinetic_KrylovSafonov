# PGS36 — Predictable good receivers and separated spatial source sublevels

21 November 2026. Author: `/root/height_particles`.
**Auxiliary same-law source and geometric theorem; audit requested.**
The exact target remains open. This note isolates a stronger geometric
use of GRC36 than a pair logarithmic energy: a predictable selection
retains the exact common receiving velocity density and gives a uniformly
bounded conditional receiving-height mean. The resulting opposite-color
spatial source supports have a fixed positive separation. The discarded
source mass and the remaining exceptional-time trace are explicit.

## 1. The actual joint receiving kernel

Use the actual HSP law on a fixed finite legal interval I=[s,t], with
length T, and an immutable color i. Fix the GRC base physical channel

    j(V_-)rho(u)du,       j(v)=c0<v>^(-d-sigma),

and a GRC sender derivative w(H_-). Let K be a spatial compact on which
the native comparison is legal for the fixed receiving support U of rho.
Include the predictable sender cutoff 1_(X in K). A global statement is
permitted only if the full native receiving geometry is supplied globally.
The true law, exits and receiving values remain those of HSP/GRC.

The finite-rate base channel has an actual joint compensator

    dt j(V_-)rho(u)du kappa_r(omega,u,dh),              (P1)

where h is the ACTUAL post-jump auxiliary height, and kappa is a
predictable probability kernel. This follows by disintegrating the
marked physical jump compensator after its finite base thinning.
The physical receiver is u, and its marginal is precisely rho.
The kernel need not be independent of u, the retained original history,
or any vertical relaxation reflected in the actual post-jump H.

Define the extended predictable conditional receiving mean

    M_r(omega)=integral rho(u) integral h
                                  kappa_r(omega,u,dh)du.       (P2)

It is not identified with an instantaneous generator height mark before
a singular relaxation. It is a conditional mean of the actual marked
receiver. No value of M is assumed at a compensator-null stopping time.

Write

    a_r=1_(X_r in K)j(V_(r-))w(H_(r-)),
    q=E integral_I a_r dr,
    Q=E sum_(all selected births in I) H_post
      =E integral_I a_r M_r dr.                      (P3)

GRC supplies Q<=E phi(H_s)+(A+c0 L_phi)T<infinity and q<=c0 T.
Since a_r is strictly positive on {X_r in K} while H,V are finite,
M is finite for dt dP-almost every such sender. This conclusion retains
the physical clock and does not assign a finite trace to M at every stop.

## 2. A previsible cutoff preserves rho and bounds every retained receipt

For L>0, select only candidate births with M_r<=L. This is a PREDICTABLE
sender selection. It changes no physical jump or future and does not
inspect the current receiving velocity or its height. Its compensator is

    dt a_r 1_(M_r<=L)rho(u)du kappa_r(omega,u,dh).      (P4)

Thus rho remains exactly unweighted. For every nonnegative predictable
pre-jump test B_r for which the displayed terms make sense,

    E sum_(good births) B_r H_post
       <=L E sum_(good births) B_r.                  (P5)

This is a precise Palm/compensator formulation of the uniform conditional
receiving mean. It is NOT a bound after conditioning on the new receiver
u, which may remain correlated with height.

Let q_L be the total expected good count. Its exact loss and tail identity
are

    q-q_L=E integral_I a_r 1_(M_r>L)dr<=Q/L,
    integral_0^infinity (q-q_L)dL=Q.                 (P6)

For q>0, any L>=2Q/q retains q_L>=q/2 (with the evident harmless choice
of a positive L when Q=0). No numerical lower bound on q is inferred
without GRC's actual entrance/live-time lower bound.

Retain the FIRST good birth. Its no-earlier-good-birth indicator is a
predictable B_r, so P5 gives

    E[1_(first good birth) H_birth]
        <=L P(first good birth).                    (P7)

The bounded rate implies, exactly as in OFH/LFR/GRC,

    P(first good birth)>=q_L/(1+c0 T).               (P8)

The first receiver therefore has the same exact rho factor, positive
mass when q_L>0, and NORMALIZED actual first height moment at most L.
This uses the full-history predictable M cutoff. Filtering only an
already averaged M(t,x) would not automatically preserve P7 under
further history-dependent first-event selection.

More generally P5 survives any further predictable selection. For each
such birth, unchanged continuation and optional sampling at deterministic
age b give the source-weighted bound

    E sum B_birth H_(birth+b)
       <=(L+A b) E sum B_birth,                      (P9)

provided the true legal horizon/exit convention permits that continuation.
Here B_birth is a pre-jump test. A no-birth stopping time is extended by
the end of I before applying optional sampling and then restricted to
the actual birth event. A receiver-dependent B is not included in P9.

## 3. A deterministic averaged native spatial height

Assume now the two genuine native lower-trace heights satisfy, on the
declared common compact geometry, the same-time pair comparison and
actual receiving trace used in RLE36:

    H_i^native(r,x,u)<=C_* H_post

on the actual color-i receiving carrier, and, for equal velocities,

    log_+(r_*/|x-y|)
       <=C_K[1+H_0^native(r,x,u)+H_1^native(r,y,u)]   (P10)

whenever both heights are finite. At x=y the finite-domain exclusion
rules out simultaneous finiteness. All native versions, classical limit
order, and receiving legality are retained.

Define the deterministic extended spatial fields

    F_i(r,x)=integral rho(u)H_i^native(r,x,u)du.       (P11)

They are lower semicontinuous in their declared variables when the native
heights have the corresponding lower-semicontinuous trace: apply Fatou
to the nonnegative velocity integral. In particular their spatial
sublevel sets are closed in K at each physical time. The actual trace
and compensator imply

    F_i(r,X_r)<=C_* M_(i,r)                          (P12)

for dt dP-almost every legal color-i sender. This inference uses the
actual POST-JUMP trace and P1; it does not evaluate an optional receiver
field at an uncharged exceptional time.

If F_0(r,x),F_1(r,y) are both finite, then both native heights are finite
for rho-almost every COMMON u. Integrating P10 in that same u gives

    log_+(r_*/|x-y|)
       <=C_K[1+F_0(r,x)+F_1(r,y)].                   (P13)

The two finite F_i domains at a fixed x are disjoint. No independent
receiving-velocity coupling is substituted for the common-u argument.

## 4. Uniform separation of good actual spatial sources

Let xi_(i,L)(r,dx) be the expected spatial source measure from P4 for
color i. P12 gives, for almost every physical time r,

    supp xi_(i,L)(r,.)
        is contained in {x in K:F_i(r,x)<=C_* L}.    (P14)

The closed-sublevel property justifies passage from an almost-everywhere
carrier assertion to the support. P13 then yields

    dist(supp xi_(0,L)(r,.),supp xi_(1,L)(r,.))
       >=r_* exp[-C_K(1+2C_*L)] =:delta_L>0,         (P15)

whenever both supports are nonempty. This is separation at the SAME
physical time. It does not erase time or compare populations at unrelated
birth times. The first-birth source, or any other predictably further
selected source, has support contained in the same closed sets.

Combining P6--8 and P15 gives a concrete tradeoff: discard at most Q_i/L
of each actual all-mark source mass, retain positive exact-rho receiver
cohorts when L is sufficiently large, and obtain uniform spatial
separation delta_L between their source supports. The tradeoff is not
claimed favorable enough to force communication by itself.

## 5. A finite pathwise receiver-mean clock, without a maximal mean

On a compact interval, HSP supplies finite sup_I H almost surely and V
has a finite cadlag supremum. Since w is positive and decreasing, the
random number

    a_min=c0<sup_I |V|>^(-d-sigma) w(sup_I H)>0

is at most j(V_-)w(H_-) throughout I. P3 is a finite expected nonnegative
integral, hence its integrand has a finite pathwise total almost surely.
It follows that

    integral_I 1_(X_r in K) M_r dr<infinity a.s.,
    integral_I 1_(X_r in K) F_i(r,X_r)dr<infinity a.s. (P16)

No expectation of sup H or sup V is used. For a stopped legal strip,
apply the statement on the genuinely live portion with its real trace
and exit terms. A global exhaustion needs its supplied geometry and
actual-law domain, not fabricated uniform constants.

## 6. The precise exceptional-time gate remains

P16 permits an integrable logarithmic blowup at a spatial crossing time:
M_r can behave like log(1/|r-r0|) without violating any displayed clock.
P15 is an ordinary-time source statement. It does not force the actual
pair's stopping-time crossing to occur in the good-source support, nor
make a full receiving fiber finite at that stopping time.

Thus a new geometric argument may work with the separated closed good
source sets and the exact discarded source tail P6. To turn it into
color constancy along continuous positions it must prove an applicable
optional trace for F_i or M, or a crossing/current estimate that charges
that tail with its real scale factor. Replacing a singular crossing trace
by ordinary occupation, or dropping a 1/e coarea factor, remains invalid.

## Frozen inputs

- GRC36, `particle_general_bounded_reservoir_and_near_critical_rate.md`,
  `f71ee2b694cfcf54b79bd6b98f7f640161193829`; independent audit
  `../audits/root_audit_general_bounded_receiver_reservoir.md`,
  `58bf35664ff3fbafa6466bf18f329c6ac17cb26a`.
- RLE36 v2, `particle_common_receiver_logarithmic_spatial_energy.md`,
  `61ef82b11e87c9b4edefaf3b185854f631b77df5`; independent audit
  `../audits/direct_audit_common_receiver_logarithmic_energy.md`,
  `c5262da2407469b8378713c6e181796a6415fe36`.
- HSP35 v2 and its exact matching root audit are the frozen sources
  recorded in GRC36. The current note uses their actual all-time own
  trace and finite pathwise height supremum, not an arbitrary lsc field.

