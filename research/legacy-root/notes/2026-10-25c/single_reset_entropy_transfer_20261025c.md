# One-reset entropy transfer at approximate actual crossings

Date: 2026-10-26. Author: /root/solution_overlap.
Status: auxiliary lemma, author checked; independent review requested.
The unrestricted target remains unresolved.

This supplements CLR's bounded likelihood method and PTM's continuous
pressure-trace sampling. It retains every original jump. An added reset
may have a very large finite rate, but is disabled after its first tag.
The entropy cost is logarithmic in the pointwise rate ratio, rather than
an exponential second-moment cost. Exact spatial matching is still open.

## SRE1. Exact path entropy for one tagged reset

Let P be an actual stopped original jump law with kernel K. Add a
predictable nonnegative kernel j, with finite total rate, and suppose

    0<=j/K<=M<infinity.

Use the compatible marked construction from RCE: under P, the original
jump measure has intensity K dw dtheta, theta uniform in [0,1]; under Q
its intensity is (K+j) dw dtheta. A current jump is tagged if

    theta<=j/(K+j).

The current auxiliary mark is uniform given the pre-jump history. Under Q
the tagged jump intensity is exactly j and the untagged intensity is K.
Set j=0 after the first tag, and also after the common comparison stop.
The flag is the same predictable path functional under both laws; an
independent tag absent from P is not introduced. Assume a finite horizon
and bounded total j rate, as will hold for every fixed strip width below.
The usual localized likelihood formula then gives

    H(Q|P)
      =E_Q integral [(K+j) log(1+j/K)-j] dw dt.          (SRE1.1)

For r>=0,

    (1+r)log(1+r)-r <= r log(1+r).

The tag compensator and the fact that at most one tag occurs imply

    E_Q integral j dw dt = E_Q N_tag <=1.

Consequently the exact useful estimate is

    H(Q|P)<=log(1+M).                                 (SRE1.2)

It holds for the augmented path laws, including the stopping and tag
record. Original residual jumps continue before and after the tag.
Localization followed by the displayed finite entropy bound justifies
the formula when the original kernel has infinite jump activity.

## SRE2. Bounded near-extremal quantities transfer logarithmically

For any path variable 0<=G<=1 with E_P G<=delta<1, the entropy variational
inequality gives, for b>0,

    b E_Q G <= H(Q|P)+log E_P exp(bG)
             <= H(Q|P)+log(1+delta(exp(b)-1)).

The last step uses exp(bg)<=1+g(exp(b)-1) on [0,1]. Choose
b=log(1/delta). Then

    E_Q G <= min(1,[log(1+M)+log2]/log(1/delta)).       (SRE2.1)

By itself this is a bounded-value transfer, not an unbounded Gamma-energy
transfer. SRE5 uses the additional PDE and one-reset structure to recover
an actual energy bound; no exponential integrability of Gamma is assumed.

For a normalized solution 0<=f<=1, let g=f at a low starting point or
g=1-f at a high starting point. If the original backward comparison has
generator -partial_s-v partial_x+L_K, the source bound and optional
stopping give

    E_P g(tau,Z_tau)<=epsilon+eta T                   (SRE2.2)

for every bounded stopping time tau, with the actual stopped state and
the stopping jump included. Auxiliary marks and an independent second
original path may be included in the filtration. Take tau to be the
first tagged reset or the comparison endpoint. Combining SRE2.1--2
controls the actual incoming value after the added tagged reset under Q.
For an approximating generator, eta must include its actual consistency
error on this solution; an unchanged original source bound is not assumed.

The argument applies simultaneously to two original paths on the same
physical clock. For their low/high gaps g_0,g_1, take
G=(g_0(tau)+g_1(tau))/2. If both original stopped expectations are at most
delta, the sum of the two Q expectations is at most twice SRE2.1. The
added reset may affect only the first path; both path variables are
transferred under the same joint likelihood.

## SRE3. Actual thin-strip reset observation

Consider two independent original stopped kinetic paths on a common
physical clock, with bounded source velocities. Let eta_l>=0 be supported
in [-l,l], integral one, and ||eta_l||_infinity<=C_eta/l. Define the raw
hazard on the untagged original pair path, up to its domain/time stop, by

    hbar_l(t)=kappa eta_l(X_0-X_1)|V_0-V_1|^p,
    j_l(t,v,u)=1_no_previous_tag hbar_l(t) H(u).       (SRE3.1)

where H is a bounded probability density on a fixed admitted receiving
interval. Stop rules must admit every current H mark, as in PWR; the first
tag itself is retained. The raw hazard and domain/time stop do not use the
auxiliary reference tagging flag. The original
stable lower bound on the bounded source/receiving range gives

    total_rate(j_l)<=C/l,       j_l/K<=C/l.            (SRE3.2)

All constants here may depend on the fixed kappa, velocity boxes and
kernel ellipticity. For each l>0 this is an actual finite-rate addition.
At its first tag S, conditional on the pre-tag history, the new velocity
U has density H, and

    |X_0(S)-X_1(S)|<=l.                               (SRE3.3)

The original-path Cox formula gives the success probability

    Q_l(tag before stop)=E_P[1-exp(-A_l)],
    A_l=integral hbar_l(t)dt                          (SRE3.4)

on the original unmarked pair path up to its domain/time stop. In
particular A_l is not truncated at the auxiliary P-tag time.

This formula concerns the first tag only; original K remains active in
the pre-tag path. For example, if E_P A_l>=a>0 and E_P A_l^2<=B uniformly,
Paley--Zygmund gives

    Q_l(success)>=(a^2/(4B))(1-exp(-a/2))>0.           (SRE3.5)

These moment assumptions are an explicit geometric interface. PTM gives
the upper-moment side under its conditional FDC hypotheses; a uniform
crossing event can supply the lower side. They are not inferred merely
from bounded velocity.

Combining SRE2 with SRE3.2 gives the actual successful incoming/outgoing
label estimate

    E_Q_l[1_success { f(S,X_0(S),U)
                      +1-f(S,X_1(S),V_1(S)) }]
          <=2[log(1+C/l)+log2]/log(1/delta),           (SRE3.6)

for a low first path and high second path. This keeps the real physical
clock, both actual positions, all residual jumps, and the fresh incoming
mark. Under the success lower bound, division by its fixed probability
also controls the conditional successful observation.

## SRE4. Exact gain and exact remaining obstruction

If delta tends to zero and

    log(1/l_delta)=o(log(1/delta)),

then SRE3.6 tends to zero although l_delta tends to zero. For example,
l_delta=exp(-sqrt(log(1/delta))) works. Thus an actual near-crossing reset
can preserve both incoming and outgoing near-extremal labels at shrinking
strip width without a bounded likelihood cap.

This does NOT give an exact crossing trace. A sequence of classical
solutions has no proved uniform spatial modulus at this scale; the two
positions in SRE3.6 may not be identified. SRE6 below supplies a separate
energy comparison at the second position because that coordinate's
generator is unchanged; this still does not equate the two positions. The
Poisson obstruction in PTM remains consistent: when an original event
has probability delta comparable to l, concentrating Q on that event
costs entropy comparable to log(1/delta), so SRE2.1 need not be small.

The new executable interface is to combine SRE3.6 with a justified
source-specific comparison of solution values across the actual strip,
at a width whose logarithm is negligible compared with log(1/delta).
Choosing l after an uncontrolled derivative norm, or replacing X_0 by
X_1 by continuity without such a bound, does not complete that step.

## SRE5. The one-reset structure also pays actual solution energy

There is a stronger consequence for the normalized PDE gap g=f or 1-f.
Under the original stopped law write its drift as b with |b|<=eta, and
assume g(0)<=epsilon. Let delta=epsilon+eta T<1 and

    G_star=sup_{0<=r<=T} g(r wedge tau,Z_{r wedge tau}).

The process g(r wedge tau)+eta(T-r wedge tau) is a nonnegative
supermartingale under P, initially at most delta. Its maximal inequality
gives P(G_star>=a)<=min(1,delta/a), and hence

    E_P G_star<=d_delta:=delta(1+log(1/delta)).         (SRE5.1)

For d_delta<1, SRE2 applied to G_star yields

    E_Q G_star <= b_delta,M
       :=min(1,[log(1+M)+log2]/log(1/d_delta)).         (SRE5.2)

This controls the pre-tag value as well as the post-tag value: left
limits are bounded by the path supremum. It avoids applying optional
stopping directly to a pre-jump value at an inaccessible tag time.

For the actual Q law, split its original K jumps from the at-most-one
tagged jump. The stopped square identity is exactly

    E_Q g_tau^2-g_0^2
      =2 E_Q integral g b dt + E_Q integral Gamma_K(g)dt
        + E_Q sum_tag [g_after^2-g_before^2].          (SRE5.3)

The tag sum has at most one term, including a tag at the terminal stop.
Since 0<=g<=1, both terminal square and pre-tag square are bounded by
G_star. Thus

    E_Q integral Gamma_K(g)dt <=2 b_delta,M+2 eta T.

The tagged compensator also gives

    E_Q integral Gamma_j(g)dt
      =E_Q sum_tag (g_after-g_before)^2
      <=E_Q G_star^2<=b_delta,M.

Consequently, on the same actual law with all original residual jumps,

    E_Q integral Gamma_(K+j)(f)dt
                        <=3 b_delta,M+2 eta T.       (SRE5.4)

The derivation can first be localized and then passed by nonnegativity;
bounded values and the single tag control the right-hand side. For the
second, unreset path in the joint-law construction the same supremum
argument applies, and its square identity has no tagged-jump term.

In particular, if M<=C/l_delta and log(1/l_delta)=o(log(1/delta)), both
actual endpoint gaps and actual total solution energy tend to zero.
This by itself does not pay energy at a different position or identify the
two positions in SRE3.6. The remaining spatial comparison in SRE4 is
unchanged by the additional common-velocity comparison below.

## SRE6. The unchanged second coordinate pays the same receiving velocity

In the pair construction only the first coordinate receives the added
reset. The second coordinate retains its original generator under Q,
even though the first-coordinate reset intensity depends on both paths.
Consequently its own optional-stopping and square identities directly
give, for its high gap g_1=1-f,

    E_Q g_1(tau)<=epsilon+eta T=delta,
    E_Q integral Gamma_K(f)(S,X_1,V_1)dt
                          <=epsilon+3 eta T<=3delta. (SRE6.1)

No entropy loss is needed for this coordinate. The common pair stop is
allowed, and the tag leaves the second coordinate unchanged.

On the bounded pre-stop velocity and receiving ranges, H(u)<=C K_1(V_1,u).
At the actual first tag its receiving law is H, and hbar_l<=C/l. Its
marked compensator therefore gives the exact comparison

    E_Q[1_success |f(S,X_1,U)-f(S,X_1,V_1)|^2]
      =E_Q integral 1_no_tag hbar_l
           integral H(u)|f(S,X_1,u)-f(S,X_1,V_1)|^2 du dt
      <=(C/l) E_Q integral Gamma_K(f)(S,X_1,V_1)dt
      <=C delta/l.                                   (SRE6.2)

The incoming U is the actual first-coordinate reset mark. No simultaneous
common-U jump of the two coordinates is inserted into an independent
reference law, and no independence of U from the whole future is used.

Let b0=[log(1+C/l)+log2]/log(1/delta). The first-coordinate bounded-gap
transfer, the unchanged second-coordinate gap, and Cauchy--Schwarz give

    E_Q[1_success { f(S,X_0,U)+1-f(S,X_1,U) }]
                         <=b0+delta+C sqrt(delta/l). (SRE6.3)

This is a common physical clock and exactly the same receiving velocity;
only the two positions differ, by at most l. Under the success lower
bound c_success from SRE3.5, it also gives

    E_Q[1_success {f(S,X_1,U)-f(S,X_0,U)}]
                 >=c_success-b0-delta-C sqrt(delta/l). (SRE6.4)

If log(1/l_delta)=o(log(1/delta)), then delta/l_delta tends to zero and
the error vanishes. A uniform upper translation estimate for the SAME
actual reset-observation measure would now yield a contradiction. Such
an estimate is not established here; ordinary pointwise continuity of
each individual classical solution does not give a uniform estimate for
this sequence of actual measures and solutions.
