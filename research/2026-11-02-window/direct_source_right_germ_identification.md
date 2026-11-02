# Right germs at actual sources are state functions on the extreme law

Date: 2026-11-02. Author: /root/direct_contact.
Status: auxiliary consequence of EOS dominated born-path uniqueness.
It identifies the RTP post-source temporal trace as a phase function;
it does not identify that function with an ordinary off-graph mean
or with the actual postjump source-label mean.

Dependencies: EOS `rank_extreme_occupation_sourced_uniqueness.md`,
`3f0538e8451315384d70d951d44146c414594a29` and later scope clarifications;
RTP/RCT for the regulated reverse projection; the genuine annular
source marking on the same selected feedback law.

## SRG1. An infinitesimal future weight still gives a born martingale law

Let tau be an actual bounded stopping rule, retained inside a strict
terminal buffer. Write F_(tau+) for the intersection of F_(tau+delta)
over positive delta, using the actual marked forward filtration.
Suppose 0<=H<=1 is F_(tau+)-measurable. Form the H-weighted actual
born-path measure starting at tau, with birth measure

              beta_H=E[H delta_(tau,Z_tau)].           (SRG1)

Its alive marginals are bounded by the original mu_t. Although H
need not be F_tau-measurable, its conditional born future solves the
same deterministic-feedback martingale problem from its birth.

Here is the needed justification. For a relative observation time
r>0, choose delta<r. Then H is F_(tau+delta)-measurable, so multiplying
any martingale increment after tau+r by H and by a bounded born-path
past test is legitimate. This gives all martingale identities whose
left endpoint lies strictly after birth. For the identity with left
endpoint at birth, use tau+delta and let delta decrease to zero.
The actual path is right-continuous; every core f is bounded continuous;
and its fixed-feedback generator L_s f is uniformly bounded. The
endpoint and the missing short generator integral therefore converge
in L1. A countable core and ordinary disintegration give the stated
conditional martingale problem from (tau,Z_tau).

This proof does not require continuity of the Borel selected row.
It uses continuity only of the phase path and of the core test f,
and boundedness of its already controlled generator. A source at the
terminal face is excluded by the stated buffer, rather than assigning
it an artificial future.

## SRG2. EOS therefore identifies the whole H-weighted future law

Put Hbar=E[H|tau,Z_tau]. The Hbar-weighted actual future born law has
exactly the same birth measure as SRG1 and also has alive marginals
bounded by mu_t. Both conditional futures solve the same feedback
martingale problem. EOS6's full born-path uniqueness identifies them:

 E[H F(tau,actual future)]
      =E[Hbar F(tau,actual future)]                 (SRG2)

for every bounded Borel future functional F, with any retained
birth-state test included. This extends the stopped-future comparison
to such infinitesimal future weights. It is still a statement on the
actual dominated born law, not a universal off-support process family.

If H itself is a Borel function of the FUTURE PHASE GERM at tau,
choose F=H in SRG2. Conditioning on the birth state gives

 E[H^2|tau,Z_tau]=E[H|tau,Z_tau]^2.                 (SRG3)

Thus every bounded future phase-germ variable is a Borel function of
the birth phase state on this actual sampling law. A countable bounded
transform extends the assertion to an almost surely finite real germ.
Independent initial mixtures of source indices give a single version
on the union of the actual source phase measures.

The proof does not infer germ triviality merely from deterministic-time
Markov identities. The infinitesimally shifted born laws and EOS
restricted uniqueness supply the additional step.

## SRG3. Application to the reverse source-tag projection

Let A_h^rev be RTP's regulated version of the ordinary posterior
`a_h(t,Z_t)=E[T_h(t)|Z_t]`, for the actual ASP exponential tag. On
almost every path it agrees with the Borel ordinary version for
Lebesgue-almost every time. Hence at every interior time its physical
right trace is the future average

 A_h^rev(t+)=lim_(delta down 0) delta^(-1)
                         integral_t^(t+delta) a_h(s,Z_s)ds.     (SRG4)

The limit exists because the regulated representative exists. It is
a Borel future phase-germ variable. Applying SRG2--3 at the actual
source times gives a Borel post-source trace function g_h^src such that

      A_h^rev(tau+)=g_h^src(tau,X_tau,V_tau)          (SRG5)

for the actual source-Palm measure. It is nonnegative. At fixed h,
its source integral is finite: the regulated L2 supremum and the
finite source-count L2 bound pay the product. No uniform h bound is
asserted by that observation.

At the physical LEFT trace there is a different, elementary payment.
The process A_h^rev(t-) is predictable in the forward filtration because
it can be read from past time averages of the ordinary Borel version.
It equals a_h(t,Z_(t-)) at dt dP-almost every point. The genuine constant
source compensator therefore gives, source almost surely,

        A_h^rev(tau-)=a_h(tau,Z_(tau-)).             (SRG6)

Bounded transforms justify this equality without needing a prior
unbounded predictable compensation identity. Thus the jump between
the two temporal traces at a source is exactly

 g_h^src(tau,X_tau,V_tau)-a_h(tau,X_tau,V_(tau-)).   (SRG7)

The function on the receiving state has now been identified as a true
phase function, but its value is not prescribed by SRG7.

## SRG4. The actual tag jump is not the projection jump

At an actual retained source,

              T_h(tau)=T_h(tau-)+1/h.

Its source-Palm conditional mean given the postjump phase is
`a_h(tau,X_tau,V_(tau-))+1/h`, because the incoming graph determines
the old velocity and the genuine mark is independent of the old
history given that incoming phase. This is a statement about the
ACTUAL source label and its past bridge.

It does NOT prove

                   g_h^src=a_h(pre)+1/h.            (SRG8)

The projection trace in SRG5 is read from the future phase germ. Its
ordinary construction and its limiting phase sampling do not replace
the source's past bridge by the ordinary one at a postjump state.
For a thinned constant source, the current category coin is also not
part of the future PHASE germ. Even for an unthinned category, an
additional bridge identification would be needed. RCT's continuous-
clock trace theorem does not apply directly to this atomic source
clock.

On a proved overlap of a continuous pressure clock's phase measure
with the source phase measure, SCF compares their future kernels.
The common future-germ functional SRG4 then makes their projection
traces agree there. This still does not identify their different
past-label bridges or supply the phase-overlap premise itself.

## SRG5. The reverse entropy boundary is an explicit receiving-state gate

In a reverse Itô entropy identity, the prevalue in reverse time is
the physical post-source trace. SRG5 therefore writes its source term
against the genuine annular source as

 integral dt mu_t(dx,dv) integral gamma(dw)
                 Phi'(g_h^src(t,x,v+w)),            (SRG9)

with the actual incoming phase and true mark intensity. The ordinary
negative reaction term involves the ordinary a_h. No equality between
these two receiving arguments is asserted.

The remaining estimate is now explicit: control this genuine
post-source trace, or its convex source difference, with the actual
pressure/source chronology. Replacing it by the ordinary incoming
mean, the actual tag jump, or a frozen-rank value would assume the
missing boundary information.
