# Audit: quantitative pressure time pairing and actual source right germs

Date: 2026-11-02. Author: /root. Observed audit begins after the
15:39 UTC milestone. Status: NO_GAP_FOUND in the stated auxiliary
claims. The unrestricted launch problem remains unresolved.

## Audited versions and exact scope

The complete files independently reconstructed here are:

- TSP `rank_temporal_sobolev_pressure_pairing.md`, git blob
  `ec9bddb033f06dea4dfbcf8f1b9ec6e8f39b214d`.
- SRG `direct_source_right_germ_identification.md`, git blob
  `da4dbc2a5638b3269f29ca1bd00ec5475faad6f3`.

RTP's complete argument was reread, as was ASP's exact source and
entropy normalization. RCT and CCP have the earlier root audits and
now the independent direct audits. These statements concern the EOS
selected, genuine feedback law, its actual marked annular source,
and the continuous weighted crossing clocks already constructed.
They do not give a universal right process at arbitrary phase points.

## TPA1. Fractional exponents and the dependence on source age

CCP gives the integrated second-moment increment bound
`E integral |A(t+d)-A(t)|^2 dt <= C d^(1+eta)`.
Consequently a localized primitive lies in `L2(Omega;H^s(time))`
for every `s<(1+eta)/2`; the integrability exponent is `eta-2s`.
Choose `s>1/2`. RTP gives, for `d<h`, an integrated increment bound
`C(1+T/h)d(lambda/h+lambda^2)`. Integrating against
`d^(-1-2r) dd`, with `r<1/2`, contributes
`C(1+T/h)h^(1-2r)(lambda/h+lambda^2)`.
For `h<=1` on a fixed buffered horizon this is at most
`C_T h^(-2r)(lambda/h+lambda^2)`. For `d>=h`, the ordinary
second moment supplies the same bound. Smooth cutoff increments
do not worsen it. Thus TSP2 has the correct power of h and does
not hide an exponential in `T/h`.

The choices `r=1/2-eta/8`, `s=1/2+3eta/8` are admissible for
`0<eta<1`, and yield `theta=r+s-1=eta/4>0`.

## TPA2. Strong pressure pairing, including singular pressure

For any measurable `|g|<=1`, the primitive `B_g=int g dA` has
increments bounded in absolute value by those of the positive A.
Its localized H^s norm is therefore bounded by the same pathwise
L2/increment expression, uniformly in g. The distributional
derivative has H^(s-1) norm bounded accordingly. Cutoff derivatives
are handled on the larger buffer; they vanish on the test support.

A regulated test F of H^r regularity with `r>1-s` has the same
Stieltjes and Sobolev pairings: its mollifications converge in
H^(1-s), and also converge pointwise away from its countable jump
set. The continuous measure dA charges none of that set; pathwise
boundedness supplies dominated convergence. This justifies using
the path-dependent sign of the mollification error as g. No
adaptedness or phase-function assertion is required of that sign.

The convolution multiplier bound and Cauchy--Schwarz in Omega give

`E int |f_(h,e)-f_h| dA <= C e^theta h^(-r)
                                      sqrt(lambda/h+lambda^2)`.

The same proof works for fixed time translations. Its convolution
against the common Gaussian envelope for slopes bounded above and
away from zero proves the stated root-freezing estimate, with the
buffered tail retained. For nonnegative functions, log(1+x) is
1-Lipschitz, so the estimate also applies to logarithmic VALUES.

This is a genuine quantitative extension to singular pressure. It
does not identify the time convolution along a path with a spatial
observation posterior, and supplies no bound on the rank derivative.
Those restrictions are essential to TSP's correct conclusion.

## TPA3. Actual source germ uniqueness

For a bounded actual stopping rule tau and `0<=H<=1` measurable
with respect to the infinitesimal forward germ, H is measurable at
every `tau+d`. Martingale increments starting at `tau+r`, `r>0`,
can therefore be multiplied by H. Sending d down to zero also
recovers increments from birth: the actual path is right continuous,
the core test is bounded continuous, and its controlled generator is
uniformly bounded. The last property follows from the chosen
compact smooth generator core and the globally controlled row; it
does not require continuity of that row.

The H-weighted born law is dominated by the actual marginals and
has birth measure `E[H delta_(tau,Z_tau)]`. Weighting instead by
`E[H|tau,Z_tau]` gives the same birth measure. EOS full born-path
uniqueness identifies their future phase laws. If H is itself a
future PHASE germ, testing against H yields zero conditional
variance. Hence a finite such germ is a phase function on the
actual sampling measure. This uses dominated born uniqueness,
not just deterministic-time Markov identities.

The regulated RTP representative agrees with the ordinary Borel
posterior for almost every time on almost every path. Its physical
right trace is thus the future average of that Borel function at
every interior time. The source-Palm right trace is a genuine
future phase germ, and SRG identifies it with `g_h^src(postphase)`.
Its left trace is predictable via past averages and agrees with
the ordinary Borel mean dt dP almost everywhere. True constant
source compensation identifies that left trace at source times.
Bounded transforms make this last assertion independent of an
unproved source-integrability estimate.

## TPA4. The distinction that must survive entropy manipulations

At a source, the actual label changes by `c=1/h`; its conditional
post-source label mean is `a_h(prephase)+c`. This uses the incoming
ordinary graph and independence of the genuine source mark from
the incoming history. The temporal projection jump is instead

`g_h^src(postphase)-a_h(prephase)`.

No argument in SRG equates these jumps. The reverse entropy
prevalue is the physical POST trace g, and the simultaneous reverse
martingale/source jump must enter a single convex jump remainder.
On a PROVED overlap with a continuous clock phase measure, the
common future germ identifies g with the RCT clock trace. The
overlap itself, its quantitative density, and the past-label bridge
are separate obligations.

These results justify an exact entropy calculation with a specified
source trace. They do not yet bound that calculation at the C/h
scale needed by ASP8--9, and do not resolve the original Holder
problem.
