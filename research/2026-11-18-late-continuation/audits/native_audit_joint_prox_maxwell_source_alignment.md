# Independent audit of JMA31: actual Maxwell identities and focal work

Date: 2026-11-18 UTC. Auditor: `/root/native_current`.
Source: `../notes/communication_joint_prox_maxwell_source_alignment.md`,
JMA31 version 1, exact blob
`c498c6c2fa2d7911d3fba414973ed4e188447731`.

Verdict: **NO_GAP_FOUND at the stated local-interface and focal-model scope.**
The note does not establish a general rough-contact source passage.

## 1. Interface signs and actual material derivatives

With the a-minus-b convention, envelope differentiation gives
`U_l,t=H_l-V_l q_l`, `Delta q=-Delta Y/delta`, and
`Delta p=-2b Delta V`. Substitution into
`phi_t+V_a phi_x` leaves exactly `Delta H-Delta V q_b`;
the branch-b and average-velocity formulas follow with the stated
signs. The center derivative is Delta p, so the actual Brownian
quadratic term and martingale coefficient in JMA5 are also correct.

For the exactly transported field, direct velocity differentiation
at fixed physical y gives `h_v=h_0,v-t h_0,y`. Taking differences
and substituting the contact gradients gives JMA6. The initial
velocity derivative is a genuine remainder and vanishes only in
the stated special case. No ordinary-time source is assigned to a
crossing local time by these identities.

## 2. Full joint minimization in the focal model

Constrained minimization of the two positive quadratic penalties
under `y+tau v=r` gives the displayed effective radius
`delta_eff=delta+tau^2/(2b)` and both minimizer formulas in JMA9.
They imply `Delta V=tau Delta Y/(2bdelta)` exactly.

The assumptions on F ensure that, for sufficiently large M, all
global minima of the reduced scalar objective lie in fixed small
neighborhoods of +-1. Away from those neighborhoods, F has a strictly
positive lower bound, including at infinity. Near each nondegenerate
well, the reduced objective is strictly convex for large M and has
one minimum. Evenness gives equal values at the two minima. Thus
the asserted pair +-r_M exists and tends to +-1 uniformly for tau
in a fixed bounded interval. At tau=0 the velocity gap is exactly
zero while the spatial gap remains macroscopic.

## 3. The receiving cost uses the full stable marks

The change of variables eta=tau w in the paired generator gives
JMA11 with the factor `M |tau|^sigma`; at tau=0 the field is independent
of v and both sides vanish. Smoothness near the wells and boundedness
at infinity justify finiteness and continuity of L_1 F. Since F is
nonnegative, vanishes at the wells, and is positive on a set of
positive measure, its generator is strictly positive there. This
proves the uniform large-M contact lower bound in JMA12.

The same positive integral can be restricted to one fixed compact
nonzero eta channel on which the paired curvature stays positive.
The actual lower ellipticity pays that channel after the literal
receiving transformation. Integrating its nonnegative lower bound
gives the stated C/[M epsilon^sigma] ordinary-contact occupation
estimate. It gives no bound for a singular crossing or a completed
image without proving that this is the law whose source is charged.

## 4. Checked optional extension to arbitrary even rows

The constant-row conclusion can be strengthened within this SAME
focal model. The reduced scalar stationarity equation and the
nondegenerate well give `|r_M-1|<=C/M`, and hence
`F(r_M)<=C/M^2`. On a fixed small increment interval the well is
convex, so the paired curvature is nonnegative. Outside that interval
its negative part is at most `2 F(r_M)`, whose stable integral is
O(M^-2). The positive integral stays bounded below by a fixed positive
constant. Therefore for every allowed even row lambda<=k<=Lambda,

`(1/2) int delta_eta^2 F(r_M) k(eta/tau) nu(deta)
 >=(lambda/2) int (delta_eta^2 F)_+ nu
   -(Lambda/2) int (delta_eta^2 F)_- nu >=c lambda`

for sufficiently large M depending on the fixed contrast. Multiplying
by `M |tau|^sigma` proves the same receiving-source lower order for
arbitrary permitted rows. This extension retains the fixed focal
profile and its actual contacts; it is not a general gap theorem.
