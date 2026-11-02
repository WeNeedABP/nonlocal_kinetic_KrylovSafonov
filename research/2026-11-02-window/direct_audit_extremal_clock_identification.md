# Independent audit of extremal-flow intrinsic-clock identification

Date: 2026-11-02. Auditor: `/root/direct_contact`.
Frozen source: `root_extremal_flow_clock_identification.md`,
blob `bc7829c9deadb76485462f9df39aed3e180bc43a` (ECI).
Verdict: **NO_GAP_FOUND** under ECI1's actual deterministic-feedback
martingale problem and DU, and ECI3's intrinsic continuous finite-L2
clock assumptions. The separate Choquet construction and its feedback
superposition are not proved by this audit.

## 1. The weighted stopped curves have exactly the same source

For bounded H measurable at a genuine stopping time tau, optional
stopping gives, for a smooth compact generator test phi,

 E[H1_(tau<=t)phi(Z_t)]
  =E[H1_(tau<=t)phi(Z_tau)]
   +integral_0^t E[H1_(tau<=s) A_s^k phi(Z_s)]ds.

The fixed Borel STATE feedback k is essential here: it makes the
last expectation the action of the same linear forward operator on
nu^H_s. Conditioning H at (tau,Z_tau) preserves the first term as a
measure of the source time and state. Since Hbar is also measurable
at tau, the identical stopped calculation applies to nuBar^H.

Thus their difference satisfies the homogeneous zero-initial equation,
not merely equality of total source masses. Any source atom at time
zero or at a deterministic time cancels. For each test, the homogeneous
integral identity gives continuity directly; domination by the tight
continuous probability flow supplies the corresponding narrow
continuity. The difference has density between -1 and 1 relative to
mu_t, so DU applies.

Independent initial randomizers change neither the martingale problem
nor the deterministic marginals. Actual retained annular labels require
the valid marked filtration already included in ECI1/ABR; no arbitrary
future enlargement is used. Cemetery tau=infinity contributes nothing
to the stopped curves.

## 2. What the resulting conditional identity says

Equality of the two curves means, for every bounded H in F_tau,

 E[H1_(tau<=t) f(Z_t)]
   =E[H E[1_(tau<=t)f(Z_t)|tau,Z_tau]].

This is precisely the conditional independence needed for each future
fixed-time state. At deterministic intermediate times the same result
allows induction on products of future coordinates. Split according
to which rational grid interval contains tau; coordinates before tau
are then killed, while the remaining ones are handled by the induction.
A countable rational determining family and cadlag paths recover the
entire future segment, including its value at tau supplied by Z_tau.
A Borel functional depending on tau and that segment is therefore
covered. This proves the needed law-specific statement without choosing
transition kernels at states not visited by the relevant stopping rule.

The proof is not assuming a global strong-Markov or Borel-right family.
Its stopped conditional identity is obtained from DU. In particular,
ordinary barycentric state conditioning of an arbitrary adapted row
would not suffice; ECI explicitly requires the actual feedback
martingale realization before starting this argument.

## 3. Extremality supplies exactly DU, when that premise is available

If an admissible signed Delta is dominated by C mu, sufficiently small
mu plus or minus epsilon Delta are positive probability curves with
the same initial law and feedback equation. Their action occupations
are the same deterministic feedback graph weighted by these new
positive curves. Their midpoint is exactly (mu,mu delta_k).

Thus extremality in the specified global controlled-forward class
implies DU. The note correctly excludes artificial moment caps that
might obstruct these perturbations; moment bounds used as consequences
of the common bounded characteristics do not create that problem.
Changing the feedback by a likelihood tilt would not be this midpoint
decomposition, and ECI does not use that false replacement.

Whether a suitable whole-graph extreme component on the same feedback
is available remains the separately stated Choquet/ABR obligation.
Nothing in the stopped-flow calculation pays that existence step by
itself.

## 4. The clock sampling uses one common conditional future law

State restriction A^n=int1_(a<=n)dA preserves adaptation, continuity
and segment locality. B^n=int a1_(a<=n)dt has the same mean phase
measure. A Borel state restriction of a continuous Stieltjes measure
still has a continuous cumulative function; the null exceptional
state set carries no A mass by the assumed mean-measure identity.

For an independent uniform level U in [0,L], inverse-clock sampling
has the subprobability phase law in ECI6. Unattained levels remain at
the cemetery. Flat clock levels and endpoint equality occur for a
null set of uniform levels, so strict versus weak hitting convention
does not change this law. No terminal state atom is silently inserted.

Mix this stopping rule with an independent uniform physical time and
reveal the coin and both randomizers initially. The coin is therefore
part of the past at the mixed stop. The stopped future-path result
forces the same future conditional law on its two outcomes, conditional
on the stop time and state. The clock-sampled phase measure is absolutely
continuous with respect to the ordinary-time phase measure, so the
ordinary conditional future version is valid at the clock sample.
This is the precise step replacing an external Revuz/right-process
theorem. It uses the SAME intrinsic future functional on both outcomes.

## 5. The energy calculation has no hidden past truncation

For fixed n and r, C=A^n-B^n is continuous FV, starts from zero and
has square-integrable total variation. Its future increment C_r-C_t
is a Borel function of the future phase segment: the cap n is a state
cap, not a cap on the past accumulated level. The auxiliary level L
is used solely to sample the clock and is then removed.

The two conditional-future identities therefore give

 E integral_0^r (C_r-C_t)dA^n_t
       =integral U_C a_n dm
       =E integral_0^r (C_r-C_t)dB^n_t.

For the clock term, the bound |C_r-C_t|<=A_r+nT and E A_r^2<infinity
pays the limiting absolute integral. Bounded truncations first prove
the conditional identities and integrability. The limiting state
measure is a_n m, so the same U_C appears in both terms. There is no
future-event conditioned compensator and no use of a past-level-capped
clock as the future functional.

Finally the elementary continuous-FV identity is indeed

       C_r^2=2 integral_0^r (C_r-C_t)dC_t.

It follows either by subtracting integral C_t dC_t=C_r^2/2 from
C_r integral dC_t=C_r^2, or directly from integration by parts.
The expected right side vanishes, so C_r=0 almost surely. Rational
r and continuity give indistinguishability. Monotone state caps then
recover dA=a(t,Z_t)dt; the exceptional infinite-density set has zero
A mass by its expected phase measure.

## 6. Scope of the anchored-clock consequence

For the PPA regular anchored clock, the restriction must be a
DETERMINISTIC Borel phase-state restriction and its expected phase
measure must be the asserted regular density with the stated ordered
pair convention. Its increments then remain intrinsic, and its L2
bound follows from AES/WCP. Under those checked interfaces ECI applies.

A bounded fixed partner-path mark may be inserted before independent
partner averaging. The resulting positive clock is dominated by the
unmarked one, is adapted to the first path, and its interval increment
still depends only on that first path segment. The same argument
therefore identifies its state density. Arbitrary integrable first
history labels may be inserted only AFTER the resulting pathwise
Stieltjes measure equality; this ordering is sound.

The theorem is a replacement-law statement on a paid DU/extreme law.
It does not prove the clock identity for every original adapted law,
and it does not annihilate singular pressure or the remaining signed
receiving-gradient current. Those limitations are correctly retained.
