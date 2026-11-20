# Independent audit of BHK34

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Candidate: `notes/challenge_birth_only_fixed_height_killing.md`, exact
**c5d23242e18393b6e62fc5cea0ace44c053789eb**.
Verdict: **NO_GAP_FOUND in the stated one-constraint, stopped-source,
fixed-height/current-gate scope.** The constrained-current sign is still
unproved, as the candidate states.

I read the complete candidate and, in the same audit, reread complete
GBC34 **b349493d309a996f9d8be89564b88637489ceec6**, CAS34
**7fc8fd2c0988f014e338f2f917caa5243e9ae024**, and FHK34
**7b81965cc5ec5ba73192298b41fda9f6c459033a**. Literal ZBU32
**13364903477669cc33c67f721b252a011b191c57** and the GST positive
mild-map proof had also been read completely in this run. I independently
audited GST earlier; I am not claiming a new audit of every historical
dependency behind these inputs.

## 1. Construction and actual source

B4 is precisely the negative of the sum of the two controlled feature
chain-rule sources. Its coefficient is fixed by the two native fields;
there is no source posterior in that coefficient. The scalar penalty
construction is the one-dimensional restriction of GBC's already stated
finite-vector construction. FHK's two deterministic killing domains
change only the known componentwise killed propagators and receiving
indicators. They preserve the positivity, fixed-stage rate-measure
continuity and the free-kernel/true-exit compactness proof used in GST.

Freezing the resulting flow gives one common state-only row. Each
component is then stopped by its declared own-height rule. The candidate
does not use the stopped pair as a common conservative Markov pair, and
does not transfer an old mean-height budget to this new law.

## 2. The joint terminal-deficit/birth budget

The sign in B5 is correct because the feature derivative is negative
and the original upper bound on the height drift is multiplied by it.
The full height-composition Bregman includes the cap contribution. Its
compensator is taken on the actual parent and actual complete row.

Rearranging B5 gives

    B_tot+E(1-S_stop)<=C p+d_B+o_j(1).

Since S_stop<=1+epsilon_alpha globally, adding the negative part of
1-S_stop costs only epsilon_alpha. This proves B7 with ONE joint budget.
It is legitimate to spend terminal deficit on one subset of paths and
crossing birth on its complement; the argument never separately grants
the full right side to each.

## 3. The crossing dichotomy is pointwise and keeps overshoots

If M0<=y<=L_alpha/2, the other receiving height is at least L_alpha/2.
Monotonicity of G and C alpha^p<=d0/2 yield B9. This covers continuous
crossings, which have y=M0.

For the jump alternative y>L_alpha/2, the pre-height x is at most M0.
With M_cap>=M0, rho_M'(x)>=1/4. Since p<=1,

    -G'(x)>=p theta/[4(1+theta M0)^2].

Also y-x>=c_*/(4alpha) under B8. The elementary lower bound
G(y)-G(x)>=-1 then proves B11 as soon as p/alpha exceeds its stated
fixed threshold. This estimate uses the full linear secant at the
actual receiving height. Capping that height at M0 would invalidate it;
the candidate does not do so.

The actual own crossing birth is one nonnegative term in the complete
jump birth sum. Stopping includes the killing jump: the predictable
indicator of times up to the stop has the same dt compensator as the
live indicator. Thus E B_cross<=B_tot, including simultaneous
height/box exits. This verifies B12--13 without a conditional post-exit
law or an unproved source after stopping.

## 4. Native diagonal and choice of the fixed core

For fixed M0 and theta, d0/p tends to log(1+theta M0). The example
p=c log(log(1/alpha))/log(1/alpha), c>1, satisfies both
alpha^p=o(p) and p/alpha tending to infinity. All finite classical
errors are removed first at fixed native parameters. The normalized
price in B14 is therefore correct. An allowance Dp contributes its
actual D/log(1+theta M0) price.

M0 is freely increased before declaring the law; it may in particular
be taken at least max(1,c0), as in the previous HLC/FHK conventions.
The fixed initial face is independent of this increase. The sink is
paid against that face, before the exponentially small core-separation
scale enters the choice of h0. Hence no comparison of 1/log M0 with
exp(-C M0) has been inserted. The auxiliary proof cutoff can tend to
zero on one fixed-band law.

## 5. What this actually restores

On the live core, own feature error is at most p theta M0 and the other
feature is at most C alpha^p. Together with B_tot=O(p)+o(p), these are
exactly the resources used by CAS's all-mark compensated source-freezing
and fixed-band passive passage. No separate absolute integrability of
uncompensated first increments at sigma>=1 is needed. CAS's explicit
distinction between the actual-subrow source and the original PDE-row
tested source remains necessary, and BHK retains it.

The candidate proves a new one-global-birth-constraint experiment with
a paid own-height sink and a fixed-band negative passive current gate.
It does not give a mean-height occupation estimate, make an unconstrained
selector feasible, or prove a favorable sign for the remaining scalar
constrained dual. I found no additional unsupported inference in its
declared conclusion.
