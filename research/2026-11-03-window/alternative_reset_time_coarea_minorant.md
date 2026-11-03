# An actual next-reset minorant after erasing its time

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete auxiliary candidate; independent audit requested.
The calculation uses a continuous reset time and pathwise coarea. It
never differentiates an original trajectory with respect to a reset
mark, initial velocity, or reset time. The original time-position
overlap obligation remains explicit.

## RTC1. Original law, completed source, and exact conclusion

Work with one position and one velocity. Let an existing actual kinetic
law have X'=V, cadlag pure-jump V, no continuous velocity martingale,
zero symmetric-truncation drift, and the full increment-even stable
bounds of order 0<sigma<2. Arbitrary dependence on actual past history
is allowed. Assume its genuine source is the completed constant-rate
reset channel of RSC: its rate is lambda0>0 everywhere, and whenever
|V_pre|<=R its TRUE postsource velocity has one fixed probability
density g0(z), independent of the incoming velocity. The density g0
has fixed compact support. Outside that region the constant-rate
filler source retains a valid bounded-increment marking.

Fix 0<a<=b and R>2b. At a known actual history s suppose

    X_s=x,       V_s in [a,b].

Let E be the elapsed time of the next selected source. Retain it only
if E<=h and the PREsource path stays in (a/2,2b) up to E. The source
jump itself is allowed to leave this cone. There is a structural h0>0
such that, for every 0<h<=h0, the actual next-source endpoint measure,
after erasing E, satisfies

 P(X_(s+E) in dy,V_(s+E) in dz,
       E<=h, V_(s+u) in (a/2,2b) for every u<E | F_s)

    >= [lambda0 e^(-lambda0 h)/(4b)]
          1_[x+ah/4,x+ah/2](y)dy g0(z)dz.          (RTC1)

It also has an upper density bound

    <=(2lambda0/a)dy g0(z)dz.                     (RTC2)

Constants depend on the displayed source/cone and row parameters,
not on the realized history or coefficient regularity. In particular,
the receiving position has a real Lebesgue minorant in this TIME-
ERASED experiment. No joint density in (E,X_(s+E)) is asserted.

## RTC2. Exact no-source disintegration

Suppress s in notation and condition on its actual known history.
Write N_u for the selected source count after s. Its constant
predictable intensity implies

    P(N_h-N_u=0 | F_(s+u))=e^(-lambda0(h-u)).

This follows directly by applying the counting-process jump formula
to its exponential generating function; the resulting conditional
scalar integral equation has deterministic rate lambda0. It does not
require independence of physical velocity noise from source marks.

Define a no-source law on the entire path through h by

    dQ_h=e^(lambda0 h)1_(N_h=0)dP.                  (RTC3)

This is a probability law. Its restriction through any u<=h has
density e^(lambda0 u)1_(N_u=0), so its prefixes are consistent. For
every bounded predictable functional F_u of the PREhistory,
first-source compensation gives

 E_P[F_E 1_(E<=h)]
    =lambda0 integral_0^h e^(-lambda0 u)E_(Q_h)[F_u]du. (RTC4)

Thus an independent exponential clock sampled on a Q_h path reproduces
the original first-source PREFIX law exactly. No Markov uniqueness or
common strong solution as initial data vary is needed for this identity.

Let tau_C be the Q_h path's first velocity exit from (a/2,2b). Source
compensation with its actual posttarget then gives, for every bounded
nonnegative test F(u,y,z),

 E_P[F(E,X_(s+E),V_(s+E))
          1_(E<=h, cone alive STRICTLY BEFORE E)]

 =lambda0 integral_0^h e^(-lambda0 u)
      E_(Q_h)[1_(u<tau_C) integral g0(z)F(u,X_(s+u),z)dz]du.
                                                        (RTC5)

Endpoints at a deterministic time have zero source probability, so
the harmless strict/equality convention at h is immaterial. The
PREcone convention is essential: a reset to near zero typically
exits the cone at its own jump, and that reset is INCLUDED in RTC5.

## RTC3. Conditional cone persistence is paid on the original row

The true conditional stable maximal estimate after the known history
gives

    P(tau_C^original<=h | F_s)<=C Lambda h a^(-sigma),

where cone exit is tested on the unrestricted original path. Indeed
the initial velocity lies at least a/2 from the lower cone boundary
and at least b from the upper one. The no-source likelihood (RTC3)
therefore implies

    Q_h(tau_C<=h)<=e^(lambda0 h)C Lambda h a^(-sigma).

Choose h0 so this is at most one half. Consequently

    Q_h(tau_C>h)>=1/2.                              (RTC6)

This is a genuine conditional POSThistory increment estimate. The
rational routing calibrations TFC/MRT do not supply this full-row
input. No conditional velocity concentration is inferred merely from
an unconditional Frostman estimate.

## RTC4. Pathwise monotone coarea

Before tau_C the Q_h position is absolutely continuous and strictly
increasing, with derivative between a/2 and 2b almost everywhere.
For each such path the image of

    lambda0 e^(-lambda0 u)1_(0<u<h wedge tau_C)du

under u->X_(s+u) has a Lebesgue density bounded above by 2lambda0/a.
This proves (RTC2) after expectation in (RTC5).

On the event tau_C>h, that path covers every point of
[x+ah/4,x+ah/2] before h. The same change of variables gives density
at least lambda0 e^(-lambda0 h)/(2b) there. Average this lower bound
over (RTC6) and keep the actual independent posttarget g0. This proves
(RTC1).

The event {tau_C>h} is imposed on the auxiliary NO-SOURCE path only
as a lower-submeasure device inside the integral in (RTC5). It is
not claimed to be an original postreset survival event. In the
original experiment the source at E resets velocity, and its actual
future after E remains unchanged. This distinction prevents a
counterfactual cone continuation from entering the conclusion.

If the initial positions range over [x_min,x_max] with diameter at
most ah/8, the same proof gives a common interval

    [x_max+ah/4, x_min+ah/2]

of length at least ah/8. The initial velocities can have any law in
[a,b], and their actual histories can be arbitrary. Mixing the
conditional result therefore preserves one common minorant.

## RTC5. Exact renewal operator and the residual drift convention

For a time-inhomogeneous Markov realization, let P_(s,t) be the
original transition family and H_(s,t) the no-source family from
(RTC3). For example the original finite-interlacing realizations have
this property. With J_s the genuine postsource averaging operator,
the exact first-source formula is

 P_(s,t)f=e^(-lambda0(t-s))H_(s,t)f
     +lambda0 integral_s^t e^(-lambda0(r-s))
                         H_(s,r)[J_r P_(r,t)f]dr.   (RTC7)

Killed versions retain their actual exit measures. In a general
history-dependent law, replace the last P by its TRUE conditional
postsource future on that history; RTC4--5 remain valid without a
state-only transition assertion.

The no-source generator is G-lambda0(J-Id). Removing this non-even
marked source does not leave an even residual row. With the canonical
small-mark truncation 1_(|w|<=1)w, its velocity part is

 integral [phi(v+w)-phi(v)-1_(|w|<=1)w phi'(v)]
                                [K(v,w)dw-lambda0 Gamma_v(dw)]
       -lambda0[ integral_(|w|<=1)w Gamma_v(dw)]phi'(v). (RTC8)

Thus the finite compensating drift in (RTC8) is retained. Whenever a
full first moment exists, removing a reset of mean -v contributes
total mean drift +lambda0 v inside the reset region. Formula (RTC8),
not an unqualified first-moment assertion, is the convention at low
stable order. RTC3's bounded-likelihood estimate already pays cone
persistence without needing to recast this residual as an even row.

## RTC6. What the minorant excludes, and what time erasure loses

There is an immediate static-label consequence. Suppose an immutable
initial label satisfies I=chi(X_t) for dt dP-almost every point in a
time interval. Since X is continuous and the source has constant
predictable rate, compensation transfers the SAME identity to its
actual source positions:

    E sum_source 1_(I!=chi(X_source))
          =lambda0 int P(I!=chi(X_t))dt=0.

If both labels have positive conditional starting mass in one of the
common phase boxes in RTC4, their retained next-source position laws
must be supported on the disjoint sets {chi=0} and {chi=1}. Yet both
contain the same positive Lebesgue interval component by (RTC1), a
contradiction. A fixed Galilean-frame label chi(X_t-ct) has the same
consequence by using a cone for V-c. This is an auxiliary static-label
exclusion, not a new unrestricted Holder theorem; related static and
one-active-coordinate subclasses were already established.

For the actual moving label chi(t,X_t), its source identity concerns
(s+E,X_(s+E)). Two disjoint time-position source measures can have
overlapping time-erased spatial marginals. In (RTC7) their future
operators are P_(s+E,t); a merely measurable time-dependent field does
not allow replacement of different E values by one common future.

The concrete remaining synchronization obligation is therefore a
positive common component BEFORE erasing E, or another exact
same-field construction that aligns those physical times at paid
cost. RTC1 alone does not supply it. Smooth dependence of X on a
reset mark or reset time is not among the premises and cannot be
inserted to fill that gap.

## Supporting sources

- RSC: `alternative_reset_source_spatial_current_cancellation.md`,
  `b3e36907824075263398e3104cde262d2a70e309`, for the genuine completed
  constant-rate reset marking and its actual-law scope.
- The conditional large-/small-jump maximal split is the same actual
  full-row estimate used in CST and PAP; it uses only evenness, the
  stable upper bound and the stated pure-jump drift convention.
- MFR: `communication_route_projection_frostman_and_floor_obstruction.md`,
  read in full to keep the conditional actual-row requirement distinct
  from its outside-scope martingale routing calibrations.

The exact target remains unresolved.
