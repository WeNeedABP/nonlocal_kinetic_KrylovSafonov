# Widening a terminal weight retains the logarithmic reaction clock

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **WTW**, version 1.
Status: exact variant and scoped calibration; no native current closure.

This short calculation tests a specific modification of IRA. A terminal
weight may widen as the ballistic horizon decreases. Its fine budget
remains valid and part of its explicit dilation score is reduced. The
reduction does not improve LGR's sharp logarithmic reaction coefficient:
the receiver scale in the score changes by the same factor.

## 1. Exact construction, mass, and fine scale

Keep IRA's actual original first-product population, sender ground,
one posterior, and full physical row. Write

    t=T-tau,   b=A tau,   z=log(tau_*/tau),
    W=V+y,     F=X+tau W+epsilon Z,
    c_tau=xi tau^theta,      0<theta<1,   0<xi<=1,
    k_tau(W)=k(c_tau W).                                  (WTW1)

Here A>=1, xi,theta are fixed before the fine/native limits, and
epsilon is fixed along each characteristic. Replace only k(W) by
k_tau(W) in IRA4. The independent reference kernel remains

    K_b(y)=int_b^infinity p_a(y) da/a.

Stable scaling gives the useful exact identity

    int K_b(y)k(c_tau(v+y))dy
        =int_(c_tau^sigma b)^infinity P_a k(c_tau v) da/a. (WTW2)

For IRA's fixed integrable soft exponential k, its right side is
bounded by C[1+log_+(1/(c_tau^sigma b))]<=C_(xi,theta) z,
uniformly in v. The same conclusion holds for LGR's logarithmic
weight with p>1 by LGR2--3. Thus the observation remains finite and
its integrated auxiliary mass is bounded by C_(xi,theta)g(V)dM_t.
The genuine coarse source floor is unchanged up to fixed constants.

For a soft exponential terminal weight and any fixed 0<r<=1,
apply WTW2 to |c_tau W|^r k(c_tau W). This gives

    E_N |F-X|^r
        <=C_(xi,theta,r)[tau^((1-theta)r)+epsilon^r].     (WTW3)

The same native classifier and logarithmic layer cake therefore
give a finite constant fine budget, with constants allowed to
depend on the fixed theta,xi. This uses a positive displacement
power (1-theta)r; it is not uniform as theta increases to one.

For the logarithmic weight, fix 0<gamma<1-theta. The event
tau|W|>tau^gamma implies
|c_tau W|>xi tau^(-(1-theta-gamma)). Splitting the scaled age
integral in WTW2 as in LGR5 gives a uniform O(z^(-p)) weighted
tail. Its logarithmic integral is finite for p>1. Thus that
variant also retains the constant native fine budget, again with
fixed theta,xi-dependent constants. No positive velocity moment
of the logarithmic reference is asserted.

## 2. Full current and the remaining actual-velocity term

Let L_b be the SAME-posterior lower face with p_b replacing K_b,
and S the actual birth loss. RKP's complete physical kernel shift
still factors out k_tau(W), because W is held fixed in the
resulting frozen-v operator. Its all-row estimate therefore gives
the same

    J<=C_0 R+C_1 L_b/(A tau z),                          (WTW4)

with no derivative of k_tau or q in this bound. The retained-core
version RKR is likewise available for the fixed soft exponential
or logarithmic weight: their first two relative velocity
derivatives stay bounded when c_tau is bounded.

The explicit derivative of the new weight is

    partial_tau k_tau(W)
                   =(theta/tau)c_tau W.grad k(c_tau W).

Adding it to IRA's exact reference dilation term gives

    R'=J-S+R/(tau z)-(sigma+1)L_b/(tau z)+E_tau,

    E_tau=(1/tau) E_N[
          c_tau ((theta-1)W+V).grad log k(c_tau W)
                                             |I-u(F)|^2]. (WTW5)

All physical receiving tails and the ONE posterior are retained.
The V term is essential; reducing the W coefficient alone is not
the full current.

For the soft exponential k, |grad log k| is bounded. WTW2 and
sup_v |v|g(v)<infinity imply the absolute estimate

    |(1/tau)E_N[c_tau V.grad log k(c_tau W)|I-u|^2]|
                          <=C_(xi,theta) tau^(theta-1)M_t(1). (WTW6)

Its integral with the critical integrating factor z is finite
at tau=0. It is an ADDITIVE mass estimate, however, not a multiple
of R and not a native-vanishing error. It cannot be substituted
for a proved risk clock or silently absorbed by the source floor.

## 3. The Cauchy logarithmic test keeps coefficient p

Take LGR's frozen d=1,sigma=1 calibration: fair immutable colors
at (X,V)=(-1,0),(1,0), with the same fixed positive integrable
output h. This is not an actual native continuation. Use

    p_a(y)=a/[pi(a^2+y^2)],
    K_b(y)=arctan(|y|/b)/(pi|y|),
    k(w)=[L/(L+log<w>)]^p,       p>1.                    (WTW7)

First set epsilon=0. The colored output densities are exactly

    p_i^tau(f)=g(0)h(f)/(2z tau)
       K_(A tau)((f-x_i)/tau)
       k(xi tau^(theta-1)(f-x_i)),      x_i=+-1.          (WTW8)

For fixed f distinct from the two centers,

    log<xi tau^(theta-1)(f-x_i)>
               =(1-theta)z+O_(f,xi,tau_*)(1).

The same minimum-density domination as in LGR14--15 then gives

    [(1-theta)^p z^(p+1)/L^p] R_tau -> C_h>0,
    C_h=int g(0)h(f)/[4(|f+1|+|f-1|)]df.                (WTW9)

Since V=0, WTW5's positive additional reaction is

    E_tau=(1-theta)p/tau * E_N[
       |c_tau W|^2/
          (<c_tau W>^2[L+log<c_tau W>]) |I-u(F)|^2].      (WTW10)

At every fixed output away from the appropriate source center,
the multiplier in WTW10, after multiplication by tau z, tends
to p. To justify integration, remove |f-x_i|<tau^delta for
any fixed 0<delta<1-theta. Outside these intervals the scaled
multiplier is uniformly bounded. Inside, the contribution of
color i is at most the opposite-color density, which is
O(z^(-p-1)); the scaled multiplier is O(z). After the scaling
in WTW9 the omitted integral is O(z tau^delta), tending to zero.
Therefore

    tau z E_tau/R_tau ->p.                              (WTW11)

The SAME-posterior lower face remains negligible. The factor
relating its color density to p_i^tau is

    z p_(A tau)(W)/K_(A tau)(W).

Off the deleted intervals its ratio without z is at most
C tau^(2-delta); inside them the opposite-color estimate
again gives O(z tau^delta). Hence L_b/R_tau tends to zero,
and

    [tau z/R_tau][E_tau-2L_b/(tau z)] ->p.               (WTW12)

Positive Gaussian floors can be restored by choosing a sufficiently
small positive floor at each fixed tau, as in LGR's dominated
fixed-floor passage. Each such floor is held fixed when the current
is differentiated. No derivative of a selected epsilon_tau is added.

Thus widening has not reduced LGR's sharp logarithmic coefficient.
The prefactor 1-theta in the derivative is canceled by the same
factor in the far-receiver logarithm. This is a frozen-prior
calibration of a proposed generic estimate, not an obstruction to
a native signed-prefix argument using the common future reward.

## Source bindings

- IRA v1, `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`.
- RKP v1, `d2e192bdf1acc218c770f314434f07260a7b53a8`.
- RKR v1, `bab46f6afa2c623590d1bcb012530cd2bbad71a4`.
- LGR v1, `ea96b762f3e149070b11a179da878d81ca5f87e4`, read in full
  for this check; WTW9--12 independently repeat its scaled argument.
- KAM v1, `kinetic_amplitude_mixture_exact_ground_and_sender_audit.md`,
  also read in full to distinguish this variation from joint amplitude
  mixing. No joint-kernel estimate is used here.

The remaining possible use of this variant would require an actual
native bound for WTW5, including its V term. The present calculation
provides no such estimate, and no target conclusion is claimed.
