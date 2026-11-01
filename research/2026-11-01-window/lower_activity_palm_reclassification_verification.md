# Bare Palm responses are paid by fresh-category reclassification on strips

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: independent reconstruction of `/root`'s retained-category energy
probe. This uses RSG's fresh-seed construction on ONE original adapted
law. It gives fixed-terminal and age-averaged estimates; PRV6 then uses the
actual bounded source-rate structure to obtain a fixed moving-lag bound.
The complete physical-current gate is not asserted.

## PRV1. Necessary conventions

Let the original unmarked physical path AND its original control be
sampled before new category seeds are added. Its predictable row is K.
It may depend on its complete original history. It does not use these
new seeds. Choose disjoint fresh channels

    A density a(w), B joint density J(dq,dw),
    j(dw)=integral J(dq,dw), rest density r=K-a-j,
    j(w)<=C_0 r(w)                                  (PRV1)

pointwise at actual predictable histories. The A channel is finite;
B can have infinite small-mark activity. Several finite A channels
may be included by replacing a by their sum. Their rates and all
accepted birth weights remain bounded.

The terminal payoff consists of actual accepted A births and their
count weights. Its acceptance rule may use the original physical/control
history and A past, but it must be INVARIANT under reclassifying a B
mark as REST. In particular the repository's deterministic carrier
acceptances and the proposed global auxiliary acceptance satisfy this.
The original row, A counts, W weights and accepted births are unchanged
by a B/REST swap of one mark. An acceptance that directly reads the
B/REST label would require an additional argument and is not covered.

Use the COMPLETE B q-clock as a label; physical B marks may either be
kept or integrated as appropriate. RSG provides the conditional remaining
compensators. Past fresh B labels convey no additional future information
given the complete original physical/control history and A history:
their conditional probabilities are functions of that original past,
and their seeds are independent of the original future and later seeds.
This remains true after the future B clock is conditioned on. A past q
label conditional on its physical mark has the fixed law J(dq|w), so it
also supplies no extra future information after that full posthistory.

## PRV2. The exact nonpredictable reclassification identity

Let C be the full B clock, and let F be ANY nonnegative measurable
functional of the complete original path/control, all A labels, a
current physical jump (s,w,q), and the B clock with that current point
absent. It may depend on the physical future. Then

    E sum_(B jumps j) F(P,A,s_j,w_j,q_j,C\{j})
      =E sum_(REST jumps j) integral J(dq|w_j)
            [j(w_j)/r_j(w_j)] F(P,A,s_j,w_j,q,C).     (PRV2)

The ratio is assigned zero on irrelevant zero-density locations. This
identity is NOT a compensation formula with a future-dependent test.
Condition on the complete original unmarked path/control and all the
category seeds except that of the displayed jump. In both alternatives
that jump is not A, so all A data and the argument clock with the point
absent are identical. Its B probability times its conditional q law is
J(dq,w)/K(w); its REST probability times the displayed factor is the
same quantity. This proves the identity for each enumerated nonzero
jump, then for sums by Tonelli. Finite-cylinder approximation gives
arbitrary full-clock measurable F, including an infinite B clock.
The bounded ratio in PRV1 yields the corresponding inequality by C_0.

This identity is exactly what permits the ACTUAL postjump hidden update
and all later row response to be retained. No state-only Markov value
or independently continued Palm path is introduced.

## PRV3. One fixed-clock future-birth potential

Fix terminal t and let H_s^C be the original physical/control history,
past A information, and complete B clock. Let R_s^{t,C} be the conditional
value of A births after s contributing to the normalized recent weight
at t. Write their conditional predictable accepted rate as a_s^acc.
RSG gives 0<=a_s^acc<=a_max uniformly in the clock. Thus

    R_s^{t,C}=E[ integral_s^t h^(-1) exp(-(t-u)/h)
                          a_u^acc du | H_s^C],
    0<=R_s^{t,C}<=a_max(1-exp(-(t-s)/h)).             (PRV3)

Using the future COMPENSATOR here is legitimate; it is the conditional
expectation of the actual future birth sum. On [t-2ell,t], R is a
nonnegative supermartingale potential R=M-D with CONTINUOUS increasing
D_s=integral_(t-2ell)^s h^(-1)exp(-(t-u)/h)a_u^acc du. It is not
necessary to identify D with the discontinuous actual birth count.
Moreover R_t=0 and its uniform cap is

    K_ell=a_max(1-exp(-2ell/h))<=C min(ell/h,1).

The elementary bounded-supermartingale square identity (FPB at p=2)
therefore gives, conditional on almost every complete B clock,

    E[ sum_(t-2ell<s<=t) (Delta R_s^{t,C})^2 | C]
                                               <=K_ell^2. (PRV4)

Its continuous martingale energy, if present, is nonnegative and may
be dropped. Localization and boundedness justify the identity. In
particular PRV4 pays the subset of actual REST jumps. The process
need not be a Markov process in physical phase.

## PRV4. Identify the incoming bare Palm response

At a candidate current B atom (s,q), remove that atom from the retained
clock and call the remaining full clock C. The no-extra-atom incoming
future value is R_(s-)^{t,C}. In the actual B-Palm history, after its
physical endpoint w, the future value is the value of this SAME
conditional potential evaluated at that complete postjump history.
Reclassifying the current B mark as REST leaves this history, A data,
and the remaining full clock C unchanged. The irrelevance of the past
fresh B/q label from PRV1 therefore identifies its difference with

    Delta R_s^{t,C}                                  (PRV5)

on the corresponding REST Campbell history. This equality is meant
on the joint Campbell/Palm sigma fields, using conditional-expectation
versions there. A regular conditional full-history kernel is not needed.
PRV2 transfers null sets, so it does not evaluate an
arbitrary conditional version on an unsupported counterfactual history.

The unchanged incoming history law can be verified explicitly under
the full clock. Apply PRV2 to a nonnegative predictable test of the
incoming history, full C and q, with no dependence on the current w.
The preserved REST compensator in the C-enlarged filtration then
cancels r against J/r and leaves dt J(dq,dw) times the ORDINARY
incoming law; integrating w leaves dt nu_B(dq). This also verifies
the equality for the exact clock-dependent incoming tests needed here.
The old terminal
count weight alpha is independent of the extra B atom and alpha>=1.
After any common observation, let e_q be the projected conditional mean
of the difference PRV5 and let m0 be the observed old density. Jensen
(or contraction of the quadratic perspective under observation) gives

    B_H(M0+e_q||M0)
       <=(1/2) integral e_q^2/m0
       <=(1/2) E_(B-Palm)[(Delta R_s^{t,C})^2].        (PRV6)

Here H uses psi, whose second derivative is at most one. The notation
M0+e_q changes only its recent component. This is exactly the bare
incoming Palm-prior Bregman term in RCI10--11, not the ordinary
endpoint-posterior Bregman term with the impending clock already fixed.

Integrate PRV6 over its true B-Palm time/q measure and the remaining
clock. PRV2 and PRV4 prove for each fixed terminal t

    integral_(t-2ell)^t B_Palm(s,t) ds
                                     <=(C_0/2) K_ell^2. (PRV7)

All terms are nonnegative; finite-band exhaustion is monotone. Thus
PRV7 also proves the required integrability rather than assuming it.
It uses the remaining channel to pay the selected channel's change
of clock configuration. Ordinary boundedness of the future value,
without reclassification and PRV1, would not prove this estimate.

## PRV5. The exact strip scope

PRV7 holds for ONE FIXED terminal t. It does not imply a bound for
B_Palm(s,s+l) at every single l. Integrate t over an interior interval
I and average l in [ell,2ell]. Fubini gives

    (1/ell) integral_I dt integral_ell^(2ell)
                          B_Palm(t-l,t) dl
                  <=C |I| K_ell^2/ell
                  <=C |I| min(ell/h^2,1/ell).        (PRV8)

In particular it is O(1/h) when ell<=h and tends to zero as ell->0
at fixed h. This is compatible with the ordered finite-strip passage;
no pointwise-lag estimate is silently used.

The independent RFS Gaussian-current/heat perturbations are pointwise
in lag and hence remain paid after this age average. Together these
results remove the bare-Palm and Gaussian-response debts identified
in RCI. They do not themselves estimate the remaining actual physical
transport current, identify a source term with the wrong time, or turn
the coefficient-one entropy balance into a strict inequality. Those
terms must be assembled on this SAME retained-category convention.

## PRV6. The actual source-rate structure also pays a fixed moving lag

A further argument proposed by `/root/carrier_packing` strengthens PRV5.
Keep ONE full B clock through a deterministic horizon T. Let B_u denote
the actual accepted A-source rate, so 0<=B_u<=a_max and B is adapted
to the original/A filtration. It is invariant under B/REST relabeling.
Crucially, B_u does not depend on the later chosen terminal t. In the
separable Hilbert space H=L2([0,T],du), define

    M_s=E[B_. | H_s^C].

For almost every clock C this is an H-valued square-integrable Doob
martingale. Its usual cadlag H-valued version has total jump energy

    E[sum_(s<=T)||Delta M_s||_H^2 | C]
       <=E[||B_.||_H^2 | C]<=a_max^2 T.              (PRV9)

A standard proof applies the scalar martingale isometry to finite
orthonormal projections and then uses monotone convergence. Conditional
expectation is a contraction in H; no pointwise source regularity is
required.

For every fixed terminal t, the potential in PRV3 is

    R_s^{t,C}=integral_s^t h^(-1)exp(-(t-u)/h) M_s(u)du.

At a REST jump s and for t>s, its jump is therefore

    Delta R_s^{t,C}=integral_s^t h^(-1)exp(-(t-u)/h)
                                                   Delta M_s(u)du. (PRV10)

This identity uses joint L2 versions; the source at the single time u=s
has zero du mass. For u<s the adapted source is already known, so the
Hilbert martingale has no jump in those coordinates. Cadlag H versions
and continuity of the displayed linear functional justify evaluation
at the actual jump times. Moving t with s does not differentiate t:
PRV10 is evaluated with that terminal held fixed on each side of the
current jump.

For t=s+l, Cauchy--Schwarz and the EXACT kernel norm give

    |Delta R_s^{s+l,C}|^2
       <=[(1-exp(-2l/h))/(2h)] ||Delta M_s||_H^2.     (PRV11)

Thus PRV2 and PRV6 now imply the fixed-lag bound

    integral_0^(T-l) B_Palm(s,s+l)ds
       <=C a_max^2 T (1-exp(-2l/h))/h
       <=C a_max^2 T min(l/h^2,1/h).                 (PRV12)

This is uniform in observation width and needs no age averaging. It
does NOT follow from boundedness of a different potential at every
terminal; it uses the single bounded source-rate process B and its one
Hilbert-valued Doob martingale. The same proof permits any deterministic measurable
choice of terminal t(s) with 0<=t(s)-s<=l, since the Cauchy--Schwarz
bound is pathwise and only the maximal kernel norm is used.

The use of the full horizon clock rather than only its part before t
is harmless here: future B increments after t are independent of the
complete original/A history up to t, and hence of B_u for u<=t. Past
B labels are already recorded in that history, or are irrelevant by
PRV1's fresh-seed factorization. Thus this H-valued representation is
compatible with the moving-future-clock incoming pair used in RCI.

As l decreases at fixed h, PRV12 tends to zero. This pays the bare
incoming Palm-prior Bregman term that RCI11 had isolated. It still does
not by itself pay the full spatial transport current or establish a
strict entropy coefficient; the exact remaining state and source terms
must be assembled without recounting the GHC/RFS Gaussian cancellation.
