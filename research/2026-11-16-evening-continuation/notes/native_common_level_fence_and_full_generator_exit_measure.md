# A common level fence with its complete actual exit measure

Date: 2026-11-17 UTC. Author: `/root/native_information`.
Identifier: **CLF26**, version 2 (first-exit precision and one-sided scope).
Status: complete stopping and source reduction; independent audit requested.
No communication theorem, Eulerian time compactness, or target closure.

The parent asked whether JKS's postbirth stopping can use one common
threshold rather than two color-dependent domains. It can, provided
that a jump across the threshold is killed even when it lands in the
other component. Initial threshold births and continuous exits must
also be retained. The resulting full-generator equation is exact; it
does not restore a lower bound to the surviving row.

## 1. A common rule, including the component record

Keep NLA v2's unchanged actual natural law, full row Q, immutable bit I,
first-birth record S, literal product source B, and actual bounded
future spatial time-average reward. On the pre-reward interval,

    U(t,Z_t)=E[Y|F_t],       0<=U<=1,
    E[(1+N_(T1))|Y-I|]<=C delta.                         (CLF1)

Fix one structural theta in (0,1). At each receiving start (r,z),
record the component

    J=minus if U(r,z)<theta,
    J=plus  if U(r,z)>theta.

A start with U(r,z)=theta is killed immediately. For a minus start
kill at the first later time U(t,Z_t)>=theta; for a plus start kill
at the first later time U(t,Z_t)<=theta. Use the actual cadlag process
U(t,Z_t), with its natural right-continuous filtration and the usual
first-exit convention. Denote the killing time by kappa_r.

This rule is independent of I. The component J is an additional
immutable record of this particular postbirth experiment. At a later
true reset a NEW experiment receives its own J. It does not inherit
the component or the survival status of an earlier experiment.

This is the direct sum of the two processes killed on leaving
{U<theta} and {U>theta}. It is NOT the ordinary process killed only
on leaving their union {U!=theta}: a jump may overshoot theta without
ever landing on it. Such a jump is an exit in CLF1's construction.
The boundary is moving in physical time and phase through U itself.

At a fixed classical stage the stopped process is well-defined by
ordinary first exits. The actual jump compensator is absolutely
continuous in time, so it has no jumps at predictable stopping times;
the smooth function U of the actual process is quasi-left-continuous.
Consequently exhaustion by inner level domains cannot create an
unrecorded predictable jump away from a boundary approached from
within. One may localize the first exits and use stopped Dynkin
directly, without assigning a boundary rate. No uniform derivative
bound on U is required for any estimate below.

## 2. Conditional probability and wrong initial components

For a minus start and I=0, exit requires the nonnegative martingale
U to reach theta, so conditional Doob gives P(exit)<=U(r,z)/theta.
For a plus start and I=0, the same bound is at least one already.
The threshold start also obeys it. Applying the same argument to
1-U for I=1 gives, in all cases,

    P_(r,z)(kappa_r<=T1 | I)
         <=C_theta |U(r,z)-I|,
    C_theta=max(theta^(-1),(1-theta)^(-1)).           (CLF2)

The event here includes immediate killing at birth. For a receiver
whose component is opposite to its bit, the simpler bound

    1_{J incompatible with I}<=C_theta |U(r,z)-I|    (CLF3)

holds as well. Thus small fidelity controls wrongly assigned births;
the common stopping rule need not inspect I to choose a component.

The full source errors and seed errors are exactly the original ones:

    epsilon_S=E_mu0 |U(S,Z)-I|,
    epsilon_B(t)=E_(B_t)|U(t,Z)-I|,
    int epsilon_B(t)dt+E epsilon_S<=C delta.          (CLF4)

The integrated estimate follows from the true postreset value in
NLA19. It is not an estimate of an instantaneous crossing hazard.

## 3. The complete receiving exit measure

For one stopped continuation define its unnormalized live law
m_t^theta(dz)=P(Z_t in dz,t<kappa_r). At immediate birth killing the
corresponding seed mass is zero. Let E^theta be the positive measure
on spacetime of the actual EXIT STATE:

    E^theta(dt,dz)=P(kappa_r in dt,Z_(kappa_r) in dz).
                                                               (CLF5)

It includes jumps, continuous exits, and any immediate birth exit.
For a jump exit, its state is the POSTJUMP receiver. For a continuous
exit, its U value is theta; its phase state is the actual stopped
state. The total measure has mass at most the left side of CLF2.

For every bounded smooth compactly supported spacetime test phi,
stopped Dynkin gives, with initial atoms written separately if needed,

    d m^theta=A_t^* m^theta dt-E^theta,
    A_t=v dot grad_x+L_Q.                            (CLF6)

One way to verify the sign and the state in CLF6 is to apply Dynkin up
to t wedge kappa_r, then subtract the value of phi at kappa_r from
the stopped process. At a killed jump the stopped process has already
received the jump, so the subtraction is at the receiver. Localization
and bounded convergence pass to the full law. Positive compensation
handles the jump part; the continuous exit part is retained as an
additional positive boundary measure. No rate density is asserted for
that part.

On the minus component the jump part of the sink has kernel

    int 1_{U(t,z_w)>=theta} Q(t,z,w) phi(z_w)nu(dw),

and similarly with <=theta on the plus component. The predictable
live indicator is retained. These jump rates may become large near
the level; only their integrated stopped exit mass is used. The
full even original row and its natural compensated drift remain in
A_t. Deleting the displayed jump marks gives a residual row without
a uniform lower bound, and it does not eliminate the continuous
boundary term.

## 4. Seeded recent mixtures and the original source

Write c=t-S and keep the ORIGINAL ordinary parents mu_c and their
full literal product receivers B_c. For each start use the common
level-fence sub-Markov transition P^theta_(r,t), with its own component
chosen at that start. For t=r this kernel equals the identity off the
threshold and zero on the threshold. Set

    nu_h^theta(c)=e^(-c/h)mu0 P^theta_(S,S+c)
       +int_0^c h^(-1)e^(-(c-r)/h)
                          B_r P^theta_(S+r,S+c)dr.   (CLF7)

The corresponding adapted actual-path weight is JKS9 with
1_{kappa_R>S+c} for this new stopping rule. Every later reset begins
a new experiment even if the path failed an earlier experiment.
Thus 0<=nu_h^theta<=nu_h as colored measures, without conditioning
or renormalizing the physical law.

For c>0 the exact full-generator equation is

    d nu_h^theta
      =A^*nu_h^theta dc+h^(-1)(B_c-nu_h^theta)dc
                        -E_h^theta.                (CLF8)

Here E_h^theta includes the positive age-zero source sink

    h^(-1)1_{U(S+c,z)=theta}B_c(dz)dc,               (CLF9)

as well as all later exits of the seeded continuations. The initial
law is mu0 restricted off the threshold. Equivalently one may retain
the full initial seed and record its threshold atom as an initial
exit measure. B in CLF8 remains the FULL original product source;
discarding CLF9 while claiming that B is unchanged would be false.

The component record is needed to define the separate stopped
continuations, but summing it yields CLF8. No source posterior is
changed to a survivor posterior, and no source law is normalized.

## 5. Quantitative losses and preserved native faces

The same positive-mixture proof as JKS gives

    (nu_h-nu_h^theta)(1)(c)
       <=C_theta[e^(-c/h)epsilon_S
             +int_0^c h^(-1)e^(-(c-r)/h)epsilon_B(r)dr].
                                                               (CLF10)

After unchanged original-birth averaging this implies

    int_0^A ||nu_h-nu_h^theta||_TV dc<=C_theta delta,
    sup_c ||nu_h-nu_h^theta||_TV<=C_theta delta(1+h^-1),
    E_h^theta([0,A] times phase)<=C_theta delta(1+h^-1).
                                                               (CLF11)

The last line follows by weighting each positive complete exit-time
measure by the exponential recent kernel, bounded by 1/h. Its atom
at age zero is included. The seed exit measure has weight at most
one. This argument treats singular continuous hitting-time laws and
jump laws together, and never evaluates a fresh boundary density.

The original coarse seed now loses O(delta) threshold mass. At a
later fixed coarse time its loss is O(delta/h), as in ABF. Homogeneous
optimized bounded-loss risks change by at most a structural multiple
of the removed mass. Their positive coarse face is therefore retained
on JSG's polynomial schedule. The SAME original spatial classifier
has a no-larger nonnegative fine loss on the submeasure, so its native
integrated fine budget is preserved. Incorrect initial components
have mass bounded by the same birth-error convolution through CLF3.

On a reversed focal characteristic the complete exit term in any
bounded envelope-risk ledger is the PLUS receiving exit-loss. Its
absolute integral is O(delta/h). Initial threshold loss is treated
at the coarse boundary. With h=delta^b, b<1/4, and the JSG
amplification at most delta^(-eta), eta<1/2, both are paid by a
positive power of delta. The product source and its unsigned old-
parent transport term remain present.

## 6. The exact communication obligation left by this reduction

An ordinary ONE-SIDED common domain cannot preserve both colors.
For example its color-one seed mass in {U<theta} is at most
epsilon_(S,1)/(1-theta), and its integrated color-one product births
obey the analogous bound. Thus killing all states outside that one
component destroys the positive two-color coarse face. The direct
sum and its component record in Section 1 are substantive requirements.

Every surviving continuation stays in its initial threshold component;
continuous passages, landing on the fence, and jump overshoots have
all been removed. This strengthens JKS's removal of only fixed-gap
jumps. It does not give a uniform communicating kernel between the
two surviving components: the transitions that would communicate
between them are precisely part of the positive exit measure.

A useful new theorem would have to bound the mass of one component
or force a definite exit mass from the FULL-generator equation CLF8,
using the original product births and the two positive color masses.
No such quantitative bound is proved here. In particular:

- First-source or reset-time coarea after erasing physical time does
  not identify a classifier depending on the retained physical time.
- NTC supplies temporal compactness of the CURRENT selected color
  along its own moving path, and permits genuine switches. It is not
  a modulus for theta_j(t,x) at a fixed x.
- HWT/HWT-D control signed transport against the specified tests;
  they do not bound Eulerian temporal variation in total variation.
- Full support and lower bounds on balls do not themselves compare
  the two singular colored measures on arbitrarily fine level sets.

Thus the common fence is a valid trace-free formulation of the
remaining communication problem, not a solution to it.

## Sources and provenance

- NLA v2, `natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  **a0b78dd9cf86ae5c47327a3028c7754b878fd8e9**, especially NLA16--22.
- JKS26 v1, `native_actual_postbirth_crossing_kill_and_unchanged_source.md`,
  **4b2627d457b89d21a0e9c49580a8a56ea305fada**, complete source/sink proof;
  root audit **2b35cc173357f0d7836907c620ab9a5b62f25f2d**.
- ABF26 v1, **f1ebb725e9d97e2bc9a9c39c4abd7c22ba4d00ad**;
  JSG26 v1, **fec603e4fc0bc3c7fea53ef6d10cea0a79d1ff47**.
- MFC, `source_moving_frame_coarea.md`,
  **676e0d3f6f971f02a76327051459da65298e5784**; RTC,
  `alternative_reset_time_coarea_minorant.md`,
  **02c6a364cb7de2cd241869dbb33a5e6c15329d2e**, both read completely.
- NTC, `native_overlap_temporal_color_compactness.md`,
  **82cfdb8c54295d043442d33ce23976a01fca9564**, read completely;
  HWT **e0c75d92c3274517b99dfc30d701f093e1a222b4** and
  HWT-D **e286419e478b8e17bdb269adf5c67a90d48a060d**, read completely.

The parent proposed the common-threshold test. The present proof keeps
its compulsory component memory, immediate birth losses, continuous
exit measure, and exact original-source chronology. Standard optional
stopping and JKS's positive birth-age accounting supply the estimates.
