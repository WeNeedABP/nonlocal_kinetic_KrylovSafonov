# Nonlinear control-radius renewal is a spatial occupation comparison

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **NPR**, version 1.
Status: exact conditional interface and a pointwise-transform obstruction.
The fixed-future native renewal implication is not proved or refuted.

## 1. The proposed improvement over linear margin accounting

RCG shows that the SAME two-sided Bellman gap pays full work throughout
the interior of its original even control ball. Moving the center
consumes that radius; the gap is not automatically a fresh envelope.
Here the proposed stronger statement deliberately permits a power loss.

Fix the unchanged initial source mu, the unchanged future time weight
a>=0 with int a=1, and one spacetime-spatial reward e(t,x) in [0,1].
Let P_r be the actual controlled laws whose original-even perturbation
has amplitude at most r, with the same source, horizon, full natural
ground, and prescribed positive structural row bounds. At the
classical stage controls can first be put on finite annuli; every
exhaustion must retain its actual law and the prescribed chronology.

Write

    V_r(e)=sup_(P in P_r) E_P int a(t)e(t,X_t)dt.        (NPR1)

A sufficient nonlinear fresh-radius theorem would be

    V_R(e)<=C V_r(e)^theta,       R>r, 0<theta<1,       (NPR2)

with C,theta structural and uniform in the native sequence. For the
immutable bit, apply this separately to e_0=theta_decoder and
e_1=1-theta_decoder with the corresponding initial tagged source.
Then original O(d_j) fidelity becomes O(d_j^theta) for the larger
family. A finite chain of such estimates still has a positive power.

Nothing in NPR2 concerns terminal velocity or a full phase density.
The spatial reward and its actual future time strip are retained.

## 2. Exact equivalence with a projected occupation capacity comparison

For a Borel set E in the SAME spacetime-spatial reward strip define

    Cap_r(E)=sup_(P in P_r) E_P int a(t)1_E(t,X_t)dt.   (NPR3)

Suppose the set comparison

    Cap_R(E)<=C Cap_r(E)^theta                       (NPR4)

holds for every such E. If epsilon=V_r(e), then for every lambda>0,

    Cap_r({e>lambda})<=min(1,epsilon/lambda).

Layer cake, with supremum outside the original expectation and then
the elementary upper bound by the integral of suprema, gives

    V_R(e)
      <=int_0^1 Cap_R({e>lambda})dlambda
      <=C int_0^1 min(1,(epsilon/lambda)^theta)dlambda
      <=C/(1-theta) epsilon^theta.                    (NPR5)

Conversely NPR2 for every bounded Borel spatial reward gives NPR4
by taking e=1_E. Thus, up to the displayed harmless factor, uniform
power renewal for this reward class is EXACTLY the projected
occupation-capacity comparison NPR4.

For normalized tagged initial laws the statement applies separately
to each tag. If the source is instead kept as a finite measure of
mass m, normalize only the scalar estimate and multiply back; the
result is C m^(1-theta)V_r(e)^theta. One must not divide by possibly
small individual birth-fiber masses.

For the single native decoder only its level sets are needed, so
NPR4 for ALL Borel E is a sufficient stronger theorem, not asserted
to be necessary for that one particular native sequence. A proof may
use additional native geometry of those level sets. That would be
new information beyond the bare two-sided gap identity.

## 3. What spatial information would suffice

For example, on the relevant future strip, a common reference measure
nu_* and estimates

    Cap_R(E)<=C nu_*(E)^p,
    nu_*(E)<=C Cap_r(E)^q,       p,q>0,                 (NPR6)

would imply NPR4 with exponent pq (or a smaller exponent below one).
The reference measure must retain physical time. Time-erased spatial
occupation, endpoint weak convergence, full support on open sets,
or estimates for a velocity observation do not give NPR6.

No such common-measure estimate is supplied by NCG or NCT. Those
results concern future potentials dominated by the SAME original
gap and finite even perturbations inside its retained margin. They
do not compare the larger spatial occupation capacity in NPR3.

## 4. A concave power does not enlarge the radius pointwise

There is a simple obstruction to proving NPR2 merely by applying a
concave scalar transform to RCG's gap. It is an obstruction to that
LOCAL ALGEBRAIC implication, not a counterexample involving a true
fixed-future Bellman pair.

Use the native positive Student ground g, a constant original row q0,
and at velocity v=0 choose the smooth bounded profile

    psi(v)=c+epsilon(1-cos(k v_1)),
    0<c<1/2,        0<epsilon<(1-c)/2.                 (NPR7)

At zero every receiving difference psi(w)-psi(0) is nonnegative.
Consequently its full ground-centered absolute work equals the
unit-row generator there:

    A_g psi(0)=L_1^g psi(0)
       =epsilon int [g(w)/g(0)](1-cos(k w_1))nu(dw).

With the convention A_g=(1/2)int|D_g|, both sides in this formula
have the displayed normalization. The evenness of g was used only
at v=0. For k>=1,

    c_0 epsilon k^sigma <= A_g psi(0)
                         <=C_0 epsilon k^sigma.       (NPR8)

The lower bound integrates a fixed scaled annulus where
1-cos(k w_1) is positive, and g(w)/g(0) is bounded below. For the
upper bound split |w| at 1/k and use the bounded ground ratio at zero.

Assign the local time derivative

    partial_t psi(t0,0)=-(q0+r)A_g psi(0).

These jets are realized by a bounded positive classical field on a
sufficiently short time neighborhood. At the displayed point they
obey the RCG-type identity D_(q0)psi=-r A_g psi.
They may equally be placed in a local pair F^+=psi, F^-=0, for which
K=A_gF^++A_gF^-=A_gpsi. No common terminal reward is claimed.

Let B>r with q0+B still in a fixed allowed positive row interval,
and let Phi be an increasing C2 concave function near [c,c+2epsilon],
with Phi'(c)>0. The exact jump chain rule gives

    D_(q0+B)Phi(psi)(t0,0)
      =Phi'(c)(B-r)A_g psi(0)-J_Phi,                  (NPR9)

where

    0<=J_Phi
       <=C_Phi(q0+B)epsilon^2 k^sigma.               (NPR10)

Indeed Taylor's remainder is bounded by C_Phi(psi(w)-c)^2 and
int(1-cos(k w_1))^2nu(dw)<=Ck^sigma. The full tails are finite.

Choose epsilon sufficiently small relative to Phi'(c)(B-r) and
then let k increase. Equations NPR8--10 give

    D_(q0+B)Phi(psi)(t0,0)>=c_Phi epsilon k^sigma.

Thus no structural reaction bound
D_(q0+B)Phi(psi)<=C Phi(psi) follows from the original gap identity
and positivity alone. In particular Phi(z)=z^theta, logarithmic
regularizations, and a fixed positive floor do not renew the radius
by this pointwise argument. The first-order centered curvature can
dominate the second-order concavity remainder.

The restriction of this example is essential: it does NOT realize
the globally synchronized fixed-future spatial reward. A positive
integrated renewal theorem could exploit that chronology, exactly
through an additional statement such as NPR4 or a narrower native
level-set comparison. NPR7 does not disprove such a theorem.

## 5. What the genuine concave-height theorem already supplies

NPG has a stronger and correct use of concavity on the actual native
law. For a positive native height G it pays the exact receiver-ratio
action involving q(sqrt(G'/G)-1)^2. The power transform has alive
density X_t^p, where X is the original normalized height
supermartingale; bounded native errors transfer by Holder as

    E[X_t^p W_t] <= (E W_t)^(1-p),       0<=W_t<=1.

This is a genuine power-loss transfer. Its receiving row is
q(G'/G)^p, with its actual killing and compensator drift. It is not
a larger ball of ORIGINAL-EVEN rows about q, and generally is not
even. Symmetrizing or replacing it by a constant row would require
a new argument. NPG's already recorded finite-action and contrast
cautions remain applicable.

Likewise finite-annulus Girsanov supplies a power transfer to a
specified larger row, but its likelihood moment contains the total
modified jump activity. That constant is not uniform as the inner
annulus radius tends to zero. Weak convergence after removing the
cutoff does not transfer the native Borel spatial decoder.

## 6. Remaining executable task

The prospective improvement is an INTEGRATED fixed-future statement,
not another scalar chain-rule calculation. One may try to prove
NPR4 on the native decoder level sets using actual time-retaining
spatial occupation, or prove a direct power comparison for the
same two future rewards from the true initial source. A proof must
retain the original controlled coefficient ball until its new
comparison is established and must account for any source-age or
receiver trace used to compare those occupations.

No fresh-radius theorem, arbitrary-contrast reduction, or target
Holder estimate is claimed here.

Exact sources read:

- RCG, `12f3709e7f7976917d74ed7ddb6dbf1c06d803be`.
- NCG, `6ab5fe9211e61239379e37d3895fc1ce0b2e60d1`.
- NCT revised, `9b23fb066a3b466bf412bba2e0d57dbf05e37aef`.
- NPG, `c0038d1bb7167b002456d57a2fe4cf26dc415958`.
- MPR, `acdb76f3e77a92916ba011b54cd466ebc5c56ca6`.
- FLR, `9b1d427185a693d19b7930ff652bf8a839cddb37`, for why
  a weak-limit label transfer cannot replace the finite-height gate.

