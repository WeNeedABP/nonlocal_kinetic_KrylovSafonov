# Lower-active conditional restarts pay source-tagged future crossing traces

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: proved partial actual-law bridge. The source label is evaluated
at the restart or trigger time and is retained as a tag on a later
crossing trace. This does not replace an arbitrary Borel label evaluated
at that later crossing by its earlier tag.

Inputs are the actual stable kinetic hypotheses, the conditional PTC
theorem after stopping times, and the independently checked critical
product/first-visit argument in `carrier_packing_pair_trace_critical_power.md`.
This uses the positive lower compensator through conditional future
concentration, unlike the zero-row free-crossing diagnostic FCS.

## PCRS1. The pair itself has lower-active conditional dynamics

Take two independent actual one-dimensional kinetic copies and put

    D=X-X',       W=V-V'.

In their product filtration the nonzero jumps of W have compensator

    [K_t(w)+K'_t(-w)]dw dt.

Simultaneous nonzero jumps of the independent copies occur with
probability zero: condition on one path's countable annular jump times
and use the other copy's absolutely continuous time compensator.
The new row is increment-even, with lower and upper stable bounds
2lambda and 2Lambda. There is no continuous martingale or symmetric-
truncation drift, and D'=W.

These facts remain true after a bounded stopping time tau, even though
the two future copies need not be independent after conditioning on
their joint history at tau. Conditional PTC applies to the resulting
adapted pair law and permits that history dependence.

Let beta>0 be its conditional spatial concentration exponent, reduced
to beta<1. For every delay ell>0 for which the future interval is
available, and every F_tau-measurable real target y,

    P(|D_(tau+ell)-y|<=r | F_tau)
       <=min(1,C [r/ell^((1+sigma)/sigma)]^beta).      (PCRS1)

The kinetic clock is integral_0^ell (ell-s)^sigma ds
=ell^(1+sigma)/(1+sigma). All constants are uniform in tau and the
entire conditioned history. This is a conditional statement, not an
application of an unconditioned marginal bound under a changed law.

## PCRS2. Conditional trace bound on a delayed interval

Fix B>=1, a pair weight power p>=2, a delay ell>0, and 0<h<=1.
Assume tau+ell+h<=T. Let z be any F_tau-measurable level and define

    T_delta(tau;ell,h,z)
      =delta^(-1) integral_(tau+ell)^(tau+ell+h)
          1_(z<D_t<z+delta)1_(|V_t|,|V'_t|<=B)(W_t)_+^p dt.

Then almost surely,

    E[T_delta(tau;ell,h,z)|F_tau]
       <=C {min(1,h^beta ell^(-(1+sigma)beta/sigma))
                                             +h},   (PCRS2)

uniformly in delta>0. For sigma<1 the same conclusion holds in the
larger range p>1+sigma, using the pure-jump variation estimate for
crossings after the first.

Here is the proof with its conditioning points explicit. Put
s=tau+ell. The actual maximal velocity estimate, first conditioned
on F_s and then on F_tau, bounds the probability that either velocity
moves by more than B during [s,s+h] by C_B h. If a level crossing occurs
in the bounded-velocity patch on the complementary event, both initial
velocities have magnitude at most 2B, all velocities on the interval
at most 3B, and its level is within 6Bh of D_s. Apply PCRS1 to that
level to pay the first crossing. This gives the first term of PCRS2
and the additional C h error.

For the critical p=2 estimate, the product of the bounded monotone
velocity transform Y and the spatial ramp F_(z,delta)(D) gives a
uniform conditional bound on the sum of all bounded-patch right-moving
level-visit speeds after any bounded stopping time. The proof uses
outgoing segments and conditional Fatou, so visits at velocity jumps
are included. Stop at the first closed-target visit with speed at
least c>0. Condition there and apply that uniform future bound. The
expected total weight is therefore at most a constant times the
conditional first-visit probability already bounded above. Let c
decrease to zero. Higher powers p>=2 cost only (2B)^(p-2).

For sigma<1 and 1+sigma<p<2, conditional expected jump-q variation
pays repeats by O(h), while the first visit has weight at most
(2B)^(p-1). This proves the same right side in that additional range.

Finally apply the area formula pathwise on the random interval and
then conditional Fubini over levels. A random level z measurable at
tau causes no difficulty: subtract it after the restart and integrate
the resulting deterministic relative level variable over (0,delta).
The conditional concentration bound is uniform in all F_tau-measurable
centers. No crossing event or terminal source label is compensated.

## PCRS3. Arbitrary Borel source tags at the restart are paid linearly

Let H_tau be any bounded nonnegative F_tau-measurable variable. In
particular it may be the indicator of an arbitrary deterministic Borel
source set evaluated at (tau,X_tau,V_tau), or at its pre-jump state
when tau is a jump trigger. Multiplying PCRS2 and taking expectation
gives

    E[H_tau T_delta(tau;ell,h,z)]
       <=C M(ell,h) E H_tau,                         (PCRS3)

where M is the bracketed expression in PCRS2. The statement is valid
with an arbitrary source-dependent F_tau-measurable level z.

It also gives a delayed occupation-tag estimate at deterministic source
times. Integrate PCRS3 with tau=s over any source time interval where
the future window is available, using H_s=1_F(s,X_s,V_s). The result is

    E integral H_s T_delta(s;ell,h,z_s)ds
       <=C M(ell,h) R(F),                            (PCRS4)

for every deterministic Borel source F. The future trace has retained
its earlier tag; its actual source value at a later crossing is not
asserted to agree with that tag.

## PCRS4. Predictable annular triggers and a scale-uniform version

Let tau_i enumerate jumps of the first particle whose marks lie in a
fixed nonzero finite-intensity annulus A. Only retain tau_i<=T-ell-h.
Use the predictable source tag

    H_i=1_F(tau_i,X_(tau_i),V_(tau_i-)).

For any level z_i measurable at tau_i, PCRS3 applies after that actual
jump. Sum its nonnegative conditional inequalities before using any
compensation. Genuine annular compensation now applies only to H_i:

    E sum_i H_i T_delta(tau_i;ell,h,z_i)
       <=C M(ell,h) E sum_i H_i
       <=C Lambda nu(A) M(ell,h) R(F).               (PCRS5)

The equality of ordinary occupation with the corresponding pre-jump
occupation uses the fact that a cadlag path's jump times are countable
and therefore dt-null. No future trace is ever inserted into a
predictable compensator test.

For the annulus A_r={w:r<=|w|<=2r}, take 0<r<=1 and

    ell=r^sigma,       h=b r^(1+sigma),       0<b<=1.

Its intensity is at most C r^(-sigma). The ratio in PCRS2 is exactly
h/ell^((1+sigma)/sigma)=b. Consequently

    r^sigma E sum_(tau_i in A_r) H_i
             T_delta(tau_i;r^sigma,b r^(1+sigma),z_i)
       <=C [b^beta+b r^(1+sigma)] R(F).              (PCRS6)

In particular, since beta<1 and b,r<=1,

    the left side of PCRS6 <=C b^beta R(F),            (PCRS7)

uniformly in r and delta, provided the indicated future windows fit
inside the horizon. This includes the critical pair power p=2 for
every 0<sigma<2.

This is a lower-active, scale-uniform, arbitrary-Borel-source estimate
for source-tagged delayed crossing traces. It supplies a legitimate
bound on traces generated from a small predictable set of birth sources.

## PCRS5. The precise remaining diagonal obligation

PCRS3--7 do not establish

    sup_delta nu_delta(F)<=C R(F)^alpha

when F is evaluated at the later crossing time itself. The former source
label is known at the restart, whereas the latter may encode arbitrary
future state information. Replacing it by its earlier value would be
an additional assertion, not a consequence of conditional PTC.

For any bounded measurable adapted source process, ordinary time
translations can converge in dt dP norm. That fact alone gives no
uniform error estimate against the crossing traces. Using it to pass
from PCRS4 to the diagonal current-source weight would assume the
uniform source absolute continuity still being sought. Also the first
term in PCRS2 deteriorates as ell decreases without a corresponding
shortening of h; the delay cannot simply be sent to zero in that bound.

The free-crossing FCS diagnostic fails PCRS1 after conditioning on its
full initial history, because its future is then deterministic. Thus
the conditional result uses an actual lower-active ingredient absent
from that diagnostic. It is a rigorous partial bridge, while the
general current-source domination gate remains open.
