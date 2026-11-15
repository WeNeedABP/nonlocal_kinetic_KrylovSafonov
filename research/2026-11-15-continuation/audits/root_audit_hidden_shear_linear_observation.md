# Root audit of the hidden-shear linear observation

Date: 2026-11-15 UTC. Reviewer: `/root`.
Status: **CHECKED / NO GAP FOUND at the finite-test and conditional scope**.

Full source reviewed:
`../notes/spatial_hidden_shear_linear_observation_has_an_observable_reference_row.md`,
Git blob `56a62946d964e874cac216927bbdd1dc7dff6df6` (HLO v1).
Root suggested testing an exact sheared phase; the worker derived the
hidden-parameter observation. This review independently reconstructs
the frozen linear maps and support identity. It does not certify either
of the explicitly open gates HLO10 or the weak posterior chain rule.

With tau=T-r, Y=(X-tau e,V+e) and C=N-e, direct substitution gives
the fine copy (Y_x-tau C,Y_v+C)=(X-tau N,V+N). The parameter C is
constant, transport is (Y_v,0,0), and a physical mark changes only
Y_v by w. Thus both the observation transport and receiving map are
closed without revealing e. Pulling back the original e-ground law
gives exactly c_e=q(Y_x+tau e,Y_v-e,w)g(Y_v+w)/g(Y_v). The reference
d=q(Y,w)g(Y_v+w)/g(Y_v) and the harmonic field U(r,Y) are observable.
Their full canonical ground drift is retained. No equality of actual
and reference rows, and no smallness of their difference, follows.

Integrating the C-noise leaves the old joint (e,Z,I) law unchanged,
so EGB's same-source native costs and BPE's coordinate jump entropy
remain literal unconditional estimates. The common source H-error
likewise equals the old GSL quantity. Two source copies conditional
on (Y,C) satisfy X-X'=tau(e-e')=tau(N-N'). Their noise marginals have
the original full Student tails after integration, which is exactly
the ingredient required in the LFB source classification argument.
No conditional independence of those noise copies is used. At the
fine face Jensen applies to the same actual joint law, with the
original auxiliary e-weight. These are finite-measure posterior
statements, not claims about posterior differentiability.

For smooth bounded tests a_i, the support is
sum[p_i log(a_i/h_i)-a_i+h_i]. Its transport derivative minus the
native support gradient is sum(p_i-a_i)D_0 log(a_i/h_i). Since h is
reference-harmonic, its remaining actual drift is L_(c_e-d)h.
Adding and subtracting the native L_(c_e-d)p_i actions gives exactly
HLO6--8, with negative native score/loss terms and the displayed
transport remainder. This reconstructs the identity without using
an evolution equation for a posterior.

Writing E_+=V_+-A_+, the first jump-support difference is
B_Phi(A_+|A)+(grad Phi(A_+)-grad Phi(A)).E_+.
Combining its c_e coefficient with the signed b_e term leaves
(c_e-b_e)B_Phi=d B_Phi and precisely HLO9's grouped remainder.
The two harmonic errors vanish exactly. The remaining native errors
are centered only under the ordinary posterior; incoming jump
reweighting is not removed by this algebra. Full small-mark pairing
and the previously established native bracket estimates are needed
before taking any limit, as the source states.

If the actual posterior is regular enough to be used as a test,
the transport remainder vanishes by ordinary conditional centering:
every coefficient of p_i-u_i is observable. There is no hidden-e
transport covariance. The noise acts in C, however, and does not
establish regularity in Y. Consequently the smooth-test identity,
the variational source/fine faces, and the conditional classical
posterior formula have been correctly distinguished. A justified
weak entropy passage and the strict current absorption HLO10 remain
separate obligations. This audit establishes neither a native
counterexample nor the target estimate.
