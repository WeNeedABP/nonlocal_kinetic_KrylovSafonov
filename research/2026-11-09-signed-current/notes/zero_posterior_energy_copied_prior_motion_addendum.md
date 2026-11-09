# Zero posterior energy does not pay copied prior motion

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.
Abbreviation: ZPM.
Status: **scoped exact finite-state diagnostic; not a kinetic counterexample**.

This addendum sharpens MRA's distinction between posterior changes and
the untagged prior commutator. It shows that the RSE posterior energy,
the EBT birth square, and a constant-along-path common profile can all
vanish while MRA17 is nonzero. Thus a bound for that term must use the
actual kinetic spatial-velocity relation, not only those information
budgets. The example has no kinetic transport and does not challenge
the repository's target.

## 1. One common process and a product birth

Fix `T>0`, `0<p<1/2`, `0<eta<1/2`, and two positive rates
`a_->a_+`. For each external parameter `delta>0`, let the physical
state be `(X,V) in {0,1}^2`, with

    X_t=X_0,
    V_t a symmetric two-state chain of rate
       a_delta(t)=a_-  on [0,delta),
                    a_+  on [delta,T].

The fair immutable label is `I=X_0`. At time zero choose the product
birth

    B=Law(I,X_0,V_0),
    P(X_0=0)=P(X_0=1)=1/2,
    P(V_0=1)=p,

with `V_0` independent of `X_0`. The receiving velocity distribution
has positive mass at both of its states. The generator acts only on
`V` and is the SAME for both tags. Freeze the true time and state at
`T`, as in RSE, and form complete resolvents `R_h^(delta)`.

The physical posterior is exactly `b(t,x,v)=x`. Hence for every mean
age and every actual transition,

    Risk(B R_h)=0,
    b_h(y')-b_h(y)=0,
    beta_B-b_h=0.                                  (ZPM1)

The full RSE scale energy and the EBT birth-refit budget are zero.
The common field `F(x,v)=x` has zero generator, zero pathwise drift,
and zero jump energy. These are abstract profile statements; the
model does not have `X'=V`.

## 2. A fixed common observation

Retain the exact physical time and observe

    O=X xor V xor N,

where `N` is independent Bernoulli noise of parameter `eta`.
The observation channel is fixed while `h` varies. Set

    c=(1-2p)(1-2eta),
    A_delta(t)=int_0^t a_delta(s)ds.

Conditional on physical time, the observed channel for `I` has
correlation `c exp(-2 A_delta(t))`. Its quadratic risk is

    r_delta(t)=[1-c^2 exp(-4 A_delta(t))]/4,
    r_delta'(t)=c^2 a_delta(t) exp(-4 A_delta(t)).    (ZPM2)

At any retained time the copied posterior is independent of whether
the age density was exponential or gamma-two. Thus the copied refit
between `B R_h^2 C` and `B R_h C` is exactly zero. Its right-time
birth trace is the birth copied posterior, so the copied birth-refit
square is zero as well.

With `r_C^(delta)(h)=Risk(B R_h^(delta) C)` and the complete source
action `S_C` of MRA5, the cap-inclusive identities are

    S_C=r_C^(delta)(h)-r_delta(0)
       =int_0^T exp(-t/h)r_delta'(t)dt,

    h partial_h r_C^(delta)(h)
       =int_0^T exp(-t/h)(t/h)r_delta'(t)dt.        (ZPM3)

The parameter `delta` and its rate field are frozen during the
derivative. Evaluating at `h=delta` and then sending `delta` to zero
gives, exactly as in MRA21,

    lim_(delta down 0)
       [S_C/delta-partial_h r_C^(delta)(delta)]
          =c^2(a_--a_+)/e >0.                     (ZPM4)

Every posterior-change term in MRA14 is zero by ZPM1. Consequently
ZPM4 is entirely the untagged second-prior increment acting on the
copied-variance field. It cannot be bounded algebraically by a
constant times the RSE energy or the birth square, with or without
an explicit factor `1/h`: those quantities vanish exactly here.

## 3. Exact scope

The example retains a common Markov family, a nontrivial pure spatial
birth label, a product birth receiver, exact physical time, the true
terminal cap, both copied refits, and a common conserved profile.
Its physical spatial coordinate is disconnected and stationary.
There is no relation `X'=V`, no Euclidean stable receiving tail, and
no assertion that its birth is the first event of HSA's actual source.

Thus it rules out a proof using only the listed posterior/source
algebra. It does NOT rule out a bound using the kinetic transport,
the full stable velocity row, the actual product-source renewal law,
or their native common-profile compatibility. Those are precisely
the additional premises a successful estimate of MRA17 must use.

## Dependency

- MRA, `changing_mean_age_copied_resolvent_and_prior_commutator.md`,
  blob `2e6bf3bf6cf8aa7730627a47fee37f1771f4f072`, especially
  MRA6, MRA14, and the cap-inclusive calculation MRA18--21.

All calculations needed for this addendum are displayed above. No
external finite-state theorem or numerical experiment is required.
