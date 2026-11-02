# Extremal forward flows identify an intrinsic clock from its mean phase measure

Date: 2026-11-02. Author: /root.
Status: theorem under the explicit DU and intrinsic L2-clock premises.
The frozen proof bc7829c9deadb76485462f9df39aed3e180bc43a passed independent
written audits by all three workers. Their exact records and the
completed replacement-law assembly are listed in
root_extreme_replacement_assembly_audit.md.
This note isolates a direct sourced-flow and clock-energy argument.
It does NOT assume or construct a Borel-right phase-Markov family.
The separate Choquet construction of a suitable extreme whole-graph
flow is proved in rank_extreme_occupation_sourced_uniqueness.md and
independently reconstructed in the assembly audit.

## ECI1. Precisely the extremality property required

Work on a fixed finite horizon [0,T] in ABR's bounded-jump auxiliary
class. Let P be an actual cadlag phase martingale solution with Borel
feedback row k(t,z), deterministic marginals mu_t, and fixed initial
law mu_0. All auxiliary independent random variables introduced below
are revealed initially and are independent of the entire phase path;
they therefore preserve its martingale problem. Actual annular marking
can also be retained in the history filtration as in ABR5.

Assume the following dominated uniqueness property:

 (DU) If a signed weakly continuous curve Delta_t solves the
 homogeneous forward equation with row k, Delta_0=0, and
 |Delta_t|<=C mu_t for every t, then Delta_t=0 for every t.

The inequalities are inequalities of measures. The same conclusion
holds if the domination and equation are first known at almost every
time, by the weak continuity supplied by the homogeneous equation.

One sufficient source of DU is EXTREMALITY of the pair

 (mu, xi),   xi(dt,dz,da)=dt mu_t(dz) delta_(k(t,z))(da),

in the global compact convex controlled-forward-equation class with
initial law mu_0 and action set the compact even stable row set. Indeed,
mu^+_t=mu_t+epsilon Delta_t and mu^-_t=mu_t-epsilon Delta_t are positive
probability solutions for sufficiently small epsilon, and
xi^+/-=dt mu^+/-_t delta_k have the same forward equation and initial
law. Their midpoint is (mu,xi). Uniform moment restrictions used only
as consequences of the bounded-characteristic dynamics add no new
constraint to this perturbation. Extremality forces both to coincide.

The action occupation is a measure on the FULL row action space, not
only its barycenter. Changing k by a likelihood tilt does not give a
midpoint decomposition of xi=mu delta_k. No such inference is used.

## ECI2. A stopped sourced-flow lemma

Let tau be any bounded stopping time, possibly randomized by the
independent variables above; allow tau=infinity as a cemetery outcome.
Let 0<=H<=1 be measurable at tau. Put, for deterministic physical t,

 nu^H_t=E[H 1_(tau<=t) delta_(Z_t)],
 Hbar=E[H | tau,Z_tau],
 nuBar^H_t=E[Hbar 1_(tau<=t) delta_(Z_t)].           (ECI1)

Both positive curves are bounded above by mu_t. Optional stopping of
the actual martingale problem shows that each solves the feedback
forward equation with the SAME source measure

 beta_H(ds,dz)=E[H 1_(tau<=T)delta_(tau,Z_tau)(ds,dz)]. (ECI2)

For the second curve the equality of source measures follows by
conditioning H at (tau,Z_tau). No new future law has been substituted:
ECI1 uses the original path throughout. Its fixed Borel feedback row
is essential for closing the conditional first-moment equation.

Consequently Delta=nu^H-nuBar^H solves the homogeneous zero-initial
forward equation. Source atoms, including any initial source atom,
cancel exactly. It has |Delta_t|<=mu_t. DU gives

                 nu^H_t=nuBar^H_t, all t.          (ECI3)

Thus the conditional law of each future fixed-time state, given the
full history at tau, depends on that history only through (tau,Z_tau),
on the event tau<=t. This assertion is initially specific to this
stopping rule; a universal transition kernel is not assumed.

At deterministic times the same result gives the ordinary Markov
conditional identity. Induction on rational deterministic future
times, using that identity at each intermediate time, upgrades ECI3
to conditional independence of the ENTIRE future path segment and
the past at tau, given (tau,Z_tau). Killed-at-tau path segments are
encoded by their values at deterministic rational times together with
tau, so this also covers a Borel functional depending on tau itself.
This step does not identify kernels at arbitrary off-support states.

## ECI3. Sampling an intrinsic continuous clock

Let A be a nonnegative continuous adapted clock with A_0=0 and
E[A_T^2]<infinity. Its increments on (s,t] must be Borel functions of
the phase path restricted to [s,t] and the physical time endpoints.
Call this the intrinsic segment property. In particular A_T-A_t is
a Borel future-segment functional, although A_t may encode the past.
The unlabelled averaged partner clock of AES has this property.

Assume its expected phase measure is absolutely continuous:

 E integral_0^T f(t,Z_t)dA_t
       =integral_0^T integral f(t,z)a(t,z)mu_t(dz)dt, (ECI4)

for every nonnegative Borel f, with finite expected total mass.
Choose a nonnegative Borel density a finite almost everywhere for
m(dt,dz)=dt mu_t(dz). Define the STATE-restricted clocks

 A^n_t=integral_0^t 1_(a(s,Z_s)<=n)dA_s,
 B^n_t=integral_0^t a(s,Z_s)1_(a(s,Z_s)<=n)ds,
 C^n=A^n-B^n.                                    (ECI5)

The cumulative A^n is continuous, adapted, intrinsic and bounded by A;
B^n_T<=nT. The mean phase measure of A^n is a_n m, where a_n=a1_(a<=n).
Any m-null exceptional set where a is undefined has zero mean A mass
by ECI4 and hence zero A mass almost surely.

For L>0, choose an independent U uniform on [0,L] and let

 tau_A=inf{t:A^n_t>U},

with cemetery outcome if the level is not attained before T. Ordinary
inverse-clock change of variables gives its (subprobability) phase law

 beta_A^L(dt,dz)=(1/L)E[1_(A^n_t<L)delta_(t,Z_t)dA^n_t]
                         <=(1/L)a_n(t,z)m(dt,dz).   (ECI6)

Endpoint choices of strict or weak inequality are immaterial under
the uniform level and continuous clock. Independently choose S uniform
on [0,T], with phase law beta_0=m/T. Finally choose an independent fair
coin and use tau=tau_A on one outcome and tau=S on the other. Reveal
all auxiliary variables at time zero, so tau is a stopping time in the
independently enlarged filtration.

Apply ECI2's future-path independence to this MIXED stopping rule, with
the coin included in the history at tau. It shows that the conditional
future law given (tau,Z_tau) is the same on both coin outcomes wherever
the two phase laws overlap. Since beta_A^L<<beta_0, the future law under
clock sampling agrees beta_A^L-almost everywhere with the ordinary
uniform-time future law. This argument needs no transition kernel on
states outside the occupation support and no right-process perfection.

## ECI4. The energy identity proves pathwise clock equality

Fix a deterministic r<=T. Stop all clocks and samples at r. For the
INTRINSIC future functional

                  F_t=C^n_r-C^n_t, 0<=t<=r,

let U_C(t,z) be its conditional expectation given the ordinary uniform
time and phase state. First use bounded truncations of F_t. ECI3 gives

 E integral_0^r 1_(A^n_t<L) F_t dA^n_t
   =E integral_0^r 1_(A^n_t<L) U_C(t,Z_t)dA^n_t.    (ECI7)

Let L increase to infinity. The bound
|F_t|<=A_r+nT and E[A_r^2]<infinity pays the left side. For the right
side, the equality first for nonnegative truncated future tests gives
integrability of U_C under the limiting mean clock measure a_n m;
indeed the left absolute integral is bounded by E[(A_r+nT)A_r].
Then monotone convergence for its positive and negative parts applies.
Thus

 E integral_0^r F_t dA^n_t=integral U_C a_n dm.      (ECI8)

Ordinary-time conditioning also gives

 E integral_0^r F_t dB^n_t=integral U_C a_n dm.      (ECI9)

These are both finite. They have the same state conditional U_C because
F_t was kept as the UNTRUNCATED intrinsic future tail, not the future
of a past-level-truncated clock.

For a continuous finite-variation path C^n with C^n_0=0,

 (C^n_r)^2=2 integral_0^r (C^n_r-C^n_t)dC^n_t.      (ECI10)

Subtract ECI9 from ECI8 and take expectations in ECI10. The result is
E[(C^n_r)^2]=0. Repeat at all rational r and use continuity to obtain
A^n=B^n indistinguishably. Finally let n increase. ECI4 eliminates the
exceptional infinite-density state set, so monotone convergence yields

                   dA_t=a(t,Z_t)dt               (ECI11)

simultaneously on the full interval, almost surely.

## ECI5. Consequence for the regular anchored partner clock

Apply the theorem on an extreme whole-graph law for which DU is paid.
Remove PPA's singular-pressure carrier and its ordinary exceptional
sets, and retain only crossings where the FIRST velocity is the
ordinary graph value. This is a Borel STATE restriction of AES's
intrinsic continuous finite-L2 clock. PPA and ordered-pair symmetry
identify its expected phase measure as p(t,R_t)dt mu_t, with factor one.
ECI11 gives dA_*=p(t,R_t)dt. Only after this identity is obtained may an
arbitrary integrable history label be inserted and conditioned.

The same argument permits any bounded partner-path mark to be inserted
BEFORE the independent partner average: it changes a fixed deterministic
partner measure, keeps first-segment locality, and gives a clock bounded
by a constant times A_*. Thus the full marked anchored factorization
in MAF follows on this extreme law as well.

This is a replacement-law conclusion. It does not assert DU or the
clock identity for every original adapted law. The separate Choquet
argument must supply an extreme component with the original graph,
row bounds, actual annular source and required moments. Even after
that argument is paid, singular pressure and the remaining signed
source-current/receiving-gradient obligations are still open.

## Source dependencies

- ABR: actual Borel-feedback superposition and valid independent annular
  source marking, with bounded jumps and moment/nonexplosion checks.
- Rank's companion extremal-flow construction: global controlled-FP
  compactness and Choquet preservation of the two Borel graph costs.
- AES/PPA/WCP: intrinsic finite-L2 partner clock and its regular
  anchored expected measure; already independently audited this run.
- MAF: precise partner-mark and endpoint orientation conventions.
- This proof itself replaces MAC's external Revuz uniqueness step by
  the stopped sourced-flow lemma and the elementary clock-energy identity.
