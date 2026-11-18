# RPC30 — An intrinsic lower bound for independent radial features

Date: 2026-11-18. Author: /root; strengthened by /root/repository_identity.
**Exact auxiliary obstruction, not a counterexample to Hölder regularity.**

HAO/HFC pay radial coefficient variation when it has a bounded Hilbert
factorization budget. This note proves that the original ellipticity and
increment-evenness hypotheses do not bound that budget, even after
allowing an entirely different factorization. The obstruction is not
merely a failure of one convenient shell expansion.

## 1. The finite Hilbert statement

Let H be any real Hilbert space. Suppose B_1,...,B_N in H satisfy
||B_l||<=B. For every sign vector s in {-1,1}^N suppose there is A_s in H,
||A_s||<=R, such that

  q_l + <B_l,A_s> = m_l + epsilon_l s_l,
                         l=1,...,N,                 (1)

where q_l,m_l are arbitrary deterministic numbers and epsilon_l>=0.
Then necessarily

  B^2 R^2 >= sum_{l=1}^N epsilon_l^2.               (2)

**Proof.** Put C_s=(A_s-A_{-s})/2. Its norm is at most R, and
<B_l,C_s>=epsilon_l s_l; both deterministic baselines disappear.
For any deterministic real vector u=(u_1,...,u_N), average over the
uniform independent signs. Cauchy--Schwarz gives

  sum_l u_l epsilon_l
    = E_s <sum_l u_l s_l B_l,C_s>
    <= R (E_s ||sum_l u_l s_l B_l||^2)^(1/2)
    = R (sum_l u_l^2 ||B_l||^2)^(1/2)
    <= RB (sum_l u_l^2)^(1/2).

Choose u_l=epsilon_l. The zero-vector case is immediate; otherwise
divide by its Euclidean norm and square. This proves (2).

This argument is dimension free, allows infinitely dimensional H,
and places no linearity or measurability requirement on the assignment
s -> A_s. It therefore applies to every proposed bounded Hilbert
representation of the finite sign-pattern table.

## 2. Actual admissible kernels with every finite pattern

Fix any d>=1, 0<sigma<2, and 0<lambda<Lambda. Put

  m=(lambda+Lambda)/2,
  0<epsilon<=(Lambda-lambda)/2.

Choose pairwise disjoint positive-width radial intervals I_l, for
example I_l=(2^(-l-1),2^(-l)]. On the first position coordinate in
(0,1), let s_l(x) be its l-th binary Rademacher sign, with arbitrary
measurable values on the dyadic null set. Every pattern of the first
N signs occurs on a set of positive position measure. Extend the
signs periodically, or define them arbitrarily outside this interval.

Define a time-independent measurable row by

  q(x,r omega)=m+epsilon s_l(x)  if r in I_l,
  q(x,r omega)=m                otherwise.          (3)

It is independent of velocity and direction, even in the increment,
and lies in [lambda,Lambda]. Therefore

  K(t,x,v,v+w)=q(x,|w|) |w|^(-d-sigma)

satisfies exactly the target's kernel hypotheses. No solution or
invariant law is being claimed.

Suppose, for contradiction, that this row has a representation

  q(t,z,r omega)=q_0(t,r,omega)+<b(t,r,omega),A(t,z,omega)>,
  ||b(t,r,omega)||<=B,   ||A(t,z,omega)||<=R,        (4)

with finite B,R, deterministic profiles, and one feature A independent
of radius. The feature may take values in any separable real Hilbert
space. The identities and bounds may hold almost everywhere.

Fix a time and direction for which Fubini gives these identities at
almost every phase and radius. On each I_l, average b and q_0 against
any fixed probability density in radius, and call the averages B_l
and q_l. Bochner integration and Jensen give ||B_l||<=B. The original
row is constant in radius on I_l, so for almost every phase

  q_l+<B_l,A(t,z,omega)>=m+epsilon s_l(x).

For any finite N, each sign pattern has positive phase measure in a
bounded position-velocity box. Choose one admissible phase point for
each pattern, outside the common null set. Equation (1) follows with
epsilon_l=epsilon. Hence B^2R^2>=N epsilon^2 for EVERY N, impossible.

Band averaging is essential only to avoid assigning meaning to a
factorization on an exceptional fixed radius. No pointwise
representative assumption is hidden in this argument.

## 3. Consequences for HFC and sharp square summability

HFC's countable representation has

  B_l=(b_j(r_l)/sqrt(c_j))_j,
  A_z=(sqrt(c_j) a_j(z))_j,
  ||B_l||^2<=K,    ||A_z||^2<=C_f=sum_j c_j.

The same band-averaged interpretation is used when needed. Thus any
HFC representation of N independent shell signs satisfies

  K C_f >= sum_{l<=N} epsilon_l^2.                  (5)

The lower bound holds over ALL alternative factorizations and all
deterministic baselines, not only the original shell coordinates.
Conversely, for disjoint shells and square-summable amplitudes, the
natural HFC representation has K=1 and C_f=sum_l epsilon_l^2.
Thus its budget is quantitatively sharp for this independent-sign
family.

Finite-N examples can also be made smooth in the phase variables:
take 2^N disjoint open phase balls, prescribe the corresponding sign
vector on smaller balls, and interpolate each component smoothly
inside [-1,1]. The same lower bound holds because every exact sign
pattern still occurs on positive measure. Ellipticity remains fixed
while the necessary factorization budget tends to infinity with N.

## 4. Precise research implication

The target's coefficient bounds alone cannot supply a structural
Hilbert feature budget. A theorem for a bounded feature class is a
proper theorem even if its constants are independent of Hilbert
dimension. Passing to infinitely many fixed-amplitude independent
shells is not a legal closure of that theorem.

This does not disprove the target. It constructs admissible kernels,
not a family of classical solutions violating every Hölder exponent.
It also does not rule out a projected-occupation argument, a kinetic
contact-set argument, or a physical-time estimate that uses the
original equation and its actual evolving populations. Those routes
would have to exploit information absent from this coefficient-only
factorization test.
