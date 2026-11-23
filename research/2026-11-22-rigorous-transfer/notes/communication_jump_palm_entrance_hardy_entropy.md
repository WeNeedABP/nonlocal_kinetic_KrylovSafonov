# Exact jump-Palm entropy and its entrance Hardy budget

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **PEH35**.
Status: **proved auxiliary estimate and terminal-weight diagnostic;
independent audit requested**.

This note removes the added-duration factor from NBI/NBS and pays the
Shannon entropy on the actual variance-marked jump Palm carrier.
Its entrance fraction has an integrable Hardy weight. The analogous
unsubtracted terminal Hardy integral can genuinely diverge because
the complete original receiver, including a terminating receiver,
need not retain the incoming bit.

## 1. The exact Palm carrier, not an endpoint-refitted law

Retain NBI35, exact **f2bd80ea5438b2838049394bce81cf357374372a**, and
its audit **afb32630f8df88cb659301f47fff578d31821a1c**. The actual
original live sender measure mu has immutable bit I and an even row

    lambda_*<=q(z,w)<=Lambda_*,
    beta=sigma/2 in (0,1),
    nu(dw)=c_beta int_0^infinity a^(-1-beta)g_a(w)da dw.

The same bounded field X in [0,1] satisfies X(z)=I at every source,
and its full original receiving cost is

    D_X=int mu(dz,dI)int |X(z+w)-I|nu(dw)<infinity.

At variance mark a, the incoming Palm density includes
bar_q(z,a)=int q(z,w)g_a(w)dw. Its actual SDR bridge at fraction
0<s<=1 has conditional displacement density

    [q(z,y/sqrt(s))/bar_q(z,a)]g_(as)(y).

Multiplying these two factors gives the exact unnormalized coloured
phase carrier

    eta_(a,s,i)(db,dv')
       =int mu(db,dv,i)q((b,v),(v'-v)/sqrt(s))
                                      g_(as)(v'-v)dv'. (P1)

Here b=(t,x) is retained. The current variance mark a and fixed fraction
s are also retained when forming its posterior; the original sender,
incoming row and endpoint are NOT revealed. Each eta_(a,s) has mass
between lambda_*||mu|| and Lambda_*||mu||. Its entropy H_(a,s) is the
degree-one Shannon entropy of its true bit posterior.

The full Palm intensity is c_beta a^(-1-beta)da. No added duration a
has been multiplied into P1. This distinguishes the following estimate
from the raw occupation formulas in NBA35.

## 2. All marks at one fraction and the entrance Hardy integral

For every 0<s<=1,

    c_beta int_0^infinity H_(a,s)a^(-1-beta)da
                          <=C Lambda_* s^beta D_X.  (P2)

Use the ONE decoder at this actual (a,s),

    d_(a,s)=P_sqrt(as) X,

where P_r has velocity variance r^2. The upper original row bound,
cross-entropy, and NBS35's equal-scale case of reverse hypercontractivity
give

    H_(a,s)
      <=Lambda_* int mu P_sqrt(as)[-log P_sqrt(as)X_I]
      <=2Lambda_* int mu[-log P_sqrt(2as)X_I].       (P3)

The sourcewise GSV logarithmic scale estimate is

    int_0^infinity [-log P_r X_I(z)]r^(-sigma)dr/r
                          <=C int |X(z+w)-I|nu(dw). (P4)

Substitute r^2=2as in P3. Then
a^(-beta)da/a=2(2s)^beta r^(-sigma)dr/r. Nonnegative Fubini
proves P2 with every variance and every true receiver included.

Consequently

    c_beta int_0^1 ds/s int_0^infinity
                       H_(a,s)a^(-1-beta)da <= C D_X. (P5)

The exact entrance power s^beta makes the Hardy integral finite.
All constants are structural. For the native exact classifier the
right side is O(alpha).

The proof also allows an extra independent velocity Gaussian of
variance theta*a*s, with any fixed bounded theta>=0. Use the same
decoder and NBS's unequal-scale inequality, then the same substitution;
only the structural constant changes. It does not permit arbitrary
spatial observation or a change of the original incoming row.

Exact dependencies: NBS35 **a0620388323922da7b00e60b7ef0ff134a50977c**,
audit **6aa5fad15fd80b30f615157dbf11cd97666ca32d**; GSV35
**bafd2578d265ddf4b6f76d3f7e2b7a497c53d15e**, audit
**8e38c7a1be2a211733da5e9284a72bb0d6ce3664**.

## 3. Why the unsubtracted terminal Hardy weight is different

P2 is bounded away from any forced vanishing factor as s approaches
one. This is necessary under the stated exact source hypotheses.
For example, take a single base, one source atom of each colour at
distinct velocities v0 and v1, and a constant original row q=1. Choose
a smooth X that equals zero in a neighbourhood of v0 and one in a
neighbourhood of v1, with 0<=X<=1. Its D_X is finite for every
0<sigma<2 because the source increments vanish near zero and the
full outer stable measure is finite.

For any fixed variance interval 0<a1<a2<infinity, P1 gives two strictly
positive Gaussian populations of variance as. Their Shannon overlap
is positive and continuous for a in [a1,a2] and s in [1/2,1]. Hence

    inf_(s in [1/2,1]) int_a1^a2 H_(a,s)a^(-1-beta)da>0,

and therefore

    int_0^1 ds/(1-s) int_0^infinity
                              H_(a,s)a^(-1-beta)da=infinity. (P6)

This is an auxiliary source-carrier diagnostic, not a native PDE
counterexample. The same endpoint mechanism is present for genuine
kill-on-leaving experiments: the complete jump Palm measure includes
the true terminating receiver, and the incoming immutable bit is not
required to equal the classifier at that receiver.

Multiplying this nonzero terminal entropy by an arbitrarily small
positive amplitude does not make P6 finite. Neither does taking any
fixed positive power of its entropy. Thus a proposed full terminal
Hardy bound must specify an exact terminal subtraction, a surviving
remaining-time factor, a finite cutoff with its explicit cost, or a
different feature/current identity. It cannot follow from a uniform
O(alpha), or even exponentially small, endpoint error alone.

## 4. What remains available for a terminal argument

NBI35 also provides a same-endpoint conditional martingale M_s with
paid total bracket and maximal error relative to the incoming bit.
That statement is compatible with P6: total bracket alone does not
bound the logarithmically weighted bracket near its terminal time.
An exact positive-profile identity such as GHP34's Gaussian profile
calculation may retain a favorable terminal subtraction; it must still
use the actual incoming law and the complete receiver.

No result here exchanges the physical and inserted diffusion clocks.
P5 supplies the ENTRANCE part of that ledger and identifies precisely
why the unsubtracted terminal part requires an additional argument.
