# Scoped reconstruction of the uniform affine-phase Holder theorem

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Frozen candidate: `label_rigidity_affine_phase_holder.md`, blob
`f742c497161cc621635c0ddb6ffbe7a2e159e534`.
Verdict: **NO_GAP_FOUND in APH1--4 within the stated one-phase subclass.**

Provenance: the auditor authored the PSH input and independently derived
the phase split before the APH author wrote this candidate. The phase
geometry was communicated between these two agents. This is a complete
reconstruction of a separate agent's frozen write-up, not a blinded or
independent-origin review. The PSH proof itself received the separate
audit `label_rigidity_planar_stationary_audit.md`. The ordinary parabolic
primary source, arXiv:1109.3247v2, Section 2.3 and Theorem 5.1, was opened
and inspected directly during this work. No formal verification is claimed.

## APA1. Recovering the reduced classical problem and its norms

For b!=0, a simultaneous orthogonal rotation of x and v preserves the
isotropic stable bounds and increment evenness. Absorb |b| in the profile
argument. Then q=c t+x_1, c=a/|b|, and the transport derivative is exactly
(c+v_1)F_q. The exact target uses t in [0,1]; the candidate retains this
convention. Its phase interval is therefore (-1,1+c) for c>=0 and
(c-1,1) for c<0, as stated.

For every interior q in this interval, there is an interior (t,x)
representation, and the discarded fiber has positive measure. The
linear change from x_1 to q has Jacobian one. Hence a positive-measure
bad set in (q,v) would pull back to a positive-measure bad set for the
original extremal inequalities. This proves the claimed Fubini transfer.
The same argument transfers the essential global solution bound to the
entire receiving strip I_c x R^d. Clipping there preserves the classical
interior values and changes the original integrals only on allowed null
sets, exactly as in the PSH input.

Fixing an interior representation of q and varying x_1 in a neighborhood
recovers a local C1 q derivative and C2 velocity derivatives of F. Different
representations give the same derivatives because the profile is the same
function. No continuity of the original multiplier is inferred or needed.

## APA2. Uniform bounded-speed geometry and grazing regularity

When |c|<=3/4, the candidate's endpoint calculations are correct:

* c>=0: output q is between c/2-1/2 and c+1/2, at least 1/2 from
  each endpoint -1 and 1+c;
* c<0: output q is between c-1/2 and c/2+1/2, at least 1/2 from
  each endpoint c-1 and 1.

For |v_0|<1/2, the shifted grazing anchor (-c,v_0') has norm at most
sqrt(13)/4. Its positive gap from the unit velocity sphere is uniform in
c and in the output point. The rescaling about this anchor transforms
(c+v_1)partial_q into the exact normalized V_1 partial_Q after multiplying
the equation by R^sigma. The source becomes R^sigma H and the kernel
bounds remain unchanged. Thus the local PSH crossing and full-tail
iteration apply on one common initial radius. This is a valid local use
of its proof, rather than an invalid direct use of PSH1 on a large shifted
velocity output ball.

For A=|c+v_01| small, r=A/16 and q=q_0+(c+v_01)r^sigma tau give the
positive coefficient (c+v_01)/(c+v_1), between 4/5 and 4/3 on |y|<4.
The grazing envelope supplies the amplitude (M+H)A^beta, including the
receiving growth envelope needed to avoid a divergent global normalized
bound. The inherited velocity cutoff has a bounded collision error because
beta<sigma. The ordinary parabolic estimate then has uniform constants.

For A bounded below, A<=5/4 throughout the bounded-speed regime. One
fixed small velocity radius ensures both the coefficient ratio and the
q-time margins are uniform. The pairwise split correctly uses shifted
NORMAL speeds, not the full velocity norm. At distances comparable to
that speed a grazing box contains both points; at smaller distances the
normalized parabolic metric is O(D/A). The beta<=alpha_0 choice gives
A^beta(D/A)^alpha_0<=D^beta. These arguments justify APH2.2.

Finally |q-p|<=|x-y|+(3/4)|t-u| yields the stated Euclidean exponent
beta/(1+sigma). Global boundedness pays pairs beyond a fixed local radius.

## APA3. Uniform large-speed parabolic domain

For |c|>3/4, dividing q by c gives
tau=t+x_1/c and the interval (-1/|c|,1+1/|c|), including when c<0.
Every output tau is larger than 1/2-1/(2|c|), so its distance from the
left endpoint exceeds 1/2+1/(2|c|). A uniform past interval is therefore
available. The shrinking future interval for |c| large is not used.

The exact chain rule is

       (1+v_1/c)G_tau = (c+v_1)F_q.

On |v-v_0|<1/16 with |v_0|<1/2, |v_1|<9/16 and thus
1/4<1+v_1/c<7/4. Division is positive for both signs of c. The resulting
even jump multiplier has bounds (4/7)lambda and 4Lambda, and the source
is at most 4H. This verifies the claimed structural parabolic interface.

A velocity cutoff supported inside the same neighborhood and equal to
one on a smaller neighborhood changes the receiving integral by at most
C M at still smaller bases. Its support is entirely in the classical
velocity domain, which gives the primary theorem's weighted time
continuity as well as continuity of the cut-off extremals. Its a.e.
inequalities consequently hold pointwise. No regularity of uncut receiving
data outside that domain is assumed.

For explicit domain bookkeeping one may choose a structural radius r so
small that 4r<1/16 and r^sigma<1/4. The backward cylinder ending at any
output tau then fits the past margin. For a nearby pair, use the larger
tau as the terminal time and a velocity center whose smaller output ball
contains both points. Making the fixed pair-distance threshold smaller
ensures both lie in the theorem's last-half-time cylinder. Because

       |tau-rho|<=|t-u|+(4/3)|x-y|,

the resulting parabolic estimate gives a structural Euclidean exponent.
If that local threshold is not met, the global bound pays the pair.
All choices are independent of c, its sign and its magnitude.

## APA4. Degenerate phases and exact conclusion

When b=0, spatial independence makes the original equation an ordinary
velocity parabolic extremal sandwich in physical time. Fubini removes
the irrelevant x dependence of the original coefficient, and the same
local cutoff estimate applies on t>1/2. This includes a=0, where the
function is also time independent. There is no division by a in this case.

Taking a common smaller positive exponent from the two regimes proves
the full norm bound, since its supremum part is bounded by M. Constants
depend only on d,sigma,lambda,Lambda. They are uniform over every affine
phase vector (a,b), including phase directions and speeds varying along
a sequence of classical solutions.

This excludes rigid traveling planar counterexample sequences. It does
not extend to arbitrary dependence on two or more independent spacetime
coordinates; no mode decomposition or approximation step establishing
that further extension is present or implied.
