# Probe: stopped live budgets do not yet pay a selected spatial encounter

Date: 2026-10-28. Author: `/root/rank_trace`.
Status: exact receiver-count estimates and scope of one attempted
closure from LSPT/SDD. No impossibility theorem for all methods is claimed.

## CRP1. What the stopped budget actually pays

In SDD's finite-alpha residual law, let

    A_t=int J(w)|b_a(t,X_t,V_t+w)-I|dw,

where J is the fixed finite testing channel. SCL3's discounted identity
implies, at a stopping time tau,

    E[int_tau^T A_t dt | F_tau] <= C S_tau.                 (CRP1.1)

Introduce virtual receiver marks with predictable intensity
ell_t(w)dt dw, where 0<=ell_t(w)<=K J(w). They may depend predictably
on the observed past. The compensator identity gives

    E[sum_(receiver marks after tau)
          |b_a(t,X_t,V_t+w)-I| | F_tau] <= C K S_tau.

In particular, if H_tau=S_tau/a, the conditional probability of at least
one marked receiver with defect >=aL is at most

    C K H_tau/L.                                         (CRP1.2)

This is also valid for marked actual jumps whenever their retained
subchannel has the indicated domination; virtual marks alone do not
alter the path or assert a jump of the process. Thus bounded predictable
receiver sampling is genuinely paid by the stopped budget.

To sample once from a time window of length comparable to r, however,
one generally needs K of order 1/r. Comparing the paid defect threshold
aL with the sharp-profile scale L comparable to log(1/r) then yields
only H_tau/[r log(1/r)]. This upper bound does not vanish as r decreases.
The spatial Dini results do not themselves remove this concentration in
physical time.

## CRP2. A transverse crossing has a vanishing finite-jump opportunity

Here is a separate actual-law estimate for the proposed one-jump
alignment mechanism. Let Y=X^0-X^1 and W=V^0-V^1 for two kinetic paths
on a filtration where their stable compensators retain the common upper
bound. Fix delta>0. At a stopping time eta suppose |Y_eta|<=r and
W_eta>=delta. Stop at T or the first subsequent time theta when either
Y leaves [-r,r] or W leaves [delta/2,infinity), whichever comes first.
Until theta, Y increases
at speed at least delta/2. Therefore

    theta-eta <=4r/delta.

The total compensator rate of jumps of either velocity with magnitude
at least delta/8 is at most C delta^(-sigma). Optional compensation
through theta, including a jump at the stopping endpoint, gives

    P(at least one such jump in (eta,theta] | F_eta)
                                   <= C r delta^(-1-sigma). (CRP2.1)

The same statement holds with reversed signs. A jump that reduces a
velocity difference of size at least delta/2 to magnitude at most
delta/4 requires a jump of at least one velocity of size delta/8
(allowing simultaneous jumps of both paths). Thus, on a
transverse passage with fixed positive phase clearance, a single finite
receiver jump has probability tending to zero of accomplishing the
needed velocity alignment before the spatial tube is left. Infinite
small-jump activity does not invalidate this estimate for the required
finite-size jump.

The argument does not rule out a multi-step control or a different
coupling mechanism. In particular it is not used to alter any marginal
compensator or to claim a Markov property. It explains why shrinking a
spatial encounter tube is not automatically a uniform-probability
receiver event paid by (CRP1.2).

## CRP3. Current executable obligation

LSPT supplies spatially separated occupation cores with integrable
discarded mass. SDD supplies bounded live-budget histories, conditional
future Dini bounds, and a conditional live-budget exit estimate. The
unproved link is a quantitative comparison between a selected receiver
or encounter current and those conditional weighted occupations, with
enough gain to avoid the 1/r time-concentration loss above.

An alternative would construct a genuinely excessive spatial separator,
with a pointwise bound on the receiver field along actual paths. The
available process S is an excessive LIVE phase-defect budget and has
not been identified with the static spatial separator Phi. Neither
replacement may be assumed from their shared first-moment bounds.
