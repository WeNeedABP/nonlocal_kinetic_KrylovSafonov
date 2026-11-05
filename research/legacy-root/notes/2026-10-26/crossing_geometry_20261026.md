# Fixed-age scalar crossing with all original jumps retained

Date: 2026-10-26. Author: `/root/crossing_geometry`.
Status: written auxiliary proof; author checked. Independent review pending.
The unrestricted target in `launch_message.txt` remains unresolved.

## CG1. Scope and actual-law hypotheses

Write sigma=2s in (0,2). This note proves the positive-success geometry
needed by SRE3 for **one spatial dimension**, on a precisely specified
three-reset steering law with a fixed positive observation age. It does
not prove spatial translation regularity of the records. In d>1 a scalar
projection crossing is not simultaneous closeness of the full positions.

Use backward kinetic time r: physical time is t_star-r and

    dX_i/dr = -V_i,    i=0,1.

The original velocity jump compensator, while the path is alive, is

    k_i(r,w) dw dr,
    lambda |w|^(-1-sigma) <= k_i(r,w)
                              <= Lambda |w|^(-1-sigma),
    k_i(r,w)=k_i(r,-w).

The coefficients may be arbitrary predictable functions of the current
pair history; original jumps of the two coordinates have no simultaneous
jumps. For the PDE reference law they are independent before controls.
Assume an actual law realizing this compensator and its usual compensated
small-jump martingales. This is an actual-law lemma, not a construction of
the measurable-kernel martingale problem. Cutoff implementation is stated
in CG7; all probability bounds are uniform in a sufficiently small cutoff.

Initially t_star>=1/2, |x_i|<=1/2, |v_i|<=1/2, and

    |x_0-x_1| <= h/8.

Stop at time T=40h or first exit from |X_i|<3/4, |V_i|<3/4, retaining an
exit-triggering jump. Choose T<=1/8. All reset marks used below lie in
(-3/4,3/4), so the reset itself is admitted. Probabilities and martingales
may equivalently be constructed under an arbitrary structural extension
of the coefficients and then stopped. No PDE outside the comparison
cylinder is used.

## CG2. Three sequential stages and the noise event

Set a=1/2 and e=1/64. Let H_0,H_-,H_+ be probability densities supported,
respectively, in [-e,e], [-a-e,-a+e], [a-e,a+e], each bounded by 1/(2e)
(uniform densities suffice). There are three nonoverlapping stages:

| Stage | Time interval | Coordinate | Receiving density |
|---|---|---|---|
| 1 | [0,h] | 1 | H_0 |
| 2 | [h,2h] | 0 | H_- |
| 3 | [12h,13h] | 0 | H_+ |

During a stage, add qH(u)du until that stage's first tagged reset, then
disable it. Set q=log(24)/h. There are at most three preliminary tags.
Their intervals are deterministic and disjoint; stage 3 is not activated
earlier even if the preceding stages finish early. Every original jump
kernel stays active throughout. Denote this preliminary controlled law R.

Let N_i^big count original jumps of size |w|>e, including a stopping
jump, and let M_i be the original compensated |w|<=e martingale, stopped
at the common stop. Increment evenness cancels the compensation drift
on each symmetric annulus. The original velocity equals its initial
value plus M_i, its original big jumps, and the tagged-reset increments.
Thus the reset law has not conditioned out or replaced residual noise.

The compensator bounds give

    E sum_i N_i^big <= (4 Lambda/sigma) T e^(-sigma),
    E [M_i]_T <= (2 Lambda/(2-sigma)) T e^(2-sigma).

The L2 maximal inequality and a union bound imply

    R(E_noise^c) <= C_noise T,
    C_noise = Lambda e^(-sigma) [4/sigma+16/(2-sigma)],

where E_noise is the event that neither coordinate has an original big
jump and sup_{r<=T}|M_i(r)|<=e for both coordinates. Choose

    T = min(1/8, 1/(8 C_noise)),    h=T/40.

Then R(E_noise)>=7/8. Bounds remain valid if the original jumps are
predictably coupled, because they use only the individual compensators.

On E_noise, before its first reset a coordinate has |V_i|<=1/2+e. After
its most recent reset to u, it has

    V_i(r)=u+M_i(r)-M_i(theta),

until the next reset. Hence all velocities have |V_i|<=a+3e=35/64<3/4,
regardless of whether the proposed stages actually fire. Furthermore

    |X_i(r)| <= 1/2+(35/64)T <3/4.

Consequently the common domain stop cannot occur on E_noise; this also
handles hypothetical first exits, since the stopped martingale includes
the exit jump and yields the same strict bounds. Physical time remains
positive because t_star-T>=3/8.

One can realize the added stages with independent rate-q proposal clocks,
leaving the original residual construction unchanged. On E_noise the
whole stage intervals are alive. Let E_tags be the event that each of the
three proposal clocks rings in its assigned length-h interval. Then

    R(E_tags^c) <= 3 exp(-qh)=1/8.

This assertion does not condition the small-jump martingale on future
clocks, and does not assert independence between E_noise and E_tags. The
union bound suffices:

    R(E_good) >=3/4,    E_good=E_noise intersect E_tags.       (CG2.1)

For a stopped construction the unused proposal clocks can be supplied
on the whole deterministic intervals; on E_noise all their first rings
are effective. They are only a realization of the same added intensities.

## CG3. Explicit crossing inequalities after a fixed positive age

Let Y=X_0-X_1 and W=V_0-V_1, so Y'=-W almost everywhere. On E_good:

* On [0,2h], |W|<=35/32.
* On [2h,12h], both initial stages have fired and
  W belongs to [-19/32,-13/32], so Y'>=13/32.
* On [12h,13h], |W|<=19/32: stage 3 can switch the sign once,
  but both the old and new first velocities stay within 3e of +/-a.
* On [13h,40h], stage 3 has fired and W belongs to [13/32,19/32].

The first three bounds and |Y(0)|<=h/8 give, at the deterministic gate
g=13h,

    Y(g) >= -h/8-(35/32)2h+(13/32)10h-(19/32)h
           =37h/32,
    Y(g) <= h/8+(35/32)2h+(19/32)11h
           =283h/32.

The final interval has length 27h, whence

    Y(T) <=283h/32-(13/32)27h=-17h/8.                (CG3.1)

Thus, for every 0<l<=h, the same good event yields a strictly monotone
traversal of the whole strip [-l,l] **after age g=13h**, with

    13/32 <= |W| <=19/32.                            (CG3.2)

The initial relative position can have either sign. No choice of its
sign, transversality assumption at the initial time, or early observation
is hidden in the argument. The opening stage first creates a known
positive separation, and the final stage reverses it before the gate.

## CG4. Direct success bound without a second-moment assumption

Let p be any fixed real exponent (in applications p>=0), and let eta_l
be a nonnegative density of total mass one supported in [-l,l], with
||eta_l||_infinity<=C_eta/l. Symmetry of eta_l is unnecessary because
CG3 traverses its entire support. Define on the preliminary R path

    A_l = kappa integral_g^T 1_alive eta_l(Y_r)|W_r|^p dr.

On E_good, Y is absolutely continuous and bi-Lipschitz on [g,T]. Its
inverse change of variables is therefore valid, with derivative -1/W
almost everywhere. Consequently

    A_l = kappa integral_{Y(T)}^{Y(g)}
                    eta_l(y)|W(r(y))|^(p-1)dy
         >= kappa c_p,
    c_p=min{(13/32)^(p-1),(19/32)^(p-1)}>0.           (CG4.1)

Now add a fourth, final reset to coordinate 0, only after g and until
its first tag, with receiving density H supported in [-1/2,1/2]:

    j_l(r,u)=1_no_final_tag kappa eta_l(Y_r)|W_r|^p H(u).

For p<0 impose a harmless bounded cutoff away from W=0 outside the good
event; for the SRE application p>=0 and bounded source velocities already
bound the rate. Stop the final observation at its first tag, domain exit,
or T. Call the resulting actual law Q_l. The usual first-tag Cox formula
is relative to R, which includes all three preliminary controls:

    Q_l(success)=E_R[1-exp(-A_l)]
       >= (3/4)[1-exp(-kappa c_p)] =: c_success>0.    (CG4.2)

The formula does not use an auxiliary reference-tag stopping time. Prior
to the final tag Q_l has exactly the preliminary R dynamics plus killing
at the displayed hazard; every original jump remains present. The final
tag is retained. It occurs at a common physical clock, with a fresh U,
and |X_0-X_1|<=l. This is precisely the same-record geometry required by
the final-strip construction.

In particular, **no bound on E_R A_l^2 is needed**. The sufficient
Paley--Zygmund interface SRE3.5 is replaced by an explicit positive-event
lower bound. An upper crossing moment may be useful elsewhere, but is
not load-bearing for CG4.2.

## CG5. Entropy and common-receiving-velocity compatibility

Before the stop |v|<=3/4 and all preliminary receiving marks satisfy
|u|<=33/64. Thus |u-v|<3/2 and the full lower bound gives

    j_pre/K <= M_pre
       := q (2e)^(-1) lambda^(-1) (3/2)^(1+sigma).

The final bounded source and receiving ranges give j_l/K<=C/l, where C
depends only on the displayed structural parameters, kappa,p,C_eta,
and ||H||_infinity. There is at most one active added stage, with three
preliminary tags and one final tag. BCE2 therefore gives, relative to the
two original reference laws with the compatible auxiliary marks,

    H(Q_l|P) <=3 log(1+M_pre)+log(1+C/l).             (CG5.1)

The independent-clock realization used for probability estimates and the
compatible-mark realization used for this entropy calculation have the
same Q_l tagged jump intensities and state law. The entropy comparison
uses the augmented reference construction from SRE/BCE; it does not
introduce under Q a tag that is absent from the reference path space.

Both PDE gap processes have the BCE maximal-gap and actual-energy bounds
with b=O((1+log(1/l))/log(1/delta)), as delta tends to zero at the usual
near-extremal scale. Coordinate 1 has only one preliminary reset and no
final reset. Its original-K square identity gives an O(b+eta T) budget.
The final tagged receiving mark has density H and intensity <=C/l, so
the SRE6 compensator proof gives

    E_Q[1_success |f(S,X_1,U)-f(S,X_1,V_1)|^2]
                          <= C(b+eta T)/l.          (CG5.2)

For L=log(1/delta), take l=L^(-a0), 0<a0<1, once l<=h. Then
b=O(log L/L), b/l tends to zero, and all common-U near-extremal errors
vanish while c_success stays fixed. Constants in preliminary stages are
independent of l and delta. This supplies the previously missing scalar
success geometry for this controlled protocol. Spatial translation of
the SAME gated records is still unproved; CG5 is not a Holder estimate.

## CG6. What does and does not extend to higher dimension

The noise estimates and fixed finite-stage steering extend to vectors,
with dimension-dependent constants. Choosing the resets near +/-a e_1
gives monotone crossing of the scalar coordinate Y dot e_1. It only
ensures |(X_0-X_1) dot e_1|<=l at observation. The transverse components
have fixed-scale residual fluctuations and are not forced into B_l.
Thus it would be invalid to substitute this scalar crossing into an
all-dimensional estimate requiring |X_0-X_1|<=l. Full positional
matching in d>1 requires an additional argument or a different protocol.

## CG7. Symmetric microscopic truncation

For a jump cutoff epsilon_cut<e, the same noise proof applies with the
small martingale integrating epsilon_cut<|w|<=e; its quadratic variation
only decreases. An added density cannot put mass on forbidden reference
jumps |u-v|<=epsilon_cut. For the preliminary stage replace H by

    H_{v,cut}(u)=H(u)1_{|u-v|>epsilon_cut}/Z(v),
    Z(v)=integral H(u)1_{|u-v|>epsilon_cut}du.

If 2 epsilon_cut ||H||_infinity<=1/2, then Z>=1/2 and the density is
bounded by 2||H||_infinity, has the same landing support, and retains
total stage rate q. All CG2--CG4 constants and bounds are unchanged.
Use the same normalized truncation for the final receiving density.
Its total final hazard remains kappa eta_l(Y)|W|^p and its mark density,
although now prehistory dependent, is bounded by 2||H||_infinity.
The common-U comparison only uses that conditional density bound and
the original lower bound on its admitted marks. Its proof still gives
CG5.2 with a doubled structural constant. For comparison with coordinate
1, also exclude |u-V_1|<=epsilon_cut in the final density; the excluded
mass is at most 4 epsilon_cut||H||_infinity, so normalization is uniformly
bounded if that is <=1/2. Its marks are then admitted for both original
cutoff energy kernels. No extra reset of coordinate 1 is inserted.

The cutoff source consistency of the PDE and passage to the desired
classical solution remain the separate target interface already recorded
in the repository. This note provides uniform geometry and entropy
constants for that interface; it does not assert an unproved convergence
or martingale-problem uniqueness theorem.
