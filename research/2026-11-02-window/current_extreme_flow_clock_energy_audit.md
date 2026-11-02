# Extreme-flow identification of an intrinsic absolutely continuous clock

Date: 2026-11-02. Author and independent auditor: /root/signed_current.
Status: the clock/Palm/energy step below is proved under the displayed
dominated-subflow uniqueness hypothesis. It does not assume a Borel-right
process or use Revuz uniqueness. The separate existence of an extreme
whole-graph feedback flow is being checked in the root/rank selection
notes. No signed inverse-gap current estimate is claimed here.

## ECE1. The exact uniqueness hypothesis needed

Let P be one actual cadlag kinetic martingale law on a finite horizon
[0,T], with a deterministic Borel state generator L_t and marginal
probabilities mu_t. The martingale problem is relative to the FULL
actual past, including the actual source marks. Independent auxiliary
randomness may be added to that past. Put m(dt,dz)=dt mu_t(dz).

Assume the following dominated homogeneous uniqueness property:

 (U) If D_t is a signed forward-equation solution with zero initial
     data and |D_t|<=C mu_t, for one finite C, then D_t=0.

It is enough to have this property in the integrability class supplied
by the actual moment bounds. If the joint state/control occupation
with Dirac feedback is an extreme point of the GLOBAL convex class of
controlled forward flows with the prescribed initial law, (U) follows:
mu+epsilon D and mu-epsilon D, with the SAME Dirac feedback, are two
nonnegative admissible forward flows for sufficiently small epsilon.
Their average is mu. Test 1 shows that they still have mass one.

An extraneous saturated moment budget cannot simply be imposed on that
convex class: it might exclude one perturbation. Uniform moment bounds
which follow from the generator and the fixed initial law cause no
such issue. This is one condition to check in the selection argument.

## ECE2. Random stopping sources and conditional future laws

Here is a direct check of the implication needed from (U). Let tau be
a bounded stopping time in the independently enlarged filtration and
H a bounded F_tau-measurable variable with

                    E[H | tau,Z_tau]=0.

Define D_t=E[H 1_(tau<=t) delta_(Z_t)]. Optional stopping, applied
first to core tests with all integrals localized, gives

 partial_t D=L_t^*D+beta_H,
 beta_H(dt,dz)=E[H delta_(tau,Z_tau)(dt,dz)]=0.       (ECE1)

The common deterministic state row is essential: it permits the
weighted future generator to be written as L_t^*D. Since
|D_t|<=||H||infinity mu_t, (U) implies D=0. Hence for every deterministic
q and bounded phase test f,

 E[H 1_(tau<=q) f(Z_q)]=0.                         (ECE2)

Taking H=1_E-E[1_E|tau,Z_tau], E in F_tau, proves conditional
independence of each future one-time phase observation from F_tau,
given the born state (tau,Z_tau). The same assertion at deterministic
times, followed by induction on absolute rational observation times,
proves it for finite future cylinders. Split according to the rational
interval containing tau when necessary. Cadlag paths and the inclusion
of Z_tau then give the entire FUTURE PHASE SEGMENT by a monotone class
argument. Equivalently, one may prove uniqueness of born-path measures
by the same deterministic-time induction after source cancellation.

This conclusion is made for each actual randomized stopping rule.
It does not construct one right-process transition family at every
phase state. For two different stopping rules, mix them using an
independent coin revealed initially. Conditional independence from
the resulting F_tau includes independence from this selection coin.
Consequently their conditional future phase kernels agree wherever
their born-state measures overlap. This overlap assertion, rather
than a global strong Markov family, is all that ECE4 needs.

## ECE3. Intrinsic continuous clock and state localization

Let A be an adapted nonnegative continuous additive clock, A_0=0,
whose increment on (s,t] is a Borel function of the first phase path
segment there and physical times. Assume

                    E A_T^2<infinity,
       E integral f(t,Z_t)dA_t=integral f a dm,     (ECE3)

for every nonnegative Borel f, where a is a nonnegative Borel density.
In particular the expected clock measure is absolutely continuous
with respect to m. Define

 A^n_t=integral_0^t 1_(a(s,Z_s)<=n)dA_s,
 B^n_t=integral_0^t a(s,Z_s)1_(a(s,Z_s)<=n)ds,
 C^n=A^n-B^n.                                     (ECE4)

Changing a on an m-null set changes neither expected clock measure nor
the pathwise clocks outside one P-null set. A^n remains continuous,
intrinsic and adapted. B^n_T<=nT and A^n_T<=A_T. Both signs of C^n
therefore have integrable square and integrable total variation.

## ECE4. Compare inverse-clock and ordinary-time sampling

Fix a deterministic terminal time r<=T and a finite level L. Reveal
an independent uniform U in (0,L) at time zero and use the inverse
level stopping time

        tau_A=inf{t<=r:A^n_t>=U},

with a cemetery outcome when the level is not reached. The hit event
is known at the stopping time. Continuity of A^n gives its hit-state
measure

 (1/L)nu_(n,L),
 nu_(n,L)(f)=E integral_0^r
            1_(A^n_t<L)f(t,Z_t)dA^n_t.           (ECE5)

Endpoint level conventions have zero Lebesgue level measure. In
particular nu_(n,L)<=a1_(a<=n)m<=n m. Mix this rule with an independent
uniform ordinary time on (0,r), again revealing the selection coin
and auxiliary levels initially. The cemetery outcome can be assigned
a separate terminal state; its future tail is zero and is immaterial.

For the intrinsic FUTURE functional

                  C^n_r-C^n_t,

ECE2 shows that the two sampling rules have the same conditional
expectation U_(n,r)(t,z) on their state overlap. This functional uses
the UNTRUNCATED A^n future increment. One must not replace it by a
clock stopped at accumulated level L, whose future would also depend
on a past level.

The uniform-time rule supplies a Borel version U_(n,r) m-almost
everywhere. Thus

 E integral_0^r 1_(A^n_t<L)(C^n_r-C^n_t)dA^n_t
                         =integral U_(n,r)dnu_(n,L). (ECE6)

Both sides have legitimate L-to-infinity limits. On paths the absolute
integral is at most (A_T+nT)A_T, which is integrable. On states,
nu_(n,L) increases to a1_(a<=n)m on [0,r], and

 integral |U_(n,r)| a1_(a<=n)dm
   <=n integral_0^r E|C^n_r-C^n_t|dt<infinity.

The corresponding ordinary-time identity immediately gives

 E integral_0^r (C^n_r-C^n_t)dA^n_t
  =integral U_(n,r) a1_(a<=n)dm
  =E integral_0^r (C^n_r-C^n_t)dB^n_t.             (ECE7)

No unbounded uniform clock level or independent replacement of the
actual clock has been used.

## ECE5. The continuous finite-variation energy identity

For every continuous finite-variation C with C_0=0,

           C_r^2=2 integral_0^r (C_r-C_t)dC_t.      (ECE8)

Indeed integral C_t dC_t=C_r^2/2 and integral C_r dC_t=C_r^2.
There is no jump-square correction because C is continuous. Combining
ECE7 with ECE8 gives E[(C^n_r)^2]=0. Repeat for rational r, use continuity,
and then let n increase. Since E integral 1_(a=infinity)dA=0, the
localizations exhaust A. Therefore

                   dA_t=a(t,Z_t)dt               (ECE9)

as pathwise measures on all actual entrance paths, outside one null set.

This argument identifies the clock on the original actual law. It
does not pass through an excessive measure, invoke quasi-everywhere
versions, or require a perfection theorem for an additive functional.

## ECE6. Application scope for the current investigation

The averaged independent-partner meeting clock is an intrinsic clock
of the first phase segment. AES/WCP supply its continuity and L2 bound
under the stated moment scope. Restrict it by the deterministic Borel
regular-pressure carrier and the anchored-first velocity indicator.
PPA gives its expected phase measure a m, with the same factor-one
normalization checked in MAC. ECE9 would therefore give precisely the
anchored-clock equality used in MAC, on any selected extreme feedback
law satisfying (U).

For a bounded nonnegative whole-PARTNER-path mark Phi, first average
Phi against that one deterministic partner path law. The resulting
first-segment clock remains intrinsic, with
0<=A_(Phi,*)<=||Phi|| A_*. Its expected state measure is dominated by
||Phi|| a m and it has an L2 bound. Apply ECE again, then multiply the
pathwise equality by arbitrary first full-path marks. This reproduces
MAF's regular conditional product without assuming that either the
marked partner law or a count-tilted first law is Markov.

The unanchored endpoint still has a phase measure singular with
respect to ordinary occupation. The singular-pressure component has
no supplied density a m. ECE does not apply to either of those unpaid
components. Nor does it bound the signed small-gap quotient or permit
rough velocity coefficients to be differentiated in a normal current.

## Independent-audit conclusion

NO_GAP_FOUND in the randomized-clock energy implication (U)+(ECE3)
=>ECE9, with the source cancellation, finite-level sampling,
untruncated future tail, L2 domination and all rational terminal times
made explicit above. The actual extreme-flow construction and its
preservation of the exact whole graph, deterministic feedback and
moment hypotheses remain separate load-bearing checks.

## Frozen root theorem checked

After completing the independent reconstruction above, I read the full
`root_extremal_flow_clock_identification.md`, frozen
`bc7829c9deadb76485462f9df39aed3e180bc43a`.
Verdict: NO_GAP_FOUND in ECI1--5 under its explicit DU and clock
hypotheses. The homogeneous difference has zero initial data even
when the stopping source has an atom at zero; the source cancellation
is conditional at the born phase. Its weak continuity follows from
the homogeneous core-test equation and the stated moment tightness.
The full-future induction, mixed-rule overlap, state rather than level
localization, integrability of both energy terms, and all-time passage
agree with the reconstruction here. ECI5 uses the factor-one anchored
clock and keeps the original partner-path marking convention.

The root theorem does not claim that feedback alone proves DU, that
every original adapted law has this property, or that the unanchored
and singular-pressure clocks have absolutely continuous phase means.
Those exclusions are necessary and are explicitly preserved.
