# Communication with a deterministic locally integrable time envelope

Date: 2026-10-28. Author: `/root/label_rigidity`.
Status: new actual-law extension of RCE/ARE; independent audit requested.
It weakens the uniform-in-time remainder budget, not the arbitrary-radial
kernel obstruction. No new classical Holder theorem is claimed here.

## TBE1. Statement

Let the existing conservative kinetic law have the conventions of RCE:
X'=V, zero symmetric-truncation velocity drift, no continuous velocity
martingale, and an increment-even predictable multiplier between positive
fixed stable bounds. Suppose it has either of the following audited
reference decompositions:

* RCE6's bounded predictable Hilbert factor with a deterministic bounded
  increment factor, plus remainder r_t(w); or
* ARE's bounded predictable radius-independent angular reference plus a
  bounded deterministic time/increment correction, plus remainder r_t(w).

All factor bounds remain uniform. Replace the uniform global remainder
bound by

    D_t(omega):=int |r_t(omega,w)|^2 |w|^(-d)dw
                  <=B(t) for dt times P-almost every point,       (TBE1.1)
    B>=0 deterministic, B in L1_loc((0,T)).

Then there is no nontrivial initial binary tag I satisfying
I=chi(t,X_t) for dt times P-almost every point with a Borel binary chi.
No initial moment assumption is needed in this final statement.

The deterministic envelope is essential to this proof. It is not replaced
by the weaker condition E D_t in L1_loc: conditioning on a rare entrance
event can increase that expectation by its inverse probability.

## TBE2. Find a phase density point at a good envelope time

Choose deterministic 0<a<b<T. For each tag choose a positive-probability
event {I=i, |Z_a|<=N_i}; this is possible because the law is conservative
and both initial tag probabilities are positive. Conditioning on such an
F_a event preserves the actual martingale characteristics after a, and
(TBE1.1) still holds pointwise. Its square-Dini remainder payment over
[a,b] is at most int_a^b B(t)dt<infinity, because

    min(1,|w|^sigma)|w|^(-d-sigma)<=|w|^(-d).

The conditional initial compact support provides the moments needed by
EAD or ARE. Their ACTUAL-law entropy theorem therefore gives absolute
continuity of each conditional phase occupation on this interval. In
particular the tag-one set

    A_1={(t,x,v):chi(t,x)=1}

has positive Lebesgue measure in an interior bounded region with a<t<b.

Almost every physical time is a finite Lebesgue point of B. The product
of its exceptional time set with phase space is Lebesgue-null. Hence one
can select a kinetic Lebesgue density point (t_0,x_0,v_0) of A_1 with
a<t_0<b and with t_0 a finite Lebesgue point of B. The kinetic
differentiation basis is exactly the one justified in RCE4.

## TBE3. The rescaled conditional budget stays bounded

Choose RCE3's fixed small normalized horizon tau>0 from the stable bounds
alone. For small r put

    s_r=t_0-tau r^sigma,
    x_r=x_0-tau r^sigma v_0,
    t=s_r+r^sigma u, 0<u<tau.

For ANY positive-probability E in F_(s_r), the rescaled law conditioned on
E has the same stable bounds. The remainder becomes r_t(rw); the global
logarithmic increment norm is dilation invariant. Its normalized
square-Dini payment is bounded, independently of P(E), by

    int_0^tau B(s_r+r^sigma u)du
      =r^(-sigma) int_(t_0-tau r^sigma)^(t_0) B(t)dt
      =tau [B(t_0)+o(1)].                                  (TBE3.1)

The final equality is the ordinary one-sided Lebesgue differentiation
property. Thus for all sufficiently small r the payment is at most
tau(B(t_0)+1), a finite constant chosen before the final radius.
The reference factor bounds are unchanged by dilation; an angular
reference retains the same direction, and any deterministic correction
remains deterministic and bounded.

Restrict now to events whose rescaled initial phase lies in RCE3's fixed
quarter box. Their moment bounds are uniform. EAD/ARE gives one common
entropy constant H for all sufficiently small r and all such events.
Consequently the normalized small-set estimate

    E_E int_0^tau 1_D(u,Z'_u)du <=M|D|+H/log M

holds uniformly. Choose M and then eta so that the right side is less
than tau/4 whenever |D|<eta, just as in RCE3. The choice of the density
point has already fixed B(t_0); there is no circular choice of eta or r.

## TBE4. Finish the same-law contradiction

For r sufficiently small, s_r>a, (TBE3.1) has its uniform bound, and the
rescaled complement of A_1 in the backward kinetic cylinder Q_r centered
at (t_0,x_0,v_0) has volume below eta. All three hold simultaneously by
letting r decrease; no uniform differentiation rate is required.

Tagged phase full support, applied after the positive compact tag-zero
event at time a, gives positive probability to

    E_r={I=0,
         |X_(s_r)-x_r|<r^(1+sigma)/4,
         |V_(s_r)-v_0|<r/4}.

It is an F_(s_r) event. Condition on it and rescale. RCE3's actual stable
confinement estimate puts at least 3tau/4 of occupation in the normalized
cylinder. TBE3 puts less than tau/4 in its complement of A_1. Thus the
conditional law spends at least tau/2 in A_1, while its immutable tag is
zero. This contradiction proves TBE1.

The proof uses only deterministic restarts and the existing actual law.
It does not need a position Markov property, stopping-time entropy, a
common tagged Markov realization, or a uniform bound for B(t).

## TBE5. Scope

A deterministic locally integrable envelope can be unbounded on every
neighborhood while still having finite Lebesgue values almost everywhere;
the selected density time pays exactly the local average needed above.
The argument is qualitative and supplies no uniform Holder exponent for
classes specified only by the integral of B. It also does not cover an
arbitrary kernel merely because each separate row has finite cost, nor
because its unconditional expected cost is integrable. The unrestricted
target still lacks the required structural remainder control.
