# A global auxiliary receiver pays every bounded future source value

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: direct corollary of LRC/SRG/RSG/TCP on the retained-lower-subclock
convention. It removes an off-diagonal source SUPPORT issue. No strict
physical-current coefficient is asserted.

## GSV1. Preserve the original divergent carrier channel

Keep the original finite A0 channel, its accepted carrier/transverse
births, and its old/recent populations EXACTLY as before. Also keep the
selected B subclock. Assume their category budget leaves a small-mark
stable floor, as in RSG7. Refine REST by a second finite channel

    A1 density a1(w)=q1 Gamma_slow(w),

with SRG's singular slow receiver supported in a sufficiently small
mark ball. Choose its fixed rate small enough that K-a0-a1-j still
has a lower stable floor and j<=C(K-a0-a1-j). Crucially, accept A1 births
at EVERY physical base time/state: its acceptance A_t is identically one.
The original unmarked law and joint A0/B labels do not change under this
categorical refinement.

Let C1_h be its actual normalized exponential recent population, with
W1=2^(-N_A1). Add its uniformly equivalent old population 2-W1 to the
original old population, and add the new recent population to the old
recent population. TCP gives

    D_total(h)>=D_original(h)-C                      (GSV1)

for logarithmic entropy after the same fixed rational observation;
the regularized psi entropy differs only by bounded mass terms. The
masses stay bounded. Thus the same original divergence survives. This
is not a replacement of the carrier source by a global source.

## GSV2. Coverage is now relative to the whole current population

Let rho be the current unweighted actual occupation, retaining the
complete B clock as a label. Since the auxiliary acceptance is one,
LRC/SRG/RSG's conditional inverse-coverage estimate has no carrier
indicator. On a fixed interior time band, for small h and 0<p<1,

    integral rho [d nu1_h/d rho]^(-p)
                            <=C_p scriptL(z_h)^p,
    z_h/scriptL(z_h)=c/h.                            (GSV2)

The estimate is first established by conditioning on the original
path/control and full marked B clock, using the fresh A1 seeds on
non-B jumps; their exact conditional probability is a1/(K-j). Other
A categories can be integrated out without changing this one-category
marginal. The lower activity and channel budget are precisely those
in RSG. At the initial time boundary use the same fixed positive margin
as LRC; no coverage at the exact initial time is asserted.

After any common positive observation O, which may depend measurably
on the retained clock and on the two time parameters, Jensen gives

    integral O rho [d O nu1_h/d O rho]^(-p)
                            <=C_p scriptL(z_h)^p.     (GSV3)

This step needs neither spatial smoothing nor velocity shift moderation:
these are current-state populations, not a shifted receiving source.
The inverse-power function is convex. Therefore the corresponding
integrated negative logarithm is

    integral O rho log_-(d O nu1_h/d O rho)
                              <=C log scriptL(z_h)+C. (GSV4)

All statements retain the same label; coarsening from full marked clock
to the q/time clock is another common observation.

## GSV3. Actual terminal Doob source values are globally dominated

At current s and terminal t=s+l, let (m_D,n_D) be the ACTUAL summed
old/recent Doob pair after the chosen common observation. Count weights
are between fixed constants, so m_D<=C O rho_s. Positivity of future
births gives

    n_D>=exp(-l/h) O nu1_h(s).                       (GSV5)

Consequently, for any nonnegative observed current-state measure V_(s,t)
with V_(s,t)<=C O rho_s,

    integral V_(s,t) log_-(n_D/m_D)
       <=C integral O rho_s log_-(O nu1_h/O rho_s)
                             +C mass(rho_s)(1+l/h).  (GSV6)

This is the elementary inequality for log_-(ab), followed by domination.
The actual terminal incoming source VALUE at the earlier state has
exactly the required domination: its conditional accepted A birth rate
is bounded by a fixed constant, even under the retained full B clock.
Taking its conditional expectation over the actual future and projecting
onto the current state therefore gives V_(s,t)<=C rho_s, before the
common observation. It need not be a receiving source at time s.

Integrating GSV6 over the fixed current-time band and applying GSV4 gives

    integral V_(s,s+l) log_-(n_D/m_D)
              <=C log scriptL(z_h)+C+C l/h.          (GSV7)

The same bound survives averaging l in any strip, with l replaced by
its maximal or averaged value. For l<=c h the last cost is O(1); an
exponential lag average of mean h also pays it. For a fixed large l/h
that explicit term must be retained.

Thus no off-diagonal identification of a future source value with a
physical receiving source is needed for this negative logarithm. The
global auxiliary cohort covers the entire current population, and the
future source value is bounded relative to that same population.

## GSV4. Choosing the gauge does not reintroduce the earlier circularity

The unmarked law, original A0 channel, and B subclock have already
been fixed before the auxiliary gauge is chosen. Their original entropy
divergence D_original(h)->infinity is unchanged by any choice of A1.
SRG permits choosing the slowly increasing scriptL so that

    log scriptL(z_h)=o(D_original(h)).                (GSV8)

The source restriction for A1 is now global, which changes only the
new component. TCP's lower bound GSV1 still preserves the original
carrier divergence, so GSV7 is subleading to the same total divergence
on l=O(h). This is the two-channel resolution of the gauge/escape
circularity: the escape estimate used to force D_original is never
asked to hold for the new global receiver.

The auxiliary channel must retain the stated categorical slack; no
frozen original receiver is silently rescaled. A bounded original
receiver near zero leaves room for the singular SRG receiver on a
sufficiently small ball, with a fixed reduced auxiliary rate. The
precise SRG regularity/budget construction governs its density.

GSV pays the negative logarithm of bounded off-diagonal future source
values. It does not bound an arbitrary spatial derivative, supply an
extra heat dissipation after GHC cancellation, or by itself turn the
critical death coefficient one into a strict coefficient.
