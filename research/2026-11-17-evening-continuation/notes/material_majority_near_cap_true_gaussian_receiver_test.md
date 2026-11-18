# Majority near-cap stopping still has a genuine Euler-weighted receiving atom

Date: 2026-11-18 UTC. Author: /root/material_time.
Identifier: **MNR28**, version 1.
Status: exact finite-state, common-law, Gaussian-terminal-test diagnostic.
It does not assert a negative complete stable kinetic current or a
counterexample to the original problem. Independent audit requested.

## 1. One actual law and all native majority budgets

Fix an odd k=2q-1, q>=2, and 0<epsilon<1/4. There are three states:

    R: (f0,f1)=(1-epsilon,0),
    C: (f0,f1)=(1,0),
    F: (f0,f1)=(0,1).

From R, at rate one, move to C with probability 1-epsilon and to F
with probability epsilon. C and F are absorbing. This is one common
Markov transition law, independent of the immutable original bit I.
Take Pr(I=0)=Pr(I=1)=1/2; conditional on I=0 start at R, and conditional
on I=1 start at F. Both f_i are bounded submartingales; f0 is a
martingale and the drift of f1 at R is epsilon. Their supports are
disjoint at every sender and receiver.

Take k complete independent copies conditional on this SAME I. Let
G_i be the multilinear strict-majority polynomial applied to the k
values of f_i. Its coordinate derivative is the nonnegative pivotal
probability, so G_i is a bounded submartingale, and

    G0 G1=0,       G0+G1<=1.

The exact one-block jump is pivotal derivative times Delta f_i.
Consequently the actual reservoir J=1-G0^2-G1^2 satisfies

    bJ<=-Gamma(G0)-Gamma(G1).

At the I=0 initial state,

    1-G0(0)=Pr(Binomial(k,epsilon)>=q)<=C_k epsilon^q;

at the I=1 initial state G1=1. Thus the initial reservoir, future
original-bit deficit, and complete expected native majority bracket
have order at most epsilon^q. This is the BMA amplification with
true receivers, not independent resampling of bits.

Choose a fixed a with 1/q<a<1 and set

    eta=epsilon^(a q).

For small epsilon the correct majority begins above 1-eta. Let tau
be its first actual passage below 1-eta, stopped at H=1; write A for
the event that the threshold was reached by time H. The receiving
value at tau is retained. Optional sampling gives

    Pr(A)<=C_k epsilon^q/eta ->0.                    (MNR1)

Before that stop, the predictable square bracket has conditional
remaining expectation at most 2eta. Its continuous compensator
therefore has exactly the small scale used in NTE. This statement
does not bound the size of an actual threshold-crossing jump.

## 2. A rare terminal cohort necessarily passed the true threshold

Put c=1-exp(-1). Under I=0, at H=1 each independent copy has masses

    Pr(F)=c epsilon,   Pr(C)=c(1-epsilon),
    Pr(R)=exp(-1).

Let L be the event I=0 and ALL k terminal states are F. Then

    Pr(L)=(c epsilon)^k/2,       L subset A.         (MNR2)

Indeed G0(H)=0 on L. There is no extra kill, reset, or modified
conditional law in MNR2. Under I=1 the terminal product state is
F^k with probability one.

## 3. One common positive Gaussian channel and its actual Euler test

Assign the states the distinct observation locations

    z(C)=-1,       z(R)=0,       z(F)=1.

Observe the terminal k-block location with independent Gaussian
noise of covariance epsilon times the k-dimensional identity.
The channel is common to both original colors. Let P_i be the
resulting ORIGINAL-color densities, including their prior masses
1/2. They are not renormalized survivors or live-feature densities.
For fixed 0<p<=1/2 put

    R_p(P0,P1)=(P0+P1)^(1-2p)(P0 P1)^p,
    E=int R_p,       beta_i=partial_(Pi)R_p.

Write m=(c epsilon)^k and let f be the Gaussian centered at F^k.
Then P1=f/2, and P0 contains mf/2 plus finitely many Gaussian
components whose centers are at distance at least one from F^k.
Monotonicity of R_p gives the lower bound E>=c_p m^p. For the upper
bound use

    R_p(x,y)<=x^p y^(1-p)+x^(1-p)y^p

and subadditivity of each scalar power in (0,1). The exact Gaussian
affinity integral for two centers z,z' and covariance epsilon I is

    int g_z^s g_z'^(1-s)
       =exp[-s(1-s)|z-z'|^2/(2epsilon)].

There are only 3^k components, with k fixed. The all-F component
contributes O_p(m^p), and every other component contributes at most
C_(p,k) exp[-p(1-p)/(2epsilon)]. Hence

    c_(p,k) epsilon^(k p)<=E<=C_(p,k) epsilon^(k p). (MNR3)

Moreover, the Euler mass coming from the actual event L satisfies

    E[ beta_I(Y_H) 1_L ]>=c_(p,k) E.                (MNR4)

For a direct proof integrate over the fixed standardized box
|Y_j-1|<=sqrt(epsilon), j=1,...,k. It has fixed positive f mass.
Every other Gaussian component divided by f is exponentially small
there, hence o(m). Thus on this box P0/P1=m(1+o(1)), and the exact
Euler formula

    beta0=[u(1-u)]^p[(1-2p)+p/u],
    u=P0/(P0+P1),

gives beta0>=c_p m^(p-1). Multiplying by the genuine L-source
density mf/2 proves MNR4 using MNR3. No inverse posterior is bounded
by a constant and no receiver is replaced by its sender.

## 4. The true future martingale has small entropy but large exit mass

Project the terminal output test onto the actual terminal phase:

    X_H=E[beta_I(Y_H) | I,Z_H],
    X_t=E[X_H | F_t],       0<=t<=H,

where F_t contains the original bit and all actual k-block histories.
This is one nonnegative integrable future MARTINGALE. Its expectation
is E by Euler homogeneity. EGE28 and conditional Jensen give

    Ent(X_H/E)<=log(4^(-p)/E)
                    <=C_(p,k)(1+log(1/epsilon)).    (MNR5)

Optional projection at the actual threshold time gives

    E[X_tau 1_A]=E[X_H 1_A]
                 >=E[X_H 1_L]>=c_(p,k) E.          (MNR6)

The projected X_H has the same L-pairing as beta_I(Y_H), because L
is measurable in the terminal original-bit/phase history; here L
is exactly I=0 and Z_H=F^k.

In contrast,

    eta Ent(X_H/E)+epsilon^q/eta ->0.               (MNR7)

Thus no uniform true-receiver estimate of the form

    E[X_tau 1_A]
       <=C E [eta Ent(X_H/E)+epsilon^q/eta]

can follow from BMA conditional independence, its amplified native
budgets, near-cap stopping, and the actual Euler terminal-entropy
bound alone. The test in this diagnostic is already a genuine
future martingale; the failure is not caused by choosing a new
posterior independently at each source time.

## 5. Exact scope of the remaining mathematical obligation

MNR does not contradict NTE: NTE pairs a predictable CONTINUOUS
compensator with X at the sender, whereas MNR6 pairs an actual
threshold receiving atom with X at that receiver. The unit atom is
not the compensator increment. Rare pivotal configurations can be
identified by a terminal Gaussian Euler test despite small total
unweighted exit probability.

The actual finite-state phase dynamics here is not a full stable
kinetic generator, has absorbing states, and does not satisfy SBR's
strict full-mark curvature comparison. No sign for a complete
combined phase/label current is asserted. A cancellation using that
actual full generator, the wide-row selector, or the classical
spacetime field may still pay these receiving atoms.

If one instead weights the terminal Euler test by a feature which
is zero after the threshold, its terminal mass can exclude L. The
corresponding source-time feature times phase test is then not
automatically the future martingale used here or in NTE; its exact
phase/label cross term must again be proved. MNR identifies this
choice precisely rather than replacing one terminal normalization
by the other.

Sources: BMA28 v2 f7212a3e3057e89d7ae34a8fdab0a908ca942835;
NTE28 v1 2e852ea208ba6e584b5c29e85033314994668c4b;
EGE28 v1 32b8f595131a6c3a2f670c681406d44cdedff045.
PAG28 already tests un-stopped rare pivotal channels. The near-cap
initial regime, genuine terminal Gaussian Euler martingale, and
actual threshold receiver calculation here are distinct additions.

Fixed deadline: 2026-11-18 04:39:15 UTC.
