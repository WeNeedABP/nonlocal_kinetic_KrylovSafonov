# Independent audit of the finite-core spatial receiver bridge

Date: 2026-11-04. Auditor: `/root/communication2`.
Verdict: **NO_GAP_FOUND** under the complete classical and actual-law
premises retained from FCS and explicitly restated in FSR.

Audited source: `counter_finite_core_spatial_receiver_bridge.md` (FSR),
Git blob `64fa3897c768e0f3b510e820bf6ec303ba5f4a6a`.
The source was read in full. This is a conditional auxiliary theorem,
not an assertion that the remaining positive core response is small.

## AFR1. The two populations and their separately paid inputs

The actual tagwise law Q^r has constant small core l=lambda/2 and
the extreme sign control outside |w|<=r. Its common-feedback law P^r
retains the same INITIAL joint tag law and the same UNCOLORED one-time
marginals. The latter statement does not identify later tagged laws.

FCS supplies tagged fidelity on P^r through its own raw-source Jensen
argument and new-law range envelope. Separately, the outside-core
absolute curvature is a nonnegative deterministic observable of
(t,Z_t,w), with no I dependence. Truncating that observable and using
the common uncolored marginal at each deterministic time transfers
the Q^r integral exactly to P^r. Monotone convergence then gives FSR4.
Neither a signed tagged quantity nor an old-law full-core curvature
budget is being transferred by this step.

The stable interval of both laws is fixed independently of r. Compact
initial phases therefore give uniform positive phase moments on the
fixed horizon, including after conditioning on either balanced tag.
The deterministic AHB range envelope and alpha<=beta/8 pay each
source overshoot by C alpha on the SAME law P^r.

## AFR2. The rescaled receiver inequality and finite core hole

For J_R(w)=j_0(R+|w|)^(-d-sigma), R>=1,

    integral J_R = C_J R^(-sigma),
    J_R(w) <= j_0 |w|^(-d-sigma).

If |y|<=R then R+|y-v|<=2R+|v|, proving the uniform lower bound
J_R(y-v)>=c R^(-d-sigma)a_R(v). Since i is a bit and the receiving
field is clipped into [0,1], its absolute deficit commutes with the
normalized B_R average. This proves FSR6 at every source v, without
a compact-source restriction.

The even-pair identity FSR7 was independently reconstructed as follows.
Write c=clip U, o=|U-c|, and e_i=1-2i. Then
|c-i|=i+e_i c. Replace the two receiving c values by their raw U
values with errors bounded by their overshoots, use
U(v+w)+U(v-w)=2U(v)+delta_w^2 U(v), and bound the signed curvature
by its absolute value. Replacing the raw source by c costs o(v).
Integrating against the even J_R yields precisely FSR7, with its
factor 1/2 in the curvature term and its full receiving overshoot.

Outside the core, J_R<=j_0 nu permits FSR4 to pay the curvature by
C Delta_r. Inside the core, the clipped values and the three actual
overshoots bound the paired increment by the expression in FSR8.
The expectation of those overshoots is uniformly bounded for |w|<=1,
and J_R<=C R^(-d-sigma). Hence the uncharged core contributes only
C r^d R^(-d-sigma). Multiplication by the receiver normalization
R^sigma produces exactly C(r/R)^d. No integral of the singular
stable density over |w|<=r has been discarded or bounded by a finite
constant.

## AFR3. Complete true receiving tail

For the full receiving overshoot, w=Ry gives the probability-type
shape (1+|y|)^(-d-sigma) times R^(-sigma). The deterministic inequality

    2+|z+(0,Ry)| <= (2+|z|)R(1+|y|)

splits the range envelope into source, receiver and scale factors.
The phase beta moment pays the source power and logarithm uniformly
for alpha<=beta/8. The y power and logarithm are uniformly integrable
for alpha<=sigma/4. The resulting bound is exactly

    C alpha R^(alpha-sigma)[1+log(2+R)].

After receiver normalization the factor is
C alpha R^alpha[1+log(2+R)], which is at most C_sigma alpha R^sigma
uniformly for R>=1. Since Delta_r>=alpha, it is absorbed into
C R^sigma Delta_r. This explicitly includes the entire true exterior
velocity field, rather than a fixed receiver-ball approximation.

Combining the source fidelity, transferred coarse curvature, core
volume and true tail proves FSR10 on P^r with constants independent
of alpha,r,R. The resulting statement is a time-integrated weighted
spatial deficit. It does not assert endpoint curvature control.

## AFR4. Weighted actual endpoint component and time integration

I read OJC in full and independently reconstructed its additive
one-jump endpoint component in the OAI audit. Requiring the independent
additive remainder to satisfy sup|R_v|<=1/s keeps probability at least
1/2, gives |R_x|<=1, and leaves the one-jump spatial inverse map and
density unchanged. On that component the selected jump has size at
most C/s and the incoming velocity is compact, so |V_T|<=C_v/s.

The literal common-feedback law has an independent potential clock
of rate M_r. Conditioning on no POTENTIAL proposal in the last
interval of length s_r=c_0/(1+M_r) costs at most a structural factor
and leaves the additive baseline independent. Uniform upper moments
put a fixed mass of each actual tag prefix in the same compact set
at T-s_r, uniformly for every deterministic T in [T_-,T_+]. Thus
the spatial projection of each tag has the claimed common component,
and that component is supported where |V_T|<=C_v/s_r.

With R_r=K/s_r, the weight a_(R_r)(V_T) is bounded below there by a
fixed positive number. Each weighted tag-conditioned spatial measure
therefore dominates the same measure on the fixed ball D. Summing
the two bit deficits gives FSR13 for ANY common spatial readout,
including m_(alpha,R_r)(T,.). No full-phase density is needed.

This lower bound holds at every deterministic T in the nondegenerate
fixed terminal interval. Integrating T first and then applying the
time-integrated upper bound FSR10 gives FSR14. This ordering correctly
matches the two measures and avoids inserting an integrated curvature
budget at a specially chosen endpoint.

## AFR5. Exponent and exact unresolved premise

For sufficiently small r, s_r is comparable with r^sigma and R_r
with r^(-sigma). The three terms in FSR14 have respective powers

    R_r^sigma Delta_r ~ r^(-sigma^2) Delta_r,
    (r/R_r)^d ~ r^(d(1+sigma)),
    s_r^(1+sigma) ~ r^(sigma(1+sigma)).

The finite core-hole term is absorbable when d>sigma. This includes
every d>=2 in the target range 0<sigma<2 and yields

    alpha+H_r >= c r^(sigma+2sigma^2).

For d=1, OJC's already established full-phase estimate has the stronger
exponent sigma(1+sigma); FSR accurately keeps that comparison distinct.
The new all-dimensional spatial bridge does not prove the smallness
of H_r on Q^r. To turn this route into a contradiction one would still
need a sequence r_alpha tending to zero with the stated classical
and true-source interface and
alpha+H_(r_alpha)=o(r_alpha^(sigma+2sigma^2)) in d>=2.
The continuous MRP limit alone does not provide that interface or
response estimate.

Exact dependencies independently checked during this window:
FCS `2a9c626655b5929c81a4107d760de85779d94f20`, audited in
`comm_audit_finite_core_source_gate.md`,
`9c4857f00eee6855b6c6e1dd2c612f2187c04420`;
OJC `666f7db8ca258d4d48e317c5272a918585fd1b8a`;
UCT `1efa64a567829cba3b575c59c958dcdd58a5fbd6`;
AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`.
The main unrestricted mathematical target remains open.
