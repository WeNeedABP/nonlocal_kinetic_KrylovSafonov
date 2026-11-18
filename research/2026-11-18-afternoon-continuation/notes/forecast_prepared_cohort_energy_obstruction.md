# A genuine prepared first cohort can have infinite ordinary-time spatial energy

Date: 2026-11-18 UTC. Author: /root/forecast_energy.
Identifier: **PFE30**, version 2.
Status: proved reduction from the independently audited HFP29/HFL29 construction;
independent audit of this reduction is pending. This is an obstruction to a
proposed preparation estimate, not a counterexample to the authoritative
classical Holder problem.

## Version and execution provenance

Version 1 was written in the local workspace with Git blob
377816537a91734fc1f963773dd2c1b37c187f6a. The execution environment became
unavailable before that file was pushed. The present version reconstructs its
mathematical argument from the saved detailed investigation state. It has
different bytes and does not claim to preserve the exact original wording.
If the environment returns, retain the original v1 separately.

The active research window began 2026-11-18 14:15:50 UTC and has fixed deadline
2026-11-18 22:15:50 UTC. The original authoritative target is unchanged.

## 1. What the proposed extension would need

RPF29 proves, at sufficiently small order, a uniform Riesz-energy estimate for
the full normalized broad first-mark preparation, including its subsequent
actual predictable dynamics. The second common-intercept argument needs a
spatial energy exponent gamma strictly above d-1. It is tempting to seek the
same conclusion for every fixed structural tuple, perhaps only after averaging
over ordinary physical time.

Here is a precise obstruction. Fix

    d >= 2,  0 < sigma < 2,  d-1 < gamma < d.

There exist one fixed finite structural contrast, a deterministic measurable
Markov row q(t,x,v,w) even in w and between two positive constants, a genuine
broad first-mark cohort, and a positive submeasure of that cohort satisfying
the usual whole-path quiet restriction, such that its spatial marginal mu_t
satisfies

    I_gamma(mu_T) = infinity,
    integral_(T-eta)^T I_gamma(mu_t) dt = infinity,       (PFE1)

where

    I_gamma(mu) = integral integral |x-y|^(-gamma) mu(dx) mu(dy).

The structural tuple is chosen before the focusing scale tends to zero. The
focusing row is one common deterministic coefficient after a deterministic
time; it is not chosen separately for each preparation history.

The retained submass can be extremely small. Consequently this result does not
exclude an estimate for a sufficiently large good subcomponent after deleting
a fixed small fraction of the cohort. Nor does it supply a sharp classical
two-color field or refute the target.

## 2. Exact audited focusing input

The input HFP29, together with its ordinary-time refinement HFL29, is the
following. Given an arbitrarily small exponent beta>0, at sufficiently high
but finite contrast there is one even stable-comparable deterministic kinetic
row and a finite horizon T_* such that every input in a fixed compact phase
box has a positive family of focusing events with these properties.

Set r_n=2^(-n). At the terminal time, and on an ordinary-time layer J_n before
it, the true law has concentration

    P( |X_t| <= C r_n^(1+sigma),
       |V_t| <= C r_n,
       entire prefix stays in one fixed compact phase box )
                         >= c r_n^beta,                (PFE2)

uniformly for t in J_n. The layers approach T_*, and

    |J_n| >= c r_n^sigma.                              (PFE3)

Constants are uniform over the fixed input box. The driver includes a fixed
positive symmetric stable part. The parameter defining that part is selected
after beta and is then kept fixed for every n. The terminal process is the
actual limiting process; no extra deterministic terminal jump is inserted.

Only the spatial concentration in PFE2 is used below. The velocity and prefix
bounds ensure compatibility with the preparation's quiet event.

The complete sources read at their use points were:

- HFP29: research/2026-11-18-morning-continuation/notes/geometry_high_contrast_full_phase_focus.md,
  blob 2dc370a92b11b428d032105262af5e03e1411552.
- HFP29 independent audit:
  research/2026-11-18-morning-continuation/audits/audit_high_contrast_full_phase_focus.md,
  blob 62bf1e88c345a2e473750cdf2c2c4a60c18257fb.
- HFL29: research/2026-11-18-morning-continuation/notes/geometry_high_contrast_spacetime_focal_obstruction.md,
  blob 3a2b98e3a872ad0347223c5d0ca1443ca5ed1035.
- HFL29 independent audit:
  research/2026-11-18-morning-continuation/audits/audit_high_contrast_spacetime_focal_obstruction.md,
  blob e91c7138745469fbc7406182ec46a37b2ce3e5cd.

In particular, the use of an ordinary layer here is not an inference from a
single exceptional terminal time.

## 3. Plant the focus after one genuine broad first tag

Use the RPF broad first-mark mechanism: the first marked jump has postvelocity
U u, with u drawn from one smooth annular density independent of the pre-tag
history. Before a deterministic time t0 run a constant positive stable row.
Require the tag to occur in a small interval strictly before t0. The tag is a
genuine thinning of the original full-tail process, and the full cohort is
normalized in the same way as RPF.

Choose one point u_* in the interior of the annular density's positive set
and put c=U u_*. We will insert a Galilean copy of HFP after t0, centered at
velocity c. Choose a later deterministic focusing time T in the desired
ordinary late strip. Its kinetic scale is

    a = ((T-t0)/T_*)^(1/sigma).                        (PFE4)

The HFP input box, in the original variables at t0, has spatial radius
comparable to a^(1+sigma) and velocity radius comparable to a.

There is positive normalized first-cohort mass in one such input box. Here
is a direct justification that does not assume a density for the pre-tag
position.

Restrict the pre-tag path to one fixed compact event of positive probability.
Partition the permitted tag interval into sufficiently small finitely many
bins, and partition the bounded pre-tag positions into sufficiently small
finitely many balls. One bin/ball has positive mass. Restrict u to a small ball
about u_*, which has positive smooth mark probability. Make the time bin
small enough that the displacement c times its width is much smaller than
a^(1+sigma), and make the mark ball small enough that the postvelocity error
is much smaller than a. After the tag, the constant-row stable increment
has a positive probability of staying in a sufficiently small velocity ball
until t0. This follows, for example, from excluding larger jumps and applying
the small-jump maximal bound after a fixed truncation. Its integrated
position error is then small too.

Thus, after fixing a suitable deterministic x0, a positive submass m>0 of the
normalized first cohort reaches

    |X_(t0)-x0| <= c0 a^(1+sigma),
    |V_(t0)-c|  <= c0 a,                              (PFE5)

for a sufficiently small fixed c0. All the restrictions are made at or before
t0. The number m may depend badly on U and on the declared preparation
parameters; it is strictly positive and independent of n.

After t0 define ONE deterministic coefficient by applying HFP in the chart

    xi = (X-x0-c(t-t0))/a^(1+sigma),
    eta = (V-c)/a,
    s = (t-t0)/a^sigma.                               (PFE6)

This is a kinetic scaling and Galilean transformation, so increment evenness
and the same stable-comparison constants are preserved. No first-tag time,
hidden label, selected input, or later output is used in the coefficient
definition. The row is defined on the whole phase space by the HFP row in
this chart, including inputs outside PFE5.

Uniformity over HFP's input box now gives, for t in the rescaled layer J_n^a,

    P_sub( |X_t-x0-c(t-t0)| <= C a^(1+sigma) r_n^(1+sigma),
           compact focusing prefix )
                          >= c m r_n^beta,             (PFE7)

and |J_n^a|>=c a^sigma r_n^sigma.

## 4. Keep the actual whole-future quiet restriction

The HFP events already bound the entire centered velocity prefix by C_* a.
The selected tag velocity differs from c by a fixed small multiple of a.
Take U so large that

    C_* a + the selected tag error < epsilon U / 4.   (PFE8)

The pre-t0 post-tag small-increment event was chosen within the same margin.
At T revert to a constant stable row. On the finite remaining preparation
horizon, the event that its new stable increments stay below epsilon U/4
has positive probability uniformly over the bounded focusing terminal
velocities, and it can be made at least 3/4 by increasing U.

Consequently the complete quiet event, including the portion after a layer
time t and after T, retains at least a fixed positive fraction of the
submass in PFE7. To obtain this assertion on a layer, use the HFP event with
its full compact prefix through T, not only the position condition at t.
The deterministic future constant-row segment supplies the final factor.

Let mu_t be the spatial marginal of the resulting quiet submeasure. Then,
for every t in J_n^a,

    mu_t( B(x0+c(t-t0), C a^(1+sigma) r_n^(1+sigma)) )
                           >= c' m r_n^beta.          (PFE9)

The same holds at T. Conditioning by the global quiet event is used only
to define this submeasure; the underlying row and genuine original paths
have not been refitted.

## 5. Energy divergence

If a finite measure mu gives mass M to a ball of radius R, then

    I_gamma(mu) >= (2R)^(-gamma) M^2.                 (PFE10)

Apply this to PFE9 and integrate over the single layer J_n^a:

    integral_(T-eta)^T I_gamma(mu_t) dt
       >= c m^2 a^(sigma-gamma(1+sigma))
                    r_n^(sigma+2 beta-gamma(1+sigma)) (PFE11)

for all large n. This uses only that each layer lies in the fixed late
strip; disjointness is not required.

Since d>=2 and gamma>d-1, gamma>1. In particular

    gamma(1+sigma)-sigma > 0.

Choose beta>0 so small that

    2 beta < gamma(1+sigma)-sigma.                  (PFE12)

This beta is fixed before selecting the finite HFP contrast. The exponent
of r_n in PFE11 is negative, so its right side tends to infinity. This proves
the ordinary-time assertion in PFE1.

At T the same argument without the factor |J_n^a| yields

    I_gamma(mu_T)
       >= c m^2 r_n^(2 beta-gamma(1+sigma)),

which also diverges under PFE12. The complete prepared cohort dominates
mu_t, so its Riesz energy also diverges.

The proof in fact applies whenever gamma(1+sigma)>sigma. In dimension one it
therefore excludes exponents gamma>sigma/(1+sigma), at suitable fixed high
contrast, but it does not exclude the much smaller positive exponents being
investigated separately.

## 6. Scope and next mathematical obligation

The result keeps a genuine broad first tag, one deterministic coefficient,
the actual post-tag dynamics, the whole-path quiet event, full stable tails,
and ordinary physical time. Thus replacing the original RPF energy lemma
by an all-order whole-cohort bound is invalid.

This does NOT rule out deleting a small bad component: m may be tiny. It also
does NOT couple this focusing example to an actual near-bit sharp-failure
field. Such a field has a genuine martingale receiving-work ledger, which
can impose restrictions absent from arbitrary uncolored rows.

The next positive task is therefore a large-retained-component estimate
using actual native work, or a signed common-bit current estimate that
does not require whole-cohort Riesz energy. No unrestricted Holder
conclusion follows from this note.
